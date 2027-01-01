"""Blender 5.2 Cycles scene builder. Invoked by render.py."""

import json
import math
import random
import sys
from pathlib import Path

import bpy as b
from mathutils import Matrix, Vector

sys.path.insert(0, str(Path(__file__).resolve().parent))
import finishes
import milled_edges

folder, face, device, quality = sys.argv[sys.argv.index("--") + 1 :]
w = Path(folder)
sc = b.context.scene


def render():
    sc.render.engine = "CYCLES"
    if quality == "draft":
        sc.render.resolution_percentage = 50
        sc.cycles.samples = 8
    sc.cycles.device = "CPU"
    if device != "CPU":
        pref = b.context.preferences.addons["cycles"].preferences
        for backend in ["OPTIX", "CUDA", "HIP"] if device == "AUTO" else [device]:
            try:
                pref.compute_device_type = backend
                pref.get_devices()
            except (TypeError, RuntimeError):
                continue
            if any(d.type == backend for d in pref.devices):
                for d in pref.devices:
                    d.use = d.type == backend
                sc.cycles.device = "GPU"
                break
        if sc.cycles.device == "CPU" and device != "AUTO":
            raise ValueError("Unavailable Cycles backend: " + device)
    sc.render.image_settings.file_format = "PNG"
    sc.render.filepath = str(w / (face + "-raw.png"))
    b.ops.render.render(write_still=True)


def mat(m, c, rough, metal=0, grain=0):
    t = m.node_tree
    t.nodes.clear()
    new = t.nodes.new
    link = t.links.new
    p = new("ShaderNodeBsdfPrincipled")
    link(p.outputs[0], new("ShaderNodeOutputMaterial").inputs[0])
    p.inputs["Base Color"].default_value = (*c, 1)
    p.inputs["Metallic"].default_value = metal
    p.inputs["Roughness"].default_value = rough
    if grain:
        noise = new("ShaderNodeTexNoise")
        noise.inputs["Scale"].default_value = grain
        link(new("ShaderNodeTexCoord").outputs["Object"], noise.inputs[0])
        bump = new("ShaderNodeBump")
        bump.inputs["Strength"].default_value = 0.22
        bump.inputs["Distance"].default_value = 0.000018
        link(noise.outputs[0], bump.inputs["Height"])
        link(bump.outputs[0], p.inputs["Normal"])
    return p


def fillet(name, x, y, side, along, pin=False, turn=0):
    cap = name.startswith("C")
    tvs = name == "D1"
    width = 0.48 if tvs else 0.85
    height = (0.84 if cap else 0.42 if tvs else 0.635) * random.uniform(0.93, 1.08)
    inner = 1.09 if tvs else 1.235
    lip = 1.40 if tvs else 1.60
    end = (2.05 if tvs else 2.155) + random.uniform(-0.026, 0.026)
    phase = random.random() * 6.28
    if name == "R2512":
        width, inner, lip, end, height = 1.68, 2.64, 3.15, 3.75, 0.86
    verts = []
    faces = []
    for j, (h, f, span) in enumerate(
        [
            (0, 1, 0.97),
            (0.11, 1, 1),
            (0.2, 0.87, 1),
            (0.31, 0.52, 0.99),
            (0.51, 0.22, 0.975),
            (0.79, 0.095, 0.96),
            (0.96, 0.038, 0.93),
            (1, -0.12, 0.87),
            (1.01, -0.33, 0.68),
        ]
    ):
        for k in range(48):
            t = math.pi * k / 24
            q = lambda u: math.copysign(abs(u) ** 0.46, u)
            z = 1.608 + h * height * (
                1 + 0.06 * math.sin(3 * t + phase) + 0.055 * math.cos(t - phase)
            )
            outer = lip + (end - lip) * f
            u = side * (inner + outer + (outer - inner) * q(math.cos(t))) / 2
            v = span * width * q(math.sin(t)) * (1 + 0.019 * math.sin(4 * t + phase))
            if pin:
                rad = (0.38 + 0.42 * f) * (1 + 0.03 * math.sin(3 * t + phase))
                u, v = rad * math.cos(t), rad * math.sin(t)
            verts.append((x + u, y + v, z) if along else (x - v, y + u, z))
            if j:
                a = (j - 1) * 48 + k
                d = (j - 1) * 48 + (k + 1) % 48
                faces.append((a, d, d + 48, a + 48)[::side])
    faces.extend([tuple(range(48))[::-side], tuple(range(384, 432))[::side]])
    mesh = b.data.meshes.new(name + " fillet")
    mesh.from_pydata(verts, [], faces)
    mesh.materials.append(solder)
    joint = b.data.objects.new(name + " solder " + str(side), mesh)
    if turn:
        pivot = Vector((x, y, 0))
        mesh.transform(
            Matrix.Translation(pivot)
            @ Matrix.Rotation(turn, 4, "Z")
            @ Matrix.Translation(-pivot)
        )
    sc.collection.objects.link(joint)
    for poly in mesh.polygons:
        poly.use_smooth = True
    joint.modifiers.new("Smooth", "SUBSURF").render_levels = 1


