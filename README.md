# Toddler car ("Carrito para armar")

A chunky toy car in 7 pieces that a small child puts together without tools or screws. It is designed for a Bambu Lab P2S with AMS, in PLA, and prints without supports.

![The assembled car](toddler-car/images/car.png)

| | |
|---|---|
| Size | about 168 x 102 x 110 mm (length, width over wheels, height) |
| Pieces | 1 white base with post, 4 teal wheels, 1 red body, 1 yellow cabin |
| Filament | about 447 g of PLA |
| Print time | about 10 h 15 min on two plates |
| Design page | [3D Builds artifact](https://claude.ai/artifact/CXaehs3e4FcgBy4RyT2siE) (private to its owner) |

## Status (25 December 2026)

- Plate 1 (red body, white base): the printer reported it finished, 461 of 461 layers.
- Plate 2 (wheels, yellow cabin): sent at 05:41. Its result is not recorded here yet.
- **Nobody has assembled the car yet.** The fits come from the CAD model and are untested in plastic.

## Print it

Open [`toddler-car/print/car-2-plates-RECOMMENDED.3mf`](toddler-car/print/car-2-plates-RECOMMENDED.3mf) in Bambu Studio.

| Plate | Prints, in this order | AMS slots | Time | Filament |
|---|---|---|---|---|
| 1 | Red body, then white base | A3, A1 | 5 h 16 min | 89 g red, 155 g white |
| 2 | Four teal wheels, then yellow cabin | A2, A4 | 4 h 59 min | 137 g teal, 66 g yellow |

| Piece | Walls | Infill | Layer |
|---|---|---|---|
| Base | 5 | 15% | 0.24 mm |
| Body | 4 | 15% | 0.20 mm |
| Wheels | 8 | 25% | 0.20 mm |
| Cabin | 4 | 15% | 0.24 mm |

AMS colors: A1 white PLA Basic, A2 teal PLA Translucent, A3 red PLA Translucent, A4 golden yellow PLA Basic. The project uses a 0.4 mm nozzle and the textured PEI plate.

1. Clear the plate, wipe it clean and remove any filament hanging from the nozzle.
2. Send plate 1. **Do not move the pieces or change their order.** Each piece prints completely before the next one starts, and the head passes close to finished pieces: plate 1 has only about 1.4 mm to spare.
3. If Bambu Studio warns about a collision, do not print.
4. Turn timelapse off, as a precaution against extra head moves near finished pieces.
5. Watch the first layer.
6. Let the plate cool, remove the pieces, clean it, then send plate 2.

Bambu Studio also shows a "floating cantilever" warning for the red body. The body is designed to print without supports, but look at the undersides of its wheel arches when it comes off the plate.

To print one color at a time, use [`toddler-car/print/car-4-plates-one-color-each.3mf`](toddler-car/print/car-4-plates-one-color-each.3mf): red 2.6 h, white 2.8 h, yellow 1.4 h, wheels 3.7 h.

## Assemble it

1. Put the base on the floor with the post pointing up.
2. Drop the four wheels into the slots, wide side out. They are all the same and should spin freely.
3. Slide the body down over the post. It closes the slots, so the wheels stay in.
4. Put the cabin on sideways, then turn it a quarter turn until it clicks into place.

To take it apart, rest the car on the floor, turn the cabin a quarter turn and lift it.

## Before a child plays with it

This is a home design, not a certified toy. Have someone qualified check it before it is used. The age it was drawn for, 2 to 3 years, is an assumption that was never confirmed.

**Main risk: PLA can crack in a hard fall.** That can leave sharp edges or pieces small enough to swallow. A rough estimate of a 75 cm fall onto tile puts every impact point above the load where damage starts:

| Where it lands | Times its limit (above 1 means damage is likely) |
|---|---|
| Cabin roof | 6.1 |
| Front of the body | 5.4 |
| Corner of the base | 4.5 |
| Edge of a wheel | 3.9 |
| Upright on a wheel | 2.3 |

An adult should:

- Sand rough edges and remove strings, then pull and twist every piece hard, above all the post and the wheel axles.
- With no child nearby, drop the assembled car four times from 90 cm onto a hard floor, on a different side each time. Take it apart and inspect every piece.
- Throw away any cracked piece and print a new one. Do not glue it.
- Inspect it again after every hard fall.
- Stay close during play, and keep the car out of the sun and hot vehicles, because PLA softens.

The strength estimates for steady loads passed, against a target safety factor of 2: a 20 kg push on the post (2.6), 20 kg on a wheel (4.5) and a 150 N pull on the cabin (7.0). They assume a good print. By the design review's estimate, a poor one could break the post at 0.88 times the 20 kg push.

## What is in this project

| Path | Contents |
|---|---|
| `toddler-car/design/project/` | **Design source.** The `.part.txt` and `.asm.txt` files are the editable CAD, with the page's tabs and strength tests |
| `toddler-car/design/fall-estimate/` | Scripts and numbers behind the fall estimate |
| `toddler-car/models/step/` | Exact solids, for Fusion or any other CAD program |
| `toddler-car/models/stl/` | Meshes, already lying the way they print |
| `toddler-car/print/*.3mf` | **Printer source.** Bambu Studio projects with settings, colors, layout and sliced G-code |
| `toddler-car/print/reslice/` | Script that rebuilds both 3MF projects from the STL files |
| `toddler-car/images/` | Pictures of the car and both plates |
| `carrito/` | Older copies of the two 3MF files, open in Bambu Studio during the first print. Safe to delete once plate 2 finishes |

For how to change the design, see [AGENTS.md](AGENTS.md).

## Other toys in this project

- [Stacking human robot](stacking-human-robot/README.md): ten pieces that click together to build a person, with hands, feet and a head that turn. Designed, waiting for the click test.

## Make another toy like this

In Claude Code, type `/new-toy` and what you want, for example `/new-toy stacking boat`. The [command](.claude/commands/new-toy.md) already knows the printer, the loaded colors and that the toy is for a toddler.

The lessons from this car are in a Claude Code skill called `3d-print-toys`: the workflow, the safety checks, the print settings, and scripts that build and check the print files. Claude should load it by itself when you ask to design or print a toy, or type `/3d-print-toys`.

The skill belongs to the `3d-toys` project, in [`.claude/skills/3d-print-toys/`](.claude/skills/3d-print-toys/SKILL.md), so open Claude Code in `3d-toys` to use it. If you share only the `toddler-car` folder, the skill and these two documents do not come with it.

After assembling the car, record the fits and the drop test both here and in the skill's [`references/car-case.md`](.claude/skills/3d-print-toys/references/car-case.md), so the next toy starts from measured numbers.
