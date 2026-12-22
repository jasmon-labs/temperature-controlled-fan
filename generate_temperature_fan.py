#!/usr/bin/env python3
"""Generate a labelled, electrically connected KiCad schematic scaffold.

The named local labels provide real KiCad net connectivity without long,
ambiguous crossing wires. This is a design-stage schematic, not a fabrication
release: verify the exact part variants, footprints, ERC, and physical design.
"""
from pathlib import Path
import argparse
import html

OUT = Path(__file__).resolve().parent
PROJECT = "temperature_controlled_fan"

# (library ID, reference, value, position in mm, footprint)
COMPONENTS = [
    ("Regulator_Linear:L7805", "U1", "7805", (45, 45), "Package_TO_SOT_THT:TO-220-3_Vertical"),
    ("TempFan_Custom:LM35_3PIN", "U2", "LM35", (45, 110), "Package_TO_SOT_THT:TO-92_Inline"),
    ("ADC0804:ADC0804", "U3", "ADC0804", (105, 110), "Package_DIP:DIP-20_W7.62mm"),
    ("AT89C51:AT89C51", "U4", "AT89C51", (175, 110), "Package_DIP:DIP-40_W15.24mm"),
    ("Display_Character:WC1602A", "DS1", "16x2 LCD", (250, 100), ""),
    ("Transistor_FET:Q_NMOS_GDS", "Q1", "IRFZ44N", (240, 165), "Package_TO_SOT_THT:TO-220-3_Vertical"),
    ("Motor:Motor_DC", "M1", "DC FAN (verify rated voltage/current)", (275, 165), ""),
    ("Device:Crystal", "Y1", "11.0592 MHz", (175, 45), "Crystal:Crystal_HC49-U_Vertical"),
    ("Device:C", "C1", "22pF", (145, 45), ""),
    ("Device:C", "C2", "22pF", (205, 45), ""),
    ("Device:R", "R1", "10k gate pull-down", (240, 190), ""),
    ("Device:R", "R2", "330R gate series", (220, 190), ""),
    ("Device:R", "R3", "10k ADC CLK", (105, 150), ""),
    ("Device:C", "C3", "150pF ADC CLK", (130, 150), ""),
    ("Device:C", "C4", "100nF decoupling", (70, 45), ""),
    ("Device:C", "C5", "10uF regulator bulk", (70, 65), ""),
    ("Connector_Generic:Conn_01x02", "J1", "DC INPUT 7-12V", (15, 45), ""),
    ("Connector_Generic:Conn_01x02", "J2", "FAN SUPPLY (rated voltage)", (275, 190), ""),
    # AT89C51 Port 0 is open-drain: one external pull-up per data bit.
    ("Device:R", "R4", "10k P0.0 pull-up", (150, 155), ""),
    ("Device:R", "R5", "10k P0.1 pull-up", (150, 165), ""),
    ("Device:R", "R6", "10k P0.2 pull-up", (150, 175), ""),
    ("Device:R", "R7", "10k P0.3 pull-up", (150, 185), ""),
    ("Device:R", "R8", "10k P0.4 pull-up", (170, 155), ""),
    ("Device:R", "R9", "10k P0.5 pull-up", (170, 165), ""),
    ("Device:R", "R10", "10k P0.6 pull-up", (170, 175), ""),
    ("Device:R", "R11", "10k P0.7 pull-up", (170, 185), ""),
    ("Device:R", "R12", "10k RESET pull-down", (195, 45), ""),
    ("Device:C", "C6", "10uF RESET capacitor", (215, 45), ""),
    # Fixed contrast divider gives a nominal low LCD contrast voltage.
    ("Device:R", "R13", "10k LCD contrast upper", (265, 55), ""),
    ("Device:R", "R14", "1k LCD contrast lower", (285, 55), ""),
    ("Device:R", "R15", "220R LCD backlight", (265, 135), ""),
]

