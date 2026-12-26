// SPDX-FileCopyrightText: 2026 Juan (maxiplux)
// SPDX-License-Identifier: MIT
import fs from 'node:fs';
const L=[
 ['Esquina de la base',['chassis'],[15.3,-83.3,11.5],[-.17,.93,.33],'gray','Todo el peso queda justo encima de la esquina: el peor caso para la base.'],
 ['Frente de la carrocería',['body'],[23.5,-82.7,46],[-.27,.96,-.04],'red','Cae de frente. Los ojos y las luces son huecos, así que no hay nada pegado que se suelte.'],
 ['Borde del techo',['cabin'],[16.8,25.2,108],[-.22,-.35,-.91],'yellow','Cae boca abajo sobre la cabina.'],
 ['Rueda, cae parado',['left_wheels','right_wheels'],[40.2,-49.6,.2],[-.01,.11,.99],'#2fb5b5','También dobla el eje, que todavía podría partirse. Por eso el tope de adentro mide {chassis.collar_d as length} de ancho: más que los 31.7 mm del cilindro que se usa para detectar piezas pequeñas.'],
 ['Rueda, cae de esquina',['left_wheels','right_wheels'],[45.5,-70.6,19.5],[-.52,.82,.25],'#2fb5b5','Todo el peso cae sobre el borde de una rueda.']];
const f=x=>+x.toFixed(4);
const pose=([,,p,n])=>{const l=Math.hypot(...n);n=n.map(x=>x/l);let ax=[n[1],-n[0],0],s=Math.hypot(...ax);ax=ax.map(x=>f(x/s));return {moves:[
 {parts:['all'],turn:`${(Math.acos(n[2])*180/Math.PI).toFixed(2)} deg`,axis:ax,about:p.map(x=>`${x} mm`)},
 {parts:['all'],by:[0,0,`${-p[2]} mm + altura * (1 - caida^2)`]}],p}};
const floor=()=>[{name:'Piso',value:'1',range:[0,1],colors:['#d8cfc0'],slice:[['-190 mm','-220 mm','-0.5 mm'],['190 mm','190 mm','-0.5 mm']]}];
const mark=(p,i)=>[{from:[`${p[0]} mm`,`${p[1]} mm`,'-45 mm'],to:[`${p[0]} mm`,`${p[1]} mm`,0],arrow:true,color:'red',text:`{hit${i} as force:0}`}];
const lets={energia:'all.mass * gravity * altura'};
L.forEach((_,k)=>{const i=k+1;lets['k'+i]=`load(${i}) / give(${i})`;
 lets['hit'+i]=`k${i} * (sqrt((cede / 2)^2 + 2 * share(${i}) * energia / k${i}) - cede / 2)`;lets['veces'+i]=`hit${i} / limit(${i})`});
lets.peor='max(veces1, veces2, veces3, veces4, veces5)';
const d=pose(L[+process.argv[3]||0]);
const tab={title:'Simular caída',about:'Estimado: caída desde una mesa',show:'model',format:'4.156',
 headline:'Hasta {peor:1}× su límite',
 note:'Estimado. Sobre 1×, es probable que se abolle o se agriete donde pega.',
 look:[-0.75,-1,0.45],let:lets,moves:d.moves,maps:floor(d.p),marks:mark(d.p,1),
 rows:[{name:'Altura',slider:'altura',range:['0.1 m','1.2 m'],start:'0.75 m',step:'0.05 m',shownAs:'distance',note:'Una mesa mide unos 75 cm.'},
 {name:'El piso cede',slider:'cede',range:[0,'15 mm'],start:0,step:'1 mm',shownAs:'length',note:'Baldosa: 0 mm. Una alfombra gruesa o un tapete de espuma: unos 5 a 15 mm.'},
 {name:'Caída',slider:'caida',range:[0,1],start:0,play:true},
 ...L.map((r,k)=>{const q=pose(r),i=k+1;return {name:r[0],parts:r[1],color:r[4],value:`{veces${i}:1}×`,warn:`veces${i} - 1`,note:`Golpe de {hit${i} as force:0}. La primera falla se calcula a {limit(${i}) as force:0}. ${r[5]}`,moves:q.moves,marks:mark(q.p,i)}}),
 {name:'Cómo se calculó',value:'Ver nota',note:'Se calculó la fuerza que inicia la primera falla en cada pieza impresa. El golpe supone que nada se abolla, así que el real suele ser menor. Pero una mala impresión puede fallar con un tercio de esa fuerza. No se calculó la forma de los pedazos.'}],
 charts:[{name:'Golpe / límite',shownAs:'ratio',x:'altura',label:'Altura',lines:[...[['Base',1],['Frente',2],['Techo',3],['Rueda, esquina',5]].map(([n,k])=>({name:n,y:`veces${k}`})),{name:'Límite',y:'1',dashed:true}]}]};
fs.writeFileSync(process.argv[2],JSON.stringify(tab,null,1));