def microfinish(m, frequency, depth, roughness, spread):
    tree = m.node_tree
    add, link = tree.nodes.new, tree.links.new
    shader = tree.nodes.get("Principled BSDF")
    grain = add("ShaderNodeTexNoise")
    grain.inputs["Scale"].default_value = frequency
    grain.inputs["Detail"].default_value = 3
    link(add("ShaderNodeNewGeometry").outputs["Position"], grain.inputs["Vector"])
    variation = add("ShaderNodeMapRange")
    variation.inputs["To Min"].default_value = roughness - spread
    variation.inputs["To Max"].default_value = roughness + spread
    link(grain.outputs["Fac"], variation.inputs["Value"])
    link(variation.outputs[0], shader.inputs["Roughness"])
    bump = add("ShaderNodeBump")
    bump.inputs["Distance"].default_value = depth
    bump.inputs["Strength"].default_value = 0.32
    link(grain.outputs["Fac"], bump.inputs["Height"])
    link(bump.outputs[0], shader.inputs["Normal"])


def contact_shadows(m):
    # Confine contact shading to the mask within a millimetre of geometry.
    tree = m.node_tree
    add, link = tree.nodes.new, tree.links.new
    ao = add("ShaderNodeAmbientOcclusion")
    ao.samples = 8
    ao.inputs["Distance"].default_value = 0.85
    weight = add("ShaderNodeMapRange")
    weight.inputs["To Min"].default_value = 0.58
    link(ao.outputs["AO"], weight.inputs["Value"])
    mix = add("ShaderNodeMixShader")
    dark = add("ShaderNodeBsdfDiffuse")
    dark.inputs["Color"].default_value = (0, 0, 0, 1)
    link(weight.outputs[0], mix.inputs[0])
    link(dark.outputs[0], mix.inputs[1])
    link(tree.nodes.get("Principled BSDF").outputs[0], mix.inputs[2])
    link(mix.outputs[0], tree.nodes.get("Material Output").inputs["Surface"])


