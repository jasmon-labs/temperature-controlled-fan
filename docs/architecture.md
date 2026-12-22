# System Architecture

## Functional signal path

```text
LM35 temperature sensor
        |
        | analogue voltage
        v
ADC0804 converter
        |
        | digital output
        v
AT89C51 microcontroller
   |                 |
   |                 +----> 16×2 LCD
   |
   +----> MOSFET gate-control signal
                 |
                 v
             DC fan
```

## Subsystem responsibilities

### Temperature sensing
The LM35 is the intended analogue temperature source. Its output must be conditioned and connected within the ADC0804 input range. The final design should document the scaling used to convert ADC counts into degrees Celsius.

### Analogue-to-digital conversion
The ADC0804 provides the digital measurement to the AT89C51. The final schematic and firmware documentation must identify the data-bus connections and conversion/read control signals. Exact pin mapping should be taken from the validated KiCad schematic, not inferred from this overview.

### Control logic
The AT89C51 is responsible for reading the converted temperature and deciding the fan state. The threshold, hysteresis, sampling interval, and any speed-control strategy should be specified in the firmware documentation before implementation is considered complete.

### Fan power stage
The IRFZ44N is intended to switch the fan load. The final circuit must verify gate-drive voltage, current and thermal margins, supply compatibility, and appropriate inductive-load transient protection. A logic-level drive assumption must not be made without checking the actual gate voltage and device operating conditions.

### Display
The 16×2 LCD is intended to present temperature and/or operating status. Its interface mode and exact AT89C51 pin allocation remain to be documented from the implemented design.

## Design traceability

The architecture is a functional overview, not a pin-level wiring specification. Pin assignments, net names, component values, footprints, and power connections must be traceable to the native KiCad schematic and checked before fabrication.
