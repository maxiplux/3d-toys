# What to send to have the board made

The folder's name is Spanish for "send to the company". This guide is also in Spanish: `0-LEE-ESTO-PRIMERO.pdf`.

Send the 4 numbered files in `1-PLACA-subir-a-PCBWay` and paste the message from the fifth. The company makes the board, buys its 20 parts and solders them all. That leaves you **6 easy wire joints**.

**PCBWay** is the suggested company because it can buy parts from any store, and a person reviews the order before you pay.

## Before you pay

- **Ask someone who knows electronics to look at the design.** Nobody has made or tested this board. The company checks that it can be made, not that the circuit is right. Show them [`toy_car_board_schematic.pdf`](../circuit-board/toy_car_board_schematic.pdf).
- **Have the ESP32 in your hand.** It must have 38 pins, and the names beside its pins must match the board: 5V, GND, 25, 26, 27, 32 and 33. A 30-pin one doesn't fit.

## Place the order

1. Go to **pcbway.com**, create your account and open **PCB Instant Quote**, then **Assembly**.
2. Fill in the two tables below. Leave anything not listed as it is.
3. Press **Calculate** and save to the cart. That price is approximate and doesn't include the parts.
4. Upload `1_Gerbers.zip`, `2_BOM.xlsx`, `3_Centroid.xlsx` and `4_Assembly_drawing_and_test.pdf`.
5. Paste the text of `5_Mensaje_para_copiar.txt`, which is in English, into the notes box or the email they send you.
6. Submit the order for review. According to their help pages, they answer with the full price in 1 or 2 working days. **You pay after that review.**

Before you accept the price, check that:

- the parts list has **4 Phoenix Contact 1770885 connectors for each assembled board**;
- they haven't changed any part without telling you;
- the total includes assembly, parts, shipping and any import taxes.

### Assembly

| Box | Choose | Why |
|---|---|---|
| Service mode | **Turnkey** | They buy all the parts |
| Board type | **Single pieces** | |
| Assembly side(s) | **Top side** | Everything is on the top |
| Quantity | **2** | One for the car and a spare. If 2 isn't allowed, use the minimum |
| Sensitive components | **No** | |
| Accept alternatives made in China | **No** | They then ask before changing a part |
| Number of Unique Parts | **16** | Different kinds of part |
| Number of SMD Parts | **14** | Per board |
| Number of BGA/QFP Parts | **0** | |
| Number of Through-Hole Parts | **6** | 4 connectors and 2 sockets, per board |
| Function test | **Yes** | They power each board before shipping, following file 4. Drop it if it costs too much |
| Firmware loading | **No** | You load the program into the ESP32 over USB |

### PCB specifications

| Box | Choose |
|---|---|
| Size | **52 × 82 mm** |
| Quantity | **5**, or the minimum allowed. The ones that aren't assembled arrive empty |
| Layers | **2** |
| Material | **FR-4** |
| Thickness | **1.6 mm** |
| Min track / spacing | **6/6 mil**. The board uses 0.3 mm and 0.2 mm, so there is room to spare |
| Min hole size | **0.3 mm** |
| Solder mask / Silkscreen | **Green / White** |
| Surface finish | **HASL lead free**, because it is for a toy |
| Finished copper | **1 oz** |

The names of the boxes may differ a little on their page.

## What is left for you

| Solder | Joints | How |
|---|---|---|
| Switch | 2 | A 25 cm wire on each leg. Cover them with heat-shrink |
| Left motor | 2 | Extend each motor lead with 15 cm of solid wire. Cover the joint |
| Right motor | 2 | Same as the left one |

Buy the motors **with their leads attached** and the ESP32 **with its pins soldered**. You don't solder anything on the board: the wires push into the connectors and the ESP32 into its socket. Battery black goes to − and red to +. Follow the [build guide](../build-guide.md) for the order and the tests.

## The plastic parts

They are a separate order. If you print them yourself, use the `.3mf` files in `print/`. If you order them, upload the `.stl` files in `3-PLASTICO-opcional` and ask for FDM, PETG, millimeters, one of each:

| File | Part |
|---|---|
| `chassis.stl` | Base of the car |
| `top.stl` | Body |
| `door.stl` | Battery door |
| `tray.stl` | Tray for the board |
| `key.stl` | Opening key, kept by an adult |

Make only `tray.stl` first, and check that the board fits and the clips close. No printed part has been tested.

## If you prefer JLCPCB

`2-PLAN-B-solo-si-usas-JLCPCB` has the files in their format. There you must check the placement drawing yourself, above all U1, Q1, C1 and D1, and whether they have the 1770885 connectors. The part rotations have not been checked in their system.

## Safety

The car is meant for small children, and none of this has been tested for real. Do every test in the build guide, and have someone with experience check the car before you hand it over.
