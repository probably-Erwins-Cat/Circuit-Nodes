# Replaceable LED

Compare LED colors and forward voltages at the same current, or change the series resistor to explore brightness.

**Fit EITHER the SMT header OR the precision socket. Never fit both.** For a permanent LED, skip both sockets and solder the LED directly to the board.

**Use an external series resistor or a current-limited supply.** The board has no current limiting or reverse-voltage protection. Disconnect power before changing LEDs. Align the cathode with the minus sign and identify it before trimming the leads.

## SMT header

<img src="component_LED_replacable_TOP.png" alt="LED inserted through the symbol face" width="360"> <img src="component_LED_replacable_BOTTOM.png" alt="Six-pad SMT header on the magnetic connector face" width="360">

Solder the HC-PM254-5.0H-2X3PS-02A header to all six pads on the magnetic connector face. Keep the two plated holes clear of solder. Feed the LED leads through the holes from the symbol face into the middle pair of contacts.

## Precision socket

<img src="precision/component_LED_replacable_precision_TOP.png" alt="LED in a two-contact precision socket on the symbol face" width="360"> <img src="precision/component_LED_replacable_precision_BOTTOM.png" alt="Two socket pins with the six SMT pads unused" width="360">

Leave the six SMT pads free of paste. Fit a two-contact precision socket (2.54 mm pitch) on the symbol face and solder its pins on the connector face. Trim the LED leads to the socket’s insertion depth and plug them in. Check that the contacts grip both leads before preparing a batch.

## Direct soldering

Leave the SMT pads bare. Insert the LED from the symbol face, solder both leads on the connector face and trim the excess.

## Choosing a series resistor

Use `R = (V_supply − V_forward) / I_LED` with current in amperes. Check the LED’s current rating and the resistor’s power rating.
