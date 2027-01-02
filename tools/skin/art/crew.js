// 잠수 대원 24명. 직업마다 도구가 다르고, 사람마다 옷·헬멧·머리·장식이 달라요.
import {THREE,add,G,sph,cap,cyl,cone,tor,box,mat,metal,glow,glass,tube,lathe,shape,octa,ico,C} from './lib.js';
const B='#d8b36a',ST='#8fa6ad',DK='#152b35';
export const CREW={
 guard:{c:'guard',suit:'#2c6f80',acc:'#e8a13c',hel:'round',hair:'#5b3a28',skin:'#e9b48d',style:'short',bulk:1.15,fx:'rivet'},
 isolde:{c:'guard',suit:'#dfeaf0',acc:'#6fb9dc',hel:'bubble',hair:'#f4f6fa',skin:'#f6d6c2',style:'long',bulk:1,fx:'ice'},
 orin:{c:'guard',suit:'#7a5a3e',acc:'#c7b06a',hel:'bell',hair:'#3a2a20',skin:'#b97f58',style:'beard',bulk:1.32,fx:'shell'},
 valen:{c:'guard',suit:'#22345c',acc:'#f2f0e2',hel:'cap',hair:'#2a2430',skin:'#e6b590',style:'short',bulk:1.05,fx:'captain'},
 archer:{c:'archer',suit:'#3d8f6e',acc:'#f4d35e',hel:'bubble',hair:'#e8bf63',skin:'#f3cba9',style:'pony',bulk:.95,fx:'fin'},
 fynn:{c:'archer',suit:'#d9793a',acc:'#1f5a63',hel:'mask',hair:'#a4442a',skin:'#eebd98',style:'spiky',bulk:.92,fx:'snorkel'},
 vera:{c:'archer',suit:'#36838c',acc:'#e46a4f',hel:'round',hair:'#56382b',skin:'#8b5a3c',style:'bun',bulk:1,fx:'double'},
 sable:{c:'archer',suit:'#4c5f34',acc:'#9fbe5b',hel:'mask',hair:'#dfe3dd',skin:'#c98f68',style:'bob',bulk:.95,fx:'kelp'},
 mage:{c:'mage',suit:'#a5382f',acc:'#ffb545',hel:'round',hair:'#d9562f',skin:'#f4cdb0',style:'long',bulk:1,fx:'vent'},
 neria:{c:'mage',suit:'#4b8fc4',acc:'#d7f4ff',hel:'bubble',hair:'#9ccbe8',skin:'#f6dccb',style:'long',bulk:.94,fx:'ice'},
 merek:{c:'mage',suit:'#5a4a8c',acc:'#63e0c4',hel:'dome',hair:'#3c3560',skin:'#d9a079',style:'short',bulk:1,fx:'gauge'},
 sol:{c:'mage',suit:'#4a3a34',acc:'#ff8a3a',hel:'bell',hair:'#241d1c',skin:'#7d4f36',style:'beard',bulk:1.2,fx:'boiler'},
 rogue:{c:'rogue',suit:'#2c2f4f',acc:'#b78cff',hel:'visor',hair:'#2b2540',skin:'#e7bb9b',style:'short',bulk:.9,fx:'sonar'},
 kira:{c:'rogue',suit:'#563a7e',acc:'#ff9fc4',hel:'mask',hair:'#35264f',skin:'#f5d3bd',style:'twin',bulk:.88,fx:'scarf'},
 vex:{c:'rogue',suit:'#295245',acc:'#b6f04a',hel:'visor',hair:'#1f3a2c',skin:'#c48d66',style:'pony',bulk:.92,fx:'jelly'},
 riven:{c:'rogue',suit:'#b9c3cc',acc:'#5a7bd0',hel:'mask',hair:'#f2f2f4',skin:'#eac3a4',style:'spiky',bulk:.98,fx:'scarf'},
 cleric:{c:'cleric',suit:'#f1e9d8',acc:'#3fbfa5',hel:'bubble',hair:'#c9c4d8',skin:'#f5d4bf',style:'bun',bulk:.96,fx:'cross'},
 mira:{c:'cleric',suit:'#3d4f9c',acc:'#cfe6ff',hel:'bubble',hair:'#2d3470',skin:'#f4d2bc',style:'long',bulk:.94,fx:'pearl'},
 aurelia:{c:'cleric',suit:'#e7c98a',acc:'#ffffff',hel:'dome',hair:'#f0cf7c',skin:'#f6d3b4',style:'bob',bulk:1,fx:'filter'},
 eon:{c:'cleric',suit:'#6a5a78',acc:'#e9c36c',hel:'cap',hair:'#4a3328',skin:'#a46b48',style:'short',bulk:1.02,fx:'horn'},
 storm:{c:'storm',suit:'#2560a8',acc:'#ffe14d',hel:'round',hair:'#2f65b8',skin:'#eec2a0',style:'spiky',bulk:1.02,fx:'coil'},
 zephyr:{c:'storm',suit:'#2aa39a',acc:'#f7f3e0',hel:'mask',hair:'#e9c267',skin:'#f0c6a2',style:'spiky',bulk:.95,fx:'prop'},
 volta:{c:'storm',suit:'#3f4450',acc:'#62e0ff',hel:'visor',hair:'#e6ecf4',skin:'#f0cbb4',style:'pony',bulk:.95,fx:'eel'},
 tempest:{c:'storm',suit:'#1f2f66',acc:'#8fa8ff',hel:'bell',hair:'#34448e',skin:'#dba985',style:'beard',bulk:1.12,fx:'coil'}};
