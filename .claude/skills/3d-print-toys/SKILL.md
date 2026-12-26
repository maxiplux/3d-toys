---
name: 3d-print-toys
description: End-to-end workflow and safety gates for designing, slicing and printing 3D-printed toys and multi-part snap or stack assemblies, especially on a Bambu Lab P2S with AMS. Use it whenever the user wants to design, change, print, re-print, slice, color-plan or send a toy, a children's item, or a multi-part or multicolor print, mentions Bambu Studio, AMS, 3MF plates or "by object" printing, or asks to start a 3D printer, even if they never say "safety" or name this skill. Also use it to record the results of a finished print.
---

# 3D-printed toys: design to safe print

Built from two real projects, a 7-part toddler car and a 10-part click-together robot. Their main lessons: decide the print plan before the shape, design for how a part breaks, test the fit on a small print, and check the real printer before every start.

Read when needed:
- `references/design-and-safety.md`: before designing or changing a part.
- `references/bambu-printing.md`: before slicing, sending or troubleshooting a print.
- `references/car-case.md` and `references/robot-case.md`: for worked numbers, or to add the results of a print. Read the robot when parts must click.

## Gates

These are stop points because each guards against something that went wrong, or nearly did. If one can't be passed, tell the user which and why. Don't quietly skip it. The user may waive the fit test, but not the first or last gate.

1. **Before every printer start: a fresh yes from the user and a fresh look at the bed.** A "yes" covers one plate. After it arrives, look at the *live* camera again, immediately before pressing Send. If you see parts, scraps, or a strand on the nozzle, don't send: say what you see and wait. If there is no live view, ask the user to look and say so. Bambu Studio can show an old still, so check its timestamp.
2. **Before the full design: the child's age, or a stated assumption.** If unknown, design for under 3 and say so.
3. **Before the full print: a fit test.** Print only the mating features (one axle with its slot, one lock) and wait for the user's result.
4. **Before slicing: the breakage review.** For each part, ask what piece comes off if it snaps and whether a child could swallow it.
5. **Before sending: `check_3mf.py` passes.** Don't print a plate that it fails or that Bambu Studio warns will collide.
6. **Before a child gets it: the adult inspection and drop test.** Tell the user every time. Never call the toy safe or certified; say features are "meant to" reduce a risk and that someone qualified should check the design.

## Workflow

### 1. Brief
Ask only for what is missing, in one go: child's age, what the toy does, printer and bed, material, filaments loaded by slot, how long it can run unattended, and the project folder. Then settle colors and plates *before* modeling, because they decide how the toy splits into parts. Default to one color per part.

### 2. Project folder
Create it on day one, never leaving the only copy in a temporary folder:

```
<project>/
  README.md     what it is, how to print, assemble and inspect
  AGENTS.md     source of truth, commands, invariants, known risks, results
  design/       editable source
  models/       STL and STEP exports
  print/        layout JSON and sliced 3MF
  images/
```

### 3. Design
Follow `references/design-and-safety.md`. If a 3D Builds artifact is available, use it and obey its own instructions. Keep key sizes and clearances as named parameters. Check overlaps, moving parts, loads and a fall. Report an unknown result as unknown.

### 4. Fit test
Print the mating features at the final settings. Record the clearance and result ("too tight", "good", "loose") in AGENTS.md and update the parameters.

### 5. Slice and check
Requires Python 3 and Bambu Studio. Copy `assets/layout-example.json` into `print/`, edit it, then run:

```
python <skill>/scripts/build_3mf.py print/layout.json print/toy.3mf --slice
python <skill>/scripts/check_3mf.py print/toy.3mf
```

Export each STL lying on its print face. Tell the user the time, grams per filament and the smallest head-clearance margin. If the source changed since the export, export again first.

### 6. Send, one plate at a time
Follow "Sending a plate" in `references/bambu-printing.md`. Never use "Print all" for plates that need the bed emptied between them.

### 7. Close out
- Give the user the adult inspection and drop-test steps.
- Ask how the parts fit, then record it in the project and, with the user's agreement, in the toy's case file in `references/`, or a new one. Replace estimates with measured results.

## Reporting
Separate three things: **measured** on a print, **estimated** by a simulation, and **not checked**. Don't let a passed load test imply that the toy survives falls.
