"""Read the untransformed board layers in KiCad 10's Y-up GLB export."""

import json
import struct

from PIL import Image, ImageDraw, ImageFilter


def prepare(path, front, face):
    blob = path.read_bytes()
    length = struct.unpack_from("<I", blob, 12)[0]
    doc = json.loads(blob[20 : 20 + length])
    data = memoryview(blob)[28 + length :]

    def read(index):
        acc = doc["accessors"][index]
        view = doc["bufferViews"][acc["bufferView"]]
        fmt = {5123: "<H", 5125: "<I", 5126: "<fff"}[acc["componentType"]]
        start = view.get("byteOffset", 0) + acc.get("byteOffset", 0)
        size = struct.calcsize(fmt)
        if view.get("byteStride", size) != size:
            raise ValueError("Unexpected interleaved KiCad geometry")
        return list(struct.iter_unpack(fmt, data[start : start + size * acc["count"]]))

    def primitives(suffix):
        for mesh in doc["meshes"]:
            if mesh.get("name", "").endswith(suffix):
                yield from mesh["primitives"]

    body = [doc["accessors"][p["attributes"]["POSITION"]] for p in primitives("_PCB")]
    low = [min(a["min"][i] for a in body) * 1000 for i in range(3)]
    high = [max(a["max"][i] for a in body) * 1000 for i in range(3)]
    width, height = (round(high[i] - low[i], 3) for i in (0, 2))
    density = min(100, 8000 / max(width, height))
    image = Image.new("L", (round(width * density), round(height * density)))
    draw = ImageDraw.Draw(image)
    for p in primitives(("_copper", "_pad")):
        points = read(p["attributes"]["POSITION"])
        indices = read(p["indices"])
        for j in range(0, len(indices), 3):
            triangle = [points[k] for (k,) in indices[j : j + 3]]
            if all(
                y * 1000 > high[1] + 0.001 if front else y * 1000 < low[1] - 0.001
                for _, y, _ in triangle
            ):
                draw.polygon(
                    [
                        (
                            round((x * 1000 - low[0]) * density),
                            round(
                                (z * 1000 - low[2] if front else high[2] - z * 1000)
                                * density
                            ),
                        )
                        for x, _, z in triangle
                    ],
                    255,
                )
    if not image.getbbox():
        print("Warning: no exposed-side copper triangles detected")
    image.filter(ImageFilter.GaussianBlur(0.04 * density)).save(
        path.with_name(face + "-copper.png")
    )
    # Assign semantic names before Blender import. Material order varies by board.
    for mesh in doc["meshes"]:
        name = mesh.get("name", "")
        for p in mesh["primitives"]:
            if "material" not in p:
                continue
            m = doc["materials"][p["material"]]
            rgb = m.get("pbrMetallicRoughness", {}).get("baseColorFactor", [1] * 4)
            for suffix in ("_PCB", "_soldermask", "_silkscreen", "_pad", "_copper"):
                if name.endswith(suffix):
                    m["name"] = "CN" + suffix
            if name.startswith(("plastic-carrier", "pogo-pin", "magnet")):
                m["name"] = "CN_" + name.rstrip("0123456789")
            if name.startswith(("C_1206", "R_1206", "D_SOD-323")):
                m["name"] = (
                    "CN_metal"
                    if min(rgb[:3]) > 0.3
                    else "CN_ceramic"
                    if name.startswith("C_")
                    else "CN_body"
                )
    header = json.dumps(doc).encode()
    header += b" " * (-len(header) % 4)
    path.with_name("studio.glb").write_bytes(
        blob[:8]
        + struct.pack("<II", len(blob) + len(header) - length, len(header))
        + blob[16:20]
        + header
        + blob[20 + length :]
    )
    return {"width": width, "height": height, "low": low, "high": high}
