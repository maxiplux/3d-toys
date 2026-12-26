// SPDX-FileCopyrightText: 2026 Juan (maxiplux)
// SPDX-License-Identifier: MIT
import fs from "fs";const [,,src,dst]=process.argv;fs.rmSync(dst,{recursive:true,force:true});fs.cpSync(src,dst,{recursive:true});
for(const f of fs.readdirSync(dst))if(/tab|tables|stress|\.test/.test(f))fs.rmSync(dst+"/"+f);
const mm=a=>a.map(x=>x+" mm");const N=(n,F)=>{const l=Math.hypot(...n);return n.map(x=>(x/l*F).toFixed(1)+" N")};
const T=(name,body,clamps,p,n,F)=>fs.writeFileSync(dst+"/"+name+".test.txt",JSON.stringify({title:name,format:"4.0",body,target:1,down:[0,0,0],duration:0,inputs:[],clamps,forces:[{name:"Golpe",spot:mm(p),force:N(n,F)}]}));
const post=[{name:"Poste",faces:[mm([19,0,50]),mm([-19,0,50])]}];
T("base","chassis",post,[15.3,-83.3,11.5],[-.17,.93,.33],1000);
T("carro","body",[{name:"Poste",faces:[mm([0,-28.75,52]),mm([0,28.75,52])]}],[23.5,-82.7,46],[-.27,.96,-.04],1000);
T("techo","cabin",[{name:"Apoyo",faces:[mm([0,40.3,64])]}],[16.8,25.2,108],[-.22,-.35,-.91],1000);
const s=[{name:"Ranura",faces:[mm([12,0,28])],between:{z:["25 mm","30 mm"]}}];
T("rueda","right_wheels[0]",s,[3.2,26.8,11],[-.1,-.99,0],500);
T("rueda_esq","right_wheels[0]",s,[24.6,7.5,5.5],[-.82,-.25,.52],1000);
