# SPDX-FileCopyrightText: 2026 Juan (maxiplux)
# SPDX-License-Identifier: MIT
import pcbnew as p,sys
import re
def imp(b):
    t=open("/tmp/car.ses").read();t=t[t.index("network_out"):]
    tok=re.findall(r'"[^"]*"|[()]|[^\s()"]+',t);U=p.FromMM(1e-4)  # 0.1 um units
    have={(x.GetStart().x,x.GetStart().y,x.GetEnd().x,x.GetEnd().y) for x in b.GetTracks()}
    vias={(round(x.GetPosition().x/5e4),round(x.GetPosition().y/5e4)) for x in b.GetTracks() if x.GetClass()=="PCB_VIA"}
    net=None;i=0;n=[0,0]
    while i<len(tok):
        if tok[i]=="(" and tok[i+1]=="net": net=b.FindNet(tok[i+2].strip('"'));assert net,tok[i+2]
        if tok[i]=="path" and tok[i-1]=="(":
            l=b.GetLayerID(tok[i+1]);w=int(float(tok[i+2])*U);j=i+3;c=[]
            while tok[j]!=")":c.append(float(tok[j]));j+=1
            P=[p.VECTOR2I(round(c[k]*U),round(-c[k+1]*U)) for k in range(0,len(c),2)]
            for a,z in zip(P,P[1:]):
                if (a.x,a.y,z.x,z.y) in have: continue
                if (z-a).EuclideanNorm()<p.FromMM(.1): continue   # router crumbs; the DRC below proves nothing is lost
                q=p.PCB_TRACK(b);q.SetStart(a);q.SetEnd(z);q.SetWidth(w);q.SetLayer(l);q.SetNet(net);b.Add(q);n[0]+=1
        if tok[i]=="via" and tok[i-1]=="(":
            m=re.search(r'_(\d+):(\d+)_um',tok[i+1]);x,y=round(float(tok[i+2])*U),round(-float(tok[i+3])*U)
            if (round(x/5e4),round(y/5e4)) not in vias:
                q=p.PCB_VIA(b);q.SetPosition(p.VECTOR2I(x,y));q.SetWidth(int(m[1])*1000);q.SetDrill(int(m[2])*1000);q.SetNet(net);b.Add(q);n[1]+=1
        i+=1
    print("tracks,vias",n)
f="/home/claude/pcb/toy_car_board/toy_car_board.kicad_pcb"
b=p.LoadBoard(f)
if sys.argv[1]=="dsn": print(p.ExportSpecctraDSN(b,"/tmp/car.dsn"))
elif sys.argv[1]=="ses":
    imp(b);p.ZONE_FILLER(b).Fill(b.Zones());p.SaveBoard(f,b)
if sys.argv[1] in("ses","drc"):
    p.WriteDRCReport(b,"/tmp/drc.rpt",p.EDA_UNITS_MILLIMETRES,True)
