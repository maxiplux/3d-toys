# AGENTS.md: Build-a-robot

Follow the `3d-print-toys` skill in `../.claude/skills/3d-print-toys/` and its gates. Units are mm, Z is up. **Never start a print without asking.**

| What | Where |
|---|---|
| CAD (Partdown 3) and stress tests | `design/project/`, same as version `1798198884-4054` of the 3D Builds artifact `5123b424-35de-407e-9c4b-163d458eefec` (page has `p2` and `p4` only) |
| Fit-test CAD | `design/fit-test/` |
| Check scripts | `design/checks/` (written for a temporary work folder, so adjust paths) |
| Exports | `models/` (export again, don't edit) |
| Printer files | `print/*-layout.json`, built with the skill's `build_3mf.py --slice`, checked with `check_3mf.py` |
| Discarded four-piece plan | `archive/four-piece-plan/` |

## User's choices

Blocky humanoid that stands on its own as a toy; separate arms and legs; taller, to discover body parts; hands and feet that move. Child is 2. The user first asked for one plate, but ten pieces need two.

## Joints

Shared sizes live in `peg.part.txt`; every part reads them. **If a joint changes, print the fit test again.**

| Joint | Size | Clearance per side | Measured |
|---|---|---|---|
| Round peg and socket (neck, wrists, hips, ankles) | 34 wide, 14 tall, 6 straight, then 45 degrees | `fit` 0.7 | |
| Arm slot, dropped in from above | hook 40 wide, 40 tall | `arm_fit` 1.0 | |

## Keep these

- **Peg 34 or wider.** A snapped peg must stay wider than the 31.7 small-parts cylinder, and there are only 2.3 to spare.
- **Limbs 50 wide**, so the rim around each socket is 7.3 thick. At 46 it was 5.3. A chipped rim is the likeliest small part.
- Limbs, hands and heels are round, so they turn without closing on a finger.
- Slot mouth bevel 2 and hook bevel 3. Without them the simulated child could not get the arms back in.
- Hands turn above the shoulders. An earlier layout left a finger gap behind each hand.
- Half the head's width stays under the arm hook's inner face (x 41), so an arm lifts out with the head on and facing forward.
- V-shaped toe and finger lines, bevelled palm, hook and slot edges, recessed face and heart, nothing glued.
- Hip sockets sit 5 behind the middle for balance.

## Print settings

Written in each part's `made by print(...)` and in `print/robot-layout.json`. Change both.

| Pieces | Walls | Infill | Layer |
|---|---|---|---|
| Legs, arms, feet | 8 | 25% | 0.20 |
| Head, hands | 8 | 20% | 0.20 |
| Body | 5 | 15% | 0.24 |

Both plates print by object. `check_3mf.py` passed with head-clearance margins of 23.4 (plate 1) and 12.2 (plate 2), and Bambu Studio gave no warnings.

## Checked in the model

- No overlaps at rest, or in 13 steps of each joint moved alone, except toes that meet when both feet turn inward. The joints are limited to outward for that reason. The tool's exact `no_collisions()` check came back **UNKNOWN**.
- Every piece prints without supports.
- Simulation: a toddler model took off and refitted the head, hands and arms, then turned the hands and head. A push of about 1.3 N on the back at shoulder height knocks the robot over. The feet and legs were not taken apart, and turning feet were checked for collisions only.
- Load tests, target 2: arm pulled at 150 N 36.6; 20 kg on an arm 4.2; 20 kg sideways on the neck 8.9, leg 3.7, ankle peg 16.3.
- Hazard review of the model: no serious fault, square edges reported and then rounded. It can miss things.

## Fall estimate: not passed

One loose piece, 75 cm, rigid floor with no give, which is the worst case. Above 1 means damage is likely to start there.

| Point | Ratio | Point | Ratio |
|---|---|---|---|
| Arm hook corner | 3.6 | Arm peg edge | 1.6 |
| Neck edge | 3.2 | Fingertips | 1.6 |
| Leg socket rim | 2.6 | Leg peg edge | 1.4 |
| Body corner | 2.1 | Hand socket rim | 1.4 |
| Head edge | 2.1 | Toe | 1.1 |

It does not say whether the damage is a dent, a crack or a loose chip. Only the physical drop test can. If pieces chip, try PETG, then redo the fit test and settings.

## Not checked

Real fits, real falls, two joints moved at once, how pieces really break, filament safety for mouthing, and the spools actually loaded.
