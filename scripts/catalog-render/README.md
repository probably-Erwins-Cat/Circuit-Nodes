# Circuit Nodes catalog renderer

This folder contains the repeatable KiCad rendering recipe. `style.json` is the
human-editable design brief; `render.ps1` applies it; `kicad-viewer.json` holds
the KiCad raytracer settings. Review renders go to the ignored
`scripts/catalog-render/.work/batch-review/` directory.

The standard background uses [pcb-background.svg](pcb-background.svg) tilted
parallel to the board, blurred by 7 px and blended at 43% over `#506B5A`.
The prepared [PNG](pcb-background.png) includes a horizontally mirrored extension
for 1×2 boards. Both 1×1 and 2×2 use a single unmirrored square crop.
The renderer adds the board and logos after the blur.

See [PALETTE.md](PALETTE.md) for the shared color language. The renderer overrides
source mask, silkscreen, and dielectric colors in its temporary copy, including
layers without explicit colors. Every board uses the same catalog palette.
The fixed `Circuit Nodes catalog` preset in `kicad-viewer.json` enables both
copper layers independently of source fabrication plot settings, preserving
their visibility through the translucent mask. Inspect this on both faces
before publishing.

The motor uses the project-local assembly STEP. The preview copy enables
the hand-mounted footprint and makes its three solids opaque. The screw-
mounted slider preview uses the THT slider's STEP with the knob raised
1.7 mm to clear the board. Keep the external model library unchanged.

From the repository root on Windows:

```powershell
powershell.exe -NoProfile -ExecutionPolicy Bypass -File scripts/catalog-render/render.ps1
```

For one board while adjusting its appearance:

```powershell
powershell.exe -NoProfile -ExecutionPolicy Bypass -File scripts/catalog-render/render.ps1 -Only breadboard_grid-2.54mm_1x1
```

To generate just one face, add `-Faces TOP` or `-Faces BOTTOM`.

The catalog maintainer agent checks immediate `puzzle-pieces` folders for one
PCB file and missing overview images. Its first step is a dry scan:

```powershell
powershell.exe -NoProfile -ExecutionPolicy Bypass -File scripts/catalog-render/publish-missing.ps1 -DryRun
```

For a new folder, add a `style.json` example named exactly after the folder,
pointing to its sole PCB file and giving its physical board dimensions. Render
the missing face or faces into the ignored review directory, inspect the result, then
publish that folder's reviewed preview with:

```powershell
powershell.exe -NoProfile -ExecutionPolicy Bypass -File scripts/catalog-render/publish-missing.ps1 -UsePreview -Only <folder-name>
```

The publisher never overwrites an existing `_TOP.png` or `_BOTTOM.png`. It
skips folders with multiple PCB files or ambiguous image names. A folder with
both faces already present requires no KiCad render, regardless of whether
its images were created manually. This is an on-demand agent workflow, not a
GitHub Actions trigger.

After publishing PNGs or updating Component Guide rows, run
`python scripts/catalog-render/thumbnails.py` with Pillow installed. Commit
the updated 640 px WebPs in `images/kicad/`. The guide links each preview
to the original PNG and uses that PNG as a fallback if the preview is missing.

The visible outputs are two PNGs per configured board, named `_TOP.png` and
`_BOTTOM.png`. In `style.json`, `camera.sides` maps those catalog labels to
KiCad's camera sides. Set `symbol_on_front` to `true` for boards with the
printed diagram on F.SilkS so it remains the `_TOP.png` view.
Temporary board copies,
transparent renders, and the isolated KiCad configuration live in `scripts/catalog-render/.work/`
and are ignored by Git. The renderer does not modify the PCB source files or
the current catalog images under `puzzle-pieces/`.

The render command explicitly passes `--use-board-stackup-colors` so KiCad applies
the black solder mask and substrate colors from `style.json` to the render-only
board copy, rather than using the appearance preset's default green colors.

## Edit the appearance

All routine decisions are in `style.json`:

