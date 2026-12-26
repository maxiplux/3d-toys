import json,math,sys
mm=lambda a:[f"{x} mm" for x in a]
def T(f,title,body,clamps,forces,target,inputs=[],down=[0,0,0]):
    json.dump({"title":title,"format":"4.0","body":body,"target":target,"down":down,"duration":0,"inputs":inputs,"clamps":clamps,"forces":forces},open(sys.argv[1]+f'/{f}.test.txt','w'),indent=1)
def C(n,*p): return [{"name":n,"faces":[mm(x) for x in p]}]
def hit(p,n,F=1000):
    l=math.hypot(*n); return [{"name":"Hit","spot":mm(p),"force":[f"{x/l*F:.1f} N" for x in n]}]
def F(n,face,v): return [{"name":n,"faces":[mm(face)],"force":v,"supports":False}]
K="20 kg * gravity"
T('f01','Body corner','body',C("Back",[0,32,40]),hit([47.4,-28.4,5],[-.6,.6,.5]),1)
T('f02','Neck edge','body',C("Bottom",[0,-26,0]),hit([13,0,84],[-.7,0,-.7]),1)
T('f03','Leg rim','legs[0]',C("Peg",[17,0,45]),hit([24.6,0,3],[-.7,0,.7]),1)
T('f04','Leg peg','legs[0]',C("Rim",[22,0,0]),hit([13,0,52],[-.7,0,-.7]),1)
T('f05','Toe','feet[0]',C("Peg",[17,0,21]),hit([0,-40.8,6],[0,.9,.4]),1)
T('f06','Arm hook','arms[0]',C("Outer side",[24.97,0,20]),hit([-33.6,18.5,20],[.8,-.6,0]),1)
T('f07','Arm peg','arms[0]',C("Bottom",[0,0,0]),hit([13,0,50],[-.7,0,-.7]),1)
T('f08','Fingertips','hands[0]',C("Rim",[22,0,0]),hit([4,0,36],[0,0,-1]),1)
T('f09','Hand rim','hands[0]',C("Palm",[4,-15,32]),hit([24.6,0,3],[-.7,0,.7]),1)
T('f10','Head edge','head',C("Underside",[29,0,0]),hit([0,-31.2,40.2],[0,.7,-.7]),1)
T('p1','Arm pulled out','arms[0]',C("Hook",[-30.34,18.5,20],[-30.34,-18.5,20]),F("Pull",[24.97,0,20],["150 N",0,0]),2,["150 N"])
T('p2','Leaning on an arm','arms[0]',C("Hook",[-30.34,18.5,20],[-30.34,-18.5,20]),[{"name":"Child","spot":mm([4,0,54]),"force":[0,0,"-"+K]}],2,[K])
T('p3','Neck pushed','body',C("Bottom",[0,-26,0]),F("Push",[17,0,77],["-"+K,0,0]),2,[K])
T('p4','Leg levered','legs[0]',C("Peg",[17,0,45]),[{"name":"Foot","spot":mm([24.9,0,10]),"force":["-"+K,0,0]}],2,[K])
T('p5','Foot peg pushed','feet[0]',C("Sole",[0,0,0]),F("Push",[17,0,21],["-"+K,0,0]),2,[K])
