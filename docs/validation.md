# Validation Plan and Evidence Log

## Current evidence

| Check | Current status | Evidence in repository |
|---|---|---|
| Functional block architecture | Documented | `docs/architecture.md`, `docs/system-design.md` |
| Native schematic | Present | `temperature_controlled_fan.kicad_sch` |
| System overview graphic | Present | `temperature_fan_system_overview.svg` |
| Named-net generation notes | Documented, not electrical proof | `CONNECTIVITY_HOTFIX.md` |
| KiCad ERC | Not verified | No ERC report committed |
| Exported netlist review | Not verified | No reviewed netlist committed |
| PCB layout | Not present in repository root | No native `.kicad_pcb` file listed |
| PCB DRC | Not verified | No DRC report committed |
| Footprint/package mapping | Pending | Footprints and manufacturer package checks needed |
| Firmware | Not present | No source/build artefacts committed |
| Simulation | No results recorded | No simulation report committed |
| Physical prototype | No results recorded | No test log or measured data committed |

## 1. Schematic review

- Open the native schematic in the KiCad version used for the project.
- Run Electrical Rules Checker (ERC).
- Export a netlist and inspect all power, ground, sensor, ADC, MCU, LCD and fan-driver connections.
- Verify every symbol's pin numbers against the selected component datasheet.
- Confirm that all power pins and unused pins are intentionally handled.
- Save the ERC report and record the KiCad version.

## 2. Electrical design review

- Confirm the LM35 package orientation and output connection.
- Confirm ADC0804 VREF/2 configuration, clock frequency and control timing.
- Verify AT89C51 reset polarity/timing, oscillator network and Port 0 pull-ups.
- Verify LCD module pinout, contrast voltage and backlight current.
- Verify the MOSFET's RDS(on) at the actual gate voltage.
- Determine fan rated voltage, normal current and startup/stall current.
- Review inductive transient suppression and common-ground routing.
- Calculate regulator dissipation and thermal margin at worst-case input/load.

## 3. PCB review

When a native PCB file is added:

- Assign footprints from the exact purchased parts.
- Check package dimensions, pad numbering, clearances and connector orientation.
- Place decoupling capacitors close to IC supply pins.
- Keep high-current fan return paths separate from sensitive analogue return paths where practical, joining grounds deliberately.
- Check MOSFET current path width, thermal relief and copper area.
- Run DRC and resolve or document every remaining violation.
- Add the board outline, mounting holes and silkscreen labels.

## 4. Firmware verification

When firmware is added:

- Document compiler, target MCU, clock and programming method.
- Verify ADC0804 conversion start, completion polling and read timing.
- Test conversion-to-temperature arithmetic against known input voltages.
- Define threshold and hysteresis explicitly.
- Verify fan output defaults to a safe state during reset and sensor/ADC faults.
- Verify LCD initialisation and displayed values.
- Include reproducible build instructions.

## 5. Bench-test record template

Copy this table into a dated test log after testing. Do not fill it with expected values.

| Test | Setup / stimulus | Expected behaviour | Measured result | Pass/fail |
|---|---|---|---|---|
| Logic rail | Record input voltage and load | Stable rail within component limits | Not tested | Pending |
| Sensor transfer | Apply known temperatures or calibrated stimulus | LM35 output follows nominal scale within datasheet tolerance | Not tested | Pending |
| ADC conversion | Apply known DC input levels | ADC code agrees with configured reference calculation | Not tested | Pending |
| LCD | Power and initialise display | Stable readable status | Not tested | Pending |
| Fan switching | Use rated fan supply and controlled gate command | Fan switches without MCU reset or excessive heating | Not tested | Pending |
| Temperature response | Apply controlled temperature changes | Fan responds at documented threshold with hysteresis | Not tested | Pending |
| Thermal run | Operate at worst-case expected load | Components remain within rated temperatures | Not tested | Pending |

## Release criteria

Do not label the design fabrication-ready until ERC, netlist review, footprint checks and PCB DRC are complete. Do not claim the system works until firmware and bench-test evidence are recorded. Attach reports and dated test data to this repository.
