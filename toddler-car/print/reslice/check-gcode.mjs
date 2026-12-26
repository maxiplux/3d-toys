// SPDX-FileCopyrightText: 2026 Juan (maxiplux)
// SPDX-License-Identifier: MIT
import fs from 'fs';
for (const p of [1,2]){
 const L=fs.readFileSync(process.argv[2]+`/p${p}.gcode`,'utf8').split('\n');
 let x=0,y=0,z=0,obj=null,rel=false; const S={}; const ev=[]; let firstDone=false,order=[];
 let post=[];
 L.forEach((l,i)=>{
  if(/^M83/.test(l))rel=true;
  let m=l.match(/^; start printing object, unique label id: (\d+)/); if(m){obj=m[1]; if(!order.includes(obj)){order.push(obj);ev.push([i+1,'start obj '+obj,x,y,z]);}}
  if(/^; stop printing object/.test(l))obj=null;
  if(/^(T\d|M620 S|M621 S|G28|G29)/.test(l))ev.push([i+1,l.trim(),x,y,z]);
  m=l.match(/^G([0-3])\s(.*)/); if(!m)return;
  const g=k=>{const r=m[2].split(';')[0].match(new RegExp(k+'(-?[\\d.]+)'));return r?+r[1]:null};
  const X=g('X'),Y=g('Y'),Z=g('Z'),E=g('E'); if(X!==null)x=X;if(Y!==null)y=Y;if(Z!==null)z=Z;
  if(obj&&E>0&&(X!==null||Y!==null)){const s=S[obj]??={x0:1e9,x1:-1e9,y0:1e9,y1:-1e9,z0:1e9,z1:-1e9,first:i+1};s.x0=Math.min(s.x0,x);s.x1=Math.max(s.x1,x);s.y0=Math.min(s.y0,y);s.y1=Math.max(s.y1,y);s.z0=Math.min(s.z0,z);s.z1=Math.max(s.z1,z);s.last=i+1}
  if(order.length>1)post.push([i+1,x,y,z]);
 });
 console.log('PLATE',p,order,JSON.stringify(S));
 console.log(ev.map(e=>e.join(' ')).join('\n').slice(0,3000));
 const a=S[order[0]]; 
 // lowest z by y band after first object finished
 const bands={}; for(const [i,X,Y,Z] of post){ if(i<a.last)continue; const b=Math.floor(Y/10)*10; if(!(b in bands)||Z<bands[b][0])bands[b]=[Z,i,X]; }
 console.log('lowest nozzle z per y band after first object (first obj top',a.z1,'needs z>',(a.z1-32.5).toFixed(1),'if rod over it)'); console.log(JSON.stringify(bands));
}
