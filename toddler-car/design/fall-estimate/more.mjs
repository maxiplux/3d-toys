// SPDX-FileCopyrightText: 2026 Juan (maxiplux)
// SPDX-License-Identifier: MIT
import fs from "fs";const dst="sim2/project";const mm=a=>a.map(x=>x+" mm");
const T=(name,body,clamps,f)=>fs.writeFileSync(dst+"/"+name+".test.txt",JSON.stringify({title:name,format:"4.0",body,target:1,down:[0,0,0],duration:0,inputs:[],clamps,forces:[{name:"Golpe",...f}]}));
T("estribo","chassis",[{name:"Poste",faces:[mm([19,0,50]),mm([-19,0,50])]}],{faces:[mm([45,0,25])],force:["-200 N","0 N","1000 N"]});
T("punta","body",[{name:"Poste",faces:[mm([0,-28.75,52]),mm([0,28.75,52])]}],{spot:mm([36.2,-75.4,55]),force:["-600 N","700 N","-300 N"]});
