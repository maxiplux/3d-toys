# SPDX-FileCopyrightText: 2026 Juan (maxiplux)
# SPDX-License-Identifier: MIT
# Try it scenes. mk4.py OUT.json DISC_MM  : clicks are stood in for by hidden attraction, tuned to the pull-off force of the fit simulation
import json,math,os,sys
D=float(os.environ.get("D",12)); DA=float(os.environ.get("DA",14)); GR=os.environ.get("GR","N35")
H=os.environ.get("HIT","body,0,-35,60,0,10,0,0.1").split(",")
box=lambda x,y,z,cx=0,cy=0,cz=0,**k: {"box":[f"{x} mm",f"{y} mm",f"{z} mm"],"at":[f"{cx} mm",f"{cy} mm",f"{cz} mm"],**k}
cyl=lambda d,z0,z1,x=0,y=0: {"cylinder":[f"{d} mm",f"{z1-z0} mm"],"at":[f"{x} mm",f"{y} mm",f"{(z0+z1)/2} mm"]}
def peg(z): return {"lathe":[[0,0],["17.2 mm",0],["17.2 mm","7.4 mm"],["16 mm","9.7 mm"],["11 mm","14.7 mm"],[0,"14.7 mm"]],"at":[0,0,f"{z} mm"]}
def ring(cx=0,cy=0,ro=29.4,h=8,ri=17.6):
    out=[]
    for k in range(8):
        a=math.radians(45*k); m=(ro+ri)/2
        out.append(box(round(ro-ri,2),14.6,h,round(cx+m*math.cos(a),3),round(cy+m*math.sin(a),3),h/2,turn=[0,0,f"{45*k} deg"]))
    return out
AX=87.5
body=[box(118,76,14,0,0,27),box(78,76,40,0,0,54,round='1.5 mm')]+ring(30.3,8)+ring(-30.3,8)
for s in(1,-1):
    for y in(1,-1): body+=[box(20,17.4,40,s*49,y*29.3,54,round='2 mm'),box(6.1,3,38,s*55.95,y*19.5,53,round='1.4 mm')]
body.append(peg(74))
leg=ring()+[cyl(60,15,36),peg(36)]
foot=[cyl(60,0,18),box(60,28,18,0,-14,9),cyl(60,0,18,0,-28),peg(18)]
arm=[cyl(60,0,40),box(34,34,40,-17,0,20,round='3 mm'),{"prism":[["-48 mm","3 mm"],["-48 mm","40 mm"],["-35.6 mm","40 mm"],["-35.6 mm","1.5 mm"],["-46.5 mm","1.5 mm"]],"width":"39.6 mm"},peg(40)]
hand=ring()+[box(44,30,26,0,0,29)]
head=ring(ro=32.5)+[box(68,66,27,0,0,28.5)]
G=lambda z,x=0:{"kind":"claw","at":[f"{x} mm",0,f"{z} mm"],"from":[0,0,1]}
WIDE={"from":["20 deg","11 deg"],"at":[0,"40 mm","200 mm"],"span":"950 mm"}
props,mag={},{}
def m(n,on,x,y,z,shape):
    props[n]={"on":on,"at":[f"{x} mm",f"{y} mm",f"{z} mm"],"shapes":[{**shape,"ghost":True}],"mass":"0.01 g"}
    mag[n]={"grade":GR,"north":[0,0,1]}
def joint(n,low,h,up,x=0,y=0,z=0): q={"cylinder":[f"{D} mm","4 mm"]}; m(n+"_a",low,0,0,h+12.7,q); m(n+"_b",up,x,y,z+18.2,q)   # 1.5 mm apart when seated
for i,s in((0,1),(1,-1)):
    joint(f"click_foot{i}",f"feet[{i}]",18,f"legs[{i}]"); joint(f"click_leg{i}",f"legs[{i}]",36,"body",s*30.3,8)
    joint(f"click_hand{i}",f"arms[{i}]",40,f"hands[{i}]")
    q={"box":["9 mm",f"{DA} mm","4 mm"]}; m(f"click_arm{i}_a",f"arms[{i}]",-33.5,0,2.2,q); m(f"click_arm{i}_b","body",s*(AX-33.5),0,30.7,q)
joint("click_neck","body",74,"head")
kid={"kid":{"model":"boy","size":0.65,"at":[0,"290 mm",0],"facing":"-90 deg","pose":"crouch"}}
both={"kid":{"model":"boy","size":0.65,"at":["-400 mm","150 mm",0],"facing":"0 deg","pose":"crouch"},"other":{"model":"girl","size":0.65,"at":[0,"-330 mm",0],"facing":"90 deg","pose":"crouch"}}
d={"title":"Try it","about":"Click it together, then another child hits it. Each click is simulated as a pull of 14 N","show":"world","format":"4.156","physics":8,"result":"simulated","place":"playroom",
 "design":{"loose":["legs","feet","arms","hands","head"],"standIns":{"body":body,"legs":leg,"feet":foot,"arms":arm,"hands":hand,"head":head}},
 "props":props,"magnets":mag,"actors":kid,"grips":{"head":G(32),"body":G(70),"arms":G(46),"hands":G(32),"legs":G(42),"feet":G(24)},
 "camera":{"from":["24 deg","9 deg"],"at":[0,0,"92 mm"],"span":"460 mm"}}
