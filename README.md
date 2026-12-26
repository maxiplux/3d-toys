# 3D-printed toys

Home-designed toys for a toddler, made with Claude and printed on a Bambu Lab P2S with AMS. Each toy has its own folder with the editable design, the print files and the instructions.

| Toy | What it is | Status (26 December 2026) |
|---|---|---|
| [Toddler car](toddler-car/README.md) | A chunky car in 7 pieces that goes together without tools. PLA, 2 plates | Both plates were sent. How the pieces fit is not recorded |
| [Build-a-robot](stacking-human-robot/README.md) | A 17 cm robot in 10 pieces that click together, for learning body parts. PLA, 2 plates | **All 10 pieces are printed.** The legs click into the body. The other fits and the drop test are not recorded |
| [Bluetooth car](remote-control-car/README.md) | A small car driven from a phone, with its own circuit board and program. PETG | Designed and simulated. No print, order or build has been recorded |

| ![Toddler car](toddler-car/images/car.png) | ![Build-a-robot](stacking-human-robot/images/robot.png) | ![Bluetooth car](remote-control-car/pictures/3_en_el_carrito.png) |
|---|---|---|

## Before a child plays with any of them

**These are home designs, not certified toys, and no drop test has been recorded for any of them.** Fall estimates for the toddler car and the robot say that a 75 cm fall onto a hard floor can damage them, and broken plastic can be sharp or small enough to swallow. Do the adult inspection and drop test in the toy's README first, throw away any cracked piece, and have someone qualified check the design.

## Print one

1. Open the toy's `.3mf` file in Bambu Studio. Its README says which one.
2. Compare the colors with the AMS, and check that each spool has enough filament.
3. Print one plate at a time, on an empty, clean plate, with timelapse off. Don't move the pieces: most plates print one color group after another, and the head passes close to what is already printed.
4. Let the plate cool and clear it completely before the next one.

## What is in this project

| Path | Contents |
|---|---|
| `toddler-car/`, `stacking-human-robot/`, `remote-control-car/` | The toys |
| [`AGENTS.md`](AGENTS.md) | Rules for the whole project, and how to change the toddler car. The other toys have their own `AGENTS.md` |
| [`.claude/skills/3d-print-toys/`](.claude/skills/3d-print-toys/SKILL.md) | Claude Code skill with the workflow, the safety checks, the print settings and the scripts that build and check print files |
| [`.claude/commands/new-toy.md`](.claude/commands/new-toy.md) | The `/new-toy` command |
| `carrito/` | Older copies of the toddler car's two 3MF files, identical to the ones in `toddler-car/print/`. Safe to delete |
| [`LICENSE.md`](LICENSE.md), `LICENSES/` | Licenses |

## Make another toy

Open Claude Code in this folder and type `/new-toy` and what you want, for example `/new-toy stacking boat`. The command already knows the printer, the loaded colors and that the toy is for a toddler. The skill loads by itself when you ask to design or print a toy.

After each toy, record how the parts fit and what broke, so the next one starts from measured numbers.

## License

Open source: MIT for code, CERN-OHL-P-2.0 for the designs and print files, and CC-BY-4.0 for the guides and pictures. See [LICENSE.md](LICENSE.md) for what each one covers and for material from others.
