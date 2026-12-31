"""Build lightweight Component Guide previews from published KiCad PNGs."""

import re
from io import BytesIO
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[2]


def main():
    guide = (ROOT / "component-guide.md").read_text(encoding="utf-8")
    paths = re.findall(r'include kicad.html path="/(puzzle-pieces/[^"]+\.png)"', guide)
    if not paths or len(paths) != 2 * guide.count("include assembled.html"):
        raise ValueError("Expected two KiCad images per catalogue row")
    dest = ROOT / "images/kicad"
    dest.mkdir(parents=True, exist_ok=True)
    seen = set()
    changed = 0
    for path in paths:
        source = ROOT / path
        target = dest / (source.stem + ".webp")
        if target.name.casefold() in seen:
            raise ValueError(f"Duplicate preview name: {target.name}")
        seen.add(target.name.casefold())
        with Image.open(source) as image:
            image.thumbnail((640, 640), Image.Resampling.LANCZOS)
            data = BytesIO()
            image.save(data, format="WEBP", quality=88, method=6)
        if not target.exists() or target.read_bytes() != data.getvalue():
            target.write_bytes(data.getvalue())
            changed += 1
    for old in dest.glob("*.webp"):
        if old.name.casefold() not in seen:
            print("Unreferenced preview:", old.name)
    print(f"{len(paths)} previews, {changed} updated")


if __name__ == "__main__":
    main()
