"""Export an inspected full-quality assembly run to the Pages catalogue."""
import argparse
import json
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[2]


def publish(run, root=ROOT):
    job = json.loads((run / "TOP.json").read_text(encoding="utf-8"))
    if job["face"] != "TOP" or job.get("assembly") is not True or job.get("draft") is not False:
        raise ValueError("Expected a full assembled TOP run with current metadata")
    node = job["board"]["name"]
    guide = (root / "component-guide.md").read_text(encoding="utf-8")
    if guide.count(f'include assembled.html node="{node}"') != 1:
        raise ValueError(f"Expected one Component Guide entry for {node}")
    dest = root / "images" / "assembled" / f"{node}_TOP.webp"
    with Image.open(run / "TOP.png") as image:
        if min(image.size) < 1800:
            raise ValueError("Expected a full-resolution branded render")
        dest.parent.mkdir(parents=True, exist_ok=True)
        tmp = dest.with_suffix(".tmp")
        image.save(tmp, format="WEBP", quality=90, method=6)
        with Image.open(tmp) as check:
            check.load()
        tmp.replace(dest)
        if dest.with_stem(dest.stem + "-preview").exists():
            write_preview(dest)
    return dest


def write_preview(dest):
    with Image.open(dest) as image:
        image.thumbnail((640, 640), Image.Resampling.LANCZOS)
        image.save(dest.with_stem(dest.stem + "-preview"), quality=90, method=6)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("run", type=Path, help="Inspected Blender output directory")
    print(publish(parser.parse_args().run))
