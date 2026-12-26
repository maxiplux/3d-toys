# SPDX-FileCopyrightText: 2026 Juan (maxiplux)
# SPDX-License-Identifier: MIT
cd /home/claude/pcb; F=fab; rm -rf $F; mkdir -p $F/gerbers; B=toy_car_board/toy_car_board.kicad_pcb
kicad-cli pcb export gerbers -o $F/gerbers/ --layers F.Cu,B.Cu,F.Paste,B.Paste,F.SilkS,B.SilkS,F.Mask,B.Mask,Edge.Cuts --subtract-soldermask $B >/dev/null
kicad-cli pcb export drill -o $F/gerbers/ --format excellon --excellon-separate-th $B >/dev/null
(cd $F/gerbers && python3 -m zipfile -c ../toy_car_board_gerbers.zip *)
/usr/bin/python3 - <<'P'
import sys,csv;sys.path.insert(0,"/home/claude/pcb")
import pcbnew as p
from parts import PARTS
b=p.LoadBoard("/home/claude/pcb/toy_car_board/toy_car_board.kicad_pcb")
ROT=(("HTSSOP",270),("SOIC",270),("CP_Elec",180))
g={}
with open("/home/claude/pcb/fab/toy_car_board_CPL.csv","w",newline="") as f:
    w=csv.writer(f);w.writerow(["Designator","Mid X","Mid Y","Layer","Rotation"])
    for q in sorted(b.GetFootprints(),key=lambda q:q.GetReference()):
        r=q.GetReference();v=PARTS[r];bb=[x.GetPosition() for x in q.Pads()]
        cx=(min(a.x for a in bb)+max(a.x for a in bb))/2e6-100;cy=(min(a.y for a in bb)+max(a.y for a in bb))/2e6-60
        off=next((o for k,o in ROT if k in v[2]),0)
        w.writerow([r,f"{cx+100:.3f}mm",f"{-(cy+60):.3f}mm","Top",round((q.GetOrientationDegrees()+off)%360)])
        g.setdefault((v[1],v[2].split(":")[1],v[3],v[4]),[]).append(r)
with open("/home/claude/pcb/fab/toy_car_board_BOM.csv","w",newline="") as f:
    w=csv.writer(f);w.writerow(["Comment","Designator","Footprint","LCSC Part #","Manufacturer part","Quantity"])
    for (v,fp,l,m),r in g.items():w.writerow([v,",".join(r),fp,l,m,len(r)])
P
ls -la $F $F/gerbers | awk '{print $5,$9}'; cat $F/*BOM.csv $F/*CPL.csv
