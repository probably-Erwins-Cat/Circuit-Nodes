"""Illustrative E10 assemblies based on the two E10-holder.png references."""

import math
import bpy


def turn(name, profile, material, x=0, y=0):
    vertices, faces = [], []
    for j, (r, z) in enumerate(profile):
        for i in range(96):
            a = math.tau * i / 96
            vertices.append((x + r * math.cos(a), y + r * math.sin(a), z))
            if j:
                u = (j - 1) * 96 + i
                v = (j - 1) * 96 + (i + 1) % 96
                faces.append((u, v, v + 96, u + 96))
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    mesh.materials.append(material)
    for p in mesh.polygons:
        p.use_smooth = True
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.scene.collection.objects.link(obj)
    return obj


def wire(points, radius, material):
    data = bpy.data.curves.new("Lamp wire", "CURVE")
    data.dimensions = "3D"
    data.bevel_depth = radius
    data.bevel_resolution = 3
    line = data.splines.new("POLY")
    line.points.add(len(points) - 1)
    for point, xyz in zip(line.points, points):
        point.co = (*xyz, 1)
    data.materials.append(material)
    bpy.context.scene.collection.objects.link(bpy.data.objects.new("Lamp wire", data))


def assemble(screw, mat):
    def finish(name, color, rough, metallic=0):
        m = bpy.data.materials.new(name)
        mat(m, color, rough, metallic)
        return m

    black = finish("Phenolic", (.012, .012, .014), .27)
    steel = finish("Nickel", (.67, .64, .58), .29, .92)
    dark = finish("Tungsten", (.085, .065, .054), .38, .8)
    glass = finish("Bulb glass", (.98, .995, 1), .035)
    shader = glass.node_tree.nodes.get("Principled BSDF")
    shader.inputs["Transmission Weight"].default_value = 1
    shader.inputs["IOR"].default_value = 1.48
    if screw:
        turn("Holder", [(0,1.71),(14.6,1.71),(15,2),(15,6.6),(14.97,6.9),
                        (14.7,7.1),(14.3,7.1),(7.5,7.1),(7.1,7.4),(7,8),
                        (7,21.3),(6.9,21.6),(6.6,21.7),(5.2,21.7),(5,21.4),
                        (5,8),(0,8)], black)
        for x,y in [(9.5,5.5),(-9.5,-5.5)]:
            turn("Terminal", [(0,7.1),(3,7.1),(3,7.5),(2.5,7.6),(2.5,8.5),
                              (2.3,8.9),(1.6,9.2),(.1,9.3)], steel,x,y)
            for axis in (0,1):
                bpy.ops.mesh.primitive_cube_add(size=1,location=(x,y,9.22))
                slot = bpy.context.object
                slot.dimensions = (3.3,.52,.15) if axis else (.52,3.3,.15)
                slot.data.materials.append(dark)
                slot.rotation_euler.z = x
        z = 21.7
    else:
        for x in (-5,5):
            turn("Socket lead", [(0,-.8),(.55,-.8),(.55,4.7),(0,4.7)], steel,x)
        turn("Socket", [(0,4),(5.3,4),(5.5,4.3),(5.5,16),(5.95,16.3),
                        (6,16.6),(5.8,16.9),(5,16.9),(5,5),(0,5)], steel)
        wire([(5.42*math.cos(i*.05),5.42*math.sin(i*.05),4.8+i*.02)
              for i in range(550)], .46, steel)
        z = 16.9
    turn("Bulb ferrule", [(0,z-2),(4.9,z-2),(4.9,z+1),(5,z+1.3),
                          (4.8,z+1.6),(4.2,z+1.6),(4,z+1),(0,z+1)], steel)
    profile = [(4.3,1),(4.3,2),(4.6,3),(5.6,5),(6.4,7),(6.7,9)]
    profile += [(6.7*math.cos(i*math.pi/48),9+7*math.sin(i*math.pi/48))
                for i in range(1,25)]
    turn("Glass envelope", [(r,z+h) for r,h in profile] +
         [(r*.96,z+h*.98) for r,h in reversed(profile)], glass)
    turn("Stem", [(1.8,z+1),(1.7,z+5),(1,z+6),(0,z+6)], glass)
    for sign in (-1,1):
        wire([(sign*.9,0,z+1),(sign*1.1,0,z+6),(sign*2.7,0,z+10)], .11, steel)
    wire([(-2.7+i*.015,.18*math.sin(i*.48),z+10+.18*math.cos(i*.48))
          for i in range(361)], .05, dark)
