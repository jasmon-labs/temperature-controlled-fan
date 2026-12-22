# Automated layout revision

This revision changes the native schematic sheet from A3 to A4 landscape and compacts component placement into functional regions:
- left: input power, 7805, LM35 and ADC0804
- centre: AT89C51, oscillator/reset support and Port 0 pull-ups
- right: LCD and fan MOSFET/load section

It retains named local net labels as the electrical connectivity mechanism. These labels are real KiCad net connections when correctly attached to pins; the drawing is not yet a fabrication release.

## Engineering review flags retained in the schematic
- ADC0804 VREF/2 (pin 9) is not populated. With the default 5 V full-scale range, an LM35's 10 mV/°C output uses only a small part of the ADC range (roughly 2 °C per count).
- IRFZ44N is not guaranteed fully enhanced from a 5 V MCU output. Use a suitable logic-level MOSFET or gate driver after checking fan current.
- Verify the selected fan voltage/current, LCD module pinout/backlight current, all footprints and connector polarity.
- Run KiCad ERC and inspect the generated netlist before fabrication.

## Local run
Activate the project's existing Python 3.11 virtual environment and run:

```bash
python generate_temperature_fan.py
```

The generator requires the installed `kicad-sch-api` package and KiCad symbol libraries on the host machine.
