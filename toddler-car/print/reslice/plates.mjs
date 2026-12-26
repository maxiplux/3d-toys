// SPDX-FileCopyrightText: 2026 Juan (maxiplux)
// SPDX-License-Identifier: MIT
import fs from "fs";
const set=(w,i,l)=>({wall_loops:w,sparse_infill_density:i+"%",layer_height:l});
const R={name:"Carrocería roja",slot:3,set:set(4,15,0.2),p:(x,y)=>[{stl:"../../../models/stl/body.stl",name:"Carrocería",at:[x,y],rot:1}]};
const B={name:"Base blanca",slot:1,set:set(5,15,0.24),p:(x,y)=>[{stl:"../../../models/stl/chassis.stl",name:"Base",at:[x,y],rot:1}]};
const Y={name:"Cabina amarilla",slot:4,set:set(4,15,0.24),p:(x,y)=>[{stl:"../../../models/stl/cabin.stl",name:"Cabina",at:[x,y]}]};
const T={name:"Cuatro ruedas",slot:2,set:set(8,25,0.2),p:pts=>pts.map((a,i)=>({stl:"../../../models/stl/wheel.stl",name:"Rueda "+(i+1),at:a}))};
const o=(q,plate,parts)=>({name:q.name,slot:q.slot,set:q.set,plate,parts});
const row=[0,1,2,3].map(i=>[41+i*58,40]);
fs.writeFileSync("two.json",JSON.stringify({names:["1 Rojo y luego blanco","2 Ruedas y luego amarillo"],seq:true,project:"project.config",objects:[o(R,1,R.p(46.5,128)),o(B,1,B.p(209.5,128)),o(T,2,T.p(row)),o(Y,2,Y.p(128,185))]}));
fs.writeFileSync("four.json",JSON.stringify({names:["1 Rojo","2 Blanco","3 Amarillo","4 Ruedas"],seq:false,project:"project.config",objects:[o(R,1,R.p(128,128)),o(B,2,B.p(128,128)),o(Y,3,Y.p(128,128)),o(T,4,T.p([[98,98],[158,98],[98,158],[158,158]]))]}));
