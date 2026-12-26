import json,math,sys
box=lambda x,y,z,cx=0,cy=0,cz=0,**k: {"box":[f"{x} mm",f"{y} mm",f"{z} mm"],"at":[f"{cx} mm",f"{cy} mm",f"{cz} mm"],**k}
cyl=lambda d,z0,z1,x=0,y=0: {"cylinder":[f"{d} mm",f"{z1-z0} mm"],"at":[f"{x} mm",f"{y} mm",f"{(z0+z1)/2} mm"]}
def peg(z): return {"lathe":[[0,0],["17 mm",0],["17 mm","6 mm"],["9 mm","14 mm"],[0,"14 mm"]],"at":[0,0,f"{z} mm"]}
def ring(cx=0,cy=0,ro=24.5,h=10,ri=17.7):
    out=[]
    for k in range(8):
        a=math.radians(45*k); m=(ro+ri)/2
        out.append(box(round(ro-ri,2),14.6,h,round(cx+m*math.cos(a),3),round(cy+m*math.sin(a),3),h/2,turn=[0,0,f"{45*k} deg"]))
    return out
body=[box(102,64,14,0,0,27),box(80,64,40,0,0,54,round='1.5 mm')]+ring(25.3,5)+ring(-25.3,5)
for s in(1,-1):
    for y in(1,-1): body+=[box(11,11,40,s*45.5,y*26.5,54,round='2 mm'),box(5,3,38,s*48.5,y*19.5,53,round='1.4 mm')]
body.append(peg(74))
leg=ring()+[cyl(50,15,42),peg(42)]
foot=[cyl(50,0,18),box(50,16,18,0,-8,9),cyl(50,0,18,0,-16),peg(18)]
arm=[cyl(50,0,40),box(30,34,40,-15,0,20,round='3 mm'),{"prism":[["-33.5 mm","3 mm"],["-33.5 mm","40 mm"],["-31.9 mm","40 mm"],["-31.9 mm","2 mm"],["-32.4 mm","0 mm"]],"width":"39.6 mm"},peg(40)]
hand=ring()+[box(40,30,21,0,0,25.5)]
head=ring(ro=30)+[box(66,64,27,0,0,28.5)]
G=lambda z,x=0:{"kind":"claw","at":[f"{x} mm",0,f"{z} mm"],"from":[0,0,1]}
WIDE={"from":["20 deg","11 deg"],"at":[0,"40 mm","200 mm"],"span":"950 mm"}
kid={"kid":{"model":"boy","size":0.65,"at":[0,"260 mm",0],"facing":"-90 deg","pose":"crouch"}}
d={"title":"Try it","about":"A toddler builds the robot and turns its hands and feet","show":"world","format":"4.156","physics":8,"result":"simulated","place":"playroom",
 "design":{"loose":["legs","feet","arms","hands","head"],"standIns":{"body":body,"legs":leg,"feet":foot,"arms":arm,"hands":hand,"head":head}},
 "actors":kid,"grips":{"head":G(32),"body":G(80),"arms":G(46),"hands":G(26),"legs":G(48),"feet":G(24)},
 "camera":{"from":["24 deg","9 deg"],"at":[0,0,"92 mm"],"span":"460 mm"}}
def c(t,p,to,hand="hand_l",btn=None,dur=1.3,**k):
    s={"t":f"{t} s","for":f"{dur} s","carry":p,"to":[x if isinstance(x,str) and not x[-1].isdigit() else f"{x} mm" for x in to],"by":"kid."+hand,"lift":"40 mm",**k}
    if btn: s["button"]=btn
    return s
at=lambda n,x,y,z:[n,f"{x} mm",f"{y} mm",f"{z} mm"]
off=[c(.6,"head",[0,-150,1.5],btn="Take it apart"),{"t":"0.6 s","for":"1.2 s","camera":WIDE},
 c(2.2,"hands[0]",[170,-90,1.5]),c(3.8,"hands[1]",[-170,-90,1.5],"hand_r"),c(5.4,"arms[0]",[180,20,1.5],lift="75 mm"),c(7.0,"arms[1]",[-180,20,1.5],"hand_r",lift="75 mm")]
on=[c(9.0,"arms[0]",at("body",74.5,0,35.5),btn="Build it",lift="75 mm"),c(10.6,"arms[1]",at("body",-74.5,0,35.5),"hand_r",lift="75 mm"),c(12.2,"hands[0]",at("arms[0]",0,0,41.5)),c(13.8,"hands[1]",at("arms[1]",0,0,41.5),"hand_r"),c(15.4,"head",at("body",0,0,75.5))]
tw=lambda t,p,to,deg,h,btn=None: c(t,p,to,h,btn,1.2,lift="0 mm",turn=[0,0,f"{deg} deg"])
turn=[{"t":"0.2 s","for":"1 s","camera":{**WIDE,"span":"620 mm","at":[0,0,"130 mm"]}},tw(.6,"hands[0]",at("arms[0]",0,0,40.3),90,"hand_l","Turn the hands"),tw(2.2,"hands[1]",at("arms[1]",0,0,40.3),-90,"hand_r"),tw(3.8,"head",at("body",0,0,74.3),35,"hand_l","Turn the head")]
d["scenes"]=[
 {"title":"Build it","duration":"18.5 s","expect":["head on body","design stays upright"],"inputs":["body.arm_fit <= 1.3 mm","peg.fit <= 1.1 mm"],"steps":off+on},
 {"title":"Turn it","duration":"6 s","expect":["head on body","design stays upright"],"inputs":[],"steps":turn},
 {"title":"Knock it over","duration":"3 s","expect":["design tips"],"inputs":[],"camera":{"from":["35 deg","16 deg"],"at":[0,"-150 mm","120 mm"],"span":"1300 mm"},"steps":[{"t":"0.6 s","for":"0.4 s","push":["body",0,"31 mm","60 mm"],"force":[0,sys.argv[2],0],"by":"kid.hand_r","button":"Knock it over"}]}]
json.dump(d,open(sys.argv[1],'w'),indent=1)