def configure_materials():
    silver = (0.69, 0.68, 0.65)
    for m in list(b.data.materials):
        role = m.name.split(".")[0]
        if not role.startswith("CN_"):
            continue
        if role in ("CN_pad", "CN_copper", "CN_metal"):
            mat(m, silver, 0.4, 0.88)
        elif role == "CN_plastic-carrier":
            mat(m, (0.009, 0.010, 0.012), 0.45)
            microfinish(m, 5, 0.002, 0.46, 0.08)
        elif role == "CN_pogo-pin":
            mat(m, (0.96, 0.55, 0.105), 0.23, 0.94)
        elif role == "CN_magnet":
            mat(m, (0.53, 0.54, 0.56), 0.25, 0.95)
        elif role == "CN_ceramic":
            ceramic = mat(m, (0.27, 0.125, 0.051), 0.31)
            ceramic.inputs["Coat Weight"].default_value = 0.13
            ceramic.inputs["Coat Roughness"].default_value = 0.24
            microfinish(m, 19, 0.0016, 0.31, 0.09)
        elif role == "CN_body":
            mat(m, (0.012, 0.013, 0.014), 0.52)
            microfinish(m, 14, 0.004, 0.52, 0.14)
        elif role == "CN_soldermask":
            mat(m, (0.003, 0.004, 0.006), 0.35, 0, 18000)
            contact_shadows(m)
        elif role == "CN_PCB":
            mat(m, (0.70, 0.68, 0.59), 0.59, 0, 12000)
        elif role == "CN_silkscreen":
            mat(m, (0.87, 0.88, 0.86), 0.52)
        else:
            mat(m, (0.012, 0.013, 0.014), 0.35)
        if role in ("CN_pad", "CN_copper", "CN_silkscreen"):
            continue
        t = m.node_tree
        new = t.nodes.new
        link = t.links.new
        p = t.nodes.get("Principled BSDF")
        if role == "CN_PCB":
            vec = new("ShaderNodeVectorMath")
            vec.operation = "MULTIPLY"
            vec.inputs[1].default_value = (9, 9, 48)
            link(new("ShaderNodeNewGeometry").outputs["Position"], vec.inputs[0])
            fibers = new("ShaderNodeTexNoise")
            fibers.inputs["Scale"].default_value = 1
            fibers.inputs["Detail"].default_value = 4
            link(vec.outputs[0], fibers.inputs[0])
            r = new("ShaderNodeValToRGB")
            link(fibers.outputs[0], r.inputs[0])
            for e, v, c in zip(
                r.color_ramp.elements,
                [0.29, 0.71],
                [(0.23, 0.20, 0.14, 1), (0.91, 0.88, 0.75, 1)],
            ):
                e.position = v
                e.color = c
            link(r.outputs[0], p.inputs[0])
            bump = new("ShaderNodeBump")
            bump.inputs["Distance"].default_value = 0.013
            link(fibers.outputs[0], bump.inputs["Height"])
            link(bump.outputs[0], p.inputs["Normal"])
        bevel = new("ShaderNodeBevel")
        bevel.samples = 6
        bevel.inputs["Radius"].default_value = (
            0.09
            if role in ("CN_plastic-carrier", "CN_PCB", "CN_soldermask", "CN_ceramic")
            else 0.062
        )
        if p.inputs["Normal"].links:
            link(p.inputs["Normal"].links[0].from_socket, bevel.inputs["Normal"])
        link(bevel.outputs[0], p.inputs["Normal"])


def placement_variations():
    # Keep both views identical. Offset only known two-terminal SMD packages.
    offsets = {}
    for obj in list(sc.objects):
        if not any(
            child.type == "MESH"
            and child.data.name.startswith(("C_1206_", "R_1206_", "D_SOD-323"))
            for child in obj.children
        ):
            continue
        rng = random.Random("placement-" + obj.name)
        dx, dy = (rng.uniform(-0.1, 0.1) for _ in range(2))
        turn = math.radians(rng.uniform(-2.0, 2.0))
        pivot = obj.matrix_world.translation.copy()
        transform = (
            Matrix.Translation(pivot + Vector((dx, dy, 0)))
            @ Matrix.Rotation(turn, 4, "Z")
            @ Matrix.Translation(-pivot)
        )
        obj.matrix_world = transform @ obj.matrix_world
        offsets[obj.name] = turn
    b.context.view_layer.update()
    print("SMD placements:", len(offsets))
    return offsets


def mlcc_details(offsets):
    random.seed(45)
    for obj in list(sc.objects):
        name = obj.name
        if name in ("R1", "R2", "D1") or (name.startswith("C") and name[1:].isdigit()):
            b.context.view_layer.update()
            x, y, _ = obj.matrix_world.translation
            for side in (-1, 1):
                fillet(name, x, y, side, name == "R1", turn=offsets.get(name, 0))

    for name, mark in [("R1", "10R0"), ("R2", "1005")]:
        o = b.data.objects[name]
        b.context.view_layer.update()
        x, y, _z = o.matrix_world.translation
        top = max(
            (child.matrix_world @ Vector(v)).z
            for child in o.children
            for v in child.bound_box
        )
        b.ops.object.text_add(
            location=(x, y, top + 0.007),
            rotation=(0, 0, offsets.get(name, 0) + (0 if name == "R1" else 1.5708)),
        )
        txt = b.context.object.data
        txt.body = mark
        txt.align_x = "CENTER"
        txt.align_y = "CENTER"
        txt.size = 0.76
        txt.materials.append(b.data.materials["CN_silkscreen"])


