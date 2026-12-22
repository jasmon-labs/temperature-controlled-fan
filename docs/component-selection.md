# Component Selection and Engineering Rationale

This document records the component roles and the checks needed before purchasing or assembling parts. Values and part labels are taken from the current KiCad schematic unless stated otherwise.

| Reference | Schematic value | Role | Selection rationale | Verification required |
|---|---|---|---|---|
| U1 | 7805 / L7805 | 5 V logic regulator | Provides a nominal regulated rail for 5 V logic | Input/output capacitor requirements, input range, load current, power dissipation, heatsink |
| U2 | LM35 | Temperature sensor | Analogue output nominally scales at 10 mV/°C | Exact package, pin orientation, supply range, accuracy and sensor placement |
| U3 | ADC0804 | 8-bit ADC | Converts LM35 analogue voltage to a parallel digital value | Reference range, clock, conversion timing, input common-mode limits, control sequence |
| U4 | AT89C51 | 8051-family controller | Reads ADC output and controls display/fan | Exact device variant, supply, oscillator, reset circuit, I/O current limits and pin map |
| DS1 | 16x2 LCD | Temperature/status display | Provides local user feedback | Exact module pinout, logic compatibility, contrast and backlight current |
| Q1 | IRLZ44N (logic-level) | Fan low-side switch | Logic-level MOSFET family is a more appropriate starting point than assuming a standard IRFZ44N is fully enhanced at a 5 V gate drive | Verify exact manufacturer's RDS(on) specification at available VGS, current, package, thermal resistance and gate charge |
| M1 | DC FAN | Controlled load | Provides forced-air cooling | Rated voltage, continuous current, startup/stall current and suppression requirements |
| Y1 | 11.0592 MHz | MCU crystal | Common 8051 clock frequency that supports convenient UART baud-rate divisors | Exact crystal load capacitance, tolerance and oscillator compatibility |
| C1, C2 | 22 pF each | Crystal load capacitors | Shown as the crystal network in the schematic | Calculate effective load with PCB/parasitic capacitance; follow crystal datasheet |
| R1 | 10 kΩ | MOSFET gate pull-down | Keeps the gate in a defined off state while the MCU pin is high impedance/resetting | Confirm leakage/noise immunity and switching requirements |
| R2 | 330 Ω | MOSFET gate series resistor | Limits peak gate charge/discharge current and damps ringing | Confirm switching speed and MCU pin current are acceptable |
| R3, C3 | 10 kΩ, 150 pF | ADC0804 RC clock network | Provides the ADC clock source | Verify calculated frequency and ADC0804 timing limits |
| C4 | 100 nF | Logic decoupling | Local high-frequency bypass capacitor | Add/verify local decoupling at every IC supply pin and PCB placement |
| C5 | 10 µF | Regulator bulk capacitor | Bulk filtering shown near regulator | Confirm regulator datasheet minimums, ESR, voltage rating and placement |
| J1 | 2-pin DC input, 7–12 V label | Main power input | External DC supply connection | Polarity, connector rating, reverse-polarity protection and actual input limits |
| J2 | 2-pin fan supply | Fan power connection | Allows fan supply to match selected fan | Confirm polarity, voltage and current rating |
| R4–R11 | 10 kΩ each | Port 0 pull-ups | Port 0 of classic 8051 devices is open-drain | Confirm exact AT89C51 variant and required logic levels |
| R12 | 10 kΩ | Reset network resistor | Part of the reset network shown | Verify reset polarity, pulse width and complete RC topology against datasheet |
| C6 | 10 µF | Reset network capacitor | Part of the reset network shown | Verify reset timing and capacitor connection/polarity |
| R13, R14 | 10 kΩ, 1 kΩ | LCD contrast network | Provides a fixed contrast bias in the current schematic | Confirm LCD V0 requirements; a trimmer may be needed for module variation |
| R15 | 220 Ω | LCD backlight resistor | Current-limiting element if the selected backlight requires it | Confirm whether module already has a resistor and calculate current from its LED forward voltage |

## Selection cautions

- The schematic's MOSFET value is **IRLZ44N**, not IRFZ44N. Do not substitute parts solely because the names look similar. Check the exact manufacturer's datasheet and the gate voltage available from the controller.
- A 7805 is a linear regulator. Its dissipation rises with input voltage and load current. The 7–12 V connector label is not proof that the regulator can safely supply every connected load.
- The fan supply may differ from the 5 V logic rail. The fan and controller must share a suitable reference if the MOSFET gate is driven relative to the controller ground.
- The current schematic's LCD contrast and backlight arrangements need checking against the exact display module. Many modules have different backlight current requirements or an onboard resistor.
- All physical footprints are currently unverified. Match each footprint's pad numbering and package dimensions to the purchased part before PCB release.

## Source of truth

The native file `temperature_controlled_fan.kicad_sch` is the source for the current references and values. This document is engineering commentary, not a substitute for manufacturer datasheets or ERC/DRC.
