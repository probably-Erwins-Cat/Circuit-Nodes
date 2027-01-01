"""CLI for the local Circuit Nodes studio. Run from any directory."""

import argparse
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
CAT = HERE.parent / "catalog-render"
OUTPUT = HERE / "output"
STYLE = CAT / "style.json"
MLCC = "component_capacitor-unpolarized-MLCC_SMT"
BASES = {
    "end-node-single_plus": "1x1",
    "wire-angle_blank": "1x1",
    "wire-angle_node-voltage": "1x1",
    "wire-bridge_blank": "1x1",
    "wire-straight_blank": "1x1",
    "wire-straight_node-voltage": "1x1",
    "wire-T-crossing_blank": "1x1",
    "wire-T-crossing_node-voltage": "1x1",
    "wire-two-angles_blank": "1x1",
    "wire-X-crossing_blank": "1x1",
    "wire-X-crossing_node-voltage": "1x1",
    "component_transistor_mosfet_n-channel_TO-92_replacable": "1x1",
    "end-node-double_AC": "1x2",
    "end-node-double_blank": "1x2",
    "end-node-double_current": "1x2",
    "end-node-double_plus-minus": "1x2",
    "end-node-double_plus-minus_with-protection": "1x2",
    "end-node-double_plus-minus_with-USB-PD": "1x2",
    "end-node-double_plus-minus_with-USB-PD_rotary": "1x2",
    "end-node-single_blank": "1x1",
    "end-node-single_minus": "1x1",
    "component_switch-micro-SPDT_THT": "1x1",
    "component_switch-On-OFF_THT": "1x1",
    "component_switch-On1-OFF-On2_THT": "1x1",
    "component_switch-On1-On2_THT": "1x1",
    "component_switch-tactile-Normally-Open_THT": "1x1",
    "component_transistor_bjt_npn_TO-92_replacable": "1x1",
    "component_transistor_mosfet_n-channel_ruggedized": "1x1",
    "component_resistor_SMT_top-mount": "1x1",
    "component_resistor_SMT_with-printed-value": "1x1",
    "component_resistor_THT_3W_with-printed-value": "1x1",
    "component_switch-micro-Normally-Closed_THT": "1x1",
    "component_switch-micro-Normally-Open_THT": "1x1",
    "component_motor-with-propeller": "1x2",
    "component_potentiometer_high-power": "1x2",
    "component_potentiometer_slider_screw-mounted": "1x2",
    "component_potentiometer_slider_THT": "1x2",
    **{name: "1x1" for name in (
        "component_charge-pump-inverter", "component_diode_general_silicon",
        "component_diode_zener", "component_fuse-PolyFuse", "component_inductance_THT",
        "component_lamp-E10_screw-socket", "component_lamp-E10_THT",
        "component_lamp-LED-module_ruggedized", "component_LED_replacable",
        "component_LED_replacable_precision",
    )},
    MLCC: "1x1",
    **{f"breadboard_grid-2.54mm_{size}": size for size in ("1x1", "1x2", "2x2")},
    "component_AC_generator_square_E3": "1x2",
    "component_AC_generator_square_E6-low-frequency": "1x2",
    "component_AC_generator_triangle_E3": "1x2",
    "component_AC_generator_triangle_E6-low-frequency": "1x2",
    "component_capacitor-polarized_ruggedized": "1x1",
    "component_capacitor-polarized_ruggedized_replacable": "1x1",
}


