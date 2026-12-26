# SPDX-FileCopyrightText: 2026 Juan (maxiplux)
# SPDX-License-Identifier: MIT
"""Builds the folder to send to the board company. Run with /usr/bin/python3 after fab.sh."""
import sys,os,csv,shutil,zipfile,math
sys.path.insert(0,"/home/claude/pcb")
import pcbnew as p
from parts import PARTS
OUT=sys.argv[1]; HERE="/home/claude/pcb"; A=f"{OUT}/1-PLACA-subir-a-PCBWay"; C=f"{OUT}/2-PLAN-B-solo-si-usas-JLCPCB"
os.makedirs(A,exist_ok=True); os.makedirs(C,exist_ok=True)
b=p.LoadBoard(f"{HERE}/toy_car_board/toy_car_board.kicad_pcb")
D={ # description, manufacturer, type, note
"C1":("Aluminium electrolytic capacitor 470uF 16V 20%, SMD 8x10.5mm","Rubycon","SMD","POLARISED: + mark on board"),
"C2":("Ceramic capacitor 10uF 25V X5R 10%","Samsung","SMD",""),
"C3":("Ceramic capacitor 100nF 50V X7R 10%","YAGEO","SMD",""),
"C4":("Ceramic capacitor 10nF 50V X7R 10%","Fenghua","SMD",""),
"C5":("Ceramic capacitor 2.2uF 16V X5R 10%","Samsung","SMD",""),
"D1":("LED green 0603","Hubei KENTO","SMD","POLARISED: cathode (-) = pad 1, on the RIGHT in the drawing"),
"F1":("Resettable fuse (PPTC) 2A hold 16V","RUILON","SMD",""),
"J1":("2-way push-in terminal, 2.5mm pitch, horizontal","Phoenix Contact","THT","Wire entry faces the board edge. DigiKey 277-2079-1-ND"),
"J5":("Pin socket 1x19, 2.54mm, straight, 8.5mm high","kinghelm","THT","Must stand perfectly upright"),
"J6":("Pin socket 2x19, 2.54mm, straight, 8.5mm high","Hong Cheng","THT","Must stand perfectly upright"),
"Q1":("P-channel MOSFET, reverse-battery protection","AOS (Alpha & Omega)","SMD","Pin 1 as in drawing"),
"R1":("Resistor 0.2 ohm 1% 1/4W","UNI-ROYAL","SMD","Motor current limit: value matters"),
"R3":("Resistor 10k 1%","UNI-ROYAL","SMD",""),"R4":("Resistor 100k 1%","UNI-ROYAL","SMD",""),"R5":("Resistor 1k 1%","UNI-ROYAL","SMD",""),
"U1":("Dual H-bridge motor driver, exposed pad","Texas Instruments","SMD","Pin 1 as in drawing. Solder the exposed pad"),}
PK={"C1":"SMD D8xL10.5mm","C2":"0805","F1":"1812","J1":"PTH 2.5mm","J5":"PTH 2.54mm","J6":"PTH 2.54mm","Q1":"SOIC-8","R1":"1206","U1":"HTSSOP-16-EP"}
g={}
for r,v in PARTS.items(): g.setdefault((v[3],v[4].replace("Phoenix ","")),[]).append(r)
rows=[(sorted(r),l,m) for (l,m),r in g.items()]; rows.sort(key=lambda x:x[0][0])
assert sum(len(r) for r,_,_ in rows)==len(PARTS)==20
# ---- Excel files
import openpyxl
from openpyxl.styles import Font,PatternFill,Alignment
def book(path,title,head,data,w):
    wb=openpyxl.Workbook();s=wb.active;s.title=title;s.append(head)
    for c in s[1]: c.font=Font(bold=True);c.fill=PatternFill("solid",fgColor="DDE6F0");c.alignment=Alignment(wrap_text=True,vertical="center")
    for d in data: s.append(d)
    for i,x in enumerate(w): s.column_dimensions["ABCDEFGHIJKL"[i]].width=x
    s.freeze_panes="A2";wb.save(path)
bom=[]
for i,(r,l,m) in enumerate(rows,1):
    d=D[r[0]];bom.append([i,len(r),", ".join(r),m,d[0],PK.get(r[0],"0603"),d[2],d[1],m,f"LCSC {l}",d[3]])
book(f"{A}/2_BOM.xlsx","BOM",["Line #","Qty per board","Reference designator","Part number","Description","Package","Type","Manufacturer","Manufacturer part number","Distributor part number","Notes"],bom,[7,10,20,24,50,17,8,22,26,18,50])
cen=[]
for q in sorted(b.GetFootprints(),key=lambda q:q.GetReference()):
    if D[next(r[0] for r,_,_ in rows if q.GetReference() in r)][2]!="SMD": continue
    x=q.GetPosition();cen.append([q.GetReference(),round(x.x/1e6,3),round(-x.y/1e6,3),round(q.GetOrientationDegrees()%360),"Top"])
