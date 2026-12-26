# SPDX-FileCopyrightText: 2026 Juan (maxiplux)
# SPDX-License-Identifier: MIT
import sys;sys.path.insert(0,"/home/claude/pcb")
import pcbnew as p, xml.etree.ElementTree as E, os
from parts import PARTS
mm=p.FromMM; V=lambda x,y:p.VECTOR2I(mm(x),mm(y)); OX,OY=100,60   # sheet offset
FP="/usr/share/kicad/footprints/"
W,H=55,82
out="/home/claude/pcb/toy_car_board/toy_car_board.kicad_pcb"
b=p.NewBoard(out)
ds=b.GetDesignSettings()
ds.m_TrackMinWidth=mm(.2);ds.m_MinClearance=mm(.2);ds.m_ViasMinSize=mm(.6);ds.m_MinThroughDrill=mm(.3);ds.m_CopperEdgeClearance=mm(.4);ds.m_ViasMinAnnularWidth=mm(.13);ds.m_HoleToHoleMin=mm(.5)
ds.SetBoardThickness(mm(1.6))
nets={}
for v in PARTS.values():
    for n in v[5].values():
        if n and n not in nets:
            ni=p.NETINFO_ITEM(b,"/"+n);b.Add(ni);nets[n]=ni
ns=ds.m_NetSettings
def cls(name,tw,cl,vd,vh,names):
    c=p.NETCLASS(name);c.SetTrackWidth(mm(tw));c.SetClearance(mm(cl));c.SetViaDiameter(mm(vd));c.SetViaDrill(mm(vh))
    if name=="Default": ns.m_DefaultNetClass=c
    else:
        ns.m_NetClasses[name]=c
        for n in names: ns.m_NetClassPatternAssignments.append((name,n)) if hasattr(ns,"m_NetClassPatternAssignments") else None
d=ns.m_DefaultNetClass;d.SetTrackWidth(mm(.3));d.SetClearance(mm(.2));d.SetViaDiameter(mm(.7));d.SetViaDrill(mm(.35))
PL={ # ref:(x,y,rot,part-centre?)
"J1":(9.75,6.0,180),"J2":(22.25,6.0,180),"J3":(35.25,6.0,180),"J4":(47.75,6.0,180),
"F1":(13.2,17.5,0),"Q1":(21.6,18.0,90),"R3":(24.4,23.9,270),"U1":(30,19.6,270),"R2":(25.6,17.3,270),"R1":(35.6,18.0,270),
"C1":(47.6,22.4,270),"C4":(28.9,25.4,0),"C2":(28.2,27.5,180),"C5":(32.0,25.4,0),"C3":(37.2,22.4,270),"R4":(34.9,22.6,90),
"R5":(48.6,33.6,0),"D1":(48.6,36.2,180),
"J5":(40.2,25.5,0),"J6":(17.34,25.5,0)}
UN={("U1","8"):"~{FAULT}"}
for ref,(ls,val,fp,lcsc,mpn,pn) in PARTS.items():
    lib,name=fp.split(":");f=p.FootprintLoad(FP+lib+".pretty",name)
    f.SetFPID(p.LIB_ID(lib,name));f.SetReference(ref);f.SetValue(val)
    f.SetProperty("LCSC",lcsc);f.SetProperty("MPN",mpn)
    b.Add(f);x,y,r=PL[ref];f.SetPosition(V(OX+x,OY+y));f.SetOrientationDegrees(r)
    for pad in f.Pads():
        n=pn.get(pad.GetNumber())
        if n: pad.SetNet(nets[n])
        elif pad.GetNumber():   # name the unused pads as the schematic does, so KiCad's own comparison is clean
            u=f"unconnected-({ref}-{UN.get((ref,pad.GetNumber()),'Pin_'+pad.GetNumber())}-Pad{pad.GetNumber()})"
            ni=p.NETINFO_ITEM(b,u);b.Add(ni);pad.SetNet(ni)
    f.Reference().SetTextSize(V(.8,.8));f.Reference().SetTextThickness(mm(.13))
    f.Value().SetVisible(False)
    if ref[0]=="J": f.Reference().SetVisible(False)
    elif ref not in("U1","F1","C1"): f.Reference().SetLayer(p.F_Fab)
# outline
def seg(x1,y1,x2,y2,l=p.Edge_Cuts,w=.1):
    s=p.PCB_SHAPE(b);s.SetShape(p.SHAPE_T_SEGMENT);s.SetStart(V(OX+x1,OY+y1));s.SetEnd(V(OX+x2,OY+y2));s.SetLayer(l);s.SetWidth(mm(w));b.Add(s)
def arc(a,m,c):
    s=p.PCB_SHAPE(b);s.SetShape(p.SHAPE_T_ARC);s.SetArcGeometry(V(OX+a[0],OY+a[1]),V(OX+m[0],OY+m[1]),V(OX+c[0],OY+c[1]));s.SetLayer(p.Edge_Cuts);s.SetWidth(mm(.1));b.Add(s)
R=3;k=R*(1-2**-.5);A,B=1.5,53.5   # 52 mm wide, so the clips clear the sloping body
seg(A+R,0,B-R,0);seg(B,R,B,H-R);seg(B-R,H,A+R,H);seg(A,H-R,A,R)
arc((A,R),(A+k,k),(A+R,0));arc((B-R,0),(B-k,k),(B,R));arc((B,H-R),(B-k,H-k),(B-R,H));arc((A+R,H),(A+k,H-k),(A,H-R))
def poly(z,pts):
    o=z.Outline();o.NewOutline()
    for x,y in pts:o.Append(mm(OX+x),mm(OY+y))
def zone(net,layer,pts,pri=0,cl=.25,solid=False):
    z=p.ZONE(b);z.SetLayer(layer);z.SetNet(nets[net]);poly(z,pts);z.SetAssignedPriority(pri);z.SetLocalClearance(mm(cl));z.SetMinThickness(mm(.25));z.SetThermalReliefGap(mm(.3));z.SetThermalReliefSpokeWidth(mm(.6))
    if solid:z.SetPadConnection(p.ZONE_CONNECTION_FULL)
    z.SetIslandRemovalMode(p.ISLAND_REMOVAL_MODE_ALWAYS);b.Add(z);return z
GY=66   # ground pour stops here: no copper under the ESP32 antenna
for l in(p.F_Cu,p.B_Cu): zone("GND",l,[(A+.5,.5),(B-.5,.5),(B-.5,GY),(A+.5,GY)])
def text(s,x,y,sz=1,l=p.F_SilkS,th=None,rot=0,j=None):
    t=p.PCB_TEXT(b);t.SetText(s);t.SetPosition(V(OX+x,OY+y));t.SetTextSize(V(sz,sz));t.SetTextThickness(mm(th or sz*.16));t.SetLayer(l);t.SetTextAngleDegrees(rot)
    if l==p.B_SilkS:t.SetMirrored(True)
    if j is not None:t.SetHorizJustify(j)
    b.Add(t)
via=lambda x,y,n:(lambda v:(v.SetPosition(V(OX+x,OY+y)),v.SetWidth(mm(.6)),v.SetDrill(mm(.3)),v.SetNet(nets[n]),b.Add(v)))(p.PCB_VIA(b))
exec(open("/home/claude/pcb/extra.py").read())
p.SaveBoard(out,b)
print("saved")
