# Triangle wave generator · RC1

Use this node to explore capacitor charging and phase shifts in RC circuits. Start at **0.1 Hz** to follow one complete cycle in about 10 seconds.

![Dial face](component_AC_generator_triangle_TOP.png)

## Classroom setup

1. Connect **12 V DC** to the **+** and **−** ports on the left. The design targets 5–20 V DC. **Do not exceed 20 V.**
2. Connect the experiment between **±V** (upper right, J3) and **COM** (lower right, J4).
3. Select **0.1, 0.2, 0.5, 1, 2, 5, 10, 20 or 50 Hz**.

**COM is the local 0 V for the experiment.** At 12 V input it sits about 6 V above the input negative terminal. The outputs are not isolated. Keep both output ports separate from input negative and grounded oscilloscope clips. Use a differential probe across J3 and J4 to view the waveform.

## Expected triangle voltage

| DC input | Peak relative to COM | Peak-to-peak |
|---:|---:|---:|
| 5 V | ±2.1 V | 4.3 V |
| 9 V | ±4.0 V | 7.9 V |
| 12 V | ±5.3 V | 10.6 V |
| 15 V | ±6.7 V | 13.4 V |
| 20 V | ±9.0 V | 17.9 V |

These are calculated values for a high-impedance load, assuming a 0.3 V diode drop and a gain of 1.82. Actual levels depend on the load and amplifier headroom.

## Assembly

![Component side](component_AC_generator_triangle_BOTTOM.png)

The [KiCad schematic](component_AC_generator_triangle.kicad_sch) gives recommended LCSC parts. For substitute resistors and capacitors, match the package, value and tolerance. Use equal or higher voltage ratings.

| Position | Part |
|---|---|
| R1–R3 | 2.2 MΩ, 1.1 MΩ, 453 kΩ respectively |
| R4–R6 | 220 kΩ, 113 kΩ, 45.3 kΩ respectively |
| R7–R9 | 22.6 kΩ, 11.3 kΩ, 4.53 kΩ respectively |
| R10, R14, R15, R19 | 10 kΩ each |
| R11, R18 | 20 kΩ and 8.2 kΩ respectively |
| C2, C6 | 10 µF ceramic each, 50 V (1206) and 25 V (0805) respectively |
| C3, C8 | 100 nF ceramic, 50 V, 0805 |
| C7 | 2.2 µF film, ±5%, 20 mm lead spacing |
| D1 | SS14 Schottky diode, SMA |
| U2, U3 | TLV9302IDR, SOIC-8 |
| SW1 | ALPS SRBQ490100, 9 positions |
| J1–J4 | Four standard Circuit Nodes magnetic connectors |

All resistors are 0805, ±1%, 125 mW.

Mount the rotary switch on the dial face and the other components on the underside. Fit the knob ([STL](Knob_SRBQ490100.stl) or [STEP](Circuit_Nodes_AC.pretty/Knob_SRBQ490100.step)) and check that its pointer indicates 0.1 Hz at the 10-second period.

**F1 and F2 — choose one option for both 0805 positions.**

- **Polyfuses** (default) — 0805L001/36XR, 10 mA hold, 30 mA trip. The amplifier may limit current before a fuse trips.
- **0 Ω jumpers** — bypass the polyfuses. Avoid short circuits with either option.

## Before classroom use

RC1 awaits bench verification. Check all nine settings, waveform symmetry, startup at 5 V and switching transients at 20 V.

**Fabrication:** The [Gerber ZIP](production/component_AC_generator_triangle.zip) includes a SUM via with a 0.10 mm annular ring. Check this against the fabricator’s limits before ordering. The project minimum is 0.15 mm.