def set_relief(m):
    t = m.node_tree
    new = t.nodes.new
    link = t.links.new
    geo = new("ShaderNodeNewGeometry")
    uv = new("ShaderNodeVectorMath")
    uv.operation = "MULTIPLY_ADD"
    uv.inputs[1].default_value = (1 / width, 1 / height, 0)
    uv.inputs[2].default_value = (0.5, 0.5, 0)
    rotate = new("ShaderNodeVectorRotate")
    rotate.rotation_type = "Z_AXIS"
    rotate.inputs["Angle"].default_value = -math.radians(angle)
    link(geo.outputs["Position"], rotate.inputs["Vector"])
    link(rotate.outputs[0], uv.inputs[0])
    tex = new("ShaderNodeTexImage")
    tex.image = b.data.images.load(
        str((w / (face + "-copper.png")).resolve()), check_existing=True
    )
    tex.image.colorspace_settings.name = "Non-Color"
    tex.extension = "EXTEND"
    link(uv.outputs[0], tex.inputs[0])
    relief = new("ShaderNodeBump")
    relief.inputs["Distance"].default_value = 0.026
    link(tex.outputs[0], relief.inputs["Height"])
    link(
        t.nodes.get("Principled BSDF").inputs["Normal"].links[0].from_socket,
        relief.inputs["Normal"],
    )
    link(relief.outputs[0], t.nodes.get("Principled BSDF").inputs["Normal"])


def connectors():
    pads = [o for o in sc.objects if o.type == "MESH" and "_pad" in o.data.name.lower()]
    points = [o.matrix_world @ v.co for o in pads for v in o.data.vertices]
    # F.Cu and flipped B.Cu have different offsets in the KiCad GLB.
    pad_surface = max(v.z for v in points)
    pins = [o for o in sc.objects if o.name.startswith("pogo-pin") and o.type == "MESH"]
    for o in pins:
        vs = [o.matrix_world @ v.co for v in o.data.vertices]
        top = max(v.z for v in vs)
        bottom = min(v.z for v in vs)
        if top > thickness + 2 and bottom < -0.1:
            tail = [v for v in vs if v.z < 0]
            x, y = [
                (min(v[i] for v in tail) + max(v[i] for v in tail)) / 2 for i in [0, 1]
            ]
            fillet("J", x, y, 1, True, True)
            continue
        tip = [v for v in vs if v.z > thickness + 0.165]
        if not tip:
            continue
        p = Vector(
            [(min(v[i] for v in tip) + max(v[i] for v in tip)) / 2 for i in range(3)]
        )
        ring = [
            v
            for v in points
            if v.z > pad_surface - 0.01 and math.hypot(v.x - p.x, v.y - p.y) < 1.17
        ]
        if not ring:
            raise ValueError("Cannot identify pad for " + o.name)
        x, y = [(min(v[i] for v in ring) + max(v[i] for v in ring)) / 2 for i in [0, 1]]
        r = max(math.hypot(v.x - x, v.y - y) for v in ring) + 0.015
        base = max(v.z for v in ring)
        h = max(0.61, top - base + 0.20)
        radius = (r * r + h * h) / (2 * h)
        z = base + h - radius
        if not 0.7 < r < 1.1 or not all(
            (v.x - x) ** 2 + (v.y - y) ** 2 + (v.z - z) ** 2 < radius**2 for v in tip
        ):
            raise ValueError("Check connector " + o.name)
        b.ops.mesh.primitive_uv_sphere_add(
            segments=80, ring_count=48, radius=radius, location=(x, y, z)
        )
        cap = b.context.object
        cap.name = "Solder dome " + o.name
        cap.data.materials.append(solder)
        b.ops.object.shade_smooth()
    print("Magnetic contacts:", len(pins))


