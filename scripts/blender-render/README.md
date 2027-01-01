# Photographic PCB rendering

Double-click **render.cmd** on Windows to build the open-base TOP view of the MLCC node
from its current KiCad board. Each run creates a separate folder inside
`scripts/blender-render/output/` and prints its path. Open `TOP.png`
for the branded result. The raw images, face-specific copper maps, GLB
geometry and packed Blender scenes stay alongside them. The output folder
is excluded from Git and Jekyll. No AI, server or open Blender window is needed.

Default to the open-base TOP view only. Install FreeCAD 1.1 for the open
base or set `FREECAD_PYTHON` to its bundled python.exe. Use `--pcb-only`
for the populated PCB. Nodes outside the `BASES` mapping render as PCB only.
Explicit BOTTOM or BOTH requests use the populated PCB profile.

## Component Guide export

Use the exact configuration name from `render.py --list`. Run the full TOP
render from KiCad with the matching open base and screws. See `BASES` in
`render.py` for supported assemblies. Skip unsupported nodes until implemented.
Inspect the branded TOP.png for model completeness, fit and framing.

From the repository root, pass the printed output directory to
`python scripts/blender-render/publish.py "<run-directory>"`. The exporter
checks TOP.json, rejects drafts and PCB-only runs, and writes a full-size
quality-90 WebP to `images/assembled/<name>_TOP.webp`. Keep source PNGs,
scenes and working files local. Commit the WebP with any catalogue changes.

Each website image cell starts with an `assembled.html` include keyed by
configuration name. Jekyll shows the assembled TOP when available and
otherwise uses the KiCad TOP. The right image is always the KiCad BOTTOM.
Run `jekyll build` and check the matching row,
full-size link and copied asset under `_site` before publishing.

## Setup on another PC

- Install Blender 5.2 LTS, Python 3.10+ and Pillow (`python -m pip install Pillow`).
  Blender uses its own bundled Python. Set `BLENDER_EXE` or pass `--blender`
  if Blender is outside the default installation folder and PATH.
- For fresh boards install KiCad 10 with its STEP libraries. Check
  `kicad.executable` and `kicad.easyeda_model_library` in
  [the catalog configuration](../catalog-render/style.json). Copy the external
  model library with its original case, including
  `easyeda2kicad.3dshapes/magnetic-connector-1x02-round-ears.step`.
- The full-resolution fabric texture ships in [assets/green-weave.jpg](assets/green-weave.jpg).
  Camera metadata has been removed. Keep it with the scripts. Fresh builds
  require no reference photos, old previews or saved scenes.
- Packed scenes can be re-rendered without KiCad or external models.
  Save hand-edited scenes separately before clearing local output.

## PowerShell examples from the repository root

```powershell
# Quick preview of the assembled MLCC TOP view
.\scripts\blender-render\render.cmd --draft

# Print all configured names, then render a specific face
.\scripts\blender-render\render.cmd --list
.\scripts\blender-render\render.cmd wire-angle_blank --face TOP

# Substitute your own run folder and repeat for BOTTOM.blend
.\scripts\blender-render\render.cmd --scene .\scripts\blender-render\output\YOUR-RUN\TOP.blend

# Explicit CPU fallback
.\scripts\blender-render\render.cmd breadboard_grid-2.54mm_1x2 --draft --device CPU
```

Full board renders use 48 Cycles samples and an 1800 px short edge.
Draft renders use 8 samples at half size. AUTO tries OptiX, CUDA and HIP
before CPU. For unattended jobs call `python scripts/blender-render/render.py`
with the same options. The CMD launcher pauses on failure. If interrupted,
request the remaining face with `--face BOTTOM` or `--face TOP`. If a packed
scene already exists, use `--scene` to skip export and scene assembly.
Use `python scripts/blender-render/brand.py input.png output.png` to apply
the lower-left root logo to a raw image without rendering again.

## Scope and implementation

The catalog list supplies board paths, assembly variants and orientations.
It is not a list of validated photorealistic models. The MLCC profile adds
1206 capacitor and resistor joints, diode fillets and resistor markings
specific to that layout. Review `mlcc_details()` if that circuit changes.
Other nodes use their imported component shapes and colours with the shared
board finishes, magnetic connector solder and detected through-hole joints.
Only configurations listed in `BASES` include a printed base. The top-mounted
2512 resistor uses two custom solder fillets. The bottom-mounted resistor
uses only the 1206 footprint in assembled views.
A missing STEP equivalent for a WRL model can leave a component absent.
Compare previews against the board before using them.

1. `render.py` invokes the catalog script with `-PrepareOnly` to resolve
   library paths and prepare a temporary board. It exports both faces
   as a single KiCad GLB. The catalog images remain untouched.
2. `copper.py` derives a separate relief map per face and names materials.
   The visible solder mask and silkscreen share that map at 0.026 mm bump
   distance. Both retain their own grain. The raised ink geometry stays
   0.025 mm thick. Rebuild from KiCad to update older packed scenes.
   `studio.py` sets up the camera, lighting, substrate, solder and fabric.
   One scene unit equals one millimetre. The camera matches the KiCad
   mounting-hole positions with slight perspective and shallow depth of field.
3. `finishes.py` treats the ink, solder mask and magnetic housings.
   `milled_edges.py` follows a single closed outer board perimeter.
   Keep the v10 muted green laminate, narrow 0.016 mm exposed lip and
   sparse fibres. Both scripts run automatically on new scenes.
