# SPDX-FileCopyrightText: 2026 Juan (maxiplux)
# SPDX-License-Identifier: MIT
import pcbnew as p,subprocess,xml.etree.ElementTree as E,collections
d="/home/claude/pcb/toy_car_board/toy_car_board"
subprocess.run(["kicad-cli","sch","export","netlist","-o","/tmp/net.xml","--format","kicadxml",d+".kicad_sch"],stdout=subprocess.DEVNULL)
S={};cnt=collections.Counter()
for n in E.parse("/tmp/net.xml").getroot().iter("net"):
    for k in n.iter("node"):
        S[(k.get("ref"),k.get("pin"))]="" if n.get("name").startswith("unconnected") else n.get("name");cnt[n.get("name")]+=1
B={(f.GetReference(),q.GetNumber()):"" if q.GetNetname().startswith("unconnected") else q.GetNetname() for f in p.LoadBoard(d+".kicad_pcb").GetFootprints() for q in f.Pads() if q.GetNumber()}
print("schematic pins",len(S),"board pins",len(B),"mismatch",[(k,S.get(k),B.get(k)) for k in set(S)|set(B) if S.get(k)!=B.get(k)])
print("single-pin nets",[n for n,c in cnt.items() if c<2 and not n.startswith("unconnected")])
