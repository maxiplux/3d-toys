---
description: Design and print a new toddler toy on the Bambu Lab P2S, from idea to finished plates
argument-hint: "[toy and any special wishes, e.g. stacking boat, 1 plate]"
disable-model-invocation: true
---

Design and print this toy: $ARGUMENTS

If no toy is named above, ask what to make and stop there. Otherwise start with the defaults below and don't ask about them again. Anything the user wrote above replaces a default, except the safety rules.

Load the `3d-print-toys` skill first and follow its gates and workflow. If it isn't available, read `.claude/skills/3d-print-toys/SKILL.md`. Where this command and the skill differ on safety, follow the stricter one.

## Defaults

- **Child:** a toddler. Design for under 3 years.
- **Printer:** always the Bambu Lab P2S with AMS, 0.4 mm nozzle, textured PEI plate, 256 x 256 x 256 mm.
- **Material:** PLA.
- **Plates:** at most 2, about 5 hours each, no supports. The fit test doesn't count.
- **Colors:** one per part, from the loaded spools:

| Slot | Filament | Color |
|---|---|---|
| A1 | PLA Basic | White `#FFFFFF` |
| A2 | PLA Translucent | Teal `#2FB5B5` |
| A3 | PLA Translucent | Red `#C8323C` |
| A4 | PLA Basic | Golden yellow `#FFC400` |
| External | PLA | Black `#000000` |

Use A1 to A4 by default. The AMS can't change to the external spool by itself, so use black only if the user asks for it, and give it a plate of its own.

These spools can change. Before slicing, compare the table with the AMS shown in Bambu Studio, and check that each spool has enough filament. If something differs, tell the user and ask.

## Requirements

- **Assembly:** a toddler can do it without tools. No small parts, *even if something breaks*.
- **Folder:** create one for the toy in the project root, named after it in kebab-case (`stacking-boat/`). From the start, keep the source, STL, STEP, 3MF, and the toy's own `README.md` and `AGENTS.md` in it. Don't overwrite another toy's folder or the root `README.md` and `AGENTS.md`; add the new toy to the tables in the root README and `AGENTS.md`. Write the documentation in English, and check that the root `LICENSE.md` covers the new folder.

## Steps

1. **Plan.** In a few lines, give the parts, the color of each, how they lock together and what goes on each plate. Settle this before modeling.
2. **Fit test.** Before the full design, model only the features that fit together and make a small print of them. Then stop and wait for the user's results.
3. **Full design.** Use the measured fits. Check overlaps, moving parts, loads, a 75 cm fall and what each part could break into. Report anything you couldn't check as unknown.
4. **Slice.** Check the print-head clearance and Bambu Studio's warnings. Report time, grams per color and the smallest margin.
5. **Print, one plate at a time.** This includes the fit test. Look at the live camera, ask the user, and wait for a yes to that plate. Look at the camera again right before pressing Send. If there are parts, scraps or a strand on the nozzle, don't send.
6. **Finish.** Give the user the adult inspection and drop-test steps, then record how the parts fit and what broke.