# Each net is a list of (reference, pin number). Labels are attached directly
# to pins, so every member with the same label is electrically one net.
NETS = {
    "+5V": [
        ("U1", "3"), ("U2", "1"), ("U3", "20"), ("U4", "40"), ("U4", "31"),
        ("DS1", "2"), ("C4", "1"), ("C5", "1"), ("C6", "1"),
        ("R4", "1"), ("R5", "1"), ("R6", "1"), ("R7", "1"),
        ("R8", "1"), ("R9", "1"), ("R10", "1"), ("R11", "1"),
        ("R13", "1"), ("R15", "1"),
    ],
    "GND": [
        ("J1", "2"), ("U1", "2"), ("U2", "3"), ("U3", "8"),
        ("U3", "10"), ("U3", "7"), ("U3", "1"), ("U4", "20"), ("DS1", "1"),
        ("DS1", "16"), ("Q1", "3"), ("J2", "2"), ("C1", "2"),
        ("C2", "2"), ("C3", "2"), ("C4", "2"), ("C5", "2"),
        ("R1", "2"), ("R12", "2"), ("R14", "2"),
    ],
    "VIN_7_TO_12V": [("J1", "1"), ("U1", "1")],
    "LM35_OUT_ADC_VINP": [("U2", "2"), ("U3", "6")],
    "ADC_RD_N": [("U3", "2"), ("U4", "17")],
    "ADC_WR_N": [("U3", "3"), ("U4", "16")],
    "ADC_CLK": [("U3", "4"), ("R3", "1"), ("C3", "1")],
    "ADC_INTR_N": [("U3", "5"), ("U4", "12")],
    "ADC_CLK_R": [("U3", "19"), ("R3", "2")],
    # ADC data bus: ADC D0..D7 to AT89C51 P0.0..P0.7 respectively.
    "ADC_D0_P00": [("U3", "18"), ("U4", "39"), ("R4", "2")],
    "ADC_D1_P01": [("U3", "17"), ("U4", "38"), ("R5", "2")],
    "ADC_D2_P02": [("U3", "16"), ("U4", "37"), ("R6", "2")],
    "ADC_D3_P03": [("U3", "15"), ("U4", "36"), ("R7", "2")],
    "ADC_D4_P04": [("U3", "14"), ("U4", "35"), ("R8", "2")],
    "ADC_D5_P05": [("U3", "13"), ("U4", "34"), ("R9", "2")],
    "ADC_D6_P06": [("U3", "12"), ("U4", "33"), ("R10", "2")],
    "ADC_D7_P07": [("U3", "11"), ("U4", "32"), ("R11", "2")],
    # LCD 8-bit interface.
    "LCD_RS": [("U4", "13"), ("DS1", "4")],
    "LCD_RW": [("U4", "14"), ("DS1", "5")],
    "LCD_E": [("U4", "15"), ("DS1", "6")],
    "LCD_D0": [("U4", "21"), ("DS1", "7")],
    "LCD_D1": [("U4", "22"), ("DS1", "8")],
    "LCD_D2": [("U4", "23"), ("DS1", "9")],
    "LCD_D3": [("U4", "24"), ("DS1", "10")],
    "LCD_D4": [("U4", "25"), ("DS1", "11")],
    "LCD_D5": [("U4", "26"), ("DS1", "12")],
    "LCD_D6": [("U4", "27"), ("DS1", "13")],
    "LCD_D7": [("U4", "28"), ("DS1", "14")],
    "LCD_CONTRAST": [("DS1", "3"), ("R13", "2"), ("R14", "1")],
    "LCD_BACKLIGHT_A": [("DS1", "15"), ("R15", "2")],
    "LCD_BACKLIGHT_K": [("DS1", "16")],
    # 8051 clock and reset.
    "XTAL2": [("U4", "18"), ("Y1", "1"), ("C1", "1")],
    "XTAL1": [("U4", "19"), ("Y1", "2"), ("C2", "1")],
    "RESET": [("U4", "9"), ("R12", "1"), ("C6", "2")],
    # Fan power is separate from the 7805 logic input. Grounds are common.
    "FAN_SUPPLY_POS": [("J2", "1"), ("M1", "1")],
    "FAN_SW_NODE": [("M1", "2"), ("Q1", "2")],
    "FAN_GATE": [("U4", "1"), ("R2", "1"), ("R1", "1")],
    "MOSFET_GATE": [("R2", "2"), ("Q1", "1")],
}


