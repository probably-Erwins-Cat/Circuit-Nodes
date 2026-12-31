---
layout: default
title: Component Guide
---

# Component Guide

## Complete Catalog

Select a component name to open its design files in `puzzle-pieces`. Select an image to see it at full resolution.

{% assign catalog_paths = site.static_files | map: 'path' %}
<table class="component-table">
  <thead>
    <tr><th>Name</th><th>Image</th></tr>
  </thead>
  <tbody>
    <tr>
      <td><a href="https://github.com/probably-erwins-cat/Circuit-Nodes/tree/main/puzzle-pieces/breadboard_grid-2.54mm_1x1">Breadboard Grid 2.54mm 1x1</a></td>
      <td>{% include kicad.html path="/puzzle-pieces/breadboard_grid-2.54mm_1x1/breadboard_grid-2.54mm_1x1_TOP.png" alt="Breadboard Grid 2.54mm 1x1 top view" %}{% include kicad.html path="/puzzle-pieces/breadboard_grid-2.54mm_1x1/breadboard_grid-2.54mm_1x1_BOTTOM.png" alt="Breadboard Grid 2.54mm 1x1 bottom view" %}{% include assembled.html node="breadboard_grid-2.54mm_1x1" label="Breadboard Grid 2.54mm 1x1" %}</td>
    </tr>
    <tr>
      <td><a href="https://github.com/probably-erwins-cat/Circuit-Nodes/tree/main/puzzle-pieces/breadboard_grid-2.54mm_1x2">Breadboard Grid 2.54mm 1x2</a></td>
      <td>{% include kicad.html path="/puzzle-pieces/breadboard_grid-2.54mm_1x2/breadboard_grid-2.54mm_1x2_TOP.png" alt="Breadboard Grid 2.54mm 1x2 top view" %}{% include kicad.html path="/puzzle-pieces/breadboard_grid-2.54mm_1x2/breadboard_grid-2.54mm_1x2_BOTTOM.png" alt="Breadboard Grid 2.54mm 1x2 bottom view" %}{% include assembled.html node="breadboard_grid-2.54mm_1x2" label="Breadboard Grid 2.54mm 1x2" %}</td>
    </tr>
    <tr>
      <td><a href="https://github.com/probably-erwins-cat/Circuit-Nodes/tree/main/puzzle-pieces/breadboard_grid-2.54mm_2x2">Breadboard Grid 2.54mm 2x2</a></td>
      <td>{% include kicad.html path="/puzzle-pieces/breadboard_grid-2.54mm_2x2/breadboard_grid-2.54mm_2x2_TOP.png" alt="Breadboard Grid 2.54mm 2x2 top view" %}{% include kicad.html path="/puzzle-pieces/breadboard_grid-2.54mm_2x2/breadboard_grid-2.54mm_2x2_BOTTOM.png" alt="Breadboard Grid 2.54mm 2x2 bottom view" %}{% include assembled.html node="breadboard_grid-2.54mm_2x2" label="Breadboard Grid 2.54mm 2x2" %}</td>
    </tr>
    <tr>
      <td><a href="https://github.com/probably-erwins-cat/Circuit-Nodes/tree/main/puzzle-pieces/component_AC_generator_square_E3">AC Generator (Square Wave) E3</a><br><small>0.1–50 Hz</small></td>
      <td>{% include kicad.html path="/puzzle-pieces/component_AC_generator_square_E3/component_AC_generator_square_E3_TOP.png" alt="Square wave generator E3 dial face" %}{% include kicad.html path="/puzzle-pieces/component_AC_generator_square_E3/component_AC_generator_square_E3_BOTTOM.png" alt="Square wave generator E3 component side" %}{% include assembled.html node="component_AC_generator_square_E3" label="AC Generator (Square Wave) E3" %}</td>
    </tr>
    <tr>
      <td><a href="https://github.com/probably-erwins-cat/Circuit-Nodes/tree/main/puzzle-pieces/component_AC_generator_square_E6-low-frequency">AC Generator (Square Wave) E6 Low Frequency</a><br><small>0.1–2.2 Hz</small></td>
      <td>{% include kicad.html path="/puzzle-pieces/component_AC_generator_square_E6-low-frequency/component_AC_generator_square_E6-low-frequency_TOP.png" alt="Square wave generator E6 dial face" %}{% include kicad.html path="/puzzle-pieces/component_AC_generator_square_E6-low-frequency/component_AC_generator_square_E6-low-frequency_BOTTOM.png" alt="Square wave generator E6 component side" %}{% include assembled.html node="component_AC_generator_square_E6-low-frequency" label="AC Generator (Square Wave) E6 Low Frequency" %}</td>
    </tr>
    <tr>
      <td><a href="https://github.com/probably-erwins-cat/Circuit-Nodes/tree/main/puzzle-pieces/component_AC_generator_triangle_E3">AC Generator (Triangle Wave) E3</a><br><small>0.1–50 Hz</small></td>
      <td>{% include kicad.html path="/puzzle-pieces/component_AC_generator_triangle_E3/component_AC_generator_triangle_E3_TOP.png" alt="Triangle wave generator E3 dial face" %}{% include kicad.html path="/puzzle-pieces/component_AC_generator_triangle_E3/component_AC_generator_triangle_E3_BOTTOM.png" alt="Triangle wave generator E3 component side" %}{% include assembled.html node="component_AC_generator_triangle_E3" label="AC Generator (Triangle Wave) E3" %}</td>
    </tr>
    <tr>
      <td><a href="https://github.com/probably-erwins-cat/Circuit-Nodes/tree/main/puzzle-pieces/component_AC_generator_triangle_E6-low-frequency">AC Generator (Triangle Wave) E6 Low Frequency</a><br><small>0.1–2.2 Hz</small></td>
      <td>{% include kicad.html path="/puzzle-pieces/component_AC_generator_triangle_E6-low-frequency/component_AC_generator_triangle_E6-low-frequency_TOP.png" alt="Triangle wave generator E6 dial face" %}{% include kicad.html path="/puzzle-pieces/component_AC_generator_triangle_E6-low-frequency/component_AC_generator_triangle_E6-low-frequency_BOTTOM.png" alt="Triangle wave generator E6 component side" %}{% include assembled.html node="component_AC_generator_triangle_E6-low-frequency" label="AC Generator (Triangle Wave) E6 Low Frequency" %}</td>
    </tr>
    <tr>
      <td><a href="https://github.com/probably-erwins-cat/Circuit-Nodes/tree/main/puzzle-pieces/component_capacitor-polarized_ruggedized">Capacitor Polarized Ruggedized</a></td>
      <td>{% include kicad.html path="/puzzle-pieces/component_capacitor-polarized_ruggedized/component_capacitor-polarized_ruggedized_TOP.png" alt="Capacitor Polarized Ruggedized top view" %}{% include kicad.html path="/puzzle-pieces/component_capacitor-polarized_ruggedized/component_capacitor-polarized_ruggedized_BOTTOM.png" alt="Capacitor Polarized Ruggedized bottom view" %}{% include assembled.html node="component_capacitor-polarized_ruggedized" label="Capacitor Polarized Ruggedized" %}</td>
    </tr>
    <tr>
      <td><a href="https://github.com/probably-erwins-cat/Circuit-Nodes/tree/main/puzzle-pieces/component_capacitor-polarized_ruggedized_replacable">Capacitor Polarized Ruggedized Replaceable</a></td>
      <td>{% include kicad.html path="/puzzle-pieces/component_capacitor-polarized_ruggedized_replacable/component_capacitor-polarized_ruggedized_replacable_TOP.png" alt="Capacitor Polarized Ruggedized Replaceable top view" %}{% include kicad.html path="/puzzle-pieces/component_capacitor-polarized_ruggedized_replacable/component_capacitor-polarized_ruggedized_replacable_BOTTOM.png" alt="Capacitor Polarized Ruggedized Replaceable bottom view" %}{% include assembled.html node="component_capacitor-polarized_ruggedized_replacable" label="Capacitor Polarized Ruggedized Replaceable" %}</td>
    </tr>
    <tr>
      <td><a href="https://github.com/probably-erwins-cat/Circuit-Nodes/tree/main/puzzle-pieces/component_capacitor-unpolarized-MLCC_SMT">Capacitor Unpolarized MLCC SMT</a></td>
      <td>{% include kicad.html path="/puzzle-pieces/component_capacitor-unpolarized-MLCC_SMT/component_capacitor-unpolarized-MLCC_SMT_TOP.png" alt="Capacitor Unpolarized MLCC SMT top view" %}{% include kicad.html path="/puzzle-pieces/component_capacitor-unpolarized-MLCC_SMT/component_capacitor-unpolarized-MLCC_SMT_BOTTOM.png" alt="Capacitor Unpolarized MLCC SMT bottom view" %}{% include assembled.html node="component_capacitor-unpolarized-MLCC_SMT" label="Capacitor Unpolarized MLCC SMT" %}</td>
    </tr>
    <tr>
      <td><a href="https://github.com/probably-erwins-cat/Circuit-Nodes/tree/main/puzzle-pieces/component_charge-pump-inverter">Charge Pump Inverter</a></td>
      <td>{% include kicad.html path="/puzzle-pieces/component_charge-pump-inverter/component_charge-pump-inverter_TOP.png" alt="Charge Pump Inverter top view" %}{% include kicad.html path="/puzzle-pieces/component_charge-pump-inverter/component_charge-pump-inverter_BOTTOM.png" alt="Charge Pump Inverter bottom view" %}{% include assembled.html node="component_charge-pump-inverter" label="Charge Pump Inverter" %}</td>
    </tr>
    <tr>
      <td><a href="https://github.com/probably-erwins-cat/Circuit-Nodes/tree/main/puzzle-pieces/component_diode_general_silicon">Diode General Silicon</a></td>
      <td>{% include kicad.html path="/puzzle-pieces/component_diode_general_silicon/component_diode_general_silicon_TOP.png" alt="Diode General Silicon top view" %}{% include kicad.html path="/puzzle-pieces/component_diode_general_silicon/component_diode_general_silicon_BOTTOM.png" alt="Diode General Silicon bottom view" %}{% include assembled.html node="component_diode_general_silicon" label="Diode General Silicon" %}</td>
    </tr>
    <tr>
      <td><a href="https://github.com/probably-erwins-cat/Circuit-Nodes/tree/main/puzzle-pieces/component_diode_zener">Diode Zener</a></td>
      <td>{% include kicad.html path="/puzzle-pieces/component_diode_zener/component_diode_zener_TOP.png" alt="Diode Zener top view" %}{% include kicad.html path="/puzzle-pieces/component_diode_zener/component_diode_zener_BOTTOM.png" alt="Diode Zener bottom view" %}{% include assembled.html node="component_diode_zener" label="Diode Zener" %}</td>
    </tr>
    <tr>
      <td><a href="https://github.com/probably-erwins-cat/Circuit-Nodes/tree/main/puzzle-pieces/component_fuse-PolyFuse">Fuse Polyfuse (SMT or THT)</a></td>
      <td>{% include kicad.html path="/puzzle-pieces/component_fuse-PolyFuse/component_fuse-PolyFuse_TOP.png" alt="Fuse Polyfuse (SMT or THT) top view" %}{% include kicad.html path="/puzzle-pieces/component_fuse-PolyFuse/component_fuse-PolyFuse_BOTTOM.png" alt="Fuse Polyfuse (SMT or THT) bottom view" %}{% include assembled.html node="component_fuse-PolyFuse" label="Fuse Polyfuse (SMT or THT)" %}</td>
    </tr>
    <tr>
      <td><a href="https://github.com/probably-erwins-cat/Circuit-Nodes/tree/main/puzzle-pieces/component_inductance_THT">Inductor 100 mH (THT)</a></td>
      <td>{% include kicad.html path="/puzzle-pieces/component_inductance_THT/component_inductance_THT_TOP.png" alt="Inductor 100 mH (THT) top view" %}{% include kicad.html path="/puzzle-pieces/component_inductance_THT/component_inductance_THT_BOTTOM.png" alt="Inductor 100 mH (THT) bottom view" %}{% include assembled.html node="component_inductance_THT" label="Inductor 100 mH (THT)" %}</td>
    </tr>
    <tr>
      <td><a href="https://github.com/probably-erwins-cat/Circuit-Nodes/tree/main/puzzle-pieces/component_lamp-E10_screw-socket">Lamp E10 Screw Socket</a></td>
      <td>{% include kicad.html path="/puzzle-pieces/component_lamp-E10_screw-socket/component_lamp-E10_screw-socket_TOP.png" alt="Lamp E10 Screw Socket top view" %}{% include kicad.html path="/puzzle-pieces/component_lamp-E10_screw-socket/component_lamp-E10_screw-socket_BOTTOM.png" alt="Lamp E10 Screw Socket bottom view" %}{% include assembled.html node="component_lamp-E10_screw-socket" label="Lamp E10 Screw Socket" %}</td>
    </tr>
    <tr>
      <td><a href="https://github.com/probably-erwins-cat/Circuit-Nodes/tree/main/puzzle-pieces/component_lamp-E10_THT">Lamp E10 THT (Solder Socket)</a></td>
      <td>{% include kicad.html path="/puzzle-pieces/component_lamp-E10_THT/component_lamp-E10_THT_TOP.png" alt="Lamp E10 THT (Solder Socket) top view" %}{% include kicad.html path="/puzzle-pieces/component_lamp-E10_THT/component_lamp-E10_THT_BOTTOM.png" alt="Lamp E10 THT (Solder Socket) bottom view" %}{% include assembled.html node="component_lamp-E10_THT" label="Lamp E10 THT (Solder Socket)" %}</td>
    </tr>
    <tr>
      <td><a href="https://github.com/probably-erwins-cat/Circuit-Nodes/tree/main/puzzle-pieces/component_lamp-LED-module_ruggedized">Lamp LED Module Ruggedized</a></td>
      <td>{% include kicad.html path="/puzzle-pieces/component_lamp-LED-module_ruggedized/component_lamp-LED-module_ruggedized_TOP.png" alt="Lamp LED Module Ruggedized top view" %}{% include kicad.html path="/puzzle-pieces/component_lamp-LED-module_ruggedized/component_lamp-LED-module_ruggedized_BOTTOM.png" alt="Lamp LED Module Ruggedized bottom view" %}{% include assembled.html node="component_lamp-LED-module_ruggedized" label="Lamp LED Module Ruggedized" %}</td>
    </tr>
    <tr>
      <td><a href="https://github.com/probably-erwins-cat/Circuit-Nodes/tree/main/puzzle-pieces/component_LED_replacable#smt-header">LED SMT Header</a></td>
      <td>{% include kicad.html path="/puzzle-pieces/component_LED_replacable/component_LED_replacable_TOP.png" alt="LED SMT Header top view" %}{% include kicad.html path="/puzzle-pieces/component_LED_replacable/component_LED_replacable_BOTTOM.png" alt="LED SMT Header bottom view" %}{% include assembled.html node="component_LED_replacable" label="LED SMT Header" %}</td>
    </tr>
    <tr>
      <td><a href="https://github.com/probably-erwins-cat/Circuit-Nodes/tree/main/puzzle-pieces/component_LED_replacable#precision-socket">LED Precision Socket</a></td>
      <td>{% include kicad.html path="/puzzle-pieces/component_LED_replacable/precision/component_LED_replacable_precision_TOP.png" alt="LED Precision Socket top view" %}{% include kicad.html path="/puzzle-pieces/component_LED_replacable/precision/component_LED_replacable_precision_BOTTOM.png" alt="LED Precision Socket bottom view" %}{% include assembled.html node="component_LED_replacable_precision" label="LED Precision Socket" %}</td>
    </tr>
    <tr>
      <td><a href="https://github.com/probably-erwins-cat/Circuit-Nodes/tree/main/puzzle-pieces/component_motor-with-propeller">Motor With Propeller</a></td>
      <td>{% include kicad.html path="/puzzle-pieces/component_motor-with-propeller/component_motor-with-propeller_TOP.png" alt="Motor With Propeller top view" %}{% include kicad.html path="/puzzle-pieces/component_motor-with-propeller/component_motor-with-propeller_BOTTOM.png" alt="Motor With Propeller bottom view" %}{% include assembled.html node="component_motor-with-propeller" label="Motor With Propeller" %}</td>
    </tr>
    <tr>
      <td><a href="https://github.com/probably-erwins-cat/Circuit-Nodes/tree/main/puzzle-pieces/component_potentiometer_high-power">Potentiometer High Power</a></td>
      <td>{% include kicad.html path="/puzzle-pieces/component_potentiometer_high-power/component_potentiometer_high-power_TOP.png" alt="Potentiometer High Power top view" %}{% include kicad.html path="/puzzle-pieces/component_potentiometer_high-power/component_potentiometer_high-power_BOTTOM.png" alt="Potentiometer High Power bottom view" %}{% include assembled.html node="component_potentiometer_high-power" label="Potentiometer High Power" %}</td>
    </tr>
    <tr>
      <td><a href="https://github.com/probably-erwins-cat/Circuit-Nodes/tree/main/puzzle-pieces/component_potentiometer_slider_screw-mounted">Potentiometer Slider Screw Mounted</a></td>
      <td>{% include kicad.html path="/puzzle-pieces/component_potentiometer_slider_screw-mounted/component_potentiometer_slider_screw-mounted_TOP.png" alt="Potentiometer Slider Screw Mounted top view" %}{% include kicad.html path="/puzzle-pieces/component_potentiometer_slider_screw-mounted/component_potentiometer_slider_screw-mounted_BOTTOM.png" alt="Potentiometer Slider Screw Mounted bottom view" %}{% include assembled.html node="component_potentiometer_slider_screw-mounted" label="Potentiometer Slider Screw Mounted" %}</td>
    </tr>
    <tr>
      <td><a href="https://github.com/probably-erwins-cat/Circuit-Nodes/tree/main/puzzle-pieces/component_potentiometer_slider_THT">Potentiometer Slider THT</a></td>
      <td>{% include kicad.html path="/puzzle-pieces/component_potentiometer_slider_THT/component_potentiometer_slider_THT_TOP.png" alt="Potentiometer Slider THT top view" %}{% include kicad.html path="/puzzle-pieces/component_potentiometer_slider_THT/component_potentiometer_slider_THT_BOTTOM.png" alt="Potentiometer Slider THT bottom view" %}{% include assembled.html node="component_potentiometer_slider_THT" label="Potentiometer Slider THT" %}</td>
    </tr>
    <tr>
      <td><a href="https://github.com/probably-erwins-cat/Circuit-Nodes/tree/main/puzzle-pieces/component_resistor_SMT_top-mount">Resistor SMT Top Mount</a></td>
      <td>{% include kicad.html path="/puzzle-pieces/component_resistor_SMT_top-mount/component_resistor_SMT_top-mount_TOP.png" alt="Resistor SMT Top Mount top view" %}{% include kicad.html path="/puzzle-pieces/component_resistor_SMT_top-mount/component_resistor_SMT_top-mount_BOTTOM.png" alt="Resistor SMT Top Mount bottom view" %}{% include assembled.html node="component_resistor_SMT_top-mount" label="Resistor SMT Top Mount" %}</td>
    </tr>
    <tr>
      <td><a href="https://github.com/probably-erwins-cat/Circuit-Nodes/tree/main/puzzle-pieces/component_resistor_SMT_with-printed-value">Resistor SMT Bottom Mount</a></td>
      <td>{% include kicad.html path="/puzzle-pieces/component_resistor_SMT_with-printed-value/component_resistor_SMT_with-printed-value_TOP.png" alt="Resistor SMT Bottom Mount top view" %}{% include kicad.html path="/puzzle-pieces/component_resistor_SMT_with-printed-value/component_resistor_SMT_with-printed-value_BOTTOM.png" alt="Resistor SMT Bottom Mount bottom view" %}{% include assembled.html node="component_resistor_SMT_with-printed-value" label="Resistor SMT Bottom Mount" %}</td>
    </tr>
    <tr>
      <td><a href="https://github.com/probably-erwins-cat/Circuit-Nodes/tree/main/puzzle-pieces/component_resistor_THT_3W_with-printed-value">Resistor THT 3W</a></td>
      <td>{% include kicad.html path="/puzzle-pieces/component_resistor_THT_3W_with-printed-value/component_resistor_THT_3W_with-printed-value_TOP.png" alt="Resistor THT 3W top view" %}{% include kicad.html path="/puzzle-pieces/component_resistor_THT_3W_with-printed-value/component_resistor_THT_3W_with-printed-value_BOTTOM.png" alt="Resistor THT 3W bottom view" %}{% include assembled.html node="component_resistor_THT_3W_with-printed-value" label="Resistor THT 3W" %}</td>
    </tr>
    <tr>
      <td><a href="https://github.com/probably-erwins-cat/Circuit-Nodes/tree/main/puzzle-pieces/component_switch-micro-Normally-Closed_THT">Microswitch Normally Closed (THT)</a></td>
      <td>{% include kicad.html path="/puzzle-pieces/component_switch-micro-Normally-Closed_THT/component_switch-micro-Normally-Closed_THT_TOP.png" alt="Microswitch Normally Closed (THT) top view" %}{% include kicad.html path="/puzzle-pieces/component_switch-micro-Normally-Closed_THT/component_switch-micro-Normally-Closed_THT_BOTTOM.png" alt="Microswitch Normally Closed (THT) bottom view" %}{% include assembled.html node="component_switch-micro-Normally-Closed_THT" label="Microswitch Normally Closed (THT)" %}</td>
    </tr>
    <tr>
      <td><a href="https://github.com/probably-erwins-cat/Circuit-Nodes/tree/main/puzzle-pieces/component_switch-micro-Normally-Open_THT">Microswitch Normally Open (THT)</a></td>
      <td>{% include kicad.html path="/puzzle-pieces/component_switch-micro-Normally-Open_THT/component_switch-micro-Normally-Open_THT_TOP.png" alt="Microswitch Normally Open (THT) top view" %}{% include kicad.html path="/puzzle-pieces/component_switch-micro-Normally-Open_THT/component_switch-micro-Normally-Open_THT_BOTTOM.png" alt="Microswitch Normally Open (THT) bottom view" %}{% include assembled.html node="component_switch-micro-Normally-Open_THT" label="Microswitch Normally Open (THT)" %}</td>
    </tr>
    <tr>
      <td><a href="https://github.com/probably-erwins-cat/Circuit-Nodes/tree/main/puzzle-pieces/component_switch-micro-SPDT_THT">Momentary SPDT Microswitch (THT)</a></td>
      <td>{% include kicad.html path="/puzzle-pieces/component_switch-micro-SPDT_THT/component_switch-micro-SPDT_THT_TOP.png" alt="Momentary SPDT Microswitch (THT) top view" %}{% include kicad.html path="/puzzle-pieces/component_switch-micro-SPDT_THT/component_switch-micro-SPDT_THT_BOTTOM.png" alt="Momentary SPDT Microswitch (THT) bottom view" %}{% include assembled.html node="component_switch-micro-SPDT_THT" label="Momentary SPDT Microswitch (THT)" %}</td>
    </tr>
    <tr>
      <td><a href="https://github.com/probably-erwins-cat/Circuit-Nodes/tree/main/puzzle-pieces/component_switch-On-OFF_THT">ON-OFF Slide Switch (THT)</a></td>
      <td>{% include kicad.html path="/puzzle-pieces/component_switch-On-OFF_THT/component_switch-On-OFF_THT_TOP.png" alt="ON-OFF Slide Switch (THT) top view" %}{% include kicad.html path="/puzzle-pieces/component_switch-On-OFF_THT/component_switch-On-OFF_THT_BOTTOM.png" alt="ON-OFF Slide Switch (THT) bottom view" %}{% include assembled.html node="component_switch-On-OFF_THT" label="ON-OFF Slide Switch (THT)" %}</td>
    </tr>
    <tr>
      <td><a href="https://github.com/probably-erwins-cat/Circuit-Nodes/tree/main/puzzle-pieces/component_switch-On1-OFF-On2_THT">ON-OFF-ON Toggle Switch (THT)</a></td>
      <td>{% include kicad.html path="/puzzle-pieces/component_switch-On1-OFF-On2_THT/component_switch-On1-OFF-On2_THT_TOP.png" alt="ON-OFF-ON Toggle Switch (THT) top view" %}{% include kicad.html path="/puzzle-pieces/component_switch-On1-OFF-On2_THT/component_switch-On1-OFF-On2_THT_BOTTOM.png" alt="ON-OFF-ON Toggle Switch (THT) bottom view" %}{% include assembled.html node="component_switch-On1-OFF-On2_THT" label="ON-OFF-ON Toggle Switch (THT)" %}</td>
    </tr>
    <tr>
      <td><a href="https://github.com/probably-erwins-cat/Circuit-Nodes/tree/main/puzzle-pieces/component_switch-On1-On2_THT">ON-ON Slide Switch (THT)</a></td>
      <td>{% include kicad.html path="/puzzle-pieces/component_switch-On1-On2_THT/component_switch-On1-On2_THT_TOP.png" alt="ON-ON Slide Switch (THT) top view" %}{% include kicad.html path="/puzzle-pieces/component_switch-On1-On2_THT/component_switch-On1-On2_THT_BOTTOM.png" alt="ON-ON Slide Switch (THT) bottom view" %}{% include assembled.html node="component_switch-On1-On2_THT" label="ON-ON Slide Switch (THT)" %}</td>
    </tr>
    <tr>
      <td><a href="https://github.com/probably-erwins-cat/Circuit-Nodes/tree/main/puzzle-pieces/component_switch-tactile-Normally-Open_THT">Switch Tactile Normally Open THT</a></td>
      <td>{% include kicad.html path="/puzzle-pieces/component_switch-tactile-Normally-Open_THT/component_switch-tactile-Normally-Open_THT_TOP.png" alt="Switch Tactile Normally Open THT top view" %}{% include kicad.html path="/puzzle-pieces/component_switch-tactile-Normally-Open_THT/component_switch-tactile-Normally-Open_THT_BOTTOM.png" alt="Switch Tactile Normally Open THT bottom view" %}{% include assembled.html node="component_switch-tactile-Normally-Open_THT" label="Switch Tactile Normally Open THT" %}</td>
    </tr>
    <tr>
      <td><a href="https://github.com/probably-erwins-cat/Circuit-Nodes/tree/main/puzzle-pieces/component_transistor_bjt_npn_TO-92_replacable">Transistor BJT NPN TO 92 Replacable</a></td>
      <td>{% include kicad.html path="/puzzle-pieces/component_transistor_bjt_npn_TO-92_replacable/component_transistor_bjt_npn_TO-92_replacable_TOP.png" alt="Transistor BJT NPN TO 92 Replacable top view" %}{% include kicad.html path="/puzzle-pieces/component_transistor_bjt_npn_TO-92_replacable/component_transistor_bjt_npn_TO-92_replacable_BOTTOM.png" alt="Transistor BJT NPN TO 92 Replacable bottom view" %}{% include assembled.html node="component_transistor_bjt_npn_TO-92_replacable" label="Transistor BJT NPN TO 92 Replacable" %}</td>
    </tr>
    <tr>
      <td><a href="https://github.com/probably-erwins-cat/Circuit-Nodes/tree/main/puzzle-pieces/component_transistor_mosfet_n-channel_ruggedized">Transistor Mosfet N Channel Ruggedized</a></td>
      <td>{% include kicad.html path="/puzzle-pieces/component_transistor_mosfet_n-channel_ruggedized/component_transistor_mosfet_n-channel_ruggedized_TOP.png" alt="Transistor Mosfet N Channel Ruggedized top view" %}{% include kicad.html path="/puzzle-pieces/component_transistor_mosfet_n-channel_ruggedized/component_transistor_mosfet_n-channel_ruggedized_BOTTOM.png" alt="Transistor Mosfet N Channel Ruggedized bottom view" %}{% include assembled.html node="component_transistor_mosfet_n-channel_ruggedized" label="Transistor Mosfet N Channel Ruggedized" %}</td>
    </tr>
    <tr>
      <td><a href="https://github.com/probably-erwins-cat/Circuit-Nodes/tree/main/puzzle-pieces/component_transistor_mosfet_n-channel_TO-92_replacable">Transistor Mosfet N Channel TO 92 Replacable</a></td>
      <td>{% include kicad.html path="/puzzle-pieces/component_transistor_mosfet_n-channel_TO-92_replacable/component_transistor_mosfet_n-channel_TO-92_replacable_TOP.png" alt="Transistor Mosfet N Channel TO 92 Replacable top view" %}{% include kicad.html path="/puzzle-pieces/component_transistor_mosfet_n-channel_TO-92_replacable/component_transistor_mosfet_n-channel_TO-92_replacable_BOTTOM.png" alt="Transistor Mosfet N Channel TO 92 Replacable bottom view" %}{% include assembled.html node="component_transistor_mosfet_n-channel_TO-92_replacable" label="Transistor Mosfet N Channel TO 92 Replacable" %}</td>
    </tr>
    <tr>
      <td><a href="https://github.com/probably-erwins-cat/Circuit-Nodes/tree/main/puzzle-pieces/end-node-double_AC">AC Source End Node</a></td>
      <td>{% include kicad.html path="/puzzle-pieces/end-node-double_AC/end-node-double_AC_TOP.png" alt="AC source with blue and green banana sockets" %}{% include kicad.html path="/puzzle-pieces/end-node-double_AC/end-node-double_AC_BOTTOM.png" alt="AC source end node underside" %}{% include assembled.html node="end-node-double_AC" label="AC Source End Node" %}</td>
    </tr>
    <tr>
      <td><a href="https://github.com/probably-erwins-cat/Circuit-Nodes/tree/main/puzzle-pieces/end-node-double_blank">Blank Double End Node</a></td>
      <td>{% include kicad.html path="/puzzle-pieces/end-node-double_blank/end-node-double_blank_TOP.png" alt="Blank node with blue and green banana sockets" %}{% include kicad.html path="/puzzle-pieces/end-node-double_blank/end-node-double_blank_BOTTOM.png" alt="Blank double end node underside" %}{% include assembled.html node="end-node-double_blank" label="Blank Double End Node" %}</td>
    </tr>
    <tr>
      <td><a href="https://github.com/probably-erwins-cat/Circuit-Nodes/tree/main/puzzle-pieces/end-node-double_current">Current Measurement (Ammeter)</a></td>
      <td>{% include kicad.html path="/puzzle-pieces/end-node-double_current/end-node-double_current_TOP.png" alt="Ammeter connection from blue to green" %}{% include kicad.html path="/puzzle-pieces/end-node-double_current/end-node-double_current_BOTTOM.png" alt="Ammeter node underside" %}{% include assembled.html node="end-node-double_current" label="Current Measurement (Ammeter)" %}</td>
    </tr>
    <tr>
      <td><a href="https://github.com/probably-erwins-cat/Circuit-Nodes/tree/main/puzzle-pieces/end-node-double_plus-minus">End Node Double Plus Minus</a></td>
      <td>{% include kicad.html path="/puzzle-pieces/end-node-double_plus-minus/end-node-double_plus-minus_TOP.png" alt="End Node Double Plus Minus top view" %}{% include kicad.html path="/puzzle-pieces/end-node-double_plus-minus/end-node-double_plus-minus_BOTTOM.png" alt="End Node Double Plus Minus bottom view" %}{% include assembled.html node="end-node-double_plus-minus" label="End Node Double Plus Minus" %}</td>
    </tr>
    <tr>
      <td><a href="https://github.com/probably-erwins-cat/Circuit-Nodes/tree/main/puzzle-pieces/end-node-double_plus-minus_with-protection">DC Supply End Node with Polyfuse</a></td>
      <td>{% include kicad.html path="/puzzle-pieces/end-node-double_plus-minus_with-protection/end-node-double_plus-minus_with-protection_TOP.png" alt="DC supply with red and black sockets" %}{% include kicad.html path="/puzzle-pieces/end-node-double_plus-minus_with-protection/end-node-double_plus-minus_with-protection_BOTTOM.png" alt="DC supply end node with polyfuse" %}{% include assembled.html node="end-node-double_plus-minus_with-protection" label="DC Supply End Node with Polyfuse" %}</td>
    </tr>
    <tr>
      <td><a href="https://github.com/probably-erwins-cat/Circuit-Nodes/tree/main/puzzle-pieces/end-node-double_plus-minus_with-USB-PD">USB-C PD Supply, DIP (5–20 V)</a></td>
      <td>{% include kicad.html path="/puzzle-pieces/end-node-double_plus-minus_with-USB-PD/end-node-double_plus-minus_with-USB-PD_TOP.png" alt="DIP switch and output polarity" %}{% include kicad.html path="/puzzle-pieces/end-node-double_plus-minus_with-USB-PD/end-node-double_plus-minus_with-USB-PD_BOTTOM.png" alt="USB-C socket and controller" %}{% include assembled.html node="end-node-double_plus-minus_with-USB-PD" label="USB-C PD Supply, DIP (5–20 V)" %}</td>
    </tr>
    <tr>
      <td><a href="https://github.com/probably-erwins-cat/Circuit-Nodes/tree/main/puzzle-pieces/end-node-double_plus-minus_with-USB-PD_rotary">USB-C PD Supply, Rotary (5–20 V)</a></td>
      <td>{% include kicad.html path="/puzzle-pieces/end-node-double_plus-minus_with-USB-PD_rotary/end-node-double_plus-minus_with-USB-PD_rotary_TOP.png" alt="Rotary dial and output polarity" %}{% include kicad.html path="/puzzle-pieces/end-node-double_plus-minus_with-USB-PD_rotary/end-node-double_plus-minus_with-USB-PD_rotary_BOTTOM.png" alt="USB-C socket and controller" %}{% include assembled.html node="end-node-double_plus-minus_with-USB-PD_rotary" label="USB-C PD Supply, Rotary (5–20 V)" %}</td>
    </tr>
    <tr>
      <td><a href="https://github.com/probably-erwins-cat/Circuit-Nodes/tree/main/puzzle-pieces/end-node-single_blank">Blank Single End Node</a></td>
      <td>{% include kicad.html path="/puzzle-pieces/end-node-single_blank/end-node-single_blank_TOP.png" alt="Yellow 4 mm banana socket" %}{% include kicad.html path="/puzzle-pieces/end-node-single_blank/end-node-single_blank_BOTTOM.png" alt="Blank single end node underside" %}{% include assembled.html node="end-node-single_blank" label="Blank Single End Node" %}</td>
    </tr>
    <tr>
      <td><a href="https://github.com/probably-erwins-cat/Circuit-Nodes/tree/main/puzzle-pieces/end-node-single_minus">Negative Single End Node</a></td>
      <td>{% include kicad.html path="/puzzle-pieces/end-node-single_minus/end-node-single_minus_TOP.png" alt="Black 4 mm banana socket and minus sign" %}{% include kicad.html path="/puzzle-pieces/end-node-single_minus/end-node-single_minus_BOTTOM.png" alt="Negative single end node underside" %}{% include assembled.html node="end-node-single_minus" label="Negative Single End Node" %}</td>
    </tr>
    <tr>
      <td><a href="https://github.com/probably-erwins-cat/Circuit-Nodes/tree/main/puzzle-pieces/end-node-single_plus">Positive Single End Node</a></td>
      <td>{% include kicad.html path="/puzzle-pieces/end-node-single_plus/end-node-single_plus_TOP.png" alt="Red 4 mm banana socket and plus sign" %}{% include kicad.html path="/puzzle-pieces/end-node-single_plus/end-node-single_plus_BOTTOM.png" alt="Positive single end node underside" %}{% include assembled.html node="end-node-single_plus" label="Positive Single End Node" %}</td>
    </tr>
    <tr>
      <td><a href="https://github.com/probably-erwins-cat/Circuit-Nodes/tree/main/puzzle-pieces/wire-angle_blank">Right-Angle Wire</a></td>
      <td>{% include kicad.html path="/puzzle-pieces/wire-angle_blank/wire-angle_blank_TOP.png" alt="Right-angle wire symbol" %}{% include kicad.html path="/puzzle-pieces/wire-angle_blank/wire-angle_blank_BOTTOM.png" alt="Two magnetic connectors on adjacent edges" %}{% include assembled.html node="wire-angle_blank" label="Right-Angle Wire" %}</td>
    </tr>
    <tr>
      <td><a href="https://github.com/probably-erwins-cat/Circuit-Nodes/tree/main/puzzle-pieces/wire-angle_node-voltage">Right-Angle Wire with Voltage Tap</a></td>
      <td>{% include kicad.html path="/puzzle-pieces/wire-angle_node-voltage/wire-angle_node-voltage_TOP.png" alt="Right-angle wire with yellow 4 mm banana socket" %}{% include kicad.html path="/puzzle-pieces/wire-angle_node-voltage/wire-angle_node-voltage_BOTTOM.png" alt="Socket nut and two magnetic connectors" %}{% include assembled.html node="wire-angle_node-voltage" label="Right-Angle Wire with Voltage Tap" %}</td>
    </tr>
    <tr>
      <td><a href="https://github.com/probably-erwins-cat/Circuit-Nodes/tree/main/puzzle-pieces/wire-bridge_blank">Wire Bridge</a></td>
      <td>{% include kicad.html path="/puzzle-pieces/wire-bridge_blank/wire-bridge_blank_TOP.png" alt="Wire bridge with two separate crossing paths" %}{% include kicad.html path="/puzzle-pieces/wire-bridge_blank/wire-bridge_blank_BOTTOM.png" alt="Four magnetic connectors and crossover vias" %}{% include assembled.html node="wire-bridge_blank" label="Wire Bridge" %}</td>
    </tr>
    <tr>
      <td><a href="https://github.com/probably-erwins-cat/Circuit-Nodes/tree/main/puzzle-pieces/wire-straight_blank">Straight Wire</a></td>
      <td>{% include kicad.html path="/puzzle-pieces/wire-straight_blank/wire-straight_blank_TOP.png" alt="Straight wire symbol" %}{% include kicad.html path="/puzzle-pieces/wire-straight_blank/wire-straight_blank_BOTTOM.png" alt="Two magnetic connectors on opposite edges" %}{% include assembled.html node="wire-straight_blank" label="Straight Wire" %}</td>
    </tr>
    <tr>
      <td><a href="https://github.com/probably-erwins-cat/Circuit-Nodes/tree/main/puzzle-pieces/wire-straight_node-voltage">Straight Wire with Voltage Tap</a></td>
      <td>{% include kicad.html path="/puzzle-pieces/wire-straight_node-voltage/wire-straight_node-voltage_TOP.png" alt="Straight wire with yellow 4 mm banana socket" %}{% include kicad.html path="/puzzle-pieces/wire-straight_node-voltage/wire-straight_node-voltage_BOTTOM.png" alt="Socket nut and two magnetic connectors" %}{% include assembled.html node="wire-straight_node-voltage" label="Straight Wire with Voltage Tap" %}</td>
    </tr>
    <tr>
      <td><a href="https://github.com/probably-erwins-cat/Circuit-Nodes/tree/main/puzzle-pieces/wire-T-crossing_blank">Wire T-Junction</a></td>
      <td>{% include kicad.html path="/puzzle-pieces/wire-T-crossing_blank/wire-T-crossing_blank_TOP.png" alt="T-shaped wire with a dot at the junction" %}{% include kicad.html path="/puzzle-pieces/wire-T-crossing_blank/wire-T-crossing_blank_BOTTOM.png" alt="Three magnetic connectors" %}{% include assembled.html node="wire-T-crossing_blank" label="Wire T-Junction" %}</td>
    </tr>
    <tr>
      <td><a href="https://github.com/probably-erwins-cat/Circuit-Nodes/tree/main/puzzle-pieces/wire-T-crossing_node-voltage">Wire T-Junction with Voltage Tap</a></td>
      <td>{% include kicad.html path="/puzzle-pieces/wire-T-crossing_node-voltage/wire-T-crossing_node-voltage_TOP.png" alt="T-junction with yellow 4 mm banana socket" %}{% include kicad.html path="/puzzle-pieces/wire-T-crossing_node-voltage/wire-T-crossing_node-voltage_BOTTOM.png" alt="Socket nut and three magnetic connectors" %}{% include assembled.html node="wire-T-crossing_node-voltage" label="Wire T-Junction with Voltage Tap" %}</td>
    </tr>
    <tr>
      <td><a href="https://github.com/probably-erwins-cat/Circuit-Nodes/tree/main/puzzle-pieces/wire-two-angles_blank">Two Right-Angle Wires</a></td>
      <td>{% include kicad.html path="/puzzle-pieces/wire-two-angles_blank/wire-two-angles_blank_TOP.png" alt="Two separate right-angle paths" %}{% include kicad.html path="/puzzle-pieces/wire-two-angles_blank/wire-two-angles_blank_BOTTOM.png" alt="Four magnetic connectors linked in pairs" %}{% include assembled.html node="wire-two-angles_blank" label="Two Right-Angle Wires" %}</td>
    </tr>
    <tr>
      <td><a href="https://github.com/probably-erwins-cat/Circuit-Nodes/tree/main/puzzle-pieces/wire-X-crossing_blank">Wire X-Junction</a></td>
      <td>{% include kicad.html path="/puzzle-pieces/wire-X-crossing_blank/wire-X-crossing_blank_TOP.png" alt="Four wires joined at the center dot" %}{% include kicad.html path="/puzzle-pieces/wire-X-crossing_blank/wire-X-crossing_blank_BOTTOM.png" alt="Four magnetic connectors" %}{% include assembled.html node="wire-X-crossing_blank" label="Wire X-Junction" %}</td>
    </tr>
    <tr>
      <td><a href="https://github.com/probably-erwins-cat/Circuit-Nodes/tree/main/puzzle-pieces/wire-X-crossing_node-voltage">Wire X-Junction with Voltage Tap</a></td>
      <td>{% include kicad.html path="/puzzle-pieces/wire-X-crossing_node-voltage/wire-X-crossing_node-voltage_TOP.png" alt="X-junction with yellow 4 mm banana socket" %}{% include kicad.html path="/puzzle-pieces/wire-X-crossing_node-voltage/wire-X-crossing_node-voltage_BOTTOM.png" alt="Socket nut and four magnetic connectors" %}{% include assembled.html node="wire-X-crossing_node-voltage" label="Wire X-Junction with Voltage Tap" %}</td>
    </tr>
  </tbody>
