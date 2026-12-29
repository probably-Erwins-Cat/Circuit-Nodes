# Square wave generator · E6 low frequency · Prototype A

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

## Assembly

![Component side](component_AC_generator_square_E6-low-frequency_BOTTOM.png)

The [KiCad schematic](component_AC_generator_square_E6-low-frequency.kicad_sch) gives recommended LCSC parts. For substitute resistors and capacitors, match the package, value and tolerance. Use equal or higher voltage ratings.

| Position | Part |
|---|---|
| R1–R3 | 2.2 MΩ, 1.5 MΩ, 1.02 MΩ respectively |
| R4–R6 | 681 kΩ, 487 kΩ, 332 kΩ respectively |
| R7–R9 | 226 kΩ, 150 kΩ, 102 kΩ respectively |
| R10, R14, R15, R19 | 10 kΩ each |
| R11, R18 | 20 kΩ and 9.1 kΩ respectively |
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

- **Polyfuses** (default) — 0805L002/36XR, 20 mA hold, 60 mA trip. The higher hold rating accommodates the square wave’s higher RMS current. The amplifier may limit current before either fuse trips.
- **0 Ω jumpers** — unprotected alternative. These bypass both polyfuses.

Avoid shorts with either option. The fuse rating does not specify the generator’s continuous output current.

[Manufacturing ZIP](production/component_AC_generator_square_E6-low-frequency.zip)