def studio():
    bottom = min(
        (o.matrix_world @ Vector(v)).z
        for o in sc.objects
        if o.type == "MESH"
        for v in o.bound_box
    )
    b.ops.mesh.primitive_plane_add(size=500, location=(0, 0, bottom - 0.01))
    floor = b.context.object
    m = b.data.materials.new("Green textile")
    floor.data.materials.append(m)
    p = mat(m, (0.1, 0.24, 0.06), 0.82)
    t = m.node_tree
    new = t.nodes.new
    link = t.links.new
    co = new("ShaderNodeTexCoord").outputs["Object"]

    fabric = Path(__file__).resolve().parent / "assets" / "green-weave.jpg"
    if not fabric.is_file():
        raise FileNotFoundError(f"Restore the bundled studio texture: {fabric}")
    mapping = new("ShaderNodeMapping")
    mapping.inputs["Scale"].default_value = (42 / 5184, 42 / 3888, 1)
    mapping.inputs["Location"].default_value = (0.48, 0.5, 0)
    link(co, mapping.inputs[0])
    cloth = new("ShaderNodeTexImage")
    cloth.extension = "MIRROR"
    cloth.image = b.data.images.load(str(fabric.resolve()))
    link(mapping.outputs[0], cloth.inputs[0])
    tone = new("ShaderNodeHueSaturation")
    tone.inputs["Value"].default_value = 1.15
    tone.inputs["Saturation"].default_value = 0.76
    link(cloth.outputs[0], tone.inputs["Color"])
    link(tone.outputs[0], p.inputs["Base Color"])
    bump = new("ShaderNodeBump")
    bump.inputs["Strength"].default_value = 0.6
    bump.inputs["Distance"].default_value = 0.056
    link(cloth.outputs[0], bump.inputs["Height"])
    link(bump.outputs[0], p.inputs["Normal"])

    sc.world = b.data.worlds.new("Studio")
    world = sc.world.node_tree
    world.nodes.clear()
    env = world.nodes.new("ShaderNodeTexEnvironment")
    hdri = Path(b.utils.system_resource("DATAFILES")) / "studiolights/world/studio.exr"
    env.image = b.data.images.load(str(hdri))
    background = world.nodes.new("ShaderNodeBackground")
    background.inputs["Strength"].default_value = 0.48
    world.links.new(env.outputs[0], background.inputs["Color"])
    world.links.new(
        background.outputs[0], world.nodes.new("ShaderNodeOutputWorld").inputs[0]
    )

    def aim(o):
        o.rotation_euler = (
            (Vector((0, 0, 1.4)) - o.location).to_track_quat("-Z", "Y").to_euler()
        )

    for pos, power, size, depth, col in [
        ((39, -22, 54), 78000, 45, 34, (1, 0.94, 0.87)),
        ((-47, -19, 36), 16000, 46, 22, (0.77, 0.88, 1)),
        ((6, 51, 29), 27000, 58, 8, (0.93, 0.97, 1)),
        ((70, 39, 55), 10500, 14, 42, (1, 0.96, 0.91)),
    ]:
        b.ops.object.light_add(type="AREA", location=Vector(pos) * factor)
        o = b.context.object
        aim(o)
        o.data.energy = power * factor**2
        o.data.shape = "RECTANGLE"
        o.data.size = size * factor
        o.data.size_y = depth * factor
        o.data.color = col
    b.ops.object.camera_add(location=Vector((-263.64, -245.05, 404)) * factor)
    cam = b.context.object
    sc.camera = cam
    aim(cam)
    cam.rotation_euler.rotate_axis("Z", 0.682)
    cam.data.lens = 396
    cam.data.shift_x = -0.004
    cam.data.shift_y = -0.008

    cam.data.clip_end = 4000
    cam.data.dof.use_dof = True
    cam.data.dof.focus_distance = (cam.location - Vector((0, 0, 2))).length
    cam.data.dof.aperture_fstop = 0.065
    sc.render.engine = "CYCLES"
    sc.cycles.samples = 48
    sc.cycles.use_denoising = True

    sc.render.resolution_x = round(1800 * max(1, width / height))
    sc.render.resolution_y = round(1800 * max(1, height / width))
    sc.render.resolution_percentage = 100
    sc.view_settings.look = "AgX - Medium High Contrast"


if b.data.filepath:
    render()
