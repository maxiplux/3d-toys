# AGENTS.md

Notes for AI agents and developers changing this car. [README.md](README.md) covers what it is and where things are. The rules for the whole project are in [../AGENTS.md](../AGENTS.md).

## Sources of truth

| What | Where | Edit it? |
|---|---|---|
| Program | `program/toy_car/toy_car.ino` | Yes. Then run the test in `simulation/program-test/` |
| Circuit board | `circuit-board/kicad/` | Yes, in KiCad. Then run its electrical and design rule checks |
| Scripts that first drew the board | `circuit-board/source/` | They use paths from the original Linux computer. Running `all.sh` draws the tracks again |
| 3D parts | `3d-design/project/*.part.txt`, `main.asm.txt` | Yes, in Partdown (`partdown 3`) |
| Built geometry, STL, 3MF, STEP | `*.mesh.txt`, `*.stress.txt`, `print/`, `3d-design/toy_car.step` | No, export again |
| Files for the board company | `ENVIAR-A-LA-EMPRESA/`, Gerbers, BOM, CPL | No, export again after any board change |

The guides are in English. Two also exist in Spanish, so change both versions together: `circuit-board/README.md` with `LEEME.md`, and `ENVIAR-A-LA-EMPRESA/README.md` with `circuit-board/source/guide_es.py`, which writes `0-LEE-ESTO-PRIMERO.pdf`.

## Keep these

- The program's pins (25, 26, 27, 33 and 32) match the board. Change both or neither.
- The board needs a 38-pin ESP-WROOM-32 with its USB end toward the car's nose.
- No screws. The clips are designed for dry PETG, so don't switch to PLA without repeating the strength tests.
- The battery door opens only with the key, which an adult keeps.

## Rules

- Don't call the car safe or certified. Nothing here has been built or tested on real hardware as of 2026-12-25.
- Never order, pay for or print anything without asking first.
- Keep the notices in [LICENSE.md](LICENSE.md), and give new code files an SPDX line.
