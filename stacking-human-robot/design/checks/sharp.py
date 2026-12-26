# SPDX-FileCopyrightText: 2026 Juan (maxiplux)
# SPDX-License-Identifier: MIT
# Convex edges whose material angle is 100 degrees or less, from the exported meshes. Edges on the print bed are included
import struct,math,sys,collections
def go(f):
    b=open(f,'rb').read(); k=struct.unpack_from('<I',b,80)[0]; T=[]
    for i in range(k):
        t=struct.unpack_from('<9f',b,84+50*i+12); v=[tuple(round(c,3) for c in t[j:j+3]) for j in(0,3,6)]
        a=[v[1][m]-v[0][m] for m in range(3)]; c=[v[2][m]-v[0][m] for m in range(3)]
        n=(a[1]*c[2]-a[2]*c[1],a[2]*c[0]-a[0]*c[2],a[0]*c[1]-a[1]*c[0]); l=math.hypot(*n)
        if l>1e-6: T.append((v,tuple(q/l for q in n)))
    E=collections.defaultdict(list)
    for v,n in T:
        for i in range(3): E[tuple(sorted((v[i],v[(i+1)%3])))].append((n,v[(i+2)%3]))
    out=collections.defaultdict(lambda:[0,[],999])
    for (p,q),s in E.items():
        if len(s)!=2: continue
        (n1,o1),(n2,o2)=s; d=sum(x*y for x,y in zip(n1,n2)); ang=180-math.degrees(math.acos(max(-1,min(1,d))))
        if sum(n1[m]*(o2[m]-p[m]) for m in range(3))<-1e-4 and ang<=100:
            m=[(p[i]+q[i])/2 for i in range(3)]; key=tuple(round(c/12) for c in m); L=math.dist(p,q); o=out[key]; o[0]+=L; o[1]=[round(c,1) for c in m]; o[2]=min(o[2],round(ang))
    return sorted(((round(o[0],1),o[2],o[1]) for o in out.values() if o[0]>3),reverse=True)
for n in('body','legs','feet','arms','hands','head'):
    r=go(f'{sys.argv[1]}/{n}.stl'); print(n,'sharp length',round(sum(x[0] for x in r)),r[:8])
