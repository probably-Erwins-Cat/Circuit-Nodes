"""Build solder on populated plated holes from the imported KiCad geometry."""

import math

import bpy
import bmesh
from mathutils import Vector


def pads(obj, middle):
    # Weld split GLB normals before grouping individual plated pads.
    bm = bmesh.new()
    bm.from_mesh(obj.data)
    bm.transform(obj.matrix_world)
    bmesh.ops.remove_doubles(bm, verts=list(bm.verts), dist=0.0005)
    remaining = set(bm.verts)
    while remaining:
        group = [remaining.pop()]
        for v in group:
            for e in v.link_edges:
                other = e.other_vert(v)
                if other in remaining:
                    group.append(other)
                    remaining.remove(other)
        lo = [min(v.co[i] for v in group) for i in range(3)]
        hi = [max(v.co[i] for v in group) for i in range(3)]
        if lo[2] < middle < hi[2]:
            yield (*[(lo[i]+hi[i])/2 for i in range(2)], hi[2],
                   *[(hi[i]-lo[i])/2 for i in range(2)])
    bm.free()


def leads(scene, middle):
    for obj in scene.objects:
        if obj.type != "MESH":
            continue
        name = obj.data.name.lower()
        if name.startswith(("pogo-pin", "plastic-carrier", "magnet")):
            continue
        if any(s in name for s in ("_pad", "_copper", "_pcb", "_soldermask", "_silkscreen", "_via")):
            continue
        z = [(obj.matrix_world @ v).z for v in map(Vector, obj.bound_box)]
        if not min(z) < middle < max(z):
            continue
        vs = [obj.matrix_world @ v.co for v in obj.data.vertices]
        for edge in obj.data.edges:
            a, b = (vs[i] for i in edge.vertices)
            if min(a.z,b.z) <= middle < max(a.z,b.z):
                p = a.lerp(b, (middle-a.z)/(b.z-a.z))
                yield p, max(a.z,b.z), name


def joint(x,y,z,rx,ry,h,material):
    n = 48
    verts, faces = [], []
    # Broad wetting at the land, taper to a rounded meniscus around the pin.
    for j,(r,d) in enumerate([(1,-.03),(1,.03),(.97,.14),(.84,.34),
                              (.69,.64),(.58,.88),(.45,.96),(.24,.995),(.04,1)]):
        for k in range(n):
            t = math.tau*k/n
            f = r*(1+.012*math.sin(3*t+x)+.008*math.cos(5*t+y))
            verts.append((x+rx*f*math.cos(t),y+ry*f*math.sin(t),z+h*d))
            if j:
                a = (j-1)*n+k
                b = (j-1)*n+(k+1)%n
                faces.append((a,b,b+n,a+n))
    faces.append(tuple(range(len(verts)-n,len(verts))))
    mesh = bpy.data.meshes.new("THT solder")
    mesh.from_pydata(verts,[],faces)
    mesh.materials.append(material)
    for poly in mesh.polygons:
        poly.use_smooth = True
    obj = bpy.data.objects.new("THT solder",mesh)
    bpy.context.scene.collection.objects.link(obj)


def apply(scene, middle, material, continuous_leads=False, node=None):
    pins = list(leads(scene,middle))
    count = 0
    for obj in list(scene.objects):
        if obj.type != "MESH" or "_pad" not in obj.data.name.lower():
            continue
        for x,y,z,rx,ry in sorted(pads(obj,middle)):
            # Banana sockets are clamped to the board with a nut.
            if node and node.startswith(("end-node-", "wire-")) and min(rx, ry) >= 3:
                continue
            # The wired controls have solder pads but no wire models. The large
            # central hole on the high-power board is for the shaft bushing.
            if node == "component_potentiometer_high-power" and rx > 5:
                continue
            wired = {
                "component_potentiometer_high-power": 0.7,
                "component_potentiometer_slider_screw-mounted": 0.7,
                "component_motor-with-propeller": 1.0,
            }.get(node)
            if wired and abs(rx - wired) < .02 and abs(ry - wired) < .02:
                joint(x, y, z, rx + .015, ry + .015, .68, material)
                count += 1
                continue
            ends = [top for p,top,name in pins if ((p.x-x)/rx)**2+((p.y-y)/ry)**2 < .75**2]
            if not ends:
                continue
            h = max(.65,min(max(ends)-z+.19,1.5*min(rx,ry)))
            if continuous_leads:
                # Wet the pad and climb the shank without covering the socket body.
                h = min(1.35, 1.15 * min(rx, ry))
            print("THT joint",round(x,2),round(y,2),round(rx,2),round(ry,2),round(h,2))
            joint(x,y,z,rx+.015,ry+.015,h,material)
            count += 1
    print("THT joints:",count)
    return count