def make_visual_svg(path: Path) -> None:
    W, H = 1500, 900
    p = []

    def box(x, y, w, h, title, subtitle, fill="#f7f9fc", stroke="#334155"):
        p.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="16" fill="{fill}" stroke="{stroke}" stroke-width="2"/>')
        p.append(f'<text x="{x+w/2}" y="{y+42}" text-anchor="middle" class="title">{html.escape(title)}</text>')
        p.append(f'<text x="{x+w/2}" y="{y+76}" text-anchor="middle" class="sub">{html.escape(subtitle)}</text>')

    def arrow(x1, y1, x2, y2, label=""):
        p.append(f'<path d="M{x1},{y1} L{x2},{y2}" class="wire" marker-end="url(#arr)"/>')
        if label:
            p.append(f'<text x="{(x1+x2)/2}" y="{(y1+y2)/2-12}" text-anchor="middle" class="label">{html.escape(label)}</text>')

    p.append(f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<defs><marker id="arr" markerWidth="10" markerHeight="10" refX="8" refY="3" orient="auto"><path d="M0,0 L0,6 L9,3 z" fill="#475569"/></marker></defs>
<style>
.bg{{fill:#fff}} .heading{{font:700 32px Arial;fill:#0f172a}} .kicker{{font:16px Arial;fill:#64748b}}
.title{{font:700 22px Arial;fill:#0f172a}} .sub{{font:16px Arial;fill:#475569}}
.label{{font:14px Arial;fill:#334155}} .wire{{fill:none;stroke:#475569;stroke-width:3}}
.note{{font:700 16px Arial;fill:#9a3412}} .small{{font:15px Arial;fill:#475569}}
</style><rect class="bg" width="100%" height="100%"/>
<text x="60" y="65" class="heading">TEMPERATURE-CONTROLLED FAN | SYSTEM OVERVIEW</text>
<text x="60" y="95" class="kicker">AT89C51 + LM35 + ADC0804 + 16x2 LCD + MOSFET fan driver</text>''')
    box(70, 180, 220, 130, "LM35 SENSOR", "10 mV / °C nominal")
    box(390, 180, 230, 130, "ADC0804", "8-bit conversion")
    box(740, 180, 250, 130, "AT89C51", "8051 controller")
    box(1120, 150, 280, 130, "16x2 LCD", "Temperature display")
    box(1120, 360, 280, 130, "MOSFET DRIVER", "IRFZ44N + gate network", "#fff7ed", "#c2410c")
    box(1120, 570, 280, 130, "DC COOLING FAN", "Separate rated supply")
    arrow(290, 245, 390, 245, "Analog voltage")
    arrow(620, 245, 740, 245, "8-bit data + control")
    arrow(990, 215, 1120, 215, "LCD bus")
    arrow(990, 275, 1120, 425, "PWM-style output")
    arrow(1260, 490, 1260, 570, "Switched current")
    box(70, 520, 250, 120, "POWER INPUT", "7-12V DC -> 7805 -> +5V", "#eff6ff", "#2563eb")
    arrow(195, 520, 195, 310, "Logic supply")
    p += [
        '<text x="70" y="760" class="note">Engineering checks before fabrication</text>',
        '<text x="70" y="790" class="small">1. IRFZ44N is not guaranteed fully enhanced by a 5 V GPIO drive.</text>',
        '<text x="70" y="815" class="small">2. Fan supply must support startup/run current; connect supply negative to logic GND.</text>',
        '<text x="70" y="840" class="small">3. Check fan type before adding a flyback diode; brushless fans may include internal drivers.</text>',
        '<text x="70" y="865" class="small">4. Port 0 requires external pull-ups; eight 10k pull-ups are included in the schematic.</text>',
        '</svg>',
    ]
    path.write_text("\n".join(p), encoding="utf-8")


def register_project_symbols(ksa) -> None:
    cache = ksa.get_symbol_cache()
    for lib in (
        OUT / "symbols" / "TempFan_Custom.kicad_sym",
        OUT / "symbols" / "ADC0804.kicad_sym",
        OUT / "symbols" / "AT89C51.kicad_sym",
    ):
        if not lib.exists():
            raise RuntimeError(f"Missing project symbol library: {lib}")
        result = cache.add_library_path(lib)
        if result is False:
            raise RuntimeError(f"Could not register project symbol library: {lib}")


def attach_net_label(sch, net_name: str, ref: str, pin: str) -> None:
    """Attach a local KiCad net label directly to a component pin."""
    try:
        sch.add_label(net_name, pin=(ref, pin))
    except TypeError as exc:
        raise RuntimeError(
            "Installed kicad-sch-api does not support add_label(..., pin=(ref, pin)); "
            "no schematic was saved."
        ) from exc


def generate_native_schematic() -> bool:
    try:
        import kicad_sch_api as ksa
    except ImportError:
        print("Install dependency: python3.11 -m pip install kicad-sch-api")
        return False

    register_project_symbols(ksa)
    missing = [lib_id for lib_id, *_ in COMPONENTS if ksa.get_symbol_info(lib_id) is None]
    if missing:
        raise RuntimeError("Missing required symbols; schematic not saved: " + ", ".join(missing))

    sch = ksa.Schematic.create(name="Temperature Controlled Fan", paper="A4")
    for lib_id, ref, value, pos, footprint in COMPONENTS:
        opts = {"footprint": footprint} if footprint else {}
        sch.components.add(lib_id, ref, value, pos, **opts)

    # Attach named labels to every pin in each declared net.
    for net_name, members in NETS.items():
        for ref, pin in members:
            attach_net_label(sch, net_name, ref, pin)

    # Check representative endpoints of each multi-pin net using the API's
    # connectivity engine. Single-pin NC/intentionally unconnected nets are
    # deliberately not treated as proof of a complete design.
    failed = []
    for net_name, members in NETS.items():
        actual = [(r, p) for r, p in members if r != "+5V"]
        if len(actual) >= 2:
            first = actual[0]
            for other in actual[1:]:
                if not sch.are_pins_connected(first[0], first[1], other[0], other[1]):
                    failed.append(f"{net_name}: {first[0]}.{first[1]} not connected to {other[0]}.{other[1]}")
    if failed:
        raise RuntimeError("Net-label connectivity verification failed:\n" + "\n".join(failed))

    sch.add_text("TEMPERATURE CONTROLLED FAN - LABELLED ELECTRICAL NETS", position=(18, 165))
    sch.add_text("P0 pull-ups fitted. LCD contrast uses fixed divider. Reset uses 10k pulldown + 10uF power-on capacitor.", position=(18, 171))
    sch.add_text("ADC0804 VREF/2 is currently NC: default 0-5V range gives about 2C/LSB with LM35.", position=(18, 177))
    sch.add_text("VERIFY: IRFZ44N 5V gate drive, fan voltage/current, exact LCD and LM35 variants, footprints, unused pins, ERC.", position=(18, 183))
    sch.add_text("DESIGN-STAGE SCHEMATIC. Do not fabricate until reviewed and ERC/footprints are confirmed.", position=(18, 189))

    out = OUT / f"{PROJECT}.kicad_sch"
    sch.save(str(out))
    print(f"Native schematic with labelled nets: {out}")
    print(f"Components placed: {len(COMPONENTS)}")
    print(f"Named nets created: {len(NETS)}")
    print("Connectivity checks passed for all multi-pin labelled nets.")
    print("NOT fabrication-ready: review ERC, symbols, pin electrical types, and exact footprints in KiCad.")
    return True


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--visual-only", action="store_true")
    args = ap.parse_args()
    svg = OUT / "temperature_fan_system_overview.svg"
    make_visual_svg(svg)
    print(f"Visual overview: {svg}")
    if not args.visual_only:
        generate_native_schematic()


if __name__ == "__main__":
    main()
