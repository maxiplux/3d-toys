# SPDX-FileCopyrightText: 2026 Juan (maxiplux)
# SPDX-License-Identifier: MIT
# clickfit.py WORK OUT : the click test, cut from the robot's own parts so it always matches them
import sys; W,D=sys.argv[1:3]; sys.path.insert(0,W); import joint as J
rd=lambda n:open(f'{W}/p4/{n}',encoding='utf-8').read(); w=lambda n,s:open(f'{D}/{n}','w',encoding='utf-8',newline='\n').write(s)
HOW='made by print(walls: 4, infill: 10, layer: 0.24 mm)'
import re
how=lambda s:re.sub(r'made by print\(walls[^\n]*',HOW,s,count=1)
w('peg.part.txt',how(rd('peg.part.txt')))
def socket(title,firm):
    s=J.sock()
    if firm: s=s.replace('peg.bead_r','easy_r')
    marks=' + '.join(f'polygon([[{x} mm, -31 mm], [{x+3} mm, -31 mm], [{x+1.5} mm, -28.2 mm]])' for x in ((-3.5,0.5) if firm else (-1.5,)))
    return f'''partdown 3
part "{title}" {{
  use peg = part("peg.part")
  material "PLA"
  color "#f4f4f2"
  {HOW}
{"  // Bites 0.15 mm less than the robot's own click" + chr(10) + "  let easy_r = peg.bead_r + 0.15 mm" + chr(10) if firm else ""}  sketch plan on xy {{ outline = circle(d: peg.limb_d) }}
  block = extrude(plan, 26 mm)
{s}  // {"Two grooves mark the easier click" if firm else "One groove marks the robot's own click"}
  sketch mark_plan on xy(27 mm) {{ marks = {marks} }}
  marks = cut(mark_plan, depth: 28 mm)
  foot_edge = chamfer(edges(block.bottom, block.sides, convex), 1.6 mm)
  frame underside = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])
}}
'''
w('socket.part.txt',socket('Socket, one groove',False)); w('socket_easy.part.txt',socket('Socket, two grooves',True))
def piece(n,extra):
    s=how(rd(n)).replace('color "#c8323c"','color "#f4f4f2"'); i=s.index('  frame '); return s[:i]+extra+s[i:]
w('body.part.txt',piece('body.part.txt','''  // Only one arm slot is kept for this test
  sketch keep_plan on xy(body_h + 20 mm) { keep = rect(30 mm, 56 mm, center: [45.5 mm, 0], corner: 2 mm) }
  keep = cut(keep_plan, outside: true)
  low = cut(below: xy(arm_z - 4 mm))
'''))
w('arm.part.txt',piece('arm.part.txt','''  // Only the hook side of the arm is kept for this test
  sketch keep_plan on xy(arm_h + 20 mm) { keep = rect(42 mm, 56 mm, center: [-30 mm, 0]) }
  keep = cut(keep_plan, outside: true)
  low = cut(above: xy(arm_h))
'''))
w('main.asm.txt','''partdown 3
assembly "Click test" {
  // One round peg, two sockets to choose from, and one arm with its slot
  use peg = part("peg.part")
  use socket = part("socket.part")
  use socket_easy = part("socket_easy.part")
  use slot = part("body.part")
  use hook = part("arm.part")
  frame a = place(origin: [90 mm, 0, 0], z: [0, 0, 1], x: [1, 0, 0])
  frame b = place(origin: [160 mm, 0, 0], z: [0, 0, 1], x: [1, 0, 0])
  frame c = place(origin: [90 mm, 70 mm, 0], z: [0, 0, 1], x: [1, 0, 0])
  joint p = fixed(a, peg.base, same_way: true)
  joint s = fixed(b, socket_easy.underside, same_way: true)
  joint q = fixed(c, socket.underside, same_way: true)
  joint arm = prismatic(slot.arm_r, hook.underside, same_way: true, limit: 0..46 mm, at: 0 mm)
}
''')
