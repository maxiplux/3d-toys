// SPDX-FileCopyrightText: 2026 Juan (maxiplux)
// SPDX-License-Identifier: MIT
import fs from "fs";import {execFileSync} from "child_process";
// usage: node mk.mjs out.3mf spec.json
const [,,out,specf]=process.argv;const spec=JSON.parse(fs.readFileSync(specf,"utf8"));
function stl(f){const b=fs.readFileSync(f);const n=b.readUInt32LE(80);const V=[],T=[],m=new Map();let mn=[1e9,1e9,1e9],mx=[-1e9,-1e9,-1e9];
 for(let i=0;i<n;i++){const t=[];for(let k=0;k<3;k++){const o=84+i*50+12+k*12;const p=[0,4,8].map(d=>b.readFloatLE(o+d));p.forEach((v,a)=>{mn[a]=Math.min(mn[a],v);mx[a]=Math.max(mx[a],v)});const key=p.map(v=>v.toFixed(5)).join();let id=m.get(key);if(id===undefined){id=V.length;m.set(key,id);V.push(p)}t.push(id)}if(t[0]!=t[1]&&t[1]!=t[2]&&t[0]!=t[2])T.push(t)}return{V,T,mn,mx}}
let res="",build="",cfg="",id=1,plates={},inst=0;
for(const o of spec.objects){const parts=[];for(const p of o.parts){const s=stl(p.stl);const c=[(s.mn[0]+s.mx[0])/2,(s.mn[1]+s.mx[1])/2];const r=p.rot?1:0;const pid=id++;console.log(p.name,(s.mx[0]-s.mn[0]).toFixed(1),(s.mx[1]-s.mn[1]).toFixed(1),(s.mx[2]-s.mn[2]).toFixed(1));
  const X=s.V.map(v=>{let x=v[0]-c[0],y=v[1]-c[1];if(r)[x,y]=[-y,x];return[x+p.at[0],y+p.at[1],v[2]-s.mn[2]]});
  res+=`<object id="${pid}" type="model"><mesh><vertices>${X.map(v=>`<vertex x="${v[0].toFixed(4)}" y="${v[1].toFixed(4)}" z="${v[2].toFixed(4)}"/>`).join("")}</vertices><triangles>${s.T.map(t=>`<triangle v1="${t[0]}" v2="${t[1]}" v3="${t[2]}"/>`).join("")}</triangles></mesh></object>\n`;parts.push([pid,p.name])}
 const oid=id++;res+=`<object id="${oid}" type="model"><components>${parts.map(p=>`<component objectid="${p[0]}" transform="1 0 0 0 1 0 0 0 1 0 0 0"/>`).join("")}</components></object>\n`;
 const col=(o.plate-1)%2,row=Math.floor((o.plate-1)/2);const dx=col*256*1.2,dy=-row*256*1.2;
 build+=`<item objectid="${oid}" transform="1 0 0 0 1 0 0 0 1 ${dx} ${dy} 0" printable="1"/>\n`;
 cfg+=`<object id="${oid}"><metadata key="name" value="${o.name}"/><metadata key="extruder" value="${o.slot}"/>${Object.entries(o.set).map(([k,v])=>`<metadata key="${k}" value="${v}"/>`).join("")}${parts.map(p=>`<part id="${p[0]}" subtype="normal_part"><metadata key="name" value="${p[1]}"/><metadata key="matrix" value="1 0 0 0 0 1 0 0 0 0 1 0 0 0 0 1"/></part>`).join("")}</object>\n`;
 (plates[o.plate]??=[]).push(oid)}
for(const[k,l]of Object.entries(plates))cfg+=`<plate><metadata key="plater_id" value="${k}"/><metadata key="plater_name" value="${spec.names[k-1]}"/><metadata key="locked" value="true"/>${spec.seq?`<metadata key="print_sequence" value="by object"/>`:""}${l.map(i=>`<model_instance><metadata key="object_id" value="${i}"/><metadata key="instance_id" value="0"/></model_instance>`).join("")}</plate>\n`;
const d="tmp3mf";fs.rmSync(d,{recursive:true,force:true});fs.mkdirSync(d+"/3D",{recursive:true});fs.mkdirSync(d+"/_rels");fs.mkdirSync(d+"/Metadata");
fs.writeFileSync(d+"/[Content_Types].xml",`<?xml version="1.0" encoding="UTF-8"?><Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/><Default Extension="config" ContentType="text/xml"/></Types>`);
fs.writeFileSync(d+"/_rels/.rels",`<?xml version="1.0" encoding="UTF-8"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Target="/3D/3dmodel.model" Id="rel-1" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/></Relationships>`);
fs.writeFileSync(d+"/3D/3dmodel.model",`<?xml version="1.0" encoding="UTF-8"?><model unit="millimeter" xml:lang="en-US" xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02" xmlns:BambuStudio="http://schemas.bambulab.com/package/2021"><metadata name="Application">BambuStudio-02.08.02.61</metadata><metadata name="BambuStudio:3mfVersion">1</metadata><resources>${res}</resources><build>${build}</build></model>`);
fs.writeFileSync(d+"/Metadata/model_settings.config",`<?xml version="1.0" encoding="UTF-8"?><config>${cfg}</config>`);
if(spec.project)fs.copyFileSync(spec.project,d+"/Metadata/project_settings.config");
