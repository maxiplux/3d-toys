# SPDX-FileCopyrightText: 2026 Juan (maxiplux)
# SPDX-License-Identifier: MIT
import json,math,sys
mm=lambda a:[f"{x} mm" for x in a]
def T(f,title,body,clamps,forces,target,inputs=[],down=[0,0,0]):
    json.dump({"title":title,"format":"4.0","body":body,"target":target,"down":down,"duration":0,"inputs":inputs,"clamps":clamps,"forces":forces},open(sys.argv[1]+f'/{f}.test.txt','w'),indent=1)
def C(n,*p): return [{"name":n,"faces":[mm(x) for x in p]}]
def hit(p,n,F=1000):
    l=math.hypot(*n); return [{"name":"Hit","spot":mm(p),"force":[f"{x/l*F:.1f} N" for x in n]}]
def F(n,face,v): return [{"name":n,"faces":[mm(face)],"force":v,"supports":False}]
K="20 kg * gravity"
T('f01','Body corner','body',C("Back",[0,38,40]),hit([55.4,-34.4,5],[-.6,.6,.5]),1)
T('f02','Neck edge','body',C("Bottom",[0,-28,0]),hit([13.5,0,86.2],[-.7,0,-.7]),1)
T('f03','Leg rim','legs[0]',C("Peg",[17,0,43.8]),hit([29.9,0,3],[-.7,0,.7]),1)
T('f04','Leg peg','legs[0]',C("Rim",[15.5,15.5,0]),hit([13.5,0,48.2],[-.7,0,-.7]),1)
T('f05','Toe','feet[0]',C("Peg",[17,0,25.8]),hit([0,-57.8,6],[0,.9,.4]),1)
T('f06','Arm hook','arms[0]',C("Outer side",[29.97,0,20]),hit([-47.2,19.2,20],[.8,-.6,0]),1)
T('f07','Arm peg','arms[0]',C("Bottom",[0,0,0]),hit([13.5,0,52.2],[-.7,0,-.7]),1)
T('f08','Fingertips','hands[0]',C("Rim",[15.5,15.5,0]),hit([4,0,42],[0,0,-1]),1)
T('f09','Hand rim','hands[0]',C("Palm",[4,-15,38]),hit([29.9,0,3],[-.7,0,.7]),1)
T('f10','Head edge','head',C("Underside",[30,0,0]),hit([0,-31.2,40.2],[0,.7,-.7]),1)
T('p1','Arm pulled out','arms[0]',C("Hook",[-35,18.5,20],[-35,-18.5,20]),F("Pull",[29.97,0,20],["150 N",0,0]),2,["150 N"])
T('p2','Leaning on an arm','arms[0]',C("Hook",[-35,18.5,20],[-35,-18.5,20]),[{"name":"Child","spot":mm([4,0,54.7]),"force":[0,0,"-"+K]}],2,[K])
T('p3','Neck pushed','body',C("Bottom",[0,-28,0]),F("Push",[17,0,81.8],["-"+K,0,0]),2,[K])
T('p4','Leg levered','legs[0]',C("Peg",[17,0,43.8]),[{"name":"Foot","spot":mm([29.9,0,10]),"force":["-"+K,0,0]}],2,[K])
T('p5','Foot peg pushed','feet[0]',C("Sole",[0,0,0]),F("Push",[17,0,25.8],["-"+K,0,0]),2,[K])

r=17.32
def P(deg,rad,z): return mm([round(rad*math.cos(math.radians(deg)),2),round(rad*math.sin(math.radians(deg)),2),z])
def V(deg,n): return [f"{round(n*math.cos(math.radians(deg)),1)} N",f"{round(n*math.sin(math.radians(deg)),1)} N",0]
LC=C("Side",[0,29.9,8],[0,29.9,28])
T('p6','Socket wall pried','legs[0]',LC,[{"name":"Pry","spot":P(-17,r,2.4),"force":V(163,90)}],1,["90 N"])
T('p7','Click spring pulled','legs[0]',LC,[{"name":"Pull","spot":P(-15,16.58,6),"force":[0,0,"-90 N"]}],1,["90 N"])
T('p8','Arm wall pried','arms[0]',C("Outer side",[29.97,0,20]),[{"name":"Pry","spot":mm([-48,-11,3]),"force":["-90 N",0,0]}],1,["90 N"])
T('p9','Peg levered in its socket','legs[0]',LC,[{"name":"Peg","spot":P(-50,r,3),"force":V(-50,90)}],1,["90 N"])

# The walls over the spring pockets, hit where a dropped piece lands on them
H,R=59,30; q=math.radians(-42)
def E(t): return [f"{-300*math.cos(q):.1f} N",f"{-300*math.sin(q):.1f} N",0]
T('q1','Arm hook edge hit','arms[0]',C("Outer side",[29.97,0,20],[0,0,55.6]),[{"name":"Hit","spot":mm([-48,0,3]),"force":["300 N",0,0]}],1,["300 N"])
T('q2','Hand rim hit','hands[0]',C("Palms",[-3.7,15,30],[-3.7,-15,30],[0,0,42]),[{"name":"Hit","spot":mm([round(R*math.cos(q),2),round(R*math.sin(q),2),3]),"force":E(0)}],1,["300 N"])
T('q3','Leg rim hit','legs[0]',C("Top",[0,0,51.6],[21,0,36]),[{"name":"Hit","spot":mm([round(R*math.cos(q),2),round(R*math.sin(q),2),3]),"force":E(0)}],1,["300 N"])
T('q4','Body back edge hit','body',C("Front",[30,-38,20]),[{"name":"Hit","spot":mm([-40.6,38,4]),"force":[0,"-300 N",0]}],1,["300 N"])
