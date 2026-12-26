# SPDX-FileCopyrightText: 2026 Juan (maxiplux)
# SPDX-License-Identifier: MIT
import sys,os,shutil,subprocess,re,glob
from concurrent.futures import ThreadPoolExecutor as P
W,cad,R=sys.argv[1:4]; T="f01 f02 f03 f04 f05 f06 f07 f08 f09 f10 p1 p2 p3 p4 p5 p6 p7 p8 p9 q1 q2 q3 q4".split(); T=os.environ.get("TESTS"," ".join(T)).split(); V=[(0,0,0)]
def one(a):
    v,t=a; d=f"{R}/w{v[0]}i{v[1]}-{t}"; os.makedirs(d+'/all'); os.makedirs(d+'/p')
    for f in glob.glob(W+'/p4/*'):
        if re.search(r'\.(part|asm)\.txt$|design\.json$|manifest\.txt$|printer\.txt$',f):
            s=open(f,encoding='utf-8').read(); open(d+'/p/'+os.path.basename(f),'w',encoding='utf-8',newline='\n').write(s)
    subprocess.run([sys.executable,W+'/fall4/mk.py',d+'/all'],check=True); shutil.copy(f'{d}/all/{t}.test.txt',d+'/p/')
    o=subprocess.run([os.environ['SH'],cad,d+'/p','--test',t,'--minutes','3'],stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,encoding='utf-8').stdout
    f=re.search(r'Safety factor ([\d.]+)',o); m=re.search(r'moves at (?:most|least) ([\d.]+)',o)
    return v,t,(f and f[1],m and m[1]) if f else o[-300:]
with P(4) as p: res=list(p.map(one,[(v,t) for v in V for t in T]))
print('test  '+'  '.join(f'w{v[0]} i{v[1]}'.ljust(14) for v in V))
for t in T: print(t.ljust(5),'  '.join(str(next(r[2] for r in res if r[0]==v and r[1]==t)).ljust(14) for v in V))