def run(*cmd):
    subprocess.run([str(x) for x in cmd], check=True, cwd=ROOT)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("node", nargs="?", default=MLCC)
    parser.add_argument("--list", action="store_true")
    parser.add_argument("--face", choices=["TOP", "BOTTOM", "BOTH"], default="TOP")
    parser.add_argument(
        "--pcb-only", action="store_true", help="Omit the open base and screws"
    )
    parser.add_argument(
        "--device", choices=["AUTO", "CPU", "OPTIX", "CUDA", "HIP"], default="AUTO"
    )
    parser.add_argument(
        "--draft", action="store_true", help="900 px short edge, 8 samples"
    )
    parser.add_argument(
        "--scene", type=Path, help="Re-render a single prepared .blend instead of a PCB"
    )
    parser.add_argument("--blender", default=os.getenv("BLENDER_EXE"))
    args = parser.parse_args()
    config = json.loads(STYLE.read_text(encoding="utf-8-sig"))
    boards = {item["name"]: item for item in config["examples"]}
    if args.list:
        print(*sorted(boards), sep="\n")
        return
    if not args.scene and args.node not in boards:
        parser.error("Unknown node. Use --list for exact names.")
    if args.scene and (
        args.scene.suffix.lower() != ".blend" or not args.scene.is_file()
    ):
        parser.error("Expected an existing .blend file")
    try:
        from PIL import Image
    except ImportError:
        parser.error("Install Pillow with python -m pip install Pillow")
    blender = (
        args.blender
        or shutil.which("blender")
        or "C:/Program Files/Blender Foundation/Blender 5.2/blender.exe"
    )
    if not shutil.which(blender):
        parser.error("Set --blender to the Blender 5.2 executable")
    OUTPUT.mkdir(exist_ok=True)
    label = args.scene.stem if args.scene else args.node
    out = Path(tempfile.mkdtemp(prefix=label + "-", dir=OUTPUT))
    print("Output folder", out, flush=True)
    if args.scene:
        jobs = [(args.scene.resolve(), label)]
    else:
        from copper import prepare

        pcb = CAT / ".work" / (args.node + "-render-only.kicad_pcb")
        run(
            "powershell.exe",
            "-NoProfile",
            "-ExecutionPolicy",
            "Bypass",
            "-File",
            CAT / "render.ps1",
            "-Only",
            args.node,
            "-PrepareOnly",
        )
        omit = {
            "component_capacitor-polarized_ruggedized": "CP_Radial_D8.0mm_P5.00mm.step",
            "component_diode_general_silicon": "D_SMB.step",
            "component_diode_zener": "D_SMA.step",
            "component_fuse-PolyFuse": "R_1206_3216Metric.step",
        }.get(args.node)
        # The assembled studio scene supplies the glass and metal lamp geometry.
        if args.node.startswith("component_lamp-E10_") and args.face == "TOP" and not args.pcb_only:
            omit = args.node.removeprefix("component_lamp-") + ".step"
        omitted = [omit] if omit else []
        if args.node == "component_resistor_SMT_with-printed-value" and args.face == "TOP" and not args.pcb_only:
            # Fit only the 1206 option in the assembled view.
            omitted = [f"R_{part}Metric.step" for part in (
                "0805_2012", "1210_3225", "2010_5025", "2512_6332"
            )]
        if omitted:
            board = pcb.read_text(encoding="utf-8")
            for name in omitted:
                model = f'/{name}"'
                if board.count(model) != 1:
                    parser.error(f"Check the alternative model {name}")
                board = board.replace(model, model + " (hide yes)")
            pcb = out / "assembly.kicad_pcb"
            pcb.write_text(board, encoding="utf-8")
        glb = out / "board.glb"
        run(
            config["kicad"]["executable"],
            "pcb",
            "export",
            "glb",
            "--subst-models",
            "--include-pads",
            "--include-tracks",
            "--include-zones",
            "--include-silkscreen",
            "--include-soldermask",
            "-o",
            glb,
            pcb,
        )
        item = boards[args.node]
        assembly = args.node in BASES and not args.pcb_only and args.face == "TOP"
        if assembly:
            size = BASES[args.node]
            python = os.getenv(
                "FREECAD_PYTHON", "C:/Program Files/FreeCAD 1.1/bin/python.exe"
            )
            if not Path(python).is_file():
                parser.error(
                    "Set FREECAD_PYTHON to FreeCAD's python.exe or use --pcb-only"
                )
            run(
                python,
                HERE / "base_mesh.py",
                ROOT / f"printable-bases/base_{size}/base_{size}_open_self-tapping_0.20.step",
                out / "open.stl",
            )
        faces = ["TOP", "BOTTOM"] if args.face == "BOTH" else [args.face]
        jobs = []
        for face in faces:
            front = (face == "TOP") == bool(item.get("symbol_on_front"))
            data = prepare(glb, front, face)
            data.update(
                board=item,
                face=face,
                mlcc=args.node == MLCC,
                front=front,
                assembly=assembly,
                base_size=size if assembly else None,
                draft=args.draft,
            )
            job = out / (face + ".json")
            job.write_text(json.dumps(data), encoding="utf8")
            jobs.append((job, face))
    for job, face in jobs:
        prefix = [blender, "-b", "--factory-startup"]
        if args.scene:
            prefix.append(job)
        run(
            *prefix,
            "--python-exit-code",
            "1",
            "-P",
            HERE / "studio.py",
            "--",
            out,
            face,
            args.device,
            "draft" if args.draft else "full",
        )
        target = out / (face + ".png")
        run(sys.executable, HERE / "brand.py", out / (face + "-raw.png"), target)
        with Image.open(target) as image:
            image.verify()
        print("Saved", target, flush=True)


if __name__ == "__main__":
    main()
