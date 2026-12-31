"""Apply Circuit Nodes finishes to a prepared, millimetre-scale Blender scene."""

import re
import sys
from pathlib import Path

import bmesh
import bpy
from mathutils import noise


def role(obj):
    if obj.type != "MESH":
        return None
    for name in (obj.data.name, obj.name):
        name = re.sub(r"\.\d+$", "", name.lower())
        if name.endswith("_silkscreen"):
            return "ink"
        if name.endswith("_soldermask"):
            return "mask"
        if name == "plastic-carrier":
            return "housing"


def ink_edges(obj, scale):
    # KiCad exports flat ink faces. Subdivide only long perimeter edges.
    obj.data = obj.data.copy()
    bm = bmesh.new()
    bm.from_mesh(obj.data)
    bmesh.ops.remove_doubles(bm, verts=list(bm.verts), dist=0.0001 / scale)
    for _ in range(12):
        edges = [
            e for e in bm.edges if e.is_boundary and e.calc_length() * scale > 0.055
        ]
        if not edges:
            break
        bmesh.ops.bisect_edges(bm, edges=edges, cuts=1)
    bm.normal_update()
    for v in bm.verts:
        if v.is_boundary:
            n = v.normal
            delta = noise.noise_vector(v.co * (scale / 0.080), noise_basis="PERLIN_NEW")
            v.co += (delta - n * delta.dot(n)) * (0.024 / scale)
    bm.to_mesh(obj.data)
    bm.free()
    obj.data.update()
    solid = obj.modifiers.new("Ink deposit", "SOLIDIFY")
    solid.thickness = 0.025 / scale
    solid.offset = -1
    bevel = obj.modifiers.new("Ink edge", "BEVEL")
    bevel.width = 0.005 / scale
    bevel.segments = 2


# Noise frequency per mm, bump distance in mm, roughness limits.
FINISH = {
    "ink": (21, 0.003, 0.48, 0.62),
    "mask": (17, 0.004, 0.385, 0.535),
    "housing": (9, 0.016, 0.39, 0.65),
}


def finish(source, kind, scale):
    material = source.copy()
    material.name = "Circuit Nodes " + kind
    tree = material.node_tree
    add, link = tree.nodes.new, tree.links.new
    shader = next(n for n in tree.nodes if n.type == "BSDF_PRINCIPLED")
    frequency, depth, low, high = FINISH[kind]
    coord = add("ShaderNodeTexCoord")
    grain = add("ShaderNodeTexNoise")
    grain.inputs["Scale"].default_value = frequency * scale
    grain.inputs["Detail"].default_value = 2.5
    link(coord.outputs["Object"], grain.inputs["Vector"])
    rough = add("ShaderNodeMapRange")
    for key, value in zip(
        ("From Min", "From Max", "To Min", "To Max"), (0.25, 0.75, low, high)
    ):
        rough.inputs[key].default_value = value
    link(grain.outputs["Fac"], rough.inputs["Value"])
    link(rough.outputs[0], shader.inputs["Roughness"])
    # Stack on the existing copper relief and edge shading.
    normal = shader.inputs["Normal"]
    bump = add("ShaderNodeBump")
    bump.inputs["Distance"].default_value = depth
    bump.inputs["Strength"].default_value = 0.55 if kind == "housing" else 0.38
    if normal.links:
        link(normal.links[0].from_socket, bump.inputs["Normal"])
    link(grain.outputs["Fac"], bump.inputs["Height"])
    link(bump.outputs[0], normal)
    for node, x, y in [
        (coord, -1250, -500),
        (grain, -1000, -500),
        (rough, -720, -420),
        (bump, -470, -800),
    ]:
        node.location = (x, y)
        node.label = kind + " finish"
    return material


