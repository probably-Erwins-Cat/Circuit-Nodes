# Triangle wave generator · E6 low frequency · single-trimmer prototype

Use this node to explore capacitor charging and phase shifts in RC circuits. Start at **0.1 Hz** to follow one complete cycle in about 10 seconds.

![Dial face](component_AC_generator_triangle_E6-low-frequency_trim_TOP.png)

## Classroom setup

1. Connect **12 V DC** to the **+** and **−** ports on the left. The design targets 5–20 V DC. **Do not exceed 20 V.**
2. Connect the experiment between **±V** (upper right, J3) and **COM** (lower right, J4).
3. Select **0.1, 0.15, 0.22, 0.33, 0.47, 0.68, 1, 1.5 or 2.2 Hz**.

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

## Frequency calibration

Set the dial to **1 Hz** and start with RV1 halfway through its travel. Adjust RV1 on the underside until **10 complete cycles take 10 seconds**. Check the two ends of the dial afterwards.

RV1 changes the charging current for all nine positions while leaving the triangle switching thresholds fixed. At 1 Hz the calculated adjustment range is about **0.87–1.14 Hz** with nominal components. Calibration compensates for a common timing error such as C7 tolerance. Individual resistor errors remain.

This prototype has not been bench-tested.

## Assembly

![Component side](component_AC_generator_triangle_E6-low-frequency_trim_BOTTOM.png)

The [KiCad schematic](component_AC_generator_triangle_E6-low-frequency_trim.kicad_sch) gives recommended LCSC parts. For substitute resistors and capacitors, match the package, value and tolerance. Use equal or higher voltage ratings.

| Position | Part |
|---|---|
| R1–R3 | 2 MΩ, 1.33 MΩ, 909 kΩ respectively |
| R4–R6 | 604 kΩ, 422 kΩ, 300 kΩ respectively |
| R7–R9 | 200 kΩ, 133 kΩ, 90.9 kΩ respectively |
| R10, R14, R15, R19 | 10 kΩ each |
| R11, R18 | 20 kΩ and 8.2 kΩ respectively |
| R20 | 3.3 kΩ |
| RV1 | Bourns 3314J-1-102E, 1 kΩ single-turn trimmer |
| C2, C6 | 10 µF ceramic each, 50 V (1206) and 25 V (0805) respectively |
| C3, C8 | 100 nF ceramic, 50 V, 0805 |
| C7 | 2.2 µF film, ±5%, 20 mm lead spacing |
| D1 | SS14 Schottky diode, SMA |
| U2, U3 | TLV9302IDR, SOIC-8 |
| SW1 | ALPS SRBQ490100, 9 positions |
| J1–J4 | Four standard Circuit Nodes magnetic connectors |

Use 0805 fixed resistors rated for at least 125 mW, ±1% or better (R3 specified at ±0.5%).

Mount the rotary switch on the dial face and the other components on the underside. Fit the knob ([STL](Knob_SRBQ490100.stl) or [STEP](Circuit_Nodes_AC.pretty/Knob_SRBQ490100.step)) and check that its pointer indicates 0.1 Hz at the 10-second period.

**F1 and F2 — choose one option for both 0805 positions.**

- **Polyfuses** (default) — 0805L001/36XR, 10 mA hold, 30 mA trip. The amplifier may limit current before a fuse trips.
- **0 Ω jumpers** — bypass the polyfuses. Avoid short circuits with either option.

[Prototype Gerbers and drill files](production/component_AC_generator_triangle_E6-low-frequency_trim.zip)
