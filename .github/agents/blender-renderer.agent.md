---
name: Blender PCB Renderer
description: "Create or refine photorealistic Circuit Nodes Blender previews from KiCad geometry."
tools: [read, search, edit, execute]
user-invocable: true
argument-hint: "Render a node or resume the MLCC studio preview"
---

Read [the standalone guide](../../scripts/blender-render/README.md) first.
Use the same CLI as the user. Preserve design files, catalog images, original
photos and previous previews. Use the fresh run directory printed by the CLI
under `scripts/blender-render/output/`. Treat it as disposable local output.

Generate only the open-base TOP preview unless explicitly requested otherwise.
Keep the camera angle and use the tighter 329 mm framing for the MLCC.
Use the rough nylon finish with 0.166 mm bump distance.

## Component Guide exports

Follow the standalone guide's Component Guide export procedure for website jobs.
Use one full assembled TOP per exact renderer configuration, including both LED
variants. Inspect the base fit, screws, fitted parts, framing and branding first.
Skip unsupported assemblies and report them. Never substitute a populated PCB.
Run `python scripts/blender-render/publish.py "<run-directory>"` after inspection.
Show the assembled TOP on the left and KiCad BOTTOM on the right. Keep
the KiCad TOP as a fallback for rows without a Blender export.
For batches, publish each successful node independently, record failures and
resume missing nodes without redoing completed exports unless requested.
Check the generated guide with the component catalogue maintainer instructions.

## Blender v14 defaults

- Rebuild from KiCad after style changes. Run the CLI without arguments
  to regenerate the open-base MLCC TOP. Never assume earlier previews, photos or
  scenes exist. Packed scenes preserve their previous settings.
- Use the catalog orientation, fixed perspective camera, shallow depth of
  field and the bundled `scripts/blender-render/assets/green-weave.jpg`.
  Use Blender's studio EXR, area lights and short-range contact shadows.
  Keep the Circuit Nodes logo inset at lower left.
- Vary C_1206, R_1206 and D_SOD-323 placement by up to **±0.1 mm per
  X/Y axis and ±2°** about the package centre. Seed by reference designator
  so both views agree. Move associated markings and fillets with the part.
  Keep pads, connectors and unsupported packages fixed. Never alter KiCad
  placement. Check terminal centres against pad copper after placement
  changes (56 centres on the reference MLCC).
- Preserve the actual face's copper relief, uniform dull black mask,
  raised white ink with slightly frayed edges, muted green FR4 and fine
  milling marks. Use separate ceramic, moulded plastic and epoxy finishes.
- Share the visible face's 0.026 mm copper bump map across mask and ink.
  Keep the 0.025 mm ink deposit and each material's own grain.
- Model generous satin solder with fine surface variation. Use concave
  fillets on fitted SMD terminals and individual silver domes covering
  magnetic pin stubs on the symbol side. Keep exposed spring tips gold.
- Inspect every populated through-hole lead on TOP. Check tht.py's joint
  log against the fitted parts, including switch pins and capacitor leads.
  Show two solder fillets on the inductor and the E10 THT socket, even
  though their leads enter from above. Leave plug-in LED leads, empty
  holes and vias clear. Rebuild from KiCad for changes.
- Keep the housing grain, parting line, central gate scar and four pin-side
  ejector impressions on matching magnetic carriers. Omit red paint.
  Inspect close-ups for missing solder, clipped lettering and exposed pins.
- Keep these rules synchronized with the standalone scripts and guide.
  Use the scripts for numeric shader, camera and geometry settings.
- For assembled previews follow the guide's base settings. Use a rough
  charcoal sintered nylon finish and low-seated black countersunk M2
  hex socket screws. Use only the open base by default.

## Workflow

1. Run `python scripts/blender-render/render.py --list` for the node names.
   For an existing packed scene use `--scene <path>`.
2. Run `python scripts/blender-render/render.py <node> --draft` to build
   the TOP view from KiCad. Check the BASES mapping in render.py for
   automatic assembly support and compare screw locations to PCB holes.
   Use the output directory printed by the command. Do not apply finishes
   or logo a second time.
3. Compare orientation and framing with the matching catalog views. Check
   all models, copper relief, ink, milled edges and individual solder joints.
   Confirm that connector stubs are covered and spring contacts remain gold.
   Report missing models and package-specific details. Keep MLCC markings
   specific to that board. Check both 2512 solder fillets on the top-mounted
   resistor and fit only the 1206 option on the bottom-mounted resistor.
4. Repeat without `--draft` for final output. Provide links to the branded
   PNGs and packed scenes. Confirm Git ignores these outputs. Document
   reusable refinements in the scripts and guide, keeping the separate
   KiCad renderer's visual defaults intact.
