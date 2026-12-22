# Design Calculations

These are first-order calculations based on the current schematic labels. They are not measured results. Recalculate them if the ADC reference, component values, supply, fan, or selected part changes.

## 1. LM35 transfer function

The LM35 nominal scale factor is:

```
V_SENSOR = 10 mV/°C × T(°C)
```

Examples:

| Temperature | Nominal LM35 output |
|---:|---:|
| 0 °C | 0 mV |
| 25 °C | 250 mV |
| 50 °C | 500 mV |
| 75 °C | 750 mV |
| 100 °C | 1,000 mV |

These values describe the nominal transfer function only. Sensor offset, accuracy, package, supply and operating range must be taken from the exact LM35 datasheet.

## 2. ADC0804 resolution with VREF/2 open

The schematic notes leave ADC0804 VREF/2 open. Under the nominal 5 V full-scale configuration:

```
V_FS ≈ 5.0 V
ADC step ≈ V_FS / 256
         ≈ 5.0 / 256
         ≈ 19.531 mV/count
```

With an LM35 scale factor of 10 mV/°C:

```
Temperature step ≈ 19.531 mV/count ÷ 10 mV/°C
                 ≈ 1.953 °C/count
```

This is a coarse temperature resolution. At 25 °C, the nominal sensor output is 250 mV, which corresponds to approximately 12.8 ADC counts. Quantisation alone can therefore create a substantial temperature step.

The approximate conversion equation for this configuration is:

```
T_estimated(°C) ≈ ADC_code × 1.953
```

Use the actual ADC reference/full-scale value in firmware rather than hard-coding this factor if the reference configuration changes.

## 3. Reference-range trade-off

The ADC0804 full-scale span is approximately twice the voltage applied to VREF/2. A smaller reference span can improve temperature resolution over a restricted measurement range, but it also reduces the maximum measurable sensor voltage before clipping.

For example, if VREF/2 were configured to 0.5 V:

```
V_FS ≈ 1.0 V
ADC step ≈ 1.0 V / 256 ≈ 3.906 mV/count
Temperature step ≈ 3.906 mV ÷ 10 mV/°C
                 ≈ 0.391 °C/count
```

This is an illustrative design option, **not the current schematic configuration**. The reference source accuracy, stability, input range, sensor maximum temperature and ADC datasheet constraints must be checked before changing the circuit.

## 4. ADC0804 RC clock estimate

The schematic labels R3 = 10 kΩ and C3 = 150 pF. Using the common first-order ADC0804 oscillator estimate:

```
f ≈ 1 / (1.1 × R × C)
  ≈ 1 / (1.1 × 10,000 × 150 × 10⁻¹²)
  ≈ 606 kHz
```

This is an estimate, not a measured clock frequency. Check the ADC0804 datasheet's recommended clock range and conversion timing, then verify the actual waveform if the circuit is built.

## 5. 7805 regulator dissipation

For a linear regulator, approximate regulator power dissipation is:

```
P_D ≈ (V_IN - 5 V) × I_OUT
```

Illustrative examples only:

| Input | Load current | Approx. regulator dissipation |
|---:|---:|---:|
| 7 V | 50 mA | 0.10 W |
| 9 V | 100 mA | 0.40 W |
| 12 V | 100 mA | 0.70 W |
| 12 V | 200 mA | 1.40 W |

The actual current is not documented. Measure or calculate the complete 5 V rail load, then check junction temperature, package thermal resistance, copper area and heatsink requirements. Do not infer safe operation from the regulator's headline current rating alone.

## 6. LCD backlight resistor

If R15 = 220 Ω is in series with a bare LED backlight, the approximate current is:

```
I_LED ≈ (5 V - V_F) / 220 Ω
```

The forward voltage and module's internal resistor arrangement are not documented. Use the exact LCD datasheet and do not add a second series resistor blindly if the module already includes current limiting.

## 7. MOSFET conduction loss

A first-order fully-enhanced MOSFET conduction estimate is:

```
P_CONDUCTION ≈ I_FAN² × R_DS(on)
```

Use the RDS(on) value specified at the actual gate-source voltage, not a value specified only at 10 V gate drive. Fan startup/stall current and switching losses also matter. The fan current and exact MOSFET manufacturer part are not yet specified, so a numerical loss estimate would be fabricated.

## 8. Calculations still needed

- Complete 5 V rail current budget.
- 7805 thermal calculation at minimum and maximum input voltage.
- Fan running and startup/stall current.
- MOSFET conduction and switching loss at the actual gate voltage.
- Flyback/transient suppression selection based on the fan type.
- Crystal load-capacitance check using the crystal datasheet and PCB parasitics.
- Reset pulse-width check against the exact AT89C51 datasheet.
- ADC reference tolerance and total temperature measurement error budget.

## Engineering note

Calculated values are not measured performance. No accuracy, temperature range, fan response time, or thermal result is claimed by this document.