assert len(cen)==14
book(f"{A}/3_Centroid.xlsx","Centroid",["Designator","X (mm)","Y (mm)","Rotation (deg)","Side"],cen,[13,12,12,15,8])
shutil.copy(f"{HERE}/fab/toy_car_board_gerbers.zip",f"{A}/1_Gerbers.zip")
# ---- plan B
shutil.copy(f"{HERE}/fab/toy_car_board_gerbers.zip",f"{C}/1_Gerbers.zip")
with open(f"{C}/2_BOM.csv","w",newline="") as f:
    w=csv.writer(f);w.writerow(["Comment","Designator","Footprint","JLCPCB Part #"])
    for r,l,m in rows: w.writerow([m,",".join(r),PK.get(r[0],"0603"),l])
shutil.copy(f"{HERE}/fab/toy_car_board_CPL.csv",f"{C}/3_CPL.csv")
# ---- assembly drawing
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter
from reportlab.lib.colors import HexColor as H
W,HH=letter; c=canvas.Canvas(f"{A}/4_Assembly_drawing_and_test.pdf",pagesize=letter);c.setTitle("Toy car board rev A - assembly drawing and test")
S=6.35; X0=(W-52*S)/2; Y0=HH-84
bb=b.GetBoardEdgesBoundingBox();ox,oy=bb.GetX()/1e6+.05,bb.GetY()/1e6+.05
P=lambda v:(X0+(v.x/1e6-ox)*S,Y0-(v.y/1e6-oy)*S)
c.setFont("Helvetica-Bold",15);c.drawString(40,HH-40,"Toy car board, rev A: assembly drawing, TOP side")
c.setFont("Helvetica",9);c.drawString(40,HH-55,"All 20 parts are on the top side. Red = pin 1 or polarity mark. Bottom side: no parts.")
def shapes(items,col,wd,fill=False):
    c.setStrokeColor(H(col));c.setLineWidth(wd)
    for d in items:
        if d.GetClass() not in("PCB_SHAPE","MGRAPHIC","FP_SHAPE"): continue
        t=d.GetShape()
        if t==p.SHAPE_T_SEGMENT: c.line(*P(d.GetStart()),*P(d.GetEnd()))
        elif t==p.SHAPE_T_CIRCLE: c.circle(*P(d.GetCenter()),d.GetRadius()/1e6*S)
        elif t==p.SHAPE_T_POLY:
            o=d.GetPolyShape().Outline(0);pts=[P(o.CPoint(i)) for i in range(o.PointCount())];z=c.beginPath();z.moveTo(*pts[0]);[z.lineTo(*k) for k in pts[1:]];z.close();c.drawPath(z)
        elif t==p.SHAPE_T_RECT:
            for k in range(4):
                e=d.GetRectCorners();c.line(*P(e[k]),*P(e[(k+1)%4]))
        elif t==p.SHAPE_T_ARC:
            q=d.GetCenter();r=d.GetRadius();a,m,e=d.GetStart(),d.GetArcMid(),d.GetEnd()
            pts=[P(a),P(m),P(e)];c.line(*pts[0],*pts[1]);c.line(*pts[1],*pts[2])
shapes([d for d in b.GetDrawings() if d.GetLayer()==p.Edge_Cuts],"#111111",1.6)
red=H("#C62828")
for q in b.GetFootprints():
    r=q.GetReference()
    c.setFillColor(H("#E3C27A"))
    for a in q.Pads():
        z=a.GetBoundingBox();x,y=P(p.VECTOR2I(z.GetX(),z.GetY()+z.GetHeight()))
        if r=="U1" and a.GetNumber() in("17",""): continue
        c.rect(x,y,z.GetWidth()/1e6*S,z.GetHeight()/1e6*S,stroke=0,fill=1)
    shapes([d for d in q.GraphicalItems() if d.GetLayer()==p.F_Fab],"#1F3A5F",.9)
    c.setFillColor(red)
    for a in q.Pads():
        if a.GetNumber()=="1":
            x,y=P(a.GetPosition())
            if r[0] in "UQJ": c.circle(x,y,2.6,stroke=0,fill=1)
            if r=="C1": c.setFont("Helvetica-Bold",13);c.drawCentredString(x+15,y-4,"+")
            if r=="D1": c.setFont("Helvetica-Bold",13);c.drawCentredString(x+9,y-4,"–")
            if r=="J1": c.setFont("Helvetica-Bold",12);c.drawCentredString(x,Y0-9,"+")
        if r=="J1" and a.GetNumber()=="2":
            x,y=P(a.GetPosition());c.setFont("Helvetica-Bold",12);c.drawCentredString(x,Y0-9,"–")
    bx=[P(a.GetPosition()) for a in q.Pads()];x=sum(i[0] for i in bx)/len(bx);y=sum(i[1] for i in bx)/len(bx)
    dx,dy,al={"C1":(-2,-3,1),"R1":(11,-3,0),"R2":(-10,-20,1),"R3":(8,-3,0),"R4":(0,-19,1),"C3":(2,13,1),"C4":(-3,-21,1),"C5":(2,-13,1),"C2":(-2,-14,1),"D1":(-13,-3,2),"R5":(-13,-3,2),"F1":(0,-3,1),"J5":(16,-90,0),"J6":(-22,-90,2)}.get(r,(0,-3,1))
    if r=="C4": dx,dy=-13,-3;al=2
    if r=="C5": dx,dy=0,-14;al=1
    if r=="R2": dx,dy=0,18;al=1
    if r[0]=="J" and r not in("J5","J6"): dy=-6
    c.setFillColor(H("#111111"));c.setFont("Helvetica-Bold",9 if r[0] in"JUQCF" else 8)
    [c.drawString,c.drawCentredString,c.drawRightString][al](x+dx,y+dy,r)