function face(h,d){const sk=mat(d.skin,{r:.75,c:0,e:d.skin,ei:.16});add(h,sph(.30),sk,[0,0,0],[0,0,0],[1,1.02,.95]);
 for(const s of[-1,1]){add(h,sph(.072),mat('#ffffff',{r:.3}),[s*.11,.0,.245],[0,s*.35,0],[.8,1.15,.5]);add(h,sph(.053),mat('#16242c',{r:.2,c:1}),[s*.108,-.005,.275],[0,0,0],[.85,1.25,.5]);add(h,sph(.017),glow('#ffffff',1),[s*.108-.016,.03,.302]);
  add(h,box(.11,.022,.03,.01),mat(d.hair),[s*.112,.115,.26],[0,s*.3,-s*.12]);add(h,sph(.05),sk,[s*.3,-.02,0]);add(h,sph(.045),mat('#f08a78',{r:.8,o:.45}),[s*.19,-.085,.222],[0,s*.6,0],[1,.6,.3])}
 add(h,sph(.028),sk,[0,-.045,.295]);add(h,tor(.045,.011,Math.PI),mat('#8a3b38'),[0,-.105,.268],[.1,0,Math.PI]);
 const hm=mat(d.hair,{r:.45,c:.5}),H=(p,s,r=[0,0,0])=>add(h,sph(1,24,18),hm,p,r,s);
 H([0,.09,-.045],[.325,.285,.30]);for(let i=-2;i<=2;i++)H([i*.105,.215-Math.abs(i)*.022,.185-Math.abs(i)*.03],[.085,.1,.07],[.3,0,i*.25]);
 if(d.style==='long'){for(const s of[-1,1])H([s*.27,-.14,-.02],[.09,.27,.13]);H([0,-.12,-.2],[.27,.33,.12])}
 if(d.style==='bob')for(const s of[-1,1])H([s*.27,-.07,.0],[.09,.19,.16]);
 if(d.style==='pony'){H([.04,.17,-.33],[.1,.1,.12]);H([.1,-.03,-.42],[.085,.25,.09],[.3,0,.25])}
 if(d.style==='twin')for(const s of[-1,1]){H([s*.33,.14,-.1],[.1,.1,.1]);H([s*.42,-.06,-.12],[.07,.22,.08],[0,0,s*.3])}
 if(d.style==='bun'){H([0,.37,-.1],[.14,.13,.14])}
 if(d.style==='spiky')for(let i=0;i<9;i++){const a=i/9*Math.PI*2;add(h,cone(.085,.24,10),hm,[Math.cos(a)*.17,.31+Math.sin(a*2)*.02,Math.sin(a)*.14-.05],[Math.sin(a)*.8,0,-Math.cos(a)*.8])}
 if(d.style==='beard'){H([0,-.2,.14],[.2,.13,.14]);for(const s of[-1,1])H([s*.17,-.13,.14],[.1,.14,.11]);H([0,-.085,.27],[.1,.025,.03])}}
