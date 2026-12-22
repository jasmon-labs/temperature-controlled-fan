# Validation Status

This page separates design intent from verified engineering evidence.

## Status summary

| Area | Status | Evidence required |
|---|---|---|
| System architecture | Documented at block level | Final schematic cross-check |
| KiCad schematic connectivity | Not independently verified here | Native schematic, netlist review, ERC report |
| Component pin/footprint mapping | Pending verification | Datasheets and KiCad symbol/footprint checks |
| ADC0804 interface | Pending verification | Pin-level schematic and firmware mapping |
| Fan power stage | Pending electrical review | Fan current, gate-drive analysis, thermal checks, transient protection |
| PCB layout | Not yet evidenced in this repository | Native PCB file and DRC report |
| Firmware | Not yet included | Source code and build instructions |
| Simulation / bench testing | No results recorded | Reproducible simulation or measured test data |

## Required evidence before release

1. Add the native KiCad project files.
2. Export and review the netlist; verify every important connection against the schematic.
3. Run ERC and document each remaining warning/error with a technical justification.
4. Verify component footprints and physical pin numbering against manufacturer datasheets.
5. Run PCB DRC after layout and resolve or justify remaining violations.
6. Record the test setup, supply conditions, sensor readings, fan response, and observed limitations for any physical test.

## Reporting rule

Do not describe the circuit as tested, working, accurate, or fabrication-ready unless the corresponding evidence is present in this repository. Keep simulated, calculated, and physically measured results clearly labelled.
