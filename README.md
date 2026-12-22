# Temperature-Controlled Fan | KiCad 10 project

Target environment: macOS, Python 3.11, KiCad 10.

## Generate

```bash
cd temperature_fan_kicad
source .venv/bin/activate
python generate_temperature_fan.py
```

The generator registers the project-local symbols in `symbols/`, preflights every requested symbol, places components, and attaches named local labels to component pins to establish electrical nets. It checks representative pin-to-pin connectivity for each multi-pin net before saving.

Outputs:
- `temperature_fan_system_overview.svg`: system-level block diagram.
- `temperature_controlled_fan.kicad_sch`: editable schematic with component placement and named electrical nets.

## Included circuit additions

- Eight 10k pull-ups for AT89C51 Port 0 (open-drain GPIO).
- 10k reset pull-down and 10uF power-on reset capacitor.
- ADC0804 10k/150pF clock network.
- LCD fixed contrast divider and 220R backlight resistor.
- 7805 logic supply and separate fan-supply connector with common ground.

## Important status

**Design-stage only, not fabrication-ready.** This revision's new net-label wiring logic has not yet been rerun in the user's local KiCad environment. Open the generated schematic in KiCad, inspect the net labels and pin mappings, run ERC, and verify all footprints and exact part variants before PCB work.

Engineering cautions:
- IRFZ44N is not guaranteed fully enhanced from a 5V GPIO. Consider a logic-level MOSFET or gate driver.
- Fan supply must match rated voltage and startup current. Share a common ground with logic, but route fan current appropriately.
- Check the fan datasheet before adding a flyback diode; many brushless fans include internal driver electronics.
- Verify ADC0804 reference/clock and all control pins, LCD pinout, reset timing, crystal load capacitors, symbol pin electrical types, and footprints.
- Confirm the selected LM35 package pinout against the actual sensor variant.

## Project contents

- `generate_temperature_fan.py`: generator.
- `symbols/TempFan_Custom.kicad_sym`: three-pin LM35 symbol.
- `symbols/ADC0804.kicad_sym`: ADC0804 DIP-20 symbol.
- `symbols/AT89C51.kicad_sym`: AT89C51 DIP-40 symbol.
- `temperature_controlled_fan_previous_scaffold.kicad_sch`: previous scaffold backup.
