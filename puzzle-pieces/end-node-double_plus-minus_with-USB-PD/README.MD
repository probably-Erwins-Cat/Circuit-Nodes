# USB-C PD Supply (5–20 V)

This node requests a DC voltage from a USB-C Power Delivery charger. Choose a charger that offers the voltage you need. Some chargers skip 12 V.

<img src="end-node-double_plus-minus_with-USB-PD_TOP.png" alt="DIP switch and output polarity" width="400"> <img src="end-node-double_plus-minus_with-USB-PD_BOTTOM.png" alt="USB-C socket and controller" width="400">

## Select the voltage

Unplug USB-C before changing the switches. Use the switch orientation shown above. **All switches OFF requests 20 V.**

| Request | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| 5 V | ON | ON | ON | ON |
| 9 V | OFF | ON | ON | ON |
| 12 V | OFF | OFF | ON | ON |
| 15 V | OFF | OFF | OFF | ON |
| 20 V | OFF | OFF | OFF | OFF |

F1 is a resettable fuse with a 50 mA hold current. Use this node for low-current experiments.
