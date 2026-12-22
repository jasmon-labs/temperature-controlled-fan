# Revision 2: grouped layout and design checks

## Changes
- Reorganized component placement into compact functional zones on A4 landscape.
- Kept pin-attached local net labels for the declared electrical nets.
- Changed the fan switch value from IRFZ44N to IRLZ44N (logic-level variant) because a 5 V MCU output is not a sound assumption for the standard IRFZ44N.
- Updated the design notes to state the ADC0804's nominal 0-5 V full-scale range with VREF/2 open and the resulting approximately 1.95 °C/LSB quantization when driven by an LM35.
- Added explicit warnings that API connectivity checks do not prove correct circuit operation.

## Important
This revision is still a design-stage schematic. The pin map, symbol pin electrical types, exact footprints, fan current, regulator dissipation, MOSFET thermal margin, and KiCad ERC must be checked before fabrication.
