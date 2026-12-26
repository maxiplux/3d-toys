# Case: click-together robot (December 2026)

Ten pieces, about 17 cm tall, PLA: two feet, two legs, body, two arms, two hands and a head. For a child of 2. Every piece had to click, because another toddler had knocked the robot apart. Full details are in `stacking-human-robot/AGENTS.md`.

## What changed and why
- **Loose pieces became clicks** after the user explained how the toy would be hit. Ask early what other children will do to it.
- **Springs that hang free were dropped.** An open ring, a closed ring and a thin plate could all shed small pieces. The final spring is 3 mm thick and sits in a closed pocket. Its slots are 2.6 mm, too narrow for a broken spring to come out.
- **Walls over the pockets grew** from 3.3-3.6 mm to over 7 on the arm, because the thin ones could chip in a drop.
- **Pegs are 34 mm wide**, 32.4 at the neck, so a snapped one stays above the 31.7 mm small-parts cylinder.

## Print
| Job | Time | Filament | Clearance margin |
|---|---|---|---|
| Click test | 2 h 29 min | 123 g | |
| Plate 1, legs then body | 7 h 31 min | 315 g | 10.5 mm |
| Plate 2, head and hands, then arms and feet | 7 h 0 min | 415 g | 8.4 mm |

- The user had asked for about 5 hours a plate. Printing solid plastic around the springs added the rest, so plan that time early.
- In an earlier layout, pieces of one color overlapped on the plate. Neither `check_3mf.py` nor Bambu Studio noticed. Run `stacking-human-robot/design/checks/layout_check.py` as well.
- Settings that change with height need `stacking-human-robot/print/slice_ranges.py`; `build_3mf.py` ignores `ranges`.
- The camera can't see the corner of the plate nearest to it. Ask the user about it.

## Results
- **Click test, reported by the user:** round click good, arm click good, springs whole and moving. No change was needed.
- **Plate 1:** finished, 535 of 535 layers. The legs click into the body well.
- **Plate 2:** finished, 407 of 407 layers. Fit of head, hands, arms and feet: **not recorded**.
- Click forces and wear: **not measured**.
- Drop test: **not recorded**. The 75 cm fall estimate was not passed, with the whole robot at 2.8 to 11.4 times the load where damage starts, depending on where it lands.