def c(t,p,to,hand="hand_l",btn=None,dur=1.3,by="kid",**k):
    s={"t":f"{t} s","for":f"{dur} s","carry":p,"to":[x if isinstance(x,str) and not x[-1].isdigit() else f"{x} mm" for x in to],"by":by+"."+hand,"lift":"40 mm",**k}
    if btn: s["button"]=btn
    return s
at=lambda n,x,y,z:[n,f"{x} mm",f"{y} mm",f"{z} mm"]
hold=lambda t,dur,btn=None: c(t,"body",[0,0,54.3],"hand_r",btn,dur,lift="0 mm")
off=[hold(.4,8.2,"Take it apart"),{"t":"0.6 s","for":"1.2 s","camera":WIDE},
 c(.8,"head",[0,-170,1.5]),c(2.4,"hands[0]",[180,-100,1.5]),c(4.0,"hands[1]",[-180,-100,1.5]),c(5.6,"arms[0]",[195,20,1.5],lift="75 mm"),c(7.2,"arms[1]",[-195,20,1.5],lift="75 mm")]
press=lambda t,p,to: c(t,p,to,dur=.6,lift="0 mm")
on=[hold(9.4,11.8,"Build it"),c(9.6,"arms[0]",at("body",AX,0,78),lift="30 mm"),press(11.0,"arms[0]",at("body",AX,0,34)),c(11.8,"arms[1]",at("body",-AX,0,78),lift="30 mm"),press(13.2,"arms[1]",at("body",-AX,0,34)),
 c(14.0,"hands[0]",at("arms[0]",0,0,57)),press(15.4,"hands[0]",at("arms[0]",0,0,40)),c(16.2,"hands[1]",at("arms[1]",0,0,57)),press(17.6,"hands[1]",at("arms[1]",0,0,40)),c(18.4,"head",at("body",0,0,91)),press(19.8,"head",at("body",0,0,74))]
tw=lambda t,p,to,deg,h,btn=None: c(t,p,to,h,btn,1.2,lift="0 mm",turn=[0,0,f"{deg} deg"])
turn=[c(.3,"body",[0,0,54],"hand_r","Turn the hands",5.2,lift="0 mm"),{"t":"0.2 s","for":"1 s","camera":{**WIDE,"span":"620 mm","at":[0,0,"130 mm"]}},tw(.6,"hands[0]",at("arms[0]",0,0,40.2),90,"hand_l"),tw(2.2,"hands[1]",at("arms[1]",0,0,40.2),-90,"hand_l"),tw(3.8,"head",at("body",0,0,74.2),35,"hand_l")]
whole=["head on body","hands on arms","arms on body","legs on body","feet on legs and the floor"]
far={"from":["78 deg","14 deg"],"at":[0,"40 mm","150 mm"],"span":"1150 mm"}
hit={"t":"0.6 s","for":f"{H[7]} s","push":[H[0]]+[f"{v} mm" for v in H[1:4]],"force":[f"{v} N" for v in H[4:7]],"by":"other.hand_r","button":"Hit it"}
carry=[c(5.9,"head",[0,-120,175],"hand_l","Carry it by the head",1.6,lift="0 mm"),c(7.5,"head",[0,0,128.3],"hand_l",None,1.9,lift="0 mm")]
Y=os.environ.get("UPY","150"); up=[c(3.0,"body",[0,float(Y),float(os.environ.get("UPZ","60"))],"hand_l","Stand it up again",2.2,lift=os.environ.get("LIFT","60")+" mm",turn=[0,0,0]),c(5.3,"body",[0,float(Y),54],"hand_l",None,.8,lift="0 mm")]
d["scenes"]=[
 {"title":"Build it","duration":"22 s","expect":whole+["design stays upright"],"inputs":["body.arm_fit <= 0.8 mm"],"steps":off+on},
 {"title":"Turn it and carry it","duration":"10.5 s","expect":whole+["design stays upright"],"inputs":[],"steps":turn+carry},
 {"title":"Another child hits it","duration":"7 s","expect":whole,"inputs":[],"actors":both,"camera":far,"steps":[hit]+(up if not os.environ.get("NOUP") else [])}]
json.dump(d,open(sys.argv[1],'w'),indent=1)
