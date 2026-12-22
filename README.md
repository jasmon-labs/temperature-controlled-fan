# Temperature-Controlled Fan

A microcontroller-based temperature monitoring and fan-control system designed around the **AT89C51**, **LM35**, and **ADC0804**. The project is being developed in KiCad, with the goal of translating an analogue temperature measurement into an automatic fan-control response and a readable LCD status display.

> **Project status:** Hardware design in progress. This repository documents the design and engineering work; it does not claim a verified physical prototype or validated end-to-end operation.

## System overview

1. The **LM35** produces an analogue voltage proportional to temperature.
2. The **ADC0804** converts the sensor output into a digital value.
3. The **AT89C51** reads the converted value and applies the fan-control logic.
4. A **16×2 LCD** is intended to display temperature/status information.
5. An **IRFZ44N MOSFET** is used as the fan power-switching element, controlled by the microcontroller.

## Main components

| Component | Intended role |
|---|---|
| AT89C51 | Main controller |
| LM35 | Analogue temperature sensor |
| ADC0804 | Analogue-to-digital conversion |
| IRFZ44N | Fan switching / power stage |
| 16×2 LCD | User-facing temperature and status display |
| DC fan | Controlled load |

## Design files

The hardware design is being developed using **KiCad**. The repository is intended to contain the native schematic and PCB project files, supporting exports, and engineering documentation.

Expected structure:

```text
.
├── hardware/
│   ├── schematic/
│   ├── pcb/
│   └── exports/
├── docs/
│   ├── architecture.md
│   └── validation-status.md
├── README.md
└── .gitignore
```

The native KiCad files and project-specific exports will be added as they are ready for review. No placeholder schematic or fabricated test results are included.

## Engineering checks still required

Before treating the design as build-ready, the following should be completed and recorded:

- Run KiCad Electrical Rules Checker (ERC) and resolve or justify every reported item.
- Verify symbol pin assignments, power pins, net connectivity, and component values.
- Confirm the ADC0804 interface and AT89C51 port mapping.
- Check the MOSFET gate-drive arrangement, fan current, supply rating, and flyback/transient protection appropriate to the selected fan.
- Assign footprints and verify physical package pinouts.
- Complete PCB layout and run the PCB Design Rules Checker (DRC).
- Validate the design through simulation and/or physical testing, documenting measured results separately from expected behaviour.

## Current scope and limitations

This repository describes the intended architecture and component roles. It should not be interpreted as evidence that the circuit has passed ERC/DRC, that the PCB has been fabricated, or that temperature accuracy and fan response have been experimentally measured.

## Tools

- KiCad for schematic capture and PCB design
- AT89C51-compatible development toolchain for firmware (to be documented when firmware is added)

## Author

**Jasmon Chowdhury**  
GitHub: [@jasmon-labs](https://github.com/jasmon-labs)

---

*Documentation will be updated alongside the actual design files, validation results, and implementation progress.*
