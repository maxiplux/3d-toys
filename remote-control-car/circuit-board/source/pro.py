# SPDX-FileCopyrightText: 2026 Juan (maxiplux)
# SPDX-License-Identifier: MIT
import json,sys
f="/home/claude/pcb/toy_car_board/toy_car_board.kicad_pro"
def c(n,w,v=.7,d=.35):return {"bus_width":12,"clearance":.2,"diff_pair_gap":.25,"diff_pair_via_gap":.25,"diff_pair_width":.2,"line_style":0,"microvia_diameter":.3,"microvia_drill":.1,"name":n,"pcb_color":"rgba(0, 0, 0, 0.000)","schematic_color":"rgba(0, 0, 0, 0.000)","track_width":w,"via_diameter":v,"via_drill":d,"wire_width":6}
j=json.load(open(f))
j["net_settings"]={"classes":[c("Default",.3),c("Motor",.5,.8,.4),c("Power",.8,.8,.4)],"meta":{"version":3},"net_colors":None,"netclass_assignments":None,
"netclass_patterns":[{"netclass":"Motor","pattern":"/M??"},{"netclass":"Motor","pattern":"/SENSE_?"},{"netclass":"Power","pattern":"/+6V"},{"netclass":"Power","pattern":"/BAT_IN"},{"netclass":"Power","pattern":"/FUSED"},{"netclass":"Power","pattern":"/SW_OUT"}]}
json.dump(j,open(f,"w"),indent=2)
