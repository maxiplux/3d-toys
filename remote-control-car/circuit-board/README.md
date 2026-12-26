# Bluetooth car circuit board, version A

A 52 × 82 mm board, 2 layers, 1.6 mm thick. **Nobody has made or tested it yet.** Have someone who knows electronics check it before you order it.

In Spanish: [LEEME.md](LEEME.md).

## Files for the manufacturer

**To order it, use the [`ENVIAR-A-LA-EMPRESA`](../ENVIAR-A-LA-EMPRESA/README.md) folder.** It has everything ready, with a step-by-step guide.

- `toy_car_board_gerbers.zip`: the shape of the board.
- `toy_car_board_BOM.csv`: the parts, with their LCSC numbers.
- `toy_car_board_CPL.csv`: where each part goes.
- `toy_car_board_schematic.pdf`: the circuit diagram.
- `kicad/`: the project, to open in KiCad 7 or later.
- `checks/`: the KiCad 10 reports. They have no errors. Their 21 warnings say that symbols and footprints differ from the copies in KiCad's current library.

## What to order

Order the board **assembled**, with every part soldered on the top side. In the manufacturer's preview, check this before you accept:

- The dots of chips U1 and Q1 match the dots drawn on the board.
- The + mark of capacitor C1 matches the + drawn on the board.
- The wire holes of the four connectors face the edge of the board.

The part rotations in `CPL` have not been checked with any manufacturer.

## The four push-in connectors

They are Phoenix Contact **1770885**, four per board. LCSC listed 390 in December 2026. DigiKey had 7,063 in October 2026, at about $0.59 each: <https://www.digikey.com/en/products/detail/phoenix-contact/1770885/2192460>.

If the board manufacturer can't get them, order the board without J1, J2, J3 and J4, buy the connectors separately and solder them from the bottom side.

## Connections

| Connector | What goes in |
|---|---|
| BATTERY | 4 AA batteries: black to −, red to + |
| SWITCH | The switch's two wires |
| MOTOR L | Left motor |
| MOTOR R | Right motor |

The ESP32 goes in with its USB end toward the connectors. It must be a **38-pin** ESP-WROOM-32 whose pin names match the ones printed on the board. Use only 4 AA batteries, and switch the car off before you plug in USB.

## First test, without the ESP32

1. With new batteries, switch it on. The green light should come on.
2. Measure between 5V and GND: 4.8 to 6.5 V.
3. If anything gets hot, smells odd or doesn't light up, take the batteries out.
