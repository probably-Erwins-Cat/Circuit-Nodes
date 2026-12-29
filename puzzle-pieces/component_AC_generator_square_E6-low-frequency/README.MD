# Square wave generator · E6 low frequency

Use this node to watch a capacitor charge and discharge through a resistor. The output alternates between positive and negative voltage with a target duty cycle of 50%. Start at **0.1 Hz** to follow one complete cycle in about 10 seconds.

![Dial face](component_AC_generator_square_E6-low-frequency_TOP.png)

## Classroom setup

1. Connect **12 V DC** to the **+** and **−** ports on the left. The design targets 5–20 V DC. **Do not exceed 20 V.**
2. Connect the experiment between **±V** (upper right, J3) and **COM** (lower right, J4).
3. Select **0.1, 0.15, 0.22, 0.33, 0.47, 0.68, 1, 1.5 or 2.2 Hz**.

**COM is the local 0 V for the experiment.** At 12 V input it sits about 6 V above the input negative terminal. The outputs are not isolated. Keep both output ports separate from input negative and grounded oscilloscope clips. Use a differential probe across J3 and J4 to view the waveform.

## Expected square-wave voltage

| DC input | Peak relative to COM | Peak-to-peak |
|---:|---:|---:|
| 5 V | ±2.1 V | 4.2 V |
| 9 V | ±4.0 V | 8.0 V |
| 12 V | ±5.3 V | 10.6 V |
| 15 V | ±6.7 V | 13.4 V |
| 20 V | ±9.0 V | 18.0 V |

These are calculated values for a high-impedance load, assuming a 0.3 V diode drop and a 0.91 output gain relative to COM. Actual levels depend on the load and amplifier headroom.

## Load power

At the same peak voltage, a symmetric square wave delivers **three times the average power** of a triangle wave into the same resistor. At ±5.3 V across 1 kΩ, that means about **28 mW** instead of **9.4 mW**. Start with a 10 kΩ load. For capacitor experiments, include a series resistor to limit current at each edge.

The dial shows nominal E6 frequencies. The 2.2 µF timing capacitor and resistor tolerances affect the actual period.

## Frequency setting — choose one

Fit **R20 (3.3 kΩ) in both versions**. At RV1, install **either the trimmer or the two fixed resistors**.

**Fixed option** — Hand-solder two **510 Ω, 1%, 0805** resistors horizontally as shown. Each connects a left pad to its adjacent inner pad. Leave the large right pad empty. Skip stencil paste at RV1 for this option.

| RV1 · 1 kΩ trimmer | RV1 · two 510 Ω resistors |
|---|---|
| ![Trimmer soldered to the three outer pads](component_AC_generator_square_E6-low-frequency_RV1-trimmer.png) | ![Two 0805 resistors on separate rows](component_AC_generator_square_E6-low-frequency_RV1-fixed.png) |

The solder joints are illustrative.

All nine dial settings still work. The divider approximates a centered trimmer. C7 tolerance still affects the frequency.

**Adjustable dial** — Fit the 1 kΩ trimmer on the three outer pads. Leave both inner pads free of solder.

Set the dial to **1 Hz** and start with RV1 halfway through its travel. Adjust RV1 on the underside until **10 complete cycles take 10 seconds**.

RV1 changes the charging current for all nine positions without changing the nominal square-wave amplitude. At 1 Hz the calculated adjustment range is about **0.87–1.14 Hz** with nominal components. Calibration compensates for a common timing error such as C7 tolerance. Individual resistor errors remain.

## Assembly

![Component side](component_AC_generator_square_E6-low-frequency_BOTTOM.png)

The [KiCad schematic](component_AC_generator_square_E6-low-frequency.kicad_sch) gives recommended LCSC parts. For substitute resistors and capacitors, match the package, value and tolerance. Use equal or higher voltage ratings.

| Position | Part |
|---|---|
| R1–R3 | 2 MΩ, 1.33 MΩ, 909 kΩ respectively |
| R4–R6 | 604 kΩ, 422 kΩ, 300 kΩ respectively |
| R7–R9 | 200 kΩ, 133 kΩ, 90.9 kΩ respectively |
| R10, R14, R15, R19 | 10 kΩ each |
| R11, R18 | 20 kΩ and 9.1 kΩ respectively |
| R20 | 3.3 kΩ |
| RV1 | Bourns 3314J-1-102E, 1 kΩ single-turn trimmer **or** two 510 Ω resistors (0805) |
| C2, C6 | 10 µF ceramic each, 50 V (1206) and 25 V (0805) respectively |
| C3, C8 | 100 nF ceramic, 50 V, 0805 |
| C7 | 2.2 µF film, ±5%, 20 mm lead spacing |
| D1 | SS14 Schottky diode, SMA |
| U2, U3 | TLV9302IDR, SOIC-8 |
| SW1 | ALPS SRBQ490100, 9 positions |
| J1–J4 | Four standard Circuit Nodes magnetic connectors |

For R1–R20, use 0805 resistors rated for at least 125 mW, ±1% or better (R3 specified at ±0.5%).

Mount the rotary switch on the dial face and the other components on the underside. Fit the knob ([STL](Knob_SRBQ490100.stl) or [STEP](Circuit_Nodes_AC.pretty/Knob_SRBQ490100.step)) with the pointer aligned to 0.1 Hz at the 10-second period.

**F1 and F2 — choose one option for both 0805 positions.**

- **Polyfuses** (default) — 0805L002/36XR, 20 mA hold, 60 mA trip. The higher hold rating accommodates the square wave’s higher RMS current. The amplifier may limit current before either fuse trips.
- **0 Ω jumpers** — unprotected alternative. These bypass both polyfuses.

Avoid shorts with either option. The fuse rating does not specify the generator’s continuous output current.

[Manufacturing ZIP](production/component_AC_generator_square_E6-low-frequency.zip)
