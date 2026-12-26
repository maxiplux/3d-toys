# Build-a-robot (stacking human robot)

A 17 cm robot in ten pieces that click together, for a 2-year-old to build and learn body parts: feet, legs, body, arms, hands and head. PLA, Bambu Lab P2S with AMS, no supports, two plates.

![The robot](images/robot.png)

**Status (26 December 2026): all ten pieces are printed. The legs click into the body well; how the head, hands, arms and feet fit is not recorded yet. Next step: the [adult inspection and drop test](#3-before-the-child-plays-with-it), before a child gets it.**

| Piece | Color (AMS slot) | Moves |
|---|---|---|
| 2 feet | White (A1) | Turn on the legs |
| 2 legs | Teal (A2) | Turn in the body |
| Body | Red (A3) | |
| 2 arms | White (A1) | Slide down into slots and click |
| 2 hands | Yellow (A4) | Turn all the way round |
| Head | Yellow (A4) | Turns all the way round |

Left and right pieces are the same, so there is no wrong side. Every piece clicks in when pressed straight down.

**To build it:** feet, legs, body, arms, hands, head.

**What the clicks do:** when another child hits the robot, it is meant to fall over in one piece, so it can be stood up again. It can still be knocked over. A hard pull or a jerk on one piece still takes it apart.

## 1. Print the click test first

![Click test](images/click-test.png)

Open [`print/click-test.3mf`](print/click-test.3mf): **2 h 29 min, 123 g of white, no supports.** These are test pieces, not toys, so keep them away from the child.

| Try | What to check |
|---|---|
| Socket with 1 groove on the round peg | This is the robot's click. Does it click, turn freely, and come off with a firm pull? |
| Socket with 2 grooves on the round peg | The same click, a little lighter |
| Arm block into its slot | Does it slide in, click near the bottom, and lift out? |

Then look into the sockets with a light: both springs should move freely, and nothing should be cracked. Say how each one feels ("too stiff", "good", "too loose") before printing the robot.

## 2. Print the robot

Open [`print/robot.3mf`](print/robot.3mf). Print one plate at a time, on an empty, clean plate, with timelapse off.

| Plate | Pieces | Time | Filament |
|---|---|---|---|
| 1 | Legs and body | 7 h 31 min | 123 g teal, 192 g red |
| 2 | Head, hands, arms and feet | 7 h 0 min | 239 g white, 176 g yellow |

This is longer than the 5 hours per plate first asked for, because the plastic around the click springs is printed solid.

## 3. Before the child plays with it

This is a home design, not a certified toy. Have someone qualified check it.

1. Pull out loose strands, above all from the sockets, eyes, smile and heart. Sand anything that catches a fingernail, then wipe off the dust.
2. Pull and twist every piece hard, above all the pegs, arm hooks and socket rims.
3. With no child nearby, drop every piece from 90 cm onto a hard floor at least four times. **Aim for the weakest edges:** the bottom edge of the arm's hook, and each socket rim beside its two curved slots. Drop the whole robot too.
4. Look into every socket and arm pocket with a light.
5. **Throw away any piece that is cracked, chipped or splitting between layers.** Don't glue it: a chip can be sharp and small enough to swallow.
6. Inspect it again after hard falls and every few weeks. Supervise play.

An adult should guide the first builds: keep fingers out of the arm slots while an arm slides down.

Keep it out of the dishwasher and hot cars, because PLA softens at about 55 to 60 °C. Wipe it clean and let it dry, since the spring pockets can trap saliva. Nobody has checked whether these filaments meet a toy standard for mouthing.

For how to change the design and what was tested, see [AGENTS.md](AGENTS.md).

## License

Open source: CERN-OHL-P-2.0 for the design and print files, MIT for the scripts, CC-BY-4.0 for the guides and pictures. See [LICENSE.md](../LICENSE.md).
