# System Architecture

## Functional signal path

```text
LM35 temperature sensor
        |
        | analogue voltage (nominally 10 mV/°C)
        v
ADC0804 converter
        |
        | 8-bit parallel data + control
        v
AT89C51 microcontroller
   |                 |
   |                 +----> 16×2 character LCD
   |
   +----> gate resistor / IRLZ44N MOSFET
                         |
                         v
                       DC fan
```

The current schematic also includes an L7805 5 V regulator, an 11.0592 MHz crystal network, reset components, ADC clock components, Port 0 pull-ups, and separate input/fan connectors.

## Subsystem responsibilities

### Temperature sensing
The LM35 is the intended analogue temperature source. Its nominal scale factor is 10 mV/°C. The physical package orientation and exact pinout must be checked against the selected manufacturer's datasheet.

### Analogue-to-digital conversion
The ADC0804 converts the sensor voltage into an 8-bit value. The current schematic notes leave VREF/2 open, giving a nominal 5 V full-scale span and approximately 1.95 °C per count with the LM35. See [calculations.md](calculations.md). The ADC data bus and control sequence must be checked against the exported netlist and datasheet.

### Control logic
The AT89C51 is intended to read the ADC result and decide the fan state. Threshold, hysteresis, sampling interval, fault handling and firmware implementation are not yet included. A hysteresis band is recommended to avoid rapid switching near the threshold.

### Fan power stage
The current schematic labels Q1 as an **IRLZ44N logic-level N-channel MOSFET**, not IRFZ44N. It is intended for low-side fan switching. Verify the exact manufacturer's RDS(on) at the actual gate-source voltage, fan running/startup current, thermal margin, grounding and transient suppression before applying power.

### Display
The 16×2 LCD is intended to present temperature and operating status. The schematic labels RS, RW, E, D0–D7, contrast and backlight nets. Confirm the exact module pinout, interface mode, contrast requirements and backlight current.

### Power
An L7805 is shown for the nominal 5 V logic rail. The input connector is labelled 7–12 V, while the fan has a separate supply connector. Calculate the regulator's worst-case dissipation from the actual load current and input voltage. Verify connector ratings, polarity protection, decoupling and the relationship between logic and fan grounds.

## Design traceability

This is a functional overview, not a pin-level wiring specification. Use the native `temperature_controlled_fan.kicad_sch` and an exported netlist to verify every pin assignment and net. The design has not been independently confirmed by ERC, DRC, simulation or bench testing. See [validation.md](validation.md).