function helmet(h,d){const A=metal(B,.28),S=mat(d.suit,{m:.35,r:.4,c:.6,d:1}),K=mat(d.acc,{m:.2,r:.4,c:.6}),gl=glass('#c9f7ff',.16);
 const ring=(y,r,t,m)=>add(h,tor(r,t),m,[0,y,0],[Math.PI/2,0,0]);ring(-.36,.37,.06,A);for(let i=0;i<10;i++){const a=i/10*6.283;add(h,sph(.026,12,8),metal('#f3dca0'),[Math.cos(a)*.42,-.36,Math.sin(a)*.42])}
 const shine=(r)=>{add(h,sph(.055),mat('#ffffff',{o:.75,e:'#ffffff',ei:.4}),[-.2*r/.5,.24*r/.5,.36*r/.5],[0,0,.6],[1.6,.6,.3]);add(h,sph(.022),mat('#ffffff',{o:.8,e:'#ffffff',ei:.4}),[-.29*r/.5,.1*r/.5,.35*r/.5])};
 if(d.hel==='bubble'){add(h,sph(.5),gl,[0,.02,0]);shine(.5);add(h,sph(.09),K,[0,.53,0],[0,0,0],[1,.5,1]);for(const s of[-1,1])add(h,cyl(.1,.1,.1),A,[s*.5,0,0],[0,0,Math.PI/2])}
 if(d.hel==='round'){const q=sph(.5);add(h,new q.constructor(.5,40,28,Math.PI*1.0,Math.PI,0,Math.PI),S,[0,.02,-.02]);add(h,sph(.485),gl,[0,.02,0]);add(h,tor(.4,.055),A,[0,.02,.27]);for(let i=0;i<8;i++){const a=i/8*6.283+.39;add(h,sph(.03,12,8),metal('#f3dca0'),[Math.cos(a)*.4,.02+Math.sin(a)*.4,.33])}shine(.48);add(h,box(.16,.09,.5,.04),K,[0,.47,-.06],[.1,0,0]);add(h,cyl(.075,.095,.13),A,[0,.48,.2],[1.3,0,0]);add(h,sph(.065),glow('#ffe7a0',2.2),[0,.5,.27])}
 if(d.hel==='bell'){add(h,new (sph().constructor)(.53,40,28,Math.PI*1.0,Math.PI),S,[0,.03,-.02]);add(h,sph(.5),gl,[0,.02,0]);add(h,tor(.42,.07),A,[0,.0,.26]);for(const x of[-.14,.14])add(h,cyl(.016,.016,.72),A,[x,0,.49]);add(h,cyl(.016,.016,.72),A,[0,.17,.49],[0,0,Math.PI/2]);add(h,cyl(.14,.2,.12),A,[0,.53,0]);add(h,tor(.08,.025),A,[0,.64,0]);shine(.5)}
 if(d.hel==='dome'){add(h,lathe([[.46,-.33],[.5,-.05],[.47,.2],[.34,.42],[.12,.55],[0,.57]]),gl);for(let i=0;i<4;i++)add(h,tor(.49,.022,Math.PI),A,[0,-.02,0],[0,i*Math.PI/4+.39,0],[1,1.18,1]);add(h,sph(.08),K,[0,.58,0]);shine(.48)}
 if(d.hel==='visor'){add(h,new (sph().constructor)(.47,40,28,Math.PI*.98,Math.PI*1.04),S,[0,.04,-.02]);add(h,new (sph().constructor)(.475,40,16,0,Math.PI,0,1.02),S,[0,.04,-.02]);add(h,sph(.46),glass(d.acc,.2),[0,.03,0]);add(h,tor(.45,.035,Math.PI),K,[0,.22,-.02],[Math.PI/2,0,0]);add(h,box(.07,.34,.12,.03),K,[0,.47,-.12],[-.6,0,0]);shine(.44)}
 if(d.hel==='mask'){add(h,tor(.2,.032),K,[0,.01,.27],[0,0,0],[1.1,.66,1]);add(h,sph(.2),glass('#c9f7ff',.2),[0,.01,.24],[0,0,0],[1.08,.64,.4]);add(h,tor(.315,.022),mat(DK),[0,.03,-.02],[Math.PI/2+.1,0,0]);add(h,cap(.032,.36),K,[.34,.2,.05],[0,0,-.1]);add(h,cyl(.045,.045,.09),glow('#ffb545',1.2),[.365,.42,.05]);add(h,tube([[.33,0,.05],[.3,-.2,.18],[.1,-.2,.28]],.028),mat(DK))}
 if(d.hel==='cap'){const W=mat(d.acc),N=mat(d.suit);add(h,cyl(.37,.33,.13),W,[0,.31,-.02],[-.08,0,0]);add(h,cyl(.335,.335,.09),N,[0,.225,-.02],[-.08,0,0]);add(h,sph(.28),mat('#101c26',{c:1}),[0,.19,.2],[.25,0,0],[1,.12,.75]);add(h,tor(.055,.02),A,[0,.25,.32]);add(h,sph(.03),glow('#ffd271',1),[0,.25,.33]);add(h,sph(.52),glass('#c9f7ff',.1),[0,.03,0]);shine(.5)}}
