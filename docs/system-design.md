# System Design

## 1. Purpose

The design is intended to monitor temperature with an LM35, digitise the sensor voltage using an ADC0804, and use an AT89C51 microcontroller to drive a DC fan through a low-side MOSFET switch. A 16×2 character LCD provides a local status interface.

This document describes the intended design visible in `temperature_controlled_fan.kicad_sch`. It is not a firmware specification or proof of a working prototype.

## 2. Functional architecture

```text
Ambient temperature
       |
       v
   LM35 sensor
   10 mV / °C
       |
       | analog voltage
       v
   ADC0804 (8-bit)
       |
       | D0-D7 + control signals
       v
    AT89C51
      |  \
      |   +------> 16×2 LCD
      |
      +----------> gate resistor / MOSFET
                            |
                            v
                          DC fan
```

The repository also shows an L7805 regulator, an 11.0592 MHz crystal network, reset components, ADC clock components, pull-ups for AT89C51 Port 0, and connectors for input and fan power.

## 3. Subsystem description

### 3.1 Power

The schematic labels the input connector as a 7–12 V DC input and includes an L7805 regulator for the nominal 5 V logic rail. The fan has a separate connector labelled for its rated supply.

The actual input current, regulator dissipation, heatsinking, decoupling placement, and fan supply compatibility have not been validated. Do not assume the 7805 can safely dissipate the required heat without a load and thermal calculation.

### 3.2 Temperature sensing

The LM35 is represented as a three-pin sensor. Its nominal transfer function is 10 mV/°C. The output is routed to the ADC0804 analogue input in the intended design.

The physical sensor package and pin orientation must be checked against the exact part datasheet before wiring or assembly.

### 3.3 Analogue-to-digital conversion

The ADC0804 is an 8-bit converter with an external RC clock network shown as 10 kΩ and 150 pF. The schematic labels the digital bus and control signals for connection to the controller.

The ADC reference configuration materially affects temperature resolution. With VREF/2 left open, the nominal full-scale span is approximately 5 V. With an LM35 at 10 mV/°C, that corresponds to approximately 1.95 °C per ADC count. See [calculations](calculations.md).

### 3.4 Controller and timing

The AT89C51 is the central controller. The schematic includes an 11.0592 MHz crystal and two 22 pF capacitors. Port 0 pull-up resistors are included because Port 0 is open-drain on the classic 8051 architecture.

The exact pin map, reset timing, firmware clock configuration, and ADC handshake sequence must be verified against the schematic and selected AT89C51 datasheet.

### 3.5 Display

A 16×2 character LCD is included. The schematic labels RS, RW, E, D0–D7, contrast, and backlight nets. The exact LCD module pin numbering and whether the firmware uses 8-bit or 4-bit mode must be confirmed before implementation.

### 3.6 Fan switching

The current schematic revision labels Q1 as an IRLZ44N logic-level N-channel MOSFET, with a 330 Ω series gate resistor and 10 kΩ gate pull-down. The intended topology is low-side switching.

The selected fan's rated voltage, running current, startup/stall current, and inductive transient behaviour are not documented. Verify MOSFET RDS(on) at the actual gate voltage, thermal margin, common-ground arrangement, and a suitable flyback/transient suppression strategy before applying power.

## 4. Intended control sequence

The intended firmware behaviour is:

1. Initialise the LCD, ADC interface, and controller I/O.
2. Trigger an ADC0804 conversion using the correct CS/WR/RD/INTR sequence.
3. Read the 8-bit conversion result.
4. Convert ADC counts to a temperature estimate using the configured ADC reference.
5. Display the temperature and fan state.
6. Compare the temperature with a defined control threshold.
7. Switch the fan accordingly.

A hysteresis band is recommended to prevent rapid on/off chatter near the threshold. No threshold, hysteresis value, sampling interval, or verified firmware implementation is currently included in this repository.

## 5. Design assumptions and open decisions

| Item | Current record | Still required |
|---|---|---|
| Logic rail | L7805 shown; nominal 5 V | Input range under load, current budget, thermal check |
| Sensor | LM35 | Exact package and pinout |
| ADC reference | VREF/2 left open in schematic notes | Decide whether default range gives adequate resolution |
| ADC clock | 10 kΩ + 150 pF shown | Confirm oscillator frequency and datasheet limits |
| MCU clock | 11.0592 MHz crystal + 22 pF capacitors | Confirm crystal load capacitance and oscillator layout |
| Fan | DC fan connector | Rated voltage, current, startup current |
| MOSFET | IRLZ44N label | Exact manufacturer part, gate voltage, RDS(on), thermal check |
| LCD | 16×2 module | Exact module pinout, interface mode, backlight current |
| Control policy | Automatic temperature response intended | Firmware, threshold, hysteresis, fail-safe behaviour |

## 6. Design status

This is a design-stage hardware project. The repository currently contains a native KiCad schematic and a system overview graphic, but no verified PCB layout, ERC/DRC report, firmware, simulation results, or measured bench-test results. The design is not released for fabrication.
