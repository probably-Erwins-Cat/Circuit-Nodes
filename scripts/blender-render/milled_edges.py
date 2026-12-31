"""Add a thin milled FR4 skin to a horizontal KiCad board in mm scene units."""

import math
import random
import re
import sys
from pathlib import Path

import bmesh
import bpy
from mathutils import Vector, noise


def outline(board):
    mesh = bmesh.new()
    mesh.from_mesh(board.data)
    mesh.transform(board.matrix_world)
    bmesh.ops.remove_doubles(mesh, verts=list(mesh.verts), dist=0.0005)
    top = max(v.co.z for v in mesh.verts)
    edges = [
        e
        for e in mesh.edges
        if all(abs(v.co.z - top) < 0.001 for v in e.verts)
        and any(abs(f.normal.z) < 0.1 for f in e.link_faces)
    ]
    adj = {}
    for edge in edges:
        for v in edge.verts:
            adj.setdefault(v, []).append(edge.other_vert(v))
    loops = []
    while adj:
        v = start = next(iter(adj))
        loop = []
        while True:
            loop.append(v.co.copy())
            pair = adj.pop(v)
            if len(pair) != 2:
                raise ValueError("Expected simple closed KiCad outline")
            v = next((p for p in pair if p in adj), start)
            if v == start:
                break
        loops.append(loop)
    mesh.free()

    def area(loop):
        return sum(a.x * b.y - b.x * a.y for a, b in zip(loop, loop[1:] + loop[:1]))

    outer = max(loops, key=lambda ring: abs(area(ring)))
    if area(outer) < 0:
        outer.reverse()
    return outer


def apply():
    scene = bpy.context.scene
    if scene.objects.get("Milled FR4 perimeter"):
        raise ValueError("Perimeter already present")

    def find(role):
        return [
            o
            for o in scene.objects
            if o.type == "MESH"
            and re.search("_" + role + r"(?:\.\d+)?$", o.data.name, re.IGNORECASE)
        ]

    (board,) = find("PCB")
    zs = [
        (o.matrix_world @ v.co).z for o in find("soldermask") for v in o.data.vertices
    ]
    low, high = min(zs), max(zs)
    if not 0.25 < high - low < 5:
        raise ValueError("Check board orientation and mm scale")
    outer = outline(board)
    rng = random.Random(147)
    verts, faces, fibers = [], [], []
    for a, b in zip(outer, outer[1:] + outer[:1]):
        tangent = (b - a).normalized()
        normal = Vector((tangent.y, -tangent.x, 0))
        count = math.ceil((b - a).length / 0.035)
        for i in range(count):
            p = a.lerp(b, i / count)
            waviness = noise.noise(p * 4, noise_basis="PERLIN_NEW")
            depth = 0.022 + 0.009 * waviness + rng.uniform(-0.005, 0.005)
            lip = 0.016 + 0.008 * waviness + rng.uniform(-0.007, 0.007)
            # Round the transition from mask to laminate, with slight breakout.
            profile = [(-lip, low + 0.002), (0.002, low), (depth, low + 0.06)]
            for j in range(1, 13):
                z = low + (high - low) * j / 13
                profile.append((depth + rng.uniform(-0.004, 0.004), z))
            profile.extend(
                [
                    (depth, high - 0.065),
                    (0.013, high - 0.022),
                    (0.001, high + 0.003),
                    (-lip, high + 0.004),
                    (-lip - 0.012, high - 0.005),
                ]
            )
            stride = len(profile)
            for offset, z in profile:
                v = p + normal * offset
                v.z = z
                verts.append(v)
            if rng.random() < 0.055:
                root = p + normal * 0.009
                root.z = high - rng.uniform(0.012, 0.13)
                tip = (
                    root
                    + normal * rng.uniform(0.025, 0.055)
                    + tangent * rng.uniform(-0.06, 0.06)
                )
                tip.z += rng.uniform(-0.022, 0.035)
                fibers.append((root, tip, tangent))
    for k in range(0, len(verts), stride):
        nxt = (k + stride) % len(verts)
        for j in range(stride - 1):
            faces.append((k + j, nxt + j, nxt + j + 1, k + j + 1))
    for root, tip, tangent in fibers:
        k = len(verts)
        verts.extend(
            [
                root - tangent * 0.009,
                root + tangent * 0.009,
                root + Vector((0, 0, 0.013)),
                tip,
            ]
        )
        faces.extend([(k, k + 1, k + 3), (k + 1, k + 2, k + 3), (k + 2, k, k + 3)])
    mesh = bpy.data.meshes.new("Routed laminate")
    mesh.from_pydata(verts, [], faces)
    laminate = board.material_slots[0].material.copy()
    laminate.name = "Milled FR4 - muted green"
    tree = laminate.node_tree
    shader = next(n for n in tree.nodes if n.type == "BSDF_PRINCIPLED")
    color = shader.inputs["Base Color"]
    tint = tree.nodes.new("ShaderNodeMixRGB")
    tint.blend_type = "MULTIPLY"
    tint.inputs[0].default_value = 1
    tint.inputs[2].default_value = (0.44, 0.60, 0.40, 1)
    if color.links:
        tree.links.new(color.links[0].from_socket, tint.inputs[1])
    else:
        tint.inputs[1].default_value = color.default_value
    tree.links.new(tint.outputs[0], color)
    mesh.materials.append(laminate)
    for face in mesh.polygons:
        face.use_smooth = True
    scene.collection.objects.link(bpy.data.objects.new("Milled FR4 perimeter", mesh))


if __name__ == "__main__":
    dest = Path(sys.argv[sys.argv.index("--") + 1]).resolve()
    if dest.exists():
        raise FileExistsError(dest)
    apply()
    bpy.ops.wm.save_as_mainfile(filepath=str(dest))