function arm(g,s,d,pose){const S=mat(d.suit,{r:.5,c:.5}),K=mat(d.acc,{r:.45,c:.5}),A=metal(B),a=G();a.position.set(s*.40*d.bulk,1.27,0);a.rotation.set(...pose[0]);add(a,sph(.17),K,[0,0,0],[0,0,0],[1,1,1]);add(a,cap(.105,.2),S,[0,-.2,0]);add(a,tor(.11,.026),A,[0,-.33,0],[Math.PI/2,0,0]);
 const f=G();f.position.set(0,-.36,0);f.rotation.set(...pose[1]);add(f,sph(.115),S);add(f,cap(.1,.15),S,[0,-.16,0]);add(f,tor(.105,.032),A,[0,-.28,0],[Math.PI/2,0,0]);add(f,sph(.125),mat('#26404b',{r:.6}),[0,-.38,0]);add(f,sph(.05),mat('#26404b',{r:.6}),[-s*.1,-.35,.05]);const hand=G();hand.position.set(0,-.38,0);f.add(hand);a.add(f);g.add(a);return hand}
function leg(g,s,d,r){const S=mat(d.suit,{r:.5,c:.5}),K=mat(d.acc,{r:.45,c:.5}),A=metal(B),a=G();a.position.set(s*.19*d.bulk,.66,0);a.rotation.set(r[0],0,r[1]);add(a,cap(.135,.17),S,[0,-.12,0]);add(a,sph(.14),K,[0,-.26,.03],[0,0,0],[.9,.75,.9]);add(a,cap(.12,.12),S,[0,-.38,0]);add(a,tor(.125,.03),A,[0,-.47,0],[Math.PI/2,0,0]);add(a,box(.26,.17,.42,.08),mat('#26404b',{r:.5,c:.5}),[0,-.57,.07]);add(a,box(.27,.05,.44,.02),metal('#6d828a'),[0,-.65,.07]);g.add(a)}
function tool(c,hr,hl,g,d){const A=metal(B),T=metal(ST),K=mat(d.acc,{r:.4,c:.6}),D=mat('#1d333d',{m:.4,r:.4}),f=d.fx;
 if(c==='guard'){const q=G();q.add(new (G().constructor)());const R=f==='shell'?.6:.56;
   if(f==='shell'){for(let i=-4;i<=4;i++)add(q,sph(.1,20,14),mat(i%2?'#c79a62':'#e9cf9a',{c:.6}),[Math.sin(i*.24)*.34,-.02+Math.cos(i*.24)*.12,.05],[0,0,-i*.24],[1,4.6,.7]);add(q,tor(.3,.05),A,[0,-.42,.06],[0,0,0],[.7,.4,1])}
   else if(f==='ice'){add(q,cyl(R,R,.09,6),mat('#bfeaff',{r:.15,c:1,m:.1}),[0,0,0],[Math.PI/2,0,0]);add(q,cyl(R*.66,R*.66,.16,6),mat('#7cc8ee',{r:.1,c:1}),[0,0,.02],[Math.PI/2,0,0]);for(let i=0;i<6;i++){const a=i/6*6.283+.52;add(q,cone(.07,.3,5),mat('#e6fbff',{r:.1,c:1}),[Math.cos(a)*.6,Math.sin(a)*.6,0],[0,0,a-Math.PI/2])}add(q,octa(.15),glow('#8fe6ff',1.4),[0,0,.14])}
   else{add(q,cyl(R,R,.1),mat(d.suit,{m:.5,r:.35,c:.6}),[0,0,0],[Math.PI/2,0,0]);add(q,tor(R,.07),A,[0,0,.03]);add(q,tor(.27,.045),A,[0,0,.08]);add(q,sph(.27),mat('#5fd6ef',{r:.05,c:1,e:'#1b8fb0',ei:.7}),[0,0,.03],[0,0,0],[1,1,.45]);for(let i=0;i<12;i++){const a=i/12*6.283;add(q,sph(.032,12,8),metal('#f3dca0'),[Math.cos(a)*.43,Math.sin(a)*.43,.06])}add(q,sph(.05),mat('#fff',{o:.8,e:'#fff',ei:.4}),[-.1,.11,.15],[0,0,.7],[1.5,.6,.3])}
   q.rotation.set(0,.25,0);q.position.set(.62*d.bulk,.95,.48);g.add(q);
   if(f==='captain'){const p=G();add(p,cyl(.022,.022,1.9),A,[0,.25,0]);add(p,shape([[0,0],[.62,-.1],[.5,-.24],[.62,-.4],[0,-.46]],.02,.01),mat('#e8f1ef'),[.02,1.12,0]);add(p,tor(.09,.025),mat('#22345c'),[.24,.88,.03]);add(p,sph(.05),glow('#ffd271',1.6),[0,1.24,0]);hr.add(p);aim(hr,p,.05,0,.12)}
   else{const p=G();add(p,cyl(.035,.035,1.15),T,[0,.1,0]);add(p,cyl(.07,.07,.2),K,[0,.5,0]);add(p,cone(.065,.24),f==='ice'?mat('#dff8ff',{c:1,r:.1}):T,[0,.76,0]);hr.add(p);aim(hr,p,.15,0,.25)}}
 if(c==='archer'){const p=G(),n=f==='double'?2:1;add(p,box(.11,.15,.72,.04),D,[0,0,.12]);add(p,box(.09,.24,.11,.03),K,[0,-.14,-.08],[.3,0,0]);add(p,box(.1,.13,.28,.03),K,[0,-.02,-.33]);for(let i=0;i<n;i++){const x=n>1?(i?.08:-.08):0;add(p,cyl(.045,.045,.95),T,[x,.08,.45],[Math.PI/2,0,0]);add(p,cyl(.018,.018,.5),metal('#e9f1f2'),[x,.08,1.08],[Math.PI/2,0,0]);add(p,cone(.06,.2,4),metal('#f3f7f7'),[x,.08,1.4],[Math.PI/2,0,0]);}add(p,tor(.1,.03),A,[0,-.1,.2],[0,Math.PI/2,0]);add(p,cyl(.05,.05,.2),A,[0,.17,-.02],[Math.PI/2,0,0]);add(p,sph(.045),glow('#9effd0',1.6),[0,.17,.09]);p.position.set(0,0,.06);hr.add(p);aim(hr,p,-.28,.75,0);
   if(f==='kelp')for(let i=0;i<5;i++)add(g,tube([[-.3+i*.14,1.35,-.22],[-.36+i*.16,.95,-.36],[-.3+i*.17,.5,-.28],[-.38+i*.2,.12,-.4]],.06,.6),mat(i%2?'#5f8a36':'#86a945',{r:.4,c:.6}),[0,0,0],[0,0,0],[1,1,.6])}
 if(c==='mage'){const p=G(),hot=f==='ice'?'#a8ecff':f==='gauge'?'#63e0c4':'#ff9a3a';add(p,cyl(.032,.038,1.7),T,[0,.15,0]);add(p,cyl(.09,.055,.2),A,[0,.95,0]);add(p,tor(.19,.035),A,[0,1.2,0]);add(p,tor(.19,.03),A,[0,1.2,0],[0,Math.PI/2,0]);add(p,f==='ice'?octa(.19):sph(.155),glow(hot,1.9),[0,1.2,0]);for(let i=0;i<5;i++)add(p,f==='ice'?octa(.05):sph(.045+.012*i,16,12),f==='ice'?mat('#dff8ff',{r:.1,c:1}):glass('#ffe2c0',.55),[Math.sin(i*2.1)*.17,1.46+i*.11,Math.cos(i*2.4)*.1]);add(p,tube([[0,.7,0],[.12,.4,.08],[0,.1,.06]],.025),mat('#d9562f'));hr.add(p);aim(hr,p,.08,0,.14);
   if(f==='boiler')for(const s of[-1,1]){add(g,cyl(.1,.12,.5),metal('#8a4a2e'),[s*.3,1.52,-.3]);add(g,cyl(.13,.1,.1),A,[s*.3,1.8,-.3]);add(g,sph(.09),glow('#ff7a2a',2),[s*.3,1.84,-.3])}
   if(f==='gauge'){add(hl,cyl(.2,.2,.06),A,[0,-.02,.12],[Math.PI/2,0,0]);add(hl,cyl(.165,.165,.07),mat('#f3f7ee'),[0,-.02,.125],[Math.PI/2,0,0]);add(hl,box(.02,.13,.02,.005),mat('#e0503a'),[.02,.02,.17],[0,0,-.5])}}
 if(c==='rogue'){for(const[h,s]of[[hr,-1],[hl,1]]){const p=G();add(p,cyl(.04,.04,.22),D);add(p,box(.2,.045,.07,.02),A,[0,.12,0]);add(p,shape([[-.05,0],[.06,0],[.075,.42],[.0,.66],[-.03,.4]],.022,.012),f==='jelly'?mat('#c9f56a',{e:'#7fbf20',ei:.5,c:1}):metal('#e6eff2',.18),[0,.14,0]);h.add(p);aim(h,p,.35,s*-.5,-s*.75)}
   if(f==='sonar'){const p=G();add(p,lathe([[0,0],[.16,.03],[.25,.12]],32),mat(d.acc,{d:1,m:.4}));add(p,cyl(.012,.012,.2),A,[0,.12,0]);add(p,sph(.035),glow('#d6b8ff',2),[0,.23,0]);p.position.set(.36,2.16,0);p.rotation.set(.9,0,-.5);g.add(p)}
   if(f==='jelly')for(let i=0;i<3;i++){const x=-.16+i*.16;add(g,cyl(.055,.055,.16),glass('#d9ffe0',.45),[x,.86,.3]);add(g,sph(.045),glow('#b6f04a',1.6),[x,.85,.3]);add(g,cyl(.058,.058,.03),A,[x,.95,.3])}
   if(f==='scarf'){const m=mat(d.acc,{r:.8,d:1});add(g,tor(.3,.075),m,[0,1.43,0],[Math.PI/2,0,0]);add(g,tube([[-.1,1.42,-.25],[-.45,1.3,-.45],[-.8,1.42,-.5],[-1.05,1.22,-.45]],.1,.5),m,[0,0,0],[0,0,0],[1,1,.5])}}
 if(c==='cleric'){const p=G();add(p,cyl(.03,.03,1.5),T,[0,.1,0]);add(p,cap(.13,.28),mat(f==='filter'?'#ffffff':'#4cc7ae',{m:.3,r:.3,c:1}),[0,1.05,0]);add(p,tor(.135,.025),A,[0,1.15,0],[Math.PI/2,0,0]);add(p,tor(.135,.025),A,[0,.93,0],[Math.PI/2,0,0]);add(p,cyl(.05,.05,.1),A,[0,1.36,0]);add(p,box(.055,.17,.03,.01),mat('#fff',{e:'#fff',ei:.5}),[0,1.04,.13]);add(p,box(.17,.055,.03,.01),mat('#fff',{e:'#fff',ei:.5}),[0,1.04,.13]);for(let i=0;i<5;i++)add(p,sph(.045+.014*(i%3),16,12),glass('#d9fbff',.5),[Math.sin(i*2)*.13,1.5+i*.1,Math.cos(i*2)*.1]);hr.add(p);aim(hr,p,.08,0,.12);
   if(f==='pearl'){add(hl,sph(.16),mat('#fbf3ff',{r:.12,c:1,m:.15,e:'#8fa8d8',ei:.25}),[0,-.02,.18]);add(hl,tor(.2,.025),A,[0,-.02,.18])}
   if(f==='horn'){add(hl,lathe([[.03,0],[.04,.2],[.09,.34],[.2,.44]],32),mat('#e9c36c',{m:.85,r:.25,d:1}),[0,0,.1],[1.0,0,0])}}
 if(c==='storm'){const p=G(),e=f==='eel'?'#62e0ff':d.acc;add(p,cyl(.036,.036,1.5),D,[0,.1,0]);for(let i=0;i<5;i++)add(p,tor(.085,.022),metal('#d98a4a'),[0,.62+i*.065,0],[Math.PI/2,0,0]);for(const s of[-1,1])add(p,tube([[0,.95,0],[s*.16,1.05,0],[s*.17,1.25,0],[s*.06,1.38,0]],.03,.4),T);add(p,sph(.1),glow('#bfe9ff',2.4),[0,1.2,0]);
   const bolt=(x,y,r,k)=>add(p,shape([[0,.2],[.1,.2],[.04,.04],[.12,.04],[-.04,-.22],[.0,-.02],[-.07,-.02]],.02,.005),glow('#dff6ff',2),[x,y,.02],[0,0,r],k);bolt(.25,1.32,-.7,.9);bolt(-.24,1.36,.7,.9);bolt(.02,1.62,.1,1);hr.add(p);aim(hr,p,.08,0,.14);
   if(f==='eel')add(g,tube([[-.55,1.15,.2],[-.2,1.42,.38],[.3,1.38,.3],[.5,1.1,-.1],[.1,1.0,-.45],[-.5,1.15,-.35],[-.85,1.5,-.1]],.085,t=>t<.1?.8+t*2:1-t*.7),mat('#4bd3ef',{c:1,r:.25,e:'#1a86b0',ei:.6}));
   if(f==='prop'){for(const s of[-1,1]){const q=G();add(q,tor(.2,.035),A);for(let i=0;i<4;i++)add(q,box(.05,.34,.02,.01),K,[0,0,0],[0,.5,i*Math.PI/4]);add(q,sph(.05),A);q.position.set(s*.46,1.45,-.38);g.add(q)}}}}