else:
    job = json.loads((w / (face + ".json")).read_text())
    low, high = job["low"], job["high"]
    thickness = high[1] - low[1]
    width, height = job["width"], job["height"]
    # Blender's AUTO sensor fit uses the long edge of a landscape frame.
    factor = max(width, height) / 40
    b.ops.wm.read_factory_settings(use_empty=True)
    b.ops.import_scene.gltf(filepath=str(w / "studio.glb"))
    sc = b.context.scene
    for o in list(sc.objects):
        if not o.parent:
            o.scale *= 1000
            o.location = o.location * 1000 + Vector(
                (-(high[0] + low[0]) / 2, (high[2] + low[2]) / 2, 0.075 - low[1])
            )
    b.context.view_layer.update()
    configure_materials()
    solder = b.data.materials.new("Satin solder")
    mat(solder, (0.48, 0.49, 0.5), 0.48, 0.84)
    microfinish(solder, 10, 0.006, 0.48, 0.19)
    offsets = placement_variations()
    if job["mlcc"]:
        mlcc_details(offsets)
    else:
        print("General board profile: no package-specific SMD solder or markings")
    b.context.view_layer.update()
    board = job["board"]
    angle = board.get("board_rotation_degrees", 0) + (
        board.get("bottom_rotation_degrees", 0) if face == "BOTTOM" else 0
    )
    if not job["front"]:
        # KiCad views B.Cu by turning the board about Y. Our photo flip is about X.
        angle += 180
        flip = Matrix.Translation((0, 0, thickness + 0.2)) @ Matrix.Rotation(
            math.pi, 4, "X"
        )
        for o in sc.objects:
            if not o.parent:
                o.matrix_world = flip @ o.matrix_world
    b.context.view_layer.update()
    counts = finishes.apply()
    if not counts["mask"]:
        raise ValueError("Missing mask geometry")
    # Keep the opposite face untouched even when both sides share a finish.
    relief_materials = {}
    for o in sc.objects:
        if o.get("cn_finish") not in ("mask", "ink"):
            continue
        if (o.matrix_world @ o.data.vertices[0].co).z <= thickness / 2:
            continue
        slot = o.material_slots[0]
        source = slot.material
        if source not in relief_materials:
            relief_materials[source] = source.copy()
            set_relief(relief_materials[source])
        slot.material = relief_materials[source]
    if face == "TOP":
        import tht

        if board["name"] == "component_resistor_SMT_top-mount":
            random.seed(2512)
            for side in (-1, 1):
                fillet("R2512", 0, 0, side, True)
        if job.get("assembly") and board["name"].startswith("component_lamp-E10_"):
            import lamps

            lamps.assemble(board["name"].endswith("screw-socket"), mat)
        if board["name"] == "component_fuse-PolyFuse":
            for obj in sc.objects:
                if obj.type == "MESH" and obj.data.name.startswith("FUSE-TH_"):
                    inv = obj.matrix_world.inverted()
                    for v in obj.data.vertices:
                        p = obj.matrix_world @ v.co
                        if p.z > thickness + 0.62:
                            p.z = thickness + 0.62
                            v.co = inv @ p
        # Plug-in LED leads must stay removable. Fixed leads wet both faces.
        if board["name"] not in (
            "component_LED_replacable", "component_LED_replacable_precision",
        ):
            b.context.view_layer.update()
            fixed = board["name"] in ("component_inductance_THT", "component_lamp-E10_THT")
            joints = tht.apply(sc, thickness / 2, solder, fixed, board["name"])
            if fixed and joints != 2:
                raise ValueError(f"Expected two soldered leads on {board['name']}, found {joints}")
    connectors()
    milled_edges.apply()
    for o in sc.objects:
        if not o.parent:
            o.matrix_world = (
                Matrix.Rotation(math.radians(angle), 4, "Z") @ o.matrix_world
            )
    b.context.view_layer.update()
    studio()
    if job.get("assembly"):
        import open_base

        open_base.assemble(w / "open.stl", job["base_size"], board["name"])
    b.ops.file.pack_all()
    sc.render.filepath = "//" + face + "-raw.png"
    b.ops.wm.save_as_mainfile(filepath=str(w / (face + ".blend")))
    render()
