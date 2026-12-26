# SPDX-FileCopyrightText: 2026 Juan (maxiplux)
# SPDX-License-Identifier: MIT
# The robot's click joint: a round peg with a ridge, and a socket with two stout springs locked in pockets of their own
PEG='''partdown 3
part "Click peg" {
  material "PLA"
  color "#f4f4f2"
  made by print(walls: 8, infill: 15, layer: 0.24 mm)

  // Every joint of the robot reads its sizes from here
  // why: the peg stays over 32 mm wide, so a snapped one is meant to be too big to swallow
  param peg_d = 34 mm in 34..36 mm "Peg diameter at its ridge"
  // rough: waiting for the click test, which decides these two
  param fit = 0.35 mm in 0.25..0.6 mm "Clearance on each side"
  param bite = %(bite)s mm in 0.2..0.8 mm "How far the click overlaps"
  param spring_t = %(t)s mm in 2.8..3.4 mm "Spring thickness"
  param spring_h = 9.5 mm in 9..11 mm "Spring height"
  // why: this leaves 5.5 mm of wall around the springs, so a hard drop is less likely to chip the rim
  param limb_d = 60 mm in 60..64 mm "Width of legs, arms, hands and feet"
  let r = peg_d / 2
  let neck_r = r - 0.8 mm
  let bore_r = r + fit
  let bead_r = r - bite
  // From the middle out: bore, wall, gap, spring, gap, shell
  let wall_r = bore_r + 2.4 mm
  let in_r = wall_r + 0.5 mm
  let out_r = in_r + spring_t
  // why: the spring meets the shell after 1.2 mm, before it can bend much further than a click needs
  let shell_r = out_r + 1.2 mm
  let peg_h = 15.6 mm

  sketch disc_plan on xy { outline = circle(d: limb_d) }
  disc = extrude(disc_plan, 4 mm)
%(pegdisc)s
  frame base = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])
  frame shoulder = place(origin: [0, 0, 4 mm], z: [0, 0, 1], x: [1, 0, 0])
}
'''
def pegtop(h,face,p='peg.'):
    return f'''  // The robot's one kind of peg. It clicks into every socket, and turns there
  sketch peg_plan on xz {{ half = polygon([[0, {h} - 1 mm], [{p}neck_r, {h} - 1 mm], [{p}neck_r, {h} + 6.16 mm], [{p}r, {h} + 7.24 mm], [{p}r, {h} + 8.3 mm], [{p}r - 1.2 mm, {h} + 10.6 mm], [{p}r - 6.2 mm, {h} + 15.6 mm], [0, {h} + 15.6 mm]]) }}
  peg_top = revolve(peg_plan, axis: y)
  peg_root = fillet(edges({face}, peg_top.sides, concave), 1.2 mm)
'''
def sock(n='',x='0 mm',y=0,p='peg.',arc=84,bead=30,turn=1):
    """Socket from below at (x, y), with two springs opposite each other"""
    o=f'''  // Click socket. Its 45 degree roof needs no supports
  sketch bore{n}_plan on xz({-y} mm) {{ half = polygon([[{x}, -1 mm], [{x} + {p}bore_r + 1 mm, -1 mm], [{x} + {p}bore_r + 1 mm, 0], [{x} + {p}bore_r, 1 mm], [{x} + {p}bore_r, 10 mm], [{x} + 8 mm, 2 mm + {p}bore_r], [{x}, 2 mm + {p}bore_r]]) }}
  bore{n} = cut(bore{n}_plan, axis: y, at: {x})
'''
    for q,g in(('a','+'),('b','-')):
        X=lambda e:f'{x} {g} {e}'
        pocket=f"[{X(p+'wall_r')} {g} 0.6 mm, -1 mm], [{X(p+'wall_r')} {g} 0.6 mm, 0.4 mm], [{X(p+'wall_r')}, 1 mm], [{X(p+'wall_r')}, {p}spring_h + 1 mm], [{X(p+'shell_r')}, {p}spring_h + 1 mm], [{X(p+'shell_r')}, 1.9 mm], [{X('('+p+'out_r - 0.3 mm)')}, 0.4 mm], [{X('('+p+'out_r - 0.3 mm)')}, -1 mm]"
        window=f"[{X('('+p+'bore_r - 1 mm)')}, 5.15 mm], [{X('('+p+'bore_r + 2.6 mm)')}, 1.55 mm], [{X('('+p+'bore_r + 2.6 mm)')}, 8 mm], [{X('('+p+'bore_r - 1 mm)')}, 8 mm]"
        leaf=f"[{X('('+p+'in_r + 0.7 mm)')}, 0], [{X('('+p+'in_r + 0.7 mm)')}, 0.4 mm], [{X(p+'in_r')}, 1.1 mm], [{X(p+'in_r')}, {p}spring_h], [{X(p+'out_r')}, {p}spring_h], [{X(p+'out_r')}, 1.85 mm], [{X('('+p+'out_r - 1.45 mm)')}, 0.4 mm], [{X('('+p+'out_r - 1.45 mm)')}, 0]"
        tip=f"[{X('('+p+'in_r + 0.5 mm)')}, 4.85 mm - ({p}in_r + 0.5 mm - {p}bore_r)], [{X(p+'bead_r')}, 4.85 mm + ({p}bore_r - {p}bead_r)], [{X(p+'bead_r')}, 6.3 mm], [{X(p+'bore_r')}, 6.3 mm + 1.35 * ({p}bore_r - {p}bead_r)], [{X('('+p+'in_r + 0.5 mm)')}, 6.3 mm + 1.35 * ({p}bore_r - {p}bead_r)]"
        s=f'on xz({-y} mm)'; A=lambda a:f'axis: y, at: {x}, angle: {a if q=="a" else -a} deg'; m=f'{n}_{q}'
        why='''  // A stout spring in a pocket of its own. Its bead reaches the peg through a window in the wall
  // why: slot, window and lips are all narrower than the spring, so a broken one is meant to stay locked inside
''' if q=='a' else ''
        o+=why+f'''  sketch room{m}_plan {s} {{ half = polygon([{pocket}]) }}
  sketch window{m}_plan {s} {{ half = polygon([{window}]) }}
  sketch spring{m}_plan {s} {{ half = polygon([{leaf}]) }}
  sketch bead{m}_plan {s} {{ half = polygon([{tip}]) }}
  room{m} = cut(room{m}_plan, {A(arc)})
  window{m} = cut(window{m}_plan, {A(bead+4)})
  spring{m} = revolve(spring{m}_plan, {A(arc+3)})
  bead{m} = revolve(bead{m}_plan, {A(bead)})
  end{m} = cut(room{m}_plan, {A(3)})
  end{m}_b = cut(window{m}_plan, {A(3)})
'''
    return o
def peg_file(bite=0.4,t=3.3):
    return PEG%dict(bite=bite,t=t,pegdisc=pegtop('4 mm','disc.top',''))