4. `brand.py` places the transparent Circuit Nodes logo on the finished
   image. At 1800 px the logo fits a 330 × 280 px box with a 25 px inset.
   The technical KiCad logo belongs to the separate catalog renderer.

Run the launcher without arguments to regenerate the MLCC TOP reference
from current board geometry. Both views use the v10 perimeter treatment.

## Surface finishes

The v14 studio uses Blender's bundled `studiolights/world/studio.exr`
at strength 0.48 alongside the existing area lights. Mask contact shading
has a 0.85 mm radius. The solder shader varies roughness and normal at
10/mm. Ceramic bodies have a light glaze, connector plastic has moulded
grain and the dark resistor and diode coatings use matte epoxy shading.
Known C_1206, R_1206 and D_SOD-323 meshes receive deterministic shifts
up to ±0.1 mm per X/Y axis and rotations up to ±2°. MLCC fillets and
resistor markings follow the component rotation. The PCB and
connector positions stay fixed. These values are visual approximations.
Rebuild from KiCad to apply the changes to older scenes.

`finishes.py` matches mesh or object names, including Blender numeric suffixes.
Each target uses one Principled material and uniform scale. The script copies
materials to isolate shared component markings and preserves existing normal
inputs. Parameters are visual estimates in mm.

| Target | Treatment |
|---|---|
| `_silkscreen` | Keep KiCad's outward face. Add 0.025 mm inward thickness and a 0.005 mm bevel. Sample edges at intervals up to 0.055 mm with a 0.024 mm lateral noise amplitude. Check that fine letters stay open. |
| `_soldermask` | Use uniform fine grain (17/mm), roughness 0.385 to 0.535 and 0.004 mm bump distance. Preserve copper relief. Avoid broad patches of uneven sheen. |
| `plastic-carrier` | Use moulded grain at 9/mm, 0.016 mm bump distance, strength 0.55 and roughness 0.39 to 0.65. Leave pins and magnets smooth. |

For 14.5 × 4 × 4 mm magnetic carriers, v13 adds local bump shading for
the flange parting line, a small central gate scar and four circular
ejector marks on the pin face. These are estimates from the connector
photos. Omit the red paint. Keep the STEP model unchanged.

## Assembled base previews

For the standalone Printable Bases gallery, keep branded PNG originals local.
Export one 1800 × 1800 WebP per view (quality 90, method 6) under
`images/bases-<size>/base-<size>-<open|closed>-<TOP|BOTTOM>.webp`.
The gallery and full-size link share this file.

Use the open self-tapping 0.20 STEP for each size. The capacitors use
1x1 bases, the three breadboard grids use their matching sizes and the
square and triangle generators use 1x2 bases. The fixed polarized
capacitor uses the SMD assembly. Keep the plug-in capacitor and socket
on the replaceable variant. The 1x1, 1x2 and 2x2 layouts use 4, 8 and 12 perimeter
screws respectively. Larger bases use automatic framing.

The diode and PolyFuse previews use the through-hole assembly only. Trim
the PolyFuse model's factory leads in the scene. Show two satin solder
fillets around the fixed leads of both the inductor and the E10 THT socket.
Leave the removable LED leads unsoldered on both socket variants.
Use the configured socket for each LED variant.

The motor and three potentiometer nodes use 1x2 bases. Frame the motor
and high-power shaft with their full projected height. A slight crop of
the propeller tip is intentional. Keep the motor mount and base visible.
Both sliders use the green knob. The screw-mounted variant has two extra
M2 screws at ±28 mm. The three wired controls show solder at the wire
pads even when the STEP models omit wires. Keep the shaft hole clear.

Both E10 projects include illustrative STEP assemblies on the outer
lamp-symbol side. For assembled TOP views, `render.py` hides the STEP
in the temporary board and `lamps.py` supplies the clear glass bulb and
holder. Keep the lamp opposite the magnetic connectors. Include the bulb
and coil in framing calculations.

The MLCC uses the 1x1 open self-tapping 0.20 STEP with a 329 mm lens
and the established camera angle. Use matte charcoal with isotropic
sintered nylon grain, visibly rougher than the connector housings. Use
noise at 7.6/mm mixed with 32% Voronoi at 13/mm, bump distance 0.166 mm,
strength 0.78 and roughness 0.77. Avoid horizontal extrusion lines.

Use black countersunk M2 screws with a recessed hex drive. The preview
approximates a 3.58 mm head with a 90 degree cone, 1.5 mm hex socket
across flats and 0.39 mm protrusion above the 3 mm PCB holes. These are
visual estimates.

## Solder

For fresh TOP renders, `tht.py` matches component geometry crossing the
board midplane to plated pads. It adds a tapered satin joint around each
occupied lead, including switch pins and film capacitor leads. Leave empty
grid holes, vias and mounting holes clear. Check the logged joint positions
against the fitted parts. Missing or short STEP leads can prevent detection.
Each square or triangle generator has ten switch joints and two capacitor joints in
addition to the magnetic contacts.

On the symbol side, cover each magnetic connector's through-hole pad and
pin stub with a separate satin silver solder dome. Centre it on the pad.
For the MLCC v8 TOP reference, each 1.7 mm pad has a 1.73 mm diameter
spherical cap rising 0.61 mm above the pad. Check that no gold shows
through the joint. Keep the outward-facing spring contacts gold.

Use the approved MLCC 10R0 resistor as the visual reference for solder.
Model generous satin solder fillets that spread across the pad and climb
the terminal. Keep each joint distinct and clear of adjacent pads.
Check every soldered terminal at the intended viewing size, including
small passives, diodes and connector pins. Each joint should be easy to
recognize without zooming in.
