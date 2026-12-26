# Bluetooth toy car

A small 3D-printed car, driven from an Android phone or iPhone over Bluetooth. The parts click together without screws.

Status on 2026-12-25: designed and simulated. **Nothing has been printed, built or tested on real hardware, and the car is not proven safe for children.** Have someone qualified check the circuit board before you order it, and the finished car before anyone plays with it.

## Start here

1. Print `print/stl/tray.stl`, the small tray that holds the circuit board, in dry PETG. Check that its clips flex without breaking.
2. Print the rest from the two files in `print/`. Check that the clips close.
3. Have the circuit board checked, then order it with the files in `ENVIAR-A-LA-EMPRESA/`.
4. Buy the parts in [shopping-list.md](shopping-list.md).
5. Follow [build-guide.md](build-guide.md).

## What's in each folder

| Folder | Contents |
|---|---|
| `print/` | Two print plates for a Bambu Lab P2S, with their settings, and one STL file for each part |
| `program/toy_car/` | The ESP32 program. Open `toy_car.ino` in Arduino IDE |
| `ENVIAR-A-LA-EMPRESA/` | Everything to send to the board company. Read its [ordering guide](ENVIAR-A-LA-EMPRESA/README.md) first. The same guide is there in Spanish, `0-LEE-ESTO-PRIMERO.pdf` |
| `circuit-board/` | Files for the manufacturer, the schematic, [notes about the board](circuit-board/README.md) (in Spanish in `LEEME.md`), the KiCad project in `kicad/`, and the KiCad 10 reports in `checks/` |
| `3d-design/` | `toy_car.step`, which opens in most CAD programs, and the design's source files |
| `simulation/` | The circuit simulation and the program test |
| `pictures/` | The board on its own, wired up, inside the car, and in its click-in tray. The labels are in Spanish |

The 3D design with the driving simulation is online: <https://claude.ai/code/artifact/0048fdfd-db78-4305-8c80-35ba7f2f1022>. It is private to its owner. This folder is a copy made on 2026-12-25, so later changes online won't appear here by themselves.

The scripts in `circuit-board/source/` and `simulation/` were written for the Linux computer where the board was designed. They contain paths from that computer, so change those before you run them.

## License

Open source: MIT for the program and scripts, CERN-OHL-P-2.0 for the circuit board and printed parts, and CC-BY-4.0 for the guides and pictures. See [LICENSE.md](LICENSE.md).
