# SPDX-FileCopyrightText: 2026 Juan (maxiplux)
# SPDX-License-Identifier: MIT
cd /home/claude/pcb; f=toy_car_board/toy_car_board.kicad_pcb
kicad-cli pcb export svg -o /tmp/top.svg --layers ${1:-F.Cu,F.Mask,F.SilkS,F.Courtyard,Edge.Cuts} --page-size-mode 2 --exclude-drawing-sheet $f >/dev/null 2>&1
python3 -c "import cairosvg;cairosvg.svg2png(url='/tmp/top.svg',write_to='/tmp/top.png',output_height=1500,background_color='white')"
ls -la /tmp/top.png