def mould_marks(material, scale):
    """Local XYZ in mm. X follows the magnets, +Y faces the solder tails."""
    tree = material.node_tree
    link = tree.links.new
    count = 0

    def node(kind):
        nonlocal count
        n = tree.nodes.new("ShaderNode" + kind)
        n.location = (-3900 + (count % 12) * 195, 1150 - (count // 12) * 370)
        count += 1
        return n

    def op(mode, *args):
        n = node("Math")
        n.operation = mode
        for socket, value in zip(n.inputs, args):
            if isinstance(value, (int, float)):
                socket.default_value = value
            else:
                link(value, socket)
        return n.outputs[0]

    def peak(distance, radius):
        v = op("MAXIMUM", 0, op("SUBTRACT", 1, op("DIVIDE", distance, radius)))
        return op("MULTIPLY", v, v)

    def delta(a, b):
        return op("ABSOLUTE", op("SUBTRACT", a, b))

    def length(a, b):
        return op("SQRT", op("ADD", op("MULTIPLY", a, a), op("MULTIPLY", b, b)))

    xyz = node("SeparateXYZ")
    link(node("TexCoord").outputs["Object"], xyz.inputs[0])
    x, y, z = [op("MULTIPLY", s, scale) for s in xyz.outputs]
    # Fine flash at the mould split, following the perimeter of the carrier.
    seam = op("MULTIPLY", 0.022, peak(op("ABSOLUTE", y), 0.057))
    # Four shallow ejector impressions with a narrow raised rim.
    radius = length(delta(op("ABSOLUTE", x), 2.24), delta(op("ABSOLUTE", z), 1.37))
    rim = op("MULTIPLY", 0.017, peak(delta(radius, 0.49), 0.063))
    dish = op("MULTIPLY", 0.023, peak(radius, 0.53))
    marks = op("MULTIPLY", op("GREATER_THAN", y, 1.97), op("SUBTRACT", rim, dish))
    # Small gate vestige on the broad side opposite the PCB.
    r = length(x, delta(y, 1.28))
    gate = op(
        "SUBTRACT",
        op("MULTIPLY", 0.036, peak(delta(r, 0.17), 0.155)),
        op("MULTIPLY", 0.047, peak(r, 0.15)),
    )
    gate = op("MULTIPLY", gate, op("GREATER_THAN", z, 1.96))
    height = op("ADD", op("ADD", marks, gate), seam)
    normal = tree.nodes.get("Principled BSDF").inputs["Normal"]
    relief = node("Bump")
    relief.label = "Parting line, ejectors and gate"
    relief.inputs["Distance"].default_value = 1.0
    link(normal.links[0].from_socket, relief.inputs["Normal"])
    link(height, relief.inputs["Height"])
    link(relief.outputs[0], normal)


def apply():
    cache = {}
    counts = dict.fromkeys(FINISH, 0)
    for obj in bpy.context.scene.objects:
        kind = role(obj)
        if not kind or obj.get("cn_finish"):
            continue
        scales = obj.matrix_world.to_scale()
        scale = max(scales)
        if not scale or min(scales) < scale * 0.999 or len(obj.material_slots) != 1:
            raise ValueError("Check scale or material slots on " + obj.name)
        slot = obj.material_slots[0]
        source = slot.material
        carrier = kind == "housing" and all(
            abs(actual - expected) < 0.02
            for actual, expected in zip(obj.dimensions, (14.5, 4, 4))
        )
        key = (source, kind, round(scale, 3), carrier)
        if key not in cache:
            cache[key] = finish(source, kind, scale)
            if carrier:
                mould_marks(cache[key], scale)
        if kind == "ink":
            ink_edges(obj, scale)
        slot = obj.material_slots[0]
        slot.link = "OBJECT"
        slot.material = cache[key]
        obj["cn_finish"] = kind
        counts[kind] += 1
    print("Applied finishes", counts)
    return counts


if __name__ == "__main__":
    dest = Path(sys.argv[sys.argv.index("--") + 1]).resolve()
    if dest == Path(bpy.data.filepath):
        raise ValueError("Choose a different output file from the input scene")
    if not any(apply().values()):
        raise ValueError("No untreated KiCad surfaces found")
    bpy.ops.wm.save_as_mainfile(filepath=str(dest))
