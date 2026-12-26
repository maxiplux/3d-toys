**Old version. Don't print `print/robot.3mf` from this folder: on plate 2 some pieces overlap and would fuse together.**

# Build-a-robot (stacking human robot)

A 17.6 cm robot in ten loose pieces for a 2-year-old to put together and learn body parts: feet, legs, body, arms, hands and head. PLA, Bambu Lab P2S with AMS, no supports, two plates.

![The robot](images/robot.png)

**Status (25 December 2026): designed and simulated. Nothing has been printed. Next step: the fit test.**

| Piece | Color (AMS slot) | Moves |
|---|---|---|
| 2 feet | White (A1) | Turn on the legs |
| 2 legs | Teal (A2) | Turn in the body |
| Body | Red (A3) | |
| 2 arms | White (A1) | Drop into slots from above |
| 2 hands | Yellow (A4) | Turn all the way round |
| Head | Yellow (A4) | Turns all the way round |

Left and right pieces are the same, so there is no wrong side. Nothing clicks: gravity holds the robot together, so lifting the head lifts only the head.

**To build it:** feet, legs, body, arms, hands, head.

## 1. Print the fit test first

![Fit test](images/fit-test.png)

Open [`print/fit-test.3mf`](print/fit-test.3mf): **1 h 42 min, 74 g of white, no supports.** These are test pieces, not toys, so keep them away from the child.

- **Round joint:** put each ring on the peg with its notches up. 1 notch = 0.4 mm of room on each side, 2 = 0.7, 3 = 1.0. The robot uses 0.7.
- **Arm joint:** drop the hook, bevelled end down, into each side of the block. 1 notch = 0.7 mm, 2 = 1.0. The robot uses 1.0.

A good fit drops in by its own weight, turns freely and lifts off with one hand.

## 2. Print the robot

Open [`print/robot.3mf`](print/robot.3mf). Print one plate at a time, on an empty, clean plate, with timelapse off.

| Plate | Pieces | Time | Filament |
|---|---|---|---|
| 1 | Legs and body | 6 h 3 min | 106 g teal, 148 g red |
| 2 | Head, hands, arms and feet | 5 h 54 min | 185 g white, 156 g yellow |

## 3. Before the child plays with it

This is a home design, not a certified toy. Have someone qualified check it.

1. Pull out loose strands, above all from the sockets, eyes, smile and heart. Sand anything that catches a fingernail, then wipe off the dust.
2. Pull and twist every piece hard, above all the pegs, arm hooks and socket rims.
3. With no child nearby, drop every piece four times from 90 cm onto a hard floor, on a different side each time. Inspect it in good light.
4. **Throw away any piece that is cracked, chipped or splitting between layers.** Don't glue it: a chip can be sharp and small enough to swallow.
5. Inspect it again after hard falls and from time to time. Supervise play.

Keep it out of the dishwasher and hot cars, because PLA softens at about 55 to 60 °C. Nobody has checked whether these filaments meet a toy standard for mouthing.

For how to change the design and what was tested, see [AGENTS.md](AGENTS.md).
