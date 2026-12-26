# AGENTS.md

Notes for AI agents and developers. This file holds the rules for the whole project and the facts about the **toddler car**. [README.md](README.md) lists the toys; [toddler-car/README.md](toddler-car/README.md) covers printing, assembling and checking the car.

| Toy | Notes |
|---|---|
| Toddler car | This file, from [Sources of truth](#sources-of-truth) on |
| Build-a-robot | [stacking-human-robot/AGENTS.md](stacking-human-robot/AGENTS.md) |
| Bluetooth car | [remote-control-car/AGENTS.md](remote-control-car/AGENTS.md) |

For every toy: write the documentation in English, follow the [Rules](#rules), keep the notices in [LICENSE.md](LICENSE.md), and start new code files with the two SPDX lines the other scripts have.

## Use the `3d-print-toys` skill

Load the `3d-print-toys` skill before you design, slice, send or record a print here. It holds the general workflow and the safety gates; this file holds the facts about this car. If they differ on a fact about the car, this file wins. If they differ on safety, follow the stricter one.

It is a project-level skill of `3d-toys`, in [`.claude/skills/3d-print-toys/`](.claude/skills/3d-print-toys/SKILL.md). Do not install a global copy. If it is not in your skill list, read its `SKILL.md` directly. If the folder is missing, tell the user and follow [Rules](#rules) below.

| Need | Read or run in the skill |
|---|---|
| Hazards, clearances, adult inspection | `references/design-and-safety.md` |
| Plate planning, sending a plate, troubleshooting | `references/bambu-printing.md` |
| This car and the robot as worked examples | `references/car-case.md`, `references/robot-case.md` |
| Pass or fail check of a sliced 3MF | `python .claude/skills/3d-print-toys/scripts/check_3mf.py FILE.3mf` |

To rebuild this car's printer files, use `toddler-car/print/reslice/`, not the skill's `build_3mf.py`, which is for new toys. Then run `check_3mf.py` on the results.

When the user reports fits or a drop test, update this file, `toddler-car/README.md` and the status table in README.md, and the skill's `car-case.md` if they agree.

## Sources of truth

| What | Where | Edit it? |
|---|---|---|
| CAD | `toddler-car/design/project/*.part.txt`, `main.asm.txt` | Yes |
| Page tabs and tests | `toddler-car/design/project/*.tab.txt`, `*.test.txt`, `design.json`, `printer.txt`, `plates.txt` | Yes |
| Built geometry and results | `toddler-car/design/project/*.mesh.txt`, `*.stress.txt` | No, the CAD tool writes them |
| Exports | `toddler-car/models/` | No, export again |
| Printer projects | `toddler-car/print/*.3mf` | No, use `toddler-car/print/reslice/` |

The live copy is a 3D Builds artifact, slug `5d599371-f0d7-4577-993f-2997461ae8a7`. `toddler-car/design/project/` matched its version `1798195036-c89e` on 2026-12-25. The page can be edited on its own, so compare both before you change either one.

## Design

Units are mm. Z is up and Y runs along the car. The text shown to the user is in Spanish; keep it that way.

| File | Part | Main sizes |
|---|---|---|
| `chassis.part.txt` | Base with post | 168 x 90, deck at z 40.5, oval post 38 x 56 up to z 87 |
| `wheel.part.txt` | Wheel, used 4 times | 54 diameter, 20 wide, 24 axle, 34 inner end |
| `body.part.txt` | Red body | z 40.5 to 64, slides over the post |
| `cabin.part.txt` | Yellow cabin | 78 x 86 x 46, locks with a quarter turn |
| `main.asm.txt` | Assembly | Joints between them |

`body`, `wheel` and `cabin` read their shared sizes from `chassis.part`, so change those there. Clearances: axle `slack` 0.8, `post_slack` 0.75, cabin `catch` 1.5. If a printed fit is too tight or loose, change these first.

### Keep these

Each one answers a hazard or a printing problem:

- **The wheel's inner end (`collar_d`) stays above 32 mm.** If an axle snaps, the loose end is meant to be too big for the 31.7 mm small-parts cylinder. An earlier version left a 28 mm piece.
- Rim, axle and inner end are one piece, with a thick root where the axle meets the rim.
- Eyes and lights are recessed, so nothing glued or raised can come off.
- No thin corners in front of the wheels, on the base or the body.
- The body covers the wheel slots, and the stops in the cabin resist turning while the car hangs from it.
- Overhangs are at 45 degrees, so nothing needs supports.
- One color per part, no loose hardware and no small parts.

## Change the CAD

The files are in Partdown (`partdown 3`). Its tool is not in this project; it belongs to the artifact type.

1. With the `claude-artifacts` tools, call `list_files` on the slug, then `read_file` with path `SKILL.md`, and follow its setup steps. The language reference is `artifact-type/v3/kernel/partdown.md`.
2. Work in a folder that holds the tool's `artifact-type/` next to a copy of `toddler-car/design/project/`, called `project/`. Below, `cad` is the script that SKILL.md has you create.
3. Edit, then run the tests and look at a picture of the result.
4. Export each part again:

```bash
cad ROOT/project --body chassis --stl chassis.stl --on-bed
cad ROOT/project --body chassis --step chassis.step
```

The bodies are `chassis`, `body`, `cabin` and `right_wheels[0]` (saved here as `wheel`). Leave out `--body` for `assembly.step`.

Without that tool, edit `toddler-car/models/step/` in any CAD program. That does not update the Partdown source, so record the change here.

## Rebuild the printer files

Needs PowerShell 7, Node.js and Bambu Studio in `C:\Program Files\Bambu Studio`. Run from the project root:

```powershell
pwsh -File toddler-car/print/reslice/reslice.ps1
```

It takes about 15 seconds and writes only to `toddler-car/print/reslice/out/`. It slices and never contacts the printer. The results are `out/sliced-two/out.3mf` and `out/sliced-four/out.3mf`; copy them over the files in `toddler-car/print/` once checked.

| File | Job |
|---|---|
| `plates.mjs` | Pieces per plate, positions, AMS slot, walls, infill and layer height |
| `base-settings.config` | Full P2S and PLA settings, from Bambu Studio 02.08.02.61 |
| `settings.mjs` | Colors, print order, textured PEI plate, no prime tower |
| `make-3mf.mjs`, `pack.ps1` | Build the 3MF |
| `slice-one.ps1`, `summary.mjs` | Slice it; print times, weights and warnings |
| `check-gcode.mjs` | Print each piece's extents and the head's moves from the G-code |

The walls, infill and layer height are written both in `plates.mjs` and in each part's `made by print(...)`. Change both.

**Clearance on the two-plate file.** It prints by object, so the head must clear finished pieces. The earlier check used 72 mm as the space needed between the two groups. Plate 1 has 73.4 mm and plate 2 has 80 mm, so a slightly wider body or base no longer fits this layout. After any change, check the extents and warnings again. If it does not fit, use the four-plate file.

The "floating cantilever" warning on the red body is expected with the current shape. Any other warning is new.

## Rules

- **Never start a print without asking first.** Slicing and preparing the send window are fine. Before pressing Send, ask the user whether the plate is empty and clean, and wait for a yes. Look at the live camera, not the saved preview image, which can be hours old.
- Send plate 2 only after plate 1 has been removed.
- Do not call any toy safe or certified. Say what a feature is meant to do, and tell the user to have someone qualified check it.
- After changing any shape, repeat the strength tests, the fall estimate and the safety review. The figures in the toy's README describe the current shape only.

## Checked, and not checked

Checked in the model: no overlapping parts at rest, wheels turning freely at 13 positions, three strength tests, and head clearance in the G-code.

Not checked:

- Real fits. Both plates were sent on 25 December 2026, but no assembly has been recorded.
- Collisions along the wheels' full path into the slots. The tool's check came back UNKNOWN, having covered 22% of the travel of two wheels.
- Real falls. The fall figures are rough estimates and do not predict the shape of broken pieces.
- The body's wheel arches, where Bambu Studio gives its warning.
- The child's age. 2 to 3 years is a guess.

## Fall estimate

`toddler-car/design/fall-estimate/tables.json` holds, for five impact points, the load that starts damage (`limit`), the give, the test load and the share of the weight. In order: base corner, body front, cabin roof, wheel upright, wheel on edge. `gen.mjs OUTPUT` writes the "Simular caída" tab, and `mk.mjs SOURCE TARGET` writes the matching load tests into a copy of the project. **It deletes the TARGET folder first**, so never point it at `toddler-car/design/project/`. `axle.mjs` and `more.mjs` add extra checks and use fixed paths from the original work folder (`sim2/project`), so adjust those before running them.

## History

- First design: 160 mm long, 50 mm wheels. The fall estimate showed a snapped axle could leave a piece small enough to swallow.
- Current design: 168 mm long, thicker axles, 34 mm inner ends, rounder corners, recessed eyes. This is the version that was sent to the printer.
