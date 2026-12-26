# AGENTS.md: Build-a-robot

Follow the project rules in [../AGENTS.md](../AGENTS.md) and the `3d-print-toys` skill in `../.claude/skills/3d-print-toys/` and its gates. Units are mm, Z is up. **Never start a print without asking.**

| What | Where |
|---|---|
| CAD (Partdown 3) and stress tests | `design/project/`, same as version `1798231794-c5ac` of the 3D Builds artifact `5123b424-35de-407e-9c4b-163d458eefec` (the page has tests `p2`, `p4`, `q1` and `q4` only) |
| Click-test CAD | `design/click-test/`, cut from the robot's own parts by `clickfit.py` |
| Scripts that wrote the CAD, scenes and tests | `design/checks/` (written for a temporary work folder, so adjust paths) |
| Exports | `models/` (export again, don't edit) |
| Printer files | `print/*-layout.json` |
| Older versions | `archive/four-piece-plan/`, `archive/loose-pieces/` |

**Don't print `archive/loose-pieces/print/robot.3mf`.** On its plate 2, pieces overlap and would fuse together.

## User's choices

Blocky humanoid that stands on its own as a toy; separate arms and legs; taller, to discover body parts; hands and feet that move. Child is 2. **Every piece must click, because another toddler knocked the robot apart and its builder cried.** The user asked for at most two plates of about 5 hours; the plates now take 7.5 and 7 hours.

## Joints

Shared sizes live in `peg.part.txt`; every part reads them. `joint.py` writes the peg and socket. **If a joint changes, print the click test again.**

- **Round (neck, wrists, hips, ankles).** A ridge on the peg (34 wide) snaps past two beads. Each bead sits on a 3 mm spring in a closed pocket behind a 2.4 wall, and reaches the peg through a window. The springs face each other and bend along the layers.
- **Arm.** A dovetail hook drops in from above. The same kind of spring sits in a pocket inside the hook, and its bead clicks under a ridge in the slot's back wall.

Simulated forces, which can be off by half:

| Joint | Usual printer, on / off | Tight | Loose |
|---|---|---|---|
| Round | 20-22 N / 31-32 N | 27-30 / 41-43 N | 9-10 / 15 N |
| Arm | 22 N / 25 N | 68 / 71 N | 5 / 5 N |

The arm is the click most likely to need tuning: change `click` in `arm.part.txt`. For the round joint, change `bite`.

## Keep these

- **Peg 34 wide, neck 32.4.** A snapped peg must stay wider than the 31.7 small-parts cylinder.
- **Slots and windows narrower than the spring** (2.6 against 3). They are what keeps a broken spring inside. In the model a long broken piece is blocked, and a 9 mm piece needs about 240 N to push out.
- **Limbs 60 wide, arm wall over 7 thick, body 118 x 76.** A review found that thinner walls over the spring pockets (3.3 to 3.6) could crack in a drop and come off as small, sharp pieces.
- No spring that hangs free. Earlier versions with an open ring, a closed ring and a thin plate could all shed small pieces.
- Head no wider than 68, or its ears touch an arm's bead as the arm lifts out.
- Limbs, hands and heels are round, so they turn without closing on a finger. Hands turn above the shoulders.
- Slot mouth bevel 2.5 and hook bevel 1.2, so an arm finds its slot.
- V-shaped toe and finger lines, recessed face and heart, nothing glued, no magnets. The "Try it" page uses hidden magnets only to stand in for the clicks.
- Hip sockets sit 8 behind the middle for balance.

## Print settings

| Pieces | Walls | Infill | Layer |
|---|---|---|---|
| Legs | 8 | 20% | 0.24 |
| Arms, feet | 8 | 15% | 0.24 |
| Head, hands | 6, but 8 in the bottom 16.8 mm | 15% | 0.24 |
| Body | 5, but 8 in the bottom 16.8 mm | 10%, bottom 15% | 0.28 |

`robot-layout.json` holds the change with height as `ranges`, which `build_3mf.py` ignores. Slice with this instead, from `print/` (it never prints):

```bash
python slice_ranges.py robot-layout.json robot.3mf ../../.claude/skills/3d-print-toys/scripts
python ../../.claude/skills/3d-print-toys/scripts/check_3mf.py robot.3mf
python ../design/checks/layout_check.py robot-layout.json
```

**Always run `layout_check.py`.** Neither `check_3mf.py` nor Bambu Studio notices pieces of one color that overlap on the plate.

Last result: both files pass, no Bambu warnings, head-clearance margins 10.5 (plate 1) and 8.4 (plate 2), pieces at least 3 apart.

## Print log, 25 and 26 December 2026

- At 15:47 on 25 December, the AMS matched the files: A1 white, A2 teal, A3 red, A4 yellow. The bars showed about 75%, 95%, 60% and 85% left. Spool sizes not confirmed.
- `click-test.3mf` was opened and sliced in Bambu Studio: 2 h 29 min, 123.41 g, no warnings. The user approved it and it was **sent at 19:49**, white from A1. It finished 183 of 183 layers.
- **Click results, reported by the user at about 22:50:** round click (1 groove) good, arm click good, springs whole and moving freely. Joint sizes stay as they are. The lighter 2-groove socket was not reported, and no forces were measured.
- **Robot plate 1 (legs, then body) was sent at 23:13** from `robot.3mf`: 7 h 32 min, 314.74 g, teal A2 and red A3, timelapse off. The stuck thread at the back edge was removed first. One loose bit of about 4 mm stayed left of the Bambu logo, roughly 30 mm from any piece; the user was told and chose to print. It finished 535 of 535 layers. **The user reported on 26 December that the legs fit the body well and click;** no forces were measured.
- **Robot plate 2 (head and hands, then arms and feet) was sent on 26 December at 07:50** from `robot.3mf`: 7 h 0 min, 414.93 g, yellow A4 and white A1, timelapse off. The plate looked empty and clean on the live camera and the user confirmed it. At layer 2 of 407 the head and both hands were stuck down flat on camera. It finished 407 of 407 layers, and the user confirmed that plate 2 was printed. How its pieces look and fit is **not recorded**.
- The printer asked for its threaded rods to be lubricated. The user removed the scraps on the front edge before the print. Two thin threads still showed on camera at the back edge, about 80 mm or more from the pieces; the user judged the plate ready. They were cleared before plate 1 of the robot.
- The page's own download has no AMS slots. `plates.txt` (`byColor`) makes it four plates, one color each. Use `print/robot.3mf` instead.

## Checked in the model

- No overlaps at rest. Moving each joint, the only overlaps are the clicks passing. The exact `no_collisions()` check was **not run**.
- Every piece prints without supports.
- **Being hit:** pushes of 2 to 3 N·s on the body, head and a hand, from the front and side, tipped it over and all ten pieces stayed together. A toddler model stood it up again. The clicks were modelled as pulls of 14 N, below the simulated pull-off force.
- **Tipping:** a steady push on the front at 11 cm high tips it at about 2.4 N (2.2 N does not). The loose version tipped at about 1.3 N.
- Load tests, target 2: arm pulled at 150 N 31.6; 20 kg on an arm 2.48; 20 kg sideways on the neck 2.83, leg 2.88, foot peg 6.22.
- Prying at 90 N, target 1: socket wall 1.5, peg levered in a socket 1.99, arm wall 5.53.
- Test `p7` pulls a spring straight down at 90 N with nothing under it, and fails at 0.41. In the real part, the lips of the pocket stop it after about 0.6 mm.

## Fall estimate: not passed

75 cm onto a rigid floor with no give, the worst case. Above 1 means damage is likely to start there.

| Point | One piece | Whole robot | Point | One piece | Whole robot |
|---|---|---|---|---|---|
| Neck edge | 5.0 | 9.7 | Arm wall over the spring | 2.0 | 6.3 |
| Body back edge over a spring* | 4.8 | 9.3 | Hand rim | 1.9 | 8.1 |
| Body corner* | 3.2 | 6.2 | Arm peg | 1.9 | 5.8 |
| Leg rim | 2.9 | 10.1 | Leg peg | 1.7 | 5.9 |
| Head edge | 2.8 | 7.8 | Arm hook corner | 1.2 | 3.7 |
| Fingertips | 2.7 | 11.4 | Toe | 0.7 | 2.8 |

*Worked out for 5 walls and 10% infill. The bottom of the body prints with 8 walls, which nearly doubles the load it takes.

It does not say whether the damage is a dent, a crack or a loose chip. Only the physical drop test can. If pieces chip, try PETG, then redo the click test and settings.

## Hazard reviews of the model

Two reviews, which can miss things. The first found that the old ring spring could break into small pieces, so it was replaced. The second found the thin walls over the pockets, which were thickened and measured again by the same tests, but not reviewed a third time. Still open: a finger can be pinched as an arm drops into its slot, standing on an arm can break a corner of the body slot, and the pockets can trap saliva.

## Not checked

How the head, hands, arms and feet fit, click wear and measured click forces, real falls, how pieces really break, two joints moved at once, and filament safety for mouthing.