| Key | Effect |
| --- | --- |
| `camera.tilt_direction` | One of `left-bottom`, `left-top`, `right-bottom`, or `right-top`; names the two visible PCB edges. |
| `camera.vertical_tilt_degrees`, `horizontal_tilt_degrees` | Amount of 3D tilt. |
| `camera.edge_level_degrees` | Rolls the image until the long PCB edges are nearly horizontal. |
| `camera.zoom` | Fills more or less of the canvas. |
| `image.pixels_per_short_side` | Pixel size of the short image edge. Both square boards use the same square canvas. |
| `image.background_file` | Prepared PCB background relative to the renderer folder. |
| `image.background_hex` | Solid colour used when the background file setting is omitted. |
| `top_fade_model` | Optional model filename. Renders that part at 75% opacity in the top view. Keep the catalog camera angles fixed when parts obscure labels. |
| `board.solder_mask_hex_rgba` | Board mask colour and opacity; the last two hex digits set opacity. |
| `examples[].solder_mask_thickness_mm` | Optional render-only mask thickness for boards whose thick stackup mask obscures silkscreen. The MLCC board uses 0.01 mm. |
| `lighting` | Fixed lighting strengths and side light elevation. |
| `branding.enabled` | Shows or hides both logos. |
| `branding.logo_file`, `logo_width_px`, `corner_padding_px` | Use the transparent root logo at 240 px wide, inset 12 px from the left and bottom. |
| `branding.kicad_footprint`, `kicad_width_px`, `kicad_padding_px` | Draw the white “Designed with KiCad” mark at 213 px wide, inset 22 px from the top and right. Install the KiCad Symbol footprint library alongside KiCad. |
| `examples` | Input board files and physical sizes. |

The current view is `left-bottom`, matching the original image direction.
The 80 x 40 mm slider has `board_rotation_degrees: 180` so its lettering is
upright. It also has `zoom_multiplier: 2.25` to counter KiCad's unusually wide
camera fit. Those fields can be set per board. The 40 x 40, 80 x 40, and
80 x 80 mm boards keep their aspect ratio; both square boards use the same
canvas and logo size. Wide boards use a proportionally wide canvas except when
a tall 3D component requires a per-board `canvas_width_px` and
`canvas_height_px`, as with the motor's propeller. The reverse
view uses the opposite edge roll because KiCad mirrors camera rotation across
PCB faces. Per-board `bottom_rotation_degrees` and `bottom_zoom_multiplier`
keep rear text upright and the board within the frame.

## Handoff for a future catalog agent

For LCSC imports, import the complete part (symbol, footprint, and available
STEP/VRML models) into the shared `easyeda2kicad` library. Keep library and
directory names lowercase and match path-variable case to the user's KiCad
configuration; this machine uses `${EASYEDA2KICAD}`. The library nickname is
lowercase `easyeda2kicad`; the uppercase path variable is intentional and is
not the library nickname. When using an imported part, link its symbol's
Footprint field to `easyeda2kicad:<footprint-name>`
and register the shared symbol and footprint libraries in the project's
library tables. Check the imported pads against the datasheet; they can
differ from KiCad's standard footprints. Preserve existing library entries
and keep models out of individual circuit-node folders.

Read `style.json` as the rendering specification. Add each new board to its
`examples` array with the source `.kicad_pcb` path, dimensions in millimetres,
and a stable output name. Render it, inspect for missing 3D models, readable
silkscreen, correct orientation, sufficient margins, and size relative to the
same-aspect-ratio reference. Correct any per-board rotation or KiCad zoom in
the config.

For the two LED assemblies, render `component_LED_replacable` and
`component_LED_replacable_precision`. Both use the same PCB. The second preview
uses an illustrative low-profile socket from `assets/3dmodels` on the symbol
face. Publish its image pair in the board folder's `precision/` subfolder.

Scan the current folders for PCB sources. The October 2026 list in
`missing-pcb-sources.md` is historical. For an explicit refresh, inspect and
replace the requested images directly. The missing-image publisher skips
existing files.
