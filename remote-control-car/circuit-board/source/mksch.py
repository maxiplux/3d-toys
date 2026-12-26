# SPDX-FileCopyrightText: 2026 Juan (maxiplux)
# SPDX-License-Identifier: MIT
import re,uuid
from parts import PARTS
S="/usr/share/kicad/symbols/"
def block(txt,start):
    d=0;q=False;i=start
    while True:
        c=txt[i]
        if c=='"' and txt[i-1]!='\\': q=not q
        if not q:
            if c=='(':d+=1
            if c==')':
                d-=1
                if d==0:return txt[start:i+1]
        i+=1
cache={}
def sym(lib,name):
    t=cache.setdefault(lib,open(S+lib+".kicad_sym").read())
    b=block(t,t.index(f'(symbol "{name}"'))
    m=re.search(r'\(extends "([^"]+)"\)',b)
    if m:
        p=m.group(1);pb=block(t,t.index(f'(symbol "{p}"'))
        b=pb.replace(f'"{p}_',f'"{name}_').replace(f'(symbol "{p}"',f'(symbol "{name}"')
    return b
def pins(b):
    out={}
    for m in re.finditer(r'\(pin (\w+) \w+ \(at ([-\d.]+) ([-\d.]+) (\d+)\)',b):
        pb=block(b,m.start());out[re.search(r'\(number "([^"]+)"',pb).group(1)]=(float(m[2]),float(m[3]),int(m[4]))
    return out
U=lambda:str(uuid.uuid4())
ROOT="6d2b9c3e-2f7f-4a55-9d2a-7c1f0e9a1b11"
pos={"J1":(45.72,45.72),"F1":(76.2,40.64),"J2":(101.6,45.72),"Q1":(127,45.72),"R3":(114.3,60.96),
"C1":(152.4,45.72),"C2":(170.18,45.72),"C3":(187.96,45.72),"R5":(208.28,45.72),"D1":(231.14,45.72),
"U1":(76.2,106.68),"R1":(114.3,106.68),"R2":(127,106.68),"C4":(139.7,106.68),"C5":(157.48,106.68),"R4":(175.26,106.68),
"J3":(45.72,152.4),"J4":(76.2,152.4),"J5":(200.66,114.3),"J6":(243.84,114.3)}
libs={};body=[];
F='(effects (font (size 1.27 1.27))%s)'
def label(n,x,y,a):
    j={0:"left",90:"left",180:"right",270:"right"}[a]
    body.append(f'(label "{n}" (at {x:.2f} {y:.2f} {a}) (effects (font (size 1.27 1.27)) (justify {j} bottom)) (uuid {U()}))')
def flag(net,x,y):
    n="#FLG0%d"%(len([1 for b in body if "PWR_FLAG" in b])+1)
    libs["power:PWR_FLAG"]=sym("power","PWR_FLAG").replace('(symbol "PWR_FLAG"','(symbol "power:PWR_FLAG"',1)
    body.append(f'(symbol (lib_id "power:PWR_FLAG") (at {x} {y} 0) (unit 1) (in_bom yes) (on_board yes) (dnp no) (uuid {U()}) (property "Reference" "{n}" (at {x} {y-3} 0) {F%" hide"}) (property "Value" "PWR_FLAG" (at {x} {y-5} 0) {F%""}) (property "Footprint" "" (at {x} {y} 0) {F%" hide"}) (property "Datasheet" "" (at {x} {y} 0) {F%" hide"}) (pin "1" (uuid {U()})) (instances (project "toy_car_board" (path "/{ROOT}" (reference "{n}") (unit 1)))))')
    label(net,x,y,270)
for ref,(ls,val,fp,lcsc,mpn,nets) in PARTS.items():
    lib,name=ls.split(":");b=sym(lib,name);P=pins(b)
    assert set(P)==set(nets),(ref,set(P)^set(nets))
    libs[ls]=b.replace(f'(symbol "{name}"',f'(symbol "{ls}"',1)
    x,y=pos[ref];tall=max(abs(p[1]) for p in P.values())
    ry=y-tall-(6 if ref in("U1","J5","J6") else 1.5)
    tx=x+3 if ref[0] in "RCF" else x
    if ref[0] in "RCF": ry=y-1
    j=' (justify left)' if ref[0] in "RCF" else ''
    props=f'(property "Reference" "{ref}" (at {tx} {ry} 0) {F%j}) (property "Value" "{val}" (at {tx} {ry+2.2} 0) {F%j}) (property "Footprint" "{fp}" (at {x} {y} 0) {F%" hide"}) (property "Datasheet" "" (at {x} {y} 0) {F%" hide"}) (property "LCSC" "{lcsc}" (at {x} {y} 0) {F%" hide"}) (property "MPN" "{mpn}" (at {x} {y} 0) {F%" hide"})'
    if ref[0]=="J" or ref=="U1": props=props.replace(f'(at {tx} {ry+2.2} 0)',f'(at {tx} {ry-2.2} 0)')
    ps=" ".join(f'(pin "{n}" (uuid {U()}))' for n in P)
    body.append(f'(symbol (lib_id "{ls}") (at {x} {y} 0) (unit 1) (in_bom yes) (on_board yes) (dnp no) (uuid {U()}) {props} {ps} (instances (project "toy_car_board" (path "/{ROOT}" (reference "{ref}") (unit 1)))))')
    seen={}
    for n,(px,py,a) in P.items():
        ax,ay=x+px,y-py;net=nets[n]
        if net is None: body.append(f'(no_connect (at {ax:.2f} {ay:.2f}) (uuid {U()}))');continue
        if (ax,ay) in seen: continue
        seen[(ax,ay)]=1
        la={0:180,180:0,270:90,90:270}[a]
        dx,dy={0:(2.54,0),180:(-2.54,0),90:(0,-2.54),270:(0,2.54)}[la]
        body.append(f'(wire (pts (xy {ax:.2f} {ay:.2f}) (xy {ax+dx:.2f} {ay+dy:.2f})) (stroke (width 0) (type default)) (uuid {U()}))')
        label(net,ax+dx,ay+dy,la)
for i,n in enumerate(["GND","+6V","BAT_IN","VINT"]): flag(n,45.72+i*20.32,71.12)
def text(s,x,y,z=2.5): body.append(f'(text "{s}" (at {x} {y} 0) (effects (font (size {z} {z}) bold) (justify left bottom)) (uuid {U()}))')
text("POWER: battery, fuse, switch, reverse-battery protection",38,28);text("MOTOR DRIVER: about 1 A limit per motor (0.2 V / 0.2 ohm)",38,78);text("MOTORS",38,142)
text("ESP32 SOCKETS (USB end = pin 1, toward the car's nose)",176,76,2)
text("J6 has two rows so narrow (22.86 mm) and wide (25.4 mm) boards both fit",176,80,1.6)
sch=f'(kicad_sch (version 20230121) (generator eeschema) (uuid {ROOT}) (paper "A4") (title_block (title "Bluetooth toy car board") (rev "A"))\n(lib_symbols\n'+"\n".join(libs.values())+')\n'+"\n".join(body)+'\n(sheet_instances (path "/" (page "1"))))\n'
open("toy_car_board/toy_car_board.kicad_sch","w").write(sch)