c.setFillColor(H("#444444"));c.setFont("Helvetica",8.5)
for t,xx in(("BATTERY",8.5),("SWITCH",21),("MOTOR L",34),("MOTOR R",46.5)): c.drawCentredString(X0+xx*S,Y0+5,t)
c.setFont("Helvetica",10)
for i,t in enumerate(("ESP32 module:","NOT supplied, do not fit.","Leave J5 and J6 empty.")): c.drawCentredString(X0+28.4*S,Y0-(47+2.3*i)*S,t)
yy=Y0-82*S-20;c.setFillColor(H("#111111"));c.setFont("Helvetica",9)
for t in("J1 to J4: the round wire openings face the top board edge in this view, the orange levers face up.",
 "U1, Q1: red dot = pin 1.   C1: red + = positive side.   D1: red – = cathode (connected to GND).",
 "J5, J6: push fully down and keep upright. A module plugs into both, so they must be parallel. Do not shorten or leave out pins."):
    c.drawString(40,yy,t);yy-=12.5
c.showPage()
c.setFont("Helvetica-Bold",15);c.drawString(40,HH-46,"Assembly notes and power test");y=HH-72
def para(t,bold=False,ind=0):
    global y
    from reportlab.pdfbase.pdfmetrics import stringWidth as sw
    f,z=("Helvetica-Bold",11.5) if bold else ("Helvetica",10);c.setFont(f,z);line=""
    if bold: y-=8
    for w in t.split():
        if sw(line+" "+w,f,z)>W-80-ind: c.drawString(40+ind,y,line);y-=13.5;line=w
        else: line=(line+" "+w).strip()
    c.drawString(40+ind,y,line);y-=16
para("Assembly",True)
for t in("Lead-free (RoHS) board finish and lead-free solder, please. The board goes into a toy.",
"No substitutions for U1, Q1, F1, R1, R2, J1–J4 without written approval. Same-value, same-size, same-or-higher-voltage equivalents are fine for C2–C5, R3–R5.",
"U1 has an exposed pad underneath. It must be soldered to the board.",
"Trim the through-hole leads on the bottom to 2 mm or less.",
"Please send photos of the first assembled board before shipping."): para("•  "+t,ind=0)
para("Power test (please run on every assembled board)",True)
for i,t in enumerate(("Nothing plugged into J5 or J6. Nothing in J3 or J4. Put a short wire link between the two holes of J2 (SWITCH).",
"With no power, measure between 5V (J5 pin 1, red dot, +) and GND (J5 pin 6, –). Wait 10 seconds. It must not be a short: more than 500 ohm.",
"Reverse-battery check first. Bench supply at 6.0 V, current limit 0.1 A, connected BACKWARDS: supply – to J1 +, supply + to J1 –. D1 must stay dark, and the current must stay below 5 mA. Switch the supply off.",
"Normal check. Set the current limit to 0.5 A and connect it the right way: supply + to J1 +, supply – to J1 –. D1 lights green. J5 pin 1 to J5 pin 6 reads 5.8 to 6.1 V. The current settles below 20 mA.",
"Remove the wire link and the supply."),1): para(f"{i}.  {t}")
para("PASS: all steps as described.  FAIL: do not ship the board; send a photo and the reading.")
para("What it should look like",True)
im=f"{HERE}/ref.png"
if os.path.exists(im):
    ih=min(y-50,300);c.drawImage(im,40,y-ih,height=ih,width=ih*IMG[0]/IMG[1]) if (IMG:=__import__("PIL.Image",fromlist=["x"]).open(im).size) else 0
c.setFont("Helvetica",8);c.drawString(40,34,"Computer image, for orientation only. If it differs from the Gerbers or the BOM, the Gerbers and the BOM win.")
c.save()
