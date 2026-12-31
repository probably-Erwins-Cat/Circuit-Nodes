"""Apply the photographic preview's lower-left logo after rendering."""

import sys
from pathlib import Path

from PIL import Image

source, dest = map(Path, sys.argv[1:])
if source.resolve() == dest.resolve():
    raise ValueError("Keep the unbranded render separate")
image = Image.open(source).convert("RGB")
logo = Image.open(Path(__file__).resolve().parents[2] / "logo.png").convert("RGBA")
scale = min(image.size) / 1800
logo.thumbnail((round(330 * scale), round(280 * scale)), Image.Resampling.LANCZOS)
pad = round(25 * scale)
image.paste(logo, (pad, image.height - logo.height - pad), logo)
image.save(dest, format="PNG")