</table>
---

## AC generators

Choose a **square wave** to watch a capacitor charge and discharge through a resistor after each voltage step. Choose a **triangle wave** to compare the rising and falling input voltage with the voltage across the capacitor.

| Dial | Square wave | Triangle wave | Frequency settings (Hz) |
|---|---|---|---|
| E3 | [Square E3](https://github.com/probably-erwins-cat/Circuit-Nodes/tree/main/puzzle-pieces/component_AC_generator_square_E3) | [Triangle E3](https://github.com/probably-erwins-cat/Circuit-Nodes/tree/main/puzzle-pieces/component_AC_generator_triangle_E3) | 0.1, 0.2, 0.5, 1, 2, 5, 10, 20, 50 |
| E6 | [Square E6](https://github.com/probably-erwins-cat/Circuit-Nodes/tree/main/puzzle-pieces/component_AC_generator_square_E6-low-frequency) | [Triangle E6](https://github.com/probably-erwins-cat/Circuit-Nodes/tree/main/puzzle-pieces/component_AC_generator_triangle_E6-low-frequency) | 0.1, 0.15, 0.22, 0.33, 0.47, 0.68, 1, 1.5, 2.2 |

Start at **0.1 Hz** for a ten-second cycle. E6 offers finer steps at low frequencies. E3 reaches 50 Hz.

All four boards accept either a 1 kΩ trimmer for calibration or two fixed 510 Ω resistors. Each linked README shows both assembly options.

## Storage & Organization

When ordering components in bulk (to reduce cost), a proper storage system becomes essential. The repository includes **parametric 3D models for a stackable PCB storage system**:

- **Window display**: See all stored components at a glance
- **Stackable design**: Compact vertical storage for many components
- **Parametric sizing**: Customize dimensions via CAD variables:
  - `int_width`: number of columns
  - `int_length`: storage container length
  - `int_multiplier`: PCB width scaling (1 or 2)

Print multiple storage bins and stack them to easily organize and access your entire component library. This is particularly useful for classroom settings where sets need to be sorted and quickly retrieved.

See the `PCB-storage-system` folder in the repository for complete design files.

