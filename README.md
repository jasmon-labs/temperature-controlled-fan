# Temperature-Controlled Fan

A KiCad-based embedded hardware design for temperature monitoring and automatic DC fan control. The current schematic uses an **LM35 temperature sensor**, **ADC0804**, **AT89C51 microcontroller**, **16×2 character LCD**, and an **IRLZ44N logic-level MOSFET** as the intended fan switch.

> **Status: design-stage.** The repository contains a native schematic and supporting engineering documentation. ERC/DRC, firmware operation, PCB fabrication, and physical testing have not been verified. This is not a fabrication-ready release.

## System overview

![System block diagram](temperature_fan_system_overview.svg)

1. The LM35 generates an analogue voltage nominally proportional to temperature (10 mV/°C).
2. The ADC0804 converts the sensor voltage into an 8-bit digital value.
3. The AT89C51 is intended to read the ADC, calculate temperature, and determine the fan state.
4. A 16×2 LCD is intended to display temperature and operating status.
5. An IRLZ44N N-channel MOSFET is shown as the low-side fan switch.

## Hardware in the current schematic

| Reference | Part / value | Function |
|---|---|---|
| U1 | 7805 / L7805 | 5 V logic regulation |
| U2 | LM35 | Temperature sensing |
| U3 | ADC0804 | 8-bit analogue-to-digital conversion |
| U4 | AT89C51 | Embedded controller |
| DS1 | 16×2 LCD | Local display |
| Q1 | IRLZ44N | Intended fan power switch |
| M1 | DC fan | Controlled load |
| Y1 | 11.0592 MHz crystal | MCU clock |
| R3, C3 | 10 kΩ, 150 pF | ADC clock network |

See [BOM.csv](BOM.csv) for the schematic-derived component list. Footprints and some electrical ratings remain to be confirmed.

## Repository structure

```text
.
├── temperature_controlled_fan.kicad_sch
├── temperature_fan_system_overview.svg
├── BOM.csv
├── docs/
│   ├── architecture.md
│   ├── system-design.md
│   ├── component-selection.md
│   ├── calculations.md
│   ├── validation-status.md
│   └── validation.md
├── CONNECTIVITY_HOTFIX.md
├── PROJECT_STATUS.md
└── REVISION_NOTES.md
```

## Engineering documentation

- [System design](docs/system-design.md): functional blocks, intended operating sequence, design assumptions and open decisions.
- [Component selection](docs/component-selection.md): component roles, selection rationale and datasheet checks.
- [Design calculations](docs/calculations.md): LM35 scaling, ADC quantisation, ADC clock estimate, regulator dissipation and MOSFET considerations.
- [Validation plan](docs/validation.md): ERC/netlist, electrical, PCB, firmware and bench-test checklist.
- [Validation status](docs/validation-status.md): current evidence versus pending verification.
- [Bill of materials](BOM.csv): references and schematic-labelled values, with unknown footprints/ratings marked TBD.

## Important engineering limitations

- With ADC0804 VREF/2 left open, the nominal full-scale span is approximately 5 V. Combined with the LM35's 10 mV/°C scale, the nominal quantisation step is approximately **1.95 °C/count**. See the calculations document.
- A smaller ADC reference span could improve resolution over a restricted temperature range, but it is not the configuration currently documented in the schematic.
- The MOSFET label is IRLZ44N. Verify the exact manufacturer's RDS(on) at the actual gate-source voltage. Do not treat IRLZ44N and IRFZ44N as interchangeable.
- Fan voltage/current, startup current, regulator load, MOSFET thermal margin, LCD backlight requirements and exact footprints are not yet validated.
- The repository currently does not evidence a native PCB layout, firmware source, ERC/DRC reports, simulation, or physical test results.

## Validation before build

1. Open the schematic in KiCad and run ERC.
2. Export and inspect the netlist, verifying pin-level connectivity against datasheets.
3. Confirm the exact part variants, packages, footprints and pin numbering.
4. Complete regulator, fan-driver, transient-protection and thermal calculations.
5. Add the native PCB file, assign footprints and run DRC.
6. Add firmware, reproducible build instructions and dated bench-test results.

Do not describe the design as working, tested, accurate, or fabrication-ready until the corresponding evidence is committed.

## Tools

- KiCad for schematic capture and PCB design
- AT89C51-compatible development toolchain (firmware not yet included)

## Author

**Jasmon Chowdhury** · [@jasmon-labs](https://github.com/jasmon-labs)
