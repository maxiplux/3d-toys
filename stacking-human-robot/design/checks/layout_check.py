# SPDX-FileCopyrightText: 2026 Juan (maxiplux)
# SPDX-License-Identifier: MIT
# layout_check.py LAYOUT.json : gap between every two parts on a plate, from their real outlines (rot applied)
import json,struct,sys,os,math
l=json.load(open(sys.argv[1])); D=os.path.dirname(os.path.abspath(sys.argv[1]))
def hull(p):
    p=sorted(set(p)); 
    def h(q):
        o=[]
        for a in q:
            while len(o)>1 and (o[-1][0]-o[-2][0])*(a[1]-o[-2][1])-(o[-1][1]-o[-2][1])*(a[0]-o[-2][0])<=0: o.pop()
            o.append(a)
        return o[:-1]
    return h(p)+h(p[::-1])
def seg(p,a,b):
    dx,dy=b[0]-a[0],b[1]-a[1]; t=max(0,min(1,((p[0]-a[0])*dx+(p[1]-a[1])*dy)/((dx*dx+dy*dy) or 1))); return math.hypot(p[0]-a[0]-t*dx,p[1]-a[1]-t*dy)
def inside(p,H): return all((H[(i+1)%len(H)][0]-H[i][0])*(p[1]-H[i][1])-(H[(i+1)%len(H)][1]-H[i][1])*(p[0]-H[i][0])>=0 for i in range(len(H)))
P=[]
for o in l['objects']:
    for p in o['parts']:
        b=open(os.path.join(D,p['stl']),'rb').read(); n=struct.unpack_from('<I',b,80)[0]
        v=[struct.unpack_from('<2f',b,84+50*i+12+12*k) for i in range(n) for k in range(3)]
        x=[a[0] for a in v]; y=[a[1] for a in v]; cx,cy=(min(x)+max(x))/2,(min(y)+max(y))/2; c,s=[(1,0),(0,1),(-1,0),(0,-1)][p.get('rot',0)//90%4]
        P.append((o['plate'],p['name'],hull([(round((a[0]-cx)*c-(a[1]-cy)*s+p['at'][0],2),round((a[0]-cx)*s+(a[1]-cy)*c+p['at'][1],2)) for a in v])))
bad=0
for i,(k,n,H) in enumerate(P):
    xs=[a[0] for a in H]; ys=[a[1] for a in H]; print(f"plate {k} {n}: x {min(xs):.1f}..{max(xs):.1f} y {min(ys):.1f}..{max(ys):.1f}")
    for k2,m,G in P[i+1:]:
        if k2!=k: continue
        g=0 if any(inside(p,G) for p in H) or any(inside(p,H) for p in G) else min([seg(p,G[j],G[(j+1)%len(G)]) for p in H for j in range(len(G))]+[seg(p,H[j],H[(j+1)%len(H)]) for p in G for j in range(len(H))])
        if g<8: print('   ',n,'-',m,f'gap {g:.1f} mm','OVERLAP' if g==0 else ''); bad|=g<2
print('FAIL' if bad else 'PASS: no parts closer than 2 mm')