// 손 방향과 상관없이 도구를 세우거나 눕혀요
function aim(hand,p,x,y,z){hand.updateWorldMatrix(true,false);const q=new THREE.Quaternion();hand.getWorldQuaternion(q);p.quaternion.copy(q.invert().multiply(new THREE.Quaternion().setFromEuler(new THREE.Euler(x,y,z))))}
export function diver(id,o={}){const d=CREW[id],g=G(),S=mat(d.suit,{r:.5,c:.5}),K=mat(d.acc,{r:.45,c:.5}),A=metal(B),D=mat('#1d333d',{m:.3,r:.5});
 const poses={guard:[[[.35,0,-.35],[-1.25,0,.1]],[[-.5,0,.5],[-1.0,0,-.3]]],archer:[[[-.15,0,-.3],[-1.1,0,.75]],[[-.7,0,.25],[-.9,0,-1.0]]],mage:[[[-.1,0,-.55],[-1.3,0,.1]],[[.15,0,.45],[-.5,0,.1]]],rogue:[[[.25,0,-.6],[-.75,0,-.15]],[[.25,0,.6],[-.75,0,.15]]],cleric:[[[-.1,0,-.5],[-1.3,0,.1]],[[-.35,0,.3],[-1.15,0,-.4]]],storm:[[[-.1,0,-.55],[-1.3,0,.1]],[[.2,0,.5],[-.7,0,.1]]]}[d.c];
 leg(g,-1,d,[.06,-.10]);leg(g,1,d,[-.1,.12]);
 add(g,sph(.34),S,[0,.74,0],[0,0,0],[d.bulk,.75,.85]);add(g,lathe([[.28,-.36],[.35,-.2],[.37,.05],[.36,.22],[.27,.36],[.2,.4]]),S,[0,1.1,0],[0,0,0],[d.bulk,1,.86]);
 add(g,tor(.335,.05),D,[0,.83,0],[Math.PI/2,0,0],[d.bulk,.88,1]);add(g,box(.16,.13,.07,.03),A,[0,.83,.31]);
 add(g,box(.36*d.bulk,.27,.12,.07),K,[0,1.14,.29]);add(g,tor(.085,.025),A,[0,1.15,.36]);add(g,sph(.075),glow(d.c==='mage'?'#ff9a3a':d.c==='storm'?'#8fd6ff':d.c==='rogue'?'#c9a2ff':d.c==='archer'?'#a8ff9e':d.c==='cleric'?'#ffe39a':'#6df0e4',1.7),[0,1.15,.35]);
 for(const s of[-1,1]){add(g,box(.07,.5,.06,.02),D,[s*.2*d.bulk,1.2,.27],[-.12,0,s*.08]);add(g,sph(.032,12,8),A,[s*.14,1.23,.36]);add(g,cap(.13,.42),mat(d.fx==='cross'?'#4cc7ae':'#c9d4d3',{m:.55,r:.3}),[s*.15,1.18,-.36]);add(g,cyl(.05,.05,.1),A,[s*.15,1.56,-.36]);add(g,tube([[s*.15,1.58,-.36],[s*.42,1.62,-.2],[s*.4,1.42,.1],[s*.1,1.24,.34]],.03),D)}
 const hr=arm(g,-1,d,poses[0]),hl=arm(g,1,d,poses[1]);const h=G();h.position.set(0,1.86,.02);h.rotation.set(.02,o.look??.12,0);face(h,d);helmet(h,d);g.add(h);
 if(d.fx==='fin'||d.fx==='ice')for(const s of[-1,1])add(g,shape([[0,0],[.26,.2],[.3,-.06],[.1,-.16]],.03,.015),d.fx==='ice'?mat('#dff8ff',{c:1,r:.1}):K,[s*.44*d.bulk,1.38,-.05],[0,s<0?Math.PI:0,0]);
 if(d.fx==='captain'||d.fx==='horn')for(const s of[-1,1]){add(g,box(.26,.06,.24,.03),A,[s*.42*d.bulk,1.42,0],[0,0,-s*.3]);}
 tool(d.c,hr,hl,g,d);return g}
