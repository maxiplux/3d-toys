# SPDX-FileCopyrightText: 2026 Juan (maxiplux)
# SPDX-License-Identifier: MIT
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__))))
import joint as J
def head(t,c,walls=8,infill=25,layer=0.2,low=0):
  note='  // The bottom 16.8 mm, around the springs, prints with 8 walls and 15% infill\n' if low else ''
  return f'''partdown 3
part "{t}" {{
  use peg = part("peg.part")
  material "PLA"
  color "{c}"
{note}  made by print(walls: {walls}, infill: {infill}, layer: {layer} mm)
  or made by print(process: "SLS"), material "PA12"

'''
w=lambda n,s:open(n+'.part.txt','w',encoding='utf-8',newline='\n').write(s)
pegtop=lambda h,body:J.pegtop(h,body+'.top')
SOCK=J.sock()
def fr(h=None):
    s='''
  frame underside = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])
'''
    if h: s+=f'  frame shoulder = place(origin: [0, 0, {h}], z: [0, 0, 1], x: [1, 0, 0])\n'
    return s+'}\n'

w('peg',J.peg_file(0.4,3.0))
w('foot',head('Foot','#f4f4f2',8,15,0.24)+'''  // Both feet are the same piece
  param foot_h = 18 mm in 16..22 mm "Foot height"
  param toe = 28 mm in 20..34 mm "Toes stick out"
  let r = peg.limb_d / 2

  // Round heel, centered under the leg, so the foot can turn beside the other one
  sketch foot_plan on xy { outline = slot(from: [0, 0], to: [0, -toe], width: peg.limb_d) }
  foot = extrude(foot_plan, foot_h)
  top_edge = fillet(edges(foot.top, foot.sides), 5 mm)
'''+pegtop('foot_h','foot')+'''
  // Wide, shallow V grooves mark five toes and leave no sharp corner
  sketch toe_plan on xy(foot_h + 1 mm) { lines = polygon([[(r -1.6 mm) * -0.5150 +0.000 mm, -toe - (r -1.6 mm) * 0.8572 -0.000 mm], [(r +2 mm) * -0.5150 +3.472 mm, -toe - (r +2 mm) * 0.8572 -2.086 mm], [(r +2 mm) * -0.5150 -3.472 mm, -toe - (r +2 mm) * 0.8572 +2.086 mm]]) + polygon([[(r -1.6 mm) * -0.1822 +0.000 mm, -toe - (r -1.6 mm) * 0.9833 -0.000 mm], [(r +2 mm) * -0.1822 +3.982 mm, -toe - (r +2 mm) * 0.9833 -0.738 mm], [(r +2 mm) * -0.1822 -3.982 mm, -toe - (r +2 mm) * 0.9833 +0.738 mm]]) + polygon([[(r -1.6 mm) * 0.1822 +0.000 mm, -toe - (r -1.6 mm) * 0.9833 +0.000 mm], [(r +2 mm) * 0.1822 +3.982 mm, -toe - (r +2 mm) * 0.9833 +0.738 mm], [(r +2 mm) * 0.1822 -3.982 mm, -toe - (r +2 mm) * 0.9833 -0.738 mm]]) + polygon([[(r -1.6 mm) * 0.5150 +0.000 mm, -toe - (r -1.6 mm) * 0.8572 +0.000 mm], [(r +2 mm) * 0.5150 +3.472 mm, -toe - (r +2 mm) * 0.8572 +2.086 mm], [(r +2 mm) * 0.5150 -3.472 mm, -toe - (r +2 mm) * 0.8572 -2.086 mm]]) }
  toes = cut(toe_plan, depth: foot_h + 2 mm)
  foot_edge = chamfer(edges(foot.bottom, foot.sides), 1.6 mm)
'''+fr('foot_h'))
w('leg',head('Leg','#2fb5b5',8,20,0.24)+'''  // Both legs are the same piece
  param leg_h = 36 mm in 34..46 mm "Leg height"

  sketch leg_plan on xy { outline = circle(d: peg.limb_d) }
  leg = extrude(leg_plan, leg_h)
'''+pegtop('leg_h','leg')+SOCK+'''
  // A shallow ring marks the knee
  sketch knee_plan on xz { ring = polygon([[peg.limb_d / 2 + 1 mm, 14.2 mm], [peg.limb_d / 2 - 1.6 mm, 16.8 mm], [peg.limb_d / 2 - 1.6 mm, 18.8 mm], [peg.limb_d / 2 + 1 mm, 21.4 mm]]) }
  knee = cut(knee_plan, axis: y)
  top_edge = fillet(edges(leg.top, leg.sides, convex), 2 mm)
  foot_edge = chamfer(edges(leg.bottom, leg.sides), 1.6 mm)
'''+fr('leg_h'))
w('body',head('Body','#c8323c',5,10,0.28,1)+'''  param width = 118 mm in 118..124 mm "Body width"
  param depth = 76 mm in 76..82 mm "Body depth"
  param body_h = 74 mm in 74..86 mm "Body height"
  // rough: waits for the fit test
  param arm_fit = 0.5 mm in 0.35..0.8 mm "Arm clearance on each side"
  // why: legs pushed together stand exactly this far apart, so the body finds both at once
  let hip_x = (peg.limb_d + 0.6 mm) / 2
  // why: the legs stand a little behind the middle, so toes and heels balance it both ways
  let hip_y = 8 mm
  let arm_x = width / 2 - 1.5 mm + peg.limb_d / 2
  // Back wall of the arm slots
  let slot_x = width / 2 - 20 mm
  // Where the dovetail starts, past the arm's spring
  let dove_x = slot_x + 9 mm
  // Arms end level with the shoulders, so the hands turn above the body with nothing behind them
  let arm_z = body_h - 40 mm

  sketch body_plan on xy { outline = rect(width, depth, corner: 12 mm) }
  body = extrude(body_plan, body_h)
'''+pegtop('body_h','body')+'''  shoulders = fillet(edges(body.top, body.sides, convex), 5 mm)

'''+J.sock('_r','hip_x',8)+J.sock('_l','-1 * hip_x',8)+'''
  // Slots for the arms: drop them in from above. The slot is wider inside, so an arm can't tip outward
  sketch slot_plan on xy(body_h + 1 mm) { slot = polygon([[arm_x, -18.5 mm - arm_fit], [arm_x, 18.5 mm + arm_fit], [width / 2, 18.5 mm + arm_fit], [width / 2 - 1.5 mm, 17 mm + arm_fit], [dove_x + 6 mm, 17 mm + arm_fit], [dove_x + 3 mm, 20 mm + arm_fit], [slot_x, 20 mm + arm_fit], [slot_x, -20 mm - arm_fit], [dove_x + 3 mm, -20 mm - arm_fit], [dove_x + 6 mm, -17 mm - arm_fit], [width / 2 - 1.5 mm, -17 mm - arm_fit], [width / 2, -18.5 mm - arm_fit]]) }
  slot = cut(slot_plan, depth: body_h + 1 mm - arm_z)
  slot_left = mirror(slot, across: yz)

  // The slots open wider at the top, to guide the arm in
  slot_mouth = chamfer(edges(body.top, slot.walls + slot_left.walls, convex), 2.5 mm)

  slot_sill = chamfer(edges(slot.floor + slot_left.floor, body.sides, convex), 1.5 mm)

  // The bead on the arm's spring runs down a channel, rides over a ridge and clicks in below it
  sketch click_plan on xz(17.5 mm) { path = polygon([[slot_x + 0.5 mm, arm_z], [slot_x - 1.8 mm, arm_z], [slot_x - 1.8 mm, arm_z + 10.85 mm], [slot_x, arm_z + 13.55 mm], [slot_x, arm_z + 14.35 mm], [slot_x - 1.8 mm, arm_z + 17.45 mm], [slot_x - 1.8 mm, body_h + 1 mm], [slot_x + 0.5 mm, body_h + 1 mm]]) }
  click_front = cut(click_plan, depth: 35 mm)
  click_left = mirror(click_front, across: yz)

  // A heart, sunk in so nothing can come off
  sketch heart_plan on body.front { heart = circle(d: 15 mm, center: [-6.2 mm, 51 mm]) + circle(d: 15 mm, center: [6.2 mm, 51 mm]) + polygon([[-11.8 mm, 46 mm], [0, 32.5 mm], [11.8 mm, 46 mm], [0, 54 mm]]) }
  heart = cut(heart_plan, depth: 2 mm)
  heart_edge = chamfer(edges(heart.walls, body.front, convex), 0.6 mm)
  foot_edge = chamfer(edges(body.bottom, body.sides), 1.6 mm)

  frame base = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])
  frame hip_r = place(origin: [hip_x, hip_y, 0], z: [0, 0, 1], x: [1, 0, 0])
  frame hip_l = place(origin: [-hip_x, hip_y, 0], z: [0, 0, 1], x: [1, 0, 0])
  frame arm_r = place(origin: [arm_x, 0, arm_z], z: [0, 0, 1], x: [1, 0, 0])
  frame arm_l = place(origin: [-arm_x, 0, arm_z], z: [0, 0, 1], x: [-1, 0, 0])
  frame shoulder = place(origin: [0, 0, body_h], z: [0, 0, 1], x: [1, 0, 0])
}
''')
w('arm',head('Arm','#f4f4f2',8,15,0.24)+'''  use body = part("body.part")
  // Both arms are the same piece. X points away from the body
  param arm_h = 40 mm in 36..44 mm "Arm height"
  let f = body.arm_fit
  let ax = body.arm_x

  sketch arm_plan on xy { outline = circle(d: peg.limb_d) }
  arm = extrude(arm_plan, arm_h)

  // why: the hook is a solid block over 32 mm both ways, so a snapped one is meant to be too big to swallow
  sketch hook_plan on xy { hook = polygon([[0, -17 mm], [0, 17 mm], [body.dove_x + 6 mm - ax, 17 mm], [body.dove_x + 3 mm - ax, 20 mm], [body.slot_x + 1.5 mm - ax + f, 20 mm], [body.slot_x - ax + f, 18.5 mm], [body.slot_x - ax + f, -18.5 mm], [body.slot_x + 1.5 mm - ax + f, -20 mm], [body.dove_x + 3 mm - ax, -20 mm], [body.dove_x + 6 mm - ax, -17 mm]]) }
  hook = extrude(hook_plan, arm_h)
'''+pegtop('arm_h','arm')+'''  top_edge = chamfer(edges(arm.top, arm.sides + hook.sides, convex), 1.2 mm)
  // The bottom of the hook tapers, so it finds the slot by itself
  hook_tip = chamfer(edges(arm.bottom + hook.bottom, hook.sides, convex), 1.2 mm)

  // The arm's click: a stout spring in a pocket of its own. Its bead reaches out through a window in the wall
  // why: slot, window and lips are all narrower than the spring, so a broken one is meant to stay locked inside
  let hook_x = body.slot_x - ax + f
  // why: this wall is the outer edge of a loose arm, so it is over 7 mm thick
  let in_x = hook_x + 7.8 mm
  let out_x = in_x + peg.spring_t
  let back_x = out_x + 1.6 mm
  let spring_h = 16 mm
  // rough: waiting for the click test
  param click = 1.6 mm in 1.3..1.9 mm "How far the arm's bead stands out"
  sketch room_plan on xz(16.5 mm) { room = polygon([[in_x + 0.1 mm, -1 mm], [in_x + 0.1 mm, 0.4 mm], [in_x - 0.5 mm, 1 mm], [in_x - 0.5 mm, spring_h + 1 mm], [back_x, spring_h + 1 mm], [back_x, 2.3 mm], [out_x - 0.3 mm, 0.4 mm], [out_x - 0.3 mm, -1 mm]]) }
  sketch window_plan on xz(16.5 mm) { window = polygon([[hook_x - 1 mm, 9.8 mm], [hook_x + 7.5 mm, 1.3 mm], [hook_x + 7.5 mm, 14.2 mm], [hook_x - 1 mm, 14.2 mm]]) }
  sketch spring_plan on xz(-17 mm) { spring = polygon([[in_x + 0.6 mm, 0], [in_x + 0.6 mm, 0.4 mm], [in_x, 1 mm], [in_x, spring_h], [out_x, spring_h], [out_x, 2.3 mm], [out_x - 1.9 mm, 0.4 mm], [out_x - 1.9 mm, 0]]) }
  sketch bead_plan on xz(7.5 mm) { bead = polygon([[in_x + 0.5 mm, 1.3 mm], [hook_x - click, 9.6 mm + click], [hook_x - click, 9.8 mm + click], [hook_x - 0.3 mm, 13.35 mm], [in_x + 0.5 mm, 13.35 mm]]) }
  room = cut(room_plan, depth: 33 mm)
  window = cut(window_plan, depth: 9.5 mm)
  spring = extrude(spring_plan, 32.5 mm)
  bead = extrude(bead_plan, 8 mm)
  foot_edge = chamfer(edges(arm.bottom, arm.sides, convex), 1.2 mm)
'''+fr('arm_h'))
w('hand',head('Hand','#ffc400',6,15,0.24,1)+'''  // Both hands are the same piece
  param hand_h = 42 mm in 40..46 mm "Hand height"
  param palm = 30 mm in 28..34 mm "Palm thickness"
  let r = peg.limb_d / 2

  sketch hand_plan on xy { outline = circle(d: peg.limb_d) }
  hand = extrude(hand_plan, hand_h)
  // Round fingertips
  sketch tips_plan on xz { tips = rect(peg.limb_d + 2 mm, hand_h, center: [0, hand_h / 2], corner: [0, 0, 17 mm, 17 mm]) }
  tips = cut(tips_plan, outside: true)
  // Flat palm, front and back, always inside the round shape so it turns freely
  sketch palm_plan on yz { sides = polygon([[palm / 2, hand_h + 1 mm], [palm / 2, 24 mm], [r + 1 mm, 24 mm - (r + 1 mm - palm / 2)], [r + 9 mm, 10 mm], [r + 9 mm, hand_h + 1 mm]]) + polygon([[-palm / 2, hand_h + 1 mm], [-palm / 2, 24 mm], [-r - 1 mm, 24 mm - (r + 1 mm - palm / 2)], [-r - 9 mm, 10 mm], [-r - 9 mm, hand_h + 1 mm]]) }
  palm_cut = cut(palm_plan)
  // No square edge where the palm meets the round side and fingertips
  soft = fillet(edges(palm_cut.walls, hand.sides + hand.top + tips.walls, convex), 1.5 mm)
'''+SOCK+'''
  // Shallow lines mark the fingers and thumb, with nothing thin to snap off
  sketch finger_plan on xy(hand_h + 1 mm) { lines = polygon([[-7.5 mm, (palm / 2 -1.4 mm)], [-4.75 mm, (palm / 2 +1 mm)], [-10.25 mm, (palm / 2 +1 mm)]]) + polygon([[0 mm, (palm / 2 -1.4 mm)], [2.75 mm, (palm / 2 +1 mm)], [-2.75 mm, (palm / 2 +1 mm)]]) + polygon([[7.5 mm, (palm / 2 -1.4 mm)], [10.25 mm, (palm / 2 +1 mm)], [4.75 mm, (palm / 2 +1 mm)]]) + polygon([[-7.5 mm, -1 * (palm / 2 -1.4 mm)], [-4.75 mm, -1 * (palm / 2 +1 mm)], [-10.25 mm, -1 * (palm / 2 +1 mm)]]) + polygon([[0 mm, -1 * (palm / 2 -1.4 mm)], [2.75 mm, -1 * (palm / 2 +1 mm)], [-2.75 mm, -1 * (palm / 2 +1 mm)]]) + polygon([[7.5 mm, -1 * (palm / 2 -1.4 mm)], [10.25 mm, -1 * (palm / 2 +1 mm)], [4.75 mm, -1 * (palm / 2 +1 mm)]]) }
  fingers = cut(finger_plan, depth: 15 mm)
  foot_edge = chamfer(edges(hand.bottom, hand.sides), 1.6 mm)
'''+fr())
w('head',head('Head','#ffc400',6,15,0.24,1)+'''  param width = 68 mm in 66..70 mm "Width"
  param depth = 66 mm in 60..70 mm "Depth"
  param head_h = 42 mm in 36..48 mm "Height"

  sketch plan on xy { outline = rect(width, depth, corner: 16 mm) }
  block = extrude(plan, head_h)

  // Ears slope at 45 degrees on all sides, so they print without supports
  sketch ear_r on block.right { ear = rect(24 mm, 24 mm, center: [0, 21 mm], corner: 5 mm) }
  ear_right = extrude(ear_r, 3 mm, draft: 45 deg)
  sketch ear_l on block.left { ear = rect(24 mm, 24 mm, center: [0, 21 mm], corner: 5 mm) }
  ear_left = extrude(ear_l, 3 mm, draft: 45 deg)
'''+SOCK+'''
  // Eyes, nose and smile are sunk in, so there is nothing to pull off
  sketch face_plan on block.front {
    eyes = circle(d: 13 mm, center: [-13 mm, 28 mm]) + circle(d: 13 mm, center: [13 mm, 28 mm])
    nose = circle(d: 5 mm, center: [0, 20.5 mm])
    smile = stroke([-12 mm, 14 mm], arc([12 mm, 14 mm], through: [0, 8.5 mm]), width: 3.4 mm)
  }
  face = cut(face_plan, depth: 2.4 mm)
  face_edge = chamfer(edges(face.walls, block.front, convex), 0.6 mm)
  crown = fillet(edges(block.top, block.sides), 6 mm)
  foot_edge = chamfer(edges(block.bottom, block.sides), 1.6 mm)
'''+fr())
open('main.asm.txt','w',encoding='utf-8',newline='\n').write('''partdown 3
assembly "Build-a-robot" {
  // Ten pieces: feet, legs, body, arms, hands and head. Each one clicks in, and the round joints turn
  use body = part("body.part")
  use legs = part("leg.part", copies: 2)
  use feet = part("foot.part", copies: 2)
  use arms = part("arm.part", copies: 2)
  use hands = part("hand.part", copies: 2)
  use head = part("head.part")

  frame hips = place(origin: [0, 0, feet.foot_h + legs.leg_h], z: [0, 0, 1], x: [1, 0, 0])
  joint stand = fixed(hips, body.base, same_way: true)
  // Legs and feet turn outward. Turned inward, the toes meet
  joint leg_right = cylindrical(body.hip_r, legs[0].shoulder, same_way: true, limit: 0..60 deg, limit_z: -30..0 mm)
  joint leg_left = cylindrical(body.hip_l, legs[1].shoulder, same_way: true, limit: -60..0 deg, limit_z: -30..0 mm)
  joint foot_right = cylindrical(legs[0].underside, feet[0].shoulder, same_way: true, limit: 0..90 deg, limit_z: -30..0 mm)
  joint foot_left = cylindrical(legs[1].underside, feet[1].shoulder, same_way: true, limit: -90..0 deg, limit_z: -30..0 mm)
  // Arms drop into their slots from above
  joint arm_right = prismatic(body.arm_r, arms[0].underside, same_way: true, limit: 0..46 mm, at: 0 mm)
  joint arm_left = prismatic(body.arm_l, arms[1].underside, same_way: true, limit: 0..46 mm, at: 0 mm)
  // Hands and head turn all the way round
  joint hand_right = cylindrical(arms[0].shoulder, hands[0].underside, same_way: true, limit: -180..180 deg, limit_z: 0..40 mm)
  joint hand_left = cylindrical(arms[1].shoulder, hands[1].underside, same_way: true, limit: -180..180 deg, limit_z: 0..40 mm)
  joint turn_head = cylindrical(body.shoulder, head.underside, same_way: true, limit: -180..180 deg, limit_z: 0..60 mm)
  // Pulling a piece straight off makes its spring overlap for about 2 mm. That is the click
}
''')
