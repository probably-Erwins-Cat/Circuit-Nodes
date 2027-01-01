"""Fit the matching open base to a supported symbol-side scene."""

import math

import bmesh
import bpy as b
from bpy_extras.object_utils import world_to_camera_view
from mathutils import Vector


def assemble(path, size, node):
    sc = b.context.scene
    cam = sc.camera
    motor = node == "component_motor-with-propeller"
    tall = motor or node == "component_potentiometer_high-power"
    if motor:
        sc.render.resolution_x = 2400
        sc.render.resolution_y = 2100
    floor = b.data.objects["Plane"]

    def shader(name, color, rough, metal):
        m = b.data.materials.new(name)
        p = m.node_tree.nodes.get("Principled BSDF")
        p.inputs["Base Color"].default_value = (*color, 1)
        p.inputs["Roughness"].default_value = rough
        p.inputs["Metallic"].default_value = metal
        return m, p

    m, p = shader("Charcoal sintered nylon", (0.018, 0.019, 0.021), 0.77, 0)
    t = m.node_tree
    new = t.nodes.new
    link = t.links.new
    co = new("ShaderNodeTexCoord").outputs["Object"]
    grain = new("ShaderNodeTexNoise")
    grain.inputs["Scale"].default_value = 7.6
    grain.inputs["Detail"].default_value = 2.2
    link(co, grain.inputs[0])
    ramp = new("ShaderNodeValToRGB")
    for e, v, c in zip(
        ramp.color_ramp.elements,
        [0.24, 0.78],
        [(0.006, 0.006, 0.007, 1), (0.043, 0.043, 0.046, 1)],
    ):
        e.position = v
        e.color = c
    link(grain.outputs[0], ramp.inputs[0])
    link(ramp.outputs[0], p.inputs["Base Color"])
    fine = new("ShaderNodeTexVoronoi")
    fine.inputs["Scale"].default_value = 13
    link(co, fine.inputs[0])
    mix = new("ShaderNodeMixRGB")
    mix.inputs[0].default_value = 0.32
    link(grain.outputs[0], mix.inputs[1])
    link(fine.outputs[0], mix.inputs[2])
    bump = new("ShaderNodeBump")
    bump.inputs["Distance"].default_value = 0.166
    bump.inputs["Strength"].default_value = 0.78
    link(mix.outputs[0], bump.inputs["Height"])
    bev = new("ShaderNodeBevel")
    bev.samples = 4
    bev.inputs["Radius"].default_value = 0.115
    link(bump.outputs[0], bev.inputs["Normal"])
    link(bev.outputs[0], p.inputs["Normal"])
    screw, _ = shader("Black oxide", (0.056, 0.05, 0.048), 0.25, 0.84)
    # 90-degree cone meets 3 mm hole at the solder-mask surface.
    vs = []
    fs = []
    for i, (r, z) in enumerate(
        [
            (0, 1.15),
            (0.96, 1.15),
            (1.79, 1.98),
            (1.79, 2.035),
            (1.75, 2.075),
            (0, 2.075),
        ]
    ):
        for k in range(64):
            a = k * math.pi / 32
            vs.append((r * math.cos(a), r * math.sin(a), z))
            if i:
                j = (i - 1) * 64 + k
                l = (i - 1) * 64 + (k + 1) % 64
                fs.append((j, l, l + 64, j + 64))
    mesh = b.data.meshes.new("M2")
    mesh.from_pydata(vs, [], fs)

    bm = bmesh.new()
    bm.from_mesh(mesh)
    bmesh.ops.remove_doubles(bm, verts=list(bm.verts), dist=0.0001)
    bm.to_mesh(mesh)
    bm.free()
    head = b.data.objects.new("M2", mesh)
    sc.collection.objects.link(head)
    mesh.materials.append(screw)
    for _ in range(1):
        b.ops.mesh.primitive_cylinder_add(
            vertices=6, radius=0.866, depth=1.22, location=(0, 0, 1.87)
        )
        cut = b.context.object
        mod = head.modifiers.new("Hex socket", "BOOLEAN")
        mod.operation = "DIFFERENCE"
        mod.object = cut
        b.context.view_layer.objects.active = head
        b.ops.object.modifier_apply(modifier=mod.name)
        b.data.objects.remove(cut, do_unlink=True)
    mod = head.modifiers.new("Edge", "BEVEL")
    mod.width = 0.028
    mod.segments = 3
    xs = (-16, 16) if size == "1x1" else (-36, -4, 4, 36)
    ys = xs if size == "2x2" else (-16, 16)
    holes = [(x, y) for y in ys for x in xs if max(abs(x), abs(y)) >= 16]
    if node == "component_potentiometer_slider_screw-mounted":
        holes.extend([(-28, 0), (28, 0)])
    for i, (x, y) in enumerate(holes):
        ob = head if not i else head.copy()
        if i:
            sc.collection.objects.link(ob)
        ob.location = (x, y, 0)
        if y == 0:
            ob.location.z = 0.5
        ob.rotation_euler.z = i * 0.75 + 0.29
        b.ops.mesh.primitive_cylinder_add(
            vertices=32, radius=0.96, depth=4 if y == 0 else 7,
            location=(x, y, -0.3 if y == 0 else -1.82)
        )
        b.context.object.data.materials.append(screw)

    b.ops.wm.stl_import(filepath=str(path))
    base = b.context.object
    base.location.z = -19.925
    if size == "1x2":
        base.rotation_euler.z = -math.pi / 2
        base.location.x = -20
    elif size == "2x2":
        base.location.x = base.location.y = -20
    base.data.materials.append(m)
    cam.data.lens = 329
    cam.data.dof.aperture_fstop = 0.12
    floor.location.z = -20.685
    cam.data.shift_x = cam.data.shift_y = 0
    b.context.view_layer.update()
    pts = [
        world_to_camera_view(sc, cam, base.matrix_world @ v.co)
        for v in list(base.data.vertices)[::10]
    ]
    if tall:
        # Include the shaft and propeller in the projected product bounds.
        cam.data.dof.aperture_fstop = 0.32
        tips = [o.matrix_world @ v.co for o in sc.objects if o.type == "MESH"
                and max((o.matrix_world @ Vector(c)).z for c in o.bound_box) > 10
                for v in o.data.vertices]
        pts.extend(world_to_camera_view(sc, cam, p) for p in tips)
    bulb = b.data.objects.get("Glass envelope")
    if not bulb and any("component_inductance_THT" in o.data.name
                        for o in sc.objects if o.type == "MESH"):
        bulb = next(o for o in sc.objects if o.type == "MESH"
                    and o.data.name.startswith("Open CASCADE"))
    if bulb:
        cam.data.dof.aperture_fstop = 0.24
        pts.extend(world_to_camera_view(sc, cam, bulb.matrix_world @ v.co)
                   for v in bulb.data.vertices)
    if size != "1x1" or bulb:
        span = max(max(p[j] for p in pts) - min(p[j] for p in pts) for j in (0, 1))
        cam.data.lens *= (0.965 if motor else 0.90) / span
        b.context.view_layer.update()
        pts = [world_to_camera_view(sc, cam, base.matrix_world @ v.co) for v in base.data.vertices]
        if tall:
            pts.extend(world_to_camera_view(sc, cam, p) for p in tips)
        if bulb:
            pts.extend(world_to_camera_view(sc, cam, bulb.matrix_world @ v.co)
                       for v in bulb.data.vertices)
    for i, attr in enumerate(["shift_x", "shift_y"]):
        lo = min(p[i] for p in pts)
        hi = max(p[i] for p in pts)
        ratio = sc.render.resolution_y / sc.render.resolution_x if i else 1
        setattr(cam.data, attr, (lo + hi - 1) * ratio / 2)
    if motor:
        # Leave space for the logo and keep the lower base tabs inside the frame.
        cam.data.shift_y -= 0.042
    cam.data.dof.focus_distance = cam.location.length
