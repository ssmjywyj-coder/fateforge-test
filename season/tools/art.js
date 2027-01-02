// 별바다 함대 시안용 그림 공장: 모든 모양은 기본 도형으로 직접 만든 것이에요.
import * as T from 'three';
import {RoomEnvironment} from 'three/addons/environments/RoomEnvironment.js';
const R=new T.WebGLRenderer({antialias:true,alpha:true,preserveDrawingBuffer:true});
R.toneMapping=T.ACESFilmicToneMapping;R.toneMappingExposure=.92;R.setPixelRatio(1);
const pm=new T.PMREMGenerator(R);const ENV=pm.fromScene(new RoomEnvironment(),.04).texture;
let seed=7;const rnd=()=>(seed=(seed*16807)%2147483647)/2147483647;
function panel(base,line,wear=.1){const c=document.createElement('canvas');c.width=c.height=512;const g=c.getContext('2d');g.fillStyle=base;g.fillRect(0,0,512,512);
 for(let i=0;i<150;i++){g.fillStyle=rnd()<.5?`rgba(0,0,0,${rnd()*wear*1.6})`:`rgba(255,255,255,${rnd()*wear})`;const w=16*(1+rnd()*7|0),h=16*(1+rnd()*5|0);g.fillRect(16*(rnd()*32|0),16*(rnd()*32|0),w,h)}
 g.strokeStyle=line;g.lineWidth=2.5;for(let i=0;i<=4;i++){g.beginPath();g.moveTo(0,i*128);g.lineTo(512,i*128);g.stroke()}for(let i=0;i<26;i++){const x=32*(rnd()*16|0),y=128*(rnd()*4|0);g.beginPath();g.moveTo(x,y);g.lineTo(x,y+128);g.stroke()}for(let i=0;i<14;i++)g.strokeRect(32*(rnd()*16|0)+8,32*(rnd()*16|0)+8,48,16)
 const t=new T.CanvasTexture(c);t.wrapS=t.wrapT=T.RepeatWrapping;t.colorSpace=T.SRGBColorSpace;return t}
const mat=(col,o={})=>{const t=panel(col,o.line||'rgba(18,26,46,.5)',o.wear);t.repeat.set(o.rep||.5,o.rep||.5);return new T.MeshStandardMaterial({map:t,bumpMap:t,bumpScale:.6,metalness:o.m??.55,roughness:o.r??.42,flatShading:true,side:T.DoubleSide})};
const M={hull:mat('#cfd6e2'),dark:mat('#2b3550',{m:.8}),trim:mat('#ff5424',{m:.25,wear:.05,r:.5}),gold:mat('#d8b06a',{m:.9}),deck:mat('#55637f',{m:.7}),
 foe:mat('#2a1a2e',{m:.75,r:.3,line:'rgba(255,60,110,.35)'}),foe2:mat('#4b2438',{m:.7,r:.35})};
const glow=(c,i=3)=>new T.MeshBasicMaterial({color:new T.Color(c).multiplyScalar(.55+i*.25),toneMapped:false});
const halo=(()=>{const c=document.createElement('canvas');c.width=c.height=128;const g=c.getContext('2d'),q=g.createRadialGradient(64,64,0,64,64,64);q.addColorStop(0,'rgba(255,255,255,1)');q.addColorStop(.18,'rgba(255,255,255,.55)');q.addColorStop(.5,'rgba(255,255,255,.12)');q.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=q;g.fillRect(0,0,128,128);return new T.CanvasTexture(c)})();
const flare=(c,s,x,y,z,o=.9)=>{const p=new T.Sprite(new T.SpriteMaterial({map:halo,color:c,blending:T.AdditiveBlending,depthWrite:false,transparent:true,opacity:o}));p.scale.set(s,s,1);p.position.set(x,y,z);return p};
const add=(g,geo,m,x=0,y=0,z=0,rx=0,ry=0,rz=0)=>{const k=new T.Mesh(geo,m);k.position.set(x,y,z);k.rotation.set(rx,ry,rz);g.add(k);return k};
// 위에서 본 외곽선(x,z)을 두께 있는 선체로: 앞은 -z
function slab(pts,h,bev=.08){const s=new T.Shape();pts.forEach((p,i)=>i?s.lineTo(p[0],-p[1]):s.moveTo(p[0],-p[1]));s.closePath();const g=new T.ExtrudeGeometry(s,{depth:h,bevelEnabled:true,bevelThickness:bev,bevelSize:bev,bevelSegments:1});g.rotateX(-Math.PI/2);return g}
const mir=p=>p.concat(p.slice().reverse().map(a=>[-a[0],a[1]]));
function greeb(g,n,w,z0,z1,y,m=M.deck,s=.1){for(let i=0;i<n;i++){const a=s*(.5+rnd()*1.6),b=s*(.5+rnd()*2.2);const x=(rnd()-.5)*w,z=z0+rnd()*(z1-z0);add(g,new T.BoxGeometry(a,s*(.4+rnd()),b),m,x,y,z)}}
function jet(g,x,y,z,r,c){add(g,new T.CylinderGeometry(r,r*1.25,r*1.6,10,1,true),M.dark,x,y,z,Math.PI/2);add(g,new T.CircleGeometry(r*.9,12),glow(c,2.6),x,y,z+r*.5);
 const f=add(g,new T.ConeGeometry(r*.75,r*4.2,12,1,true),new T.MeshBasicMaterial({color:c,transparent:true,opacity:.5,blending:T.AdditiveBlending,depthWrite:false,side:T.DoubleSide}),x,y,z+r*2.6,Math.PI/2);g.add(flare(c,r*6,x,y,z+r*1.3))}
const COL={guard:'#45e6ff',archer:'#9dff6a',mage:'#ff7a35',rogue:'#c07bff',cleric:'#ffd978',storm:'#5aa4ff'};
const ships={
 guard(c){const g=new T.Group();add(g,slab(mir([[0,-1.1],[.75,-.95],[1.15,-.35],[.95,.0]]),.34),M.hull,0,0,0);add(g,slab(mir([[0,-1.0],[.55,-.86],[.85,-.38],[.3,-.3]]),.08),M.trim,0,.44,0);
  add(g,slab(mir([[0,-.2],[.45,-.1],[.5,1.0],[.25,1.25]]),.4),M.dark);add(g,new T.CylinderGeometry(.26,.32,.3,6),M.hull,0,.55,.35);add(g,new T.CylinderGeometry(.15,.15,.34,6),glow(c),0,.56,.35);
  for(const s of[-1,1]){add(g,slab([[s*.55,.1],[s*.9,.2],[s*.85,1.05],[s*.6,1.1]],.22),M.hull);jet(g,s*.72,.1,1.15,.13,c);add(g,new T.BoxGeometry(.05,.05,.62),glow(c),s*.78,.38,-.35,0,-s*.5)}jet(g,0,.15,1.3,.17,c);greeb(g,16,.7,.5,1.1,.45);return g},
 archer(c){const g=new T.Group();add(g,slab(mir([[0,-1.55],[.1,-1.5],[.17,.2],[.34,.55],[.28,1.15]]),.24),M.hull);add(g,new T.BoxGeometry(.06,.07,2.1),glow(c),0,.34,-.5);
  for(const s of[-1,1]){add(g,slab([[s*.2,.1],[s*1.15,-.55],[s*1.25,-.5],[s*.95,.15],[s*.3,.7]],.1),M.dark,0,.06,0);add(g,slab([[s*.95,-.4],[s*1.25,-.62],[s*1.3,-.5],[s*.98,-.25]],.14),M.trim,0,.06,0);add(g,new T.BoxGeometry(.04,.16,1.3),M.gold,s*.2,.2,-.75);jet(g,s*.2,.12,1.22,.12,c)}
  add(g,new T.SphereGeometry(.13,8,6),glow(c,2),0,.36,.62);greeb(g,10,.4,.5,1.05,.34);return g},
 mage(c){const g=new T.Group();for(let i=0;i<3;i++){const a=i*2.094-Math.PI/2,x=Math.cos(a)*.55,z=Math.sin(a)*.55;const k=new T.Group();add(k,new T.CylinderGeometry(.42,.52,.3,6),M.hull);add(k,new T.CylinderGeometry(.27,.3,.36,6),M.dark);add(k,new T.SphereGeometry(.19,10,8),glow(c),0,.16,0);k.add(flare(c,1.0,0,.35,0,.8));k.position.set(x,.1,z);g.add(k)}
  add(g,slab(mir([[0,-1.35],[.16,-1.2],[.22,-.6],[.12,.4]]),.28),M.trim,0,.08,0);add(g,slab(mir([[0,.1],[.3,.2],[.34,1.05],[.2,1.2]]),.3),M.dark);for(const s of[-1,1]){jet(g,s*.22,.15,1.25,.14,c);add(g,slab([[s*.85,.0],[s*1.05,.1],[s*.98,.95],[s*.84,.9]],.14),M.gold)}greeb(g,12,.5,.5,1,.38);return g},
 rogue(c){const g=new T.Group();add(g,slab([[0,-1.55],[.22,-.5],[.5,.2],[.3,1.1],[-.15,1.2],[-.28,.1],[-.14,-.7]],.24),M.dark);add(g,slab([[.02,-1.3],[.14,-.5],[.06,.9],[-.05,.9]],.07),glow(c,1.6),0,.3,0);
  add(g,slab([[-.25,.0],[-1.05,.75],[-.95,.95],[-.15,.95]],.09),M.hull,0,.07,0);add(g,slab([[.42,-.1],[.95,-.75],[1.05,-.55],[.5,.75]],.09),M.hull,0,.07,0);add(g,slab([[.84,-.62],[.95,-.77],[1.06,-.55],[.8,-.2]],.13),M.trim,0,.08,0);jet(g,.1,.12,1.25,.14,c);jet(g,-.45,.1,1.05,.09,c);return g},
 cleric(c){const g=new T.Group();add(g,new T.TorusGeometry(.82,.11,6,24),M.hull,0,.2,-.1,Math.PI/2);add(g,new T.TorusGeometry(.82,.035,6,40),glow(c),0,.32,-.1,Math.PI/2);add(g,slab(mir([[0,-1.25],[.2,-1.0],[.24,.8],[.16,1.15]]),.32),M.hull);
  for(let i=0;i<4;i++)add(g,new T.BoxGeometry(1.5,.08,.13),M.gold,0,.18,-.1,0,i*Math.PI/4);add(g,new T.OctahedronGeometry(.25),glow(c,2.2),0,.5,-.1);g.add(flare(c,1.5,0,.7,-.1,.8));add(g,slab(mir([[0,-1.2],[.12,-1],[.12,-.6]]),.08),M.trim,0,.4,0);for(const s of[-1,1])jet(g,s*.13,.14,1.2,.11,c);return g},
 storm(c){const g=new T.Group();for(const s of[-1,1]){add(g,slab([[s*.3,-1.35],[s*.5,-1.2],[s*.72,.3],[s*.4,.9],[s*.22,.3]],.28),M.hull);add(g,slab([[s*.34,-1.3],[s*.48,-1.15],[s*.5,-.7],[s*.33,-.7]],.06),M.trim,0,.36,0);for(let i=0;i<4;i++)add(g,new T.TorusGeometry(.15,.035,6,12),glow(c,1.8),s*.47,.34,-.5+i*.24);jet(g,s*.48,.12,1.0,.14,c)}
  add(g,slab(mir([[0,-.1],[.3,.05],[.34,.8],[.15,1.15]]),.34),M.dark);const pts=[];for(let i=0;i<=8;i++)pts.push(new T.Vector3(-.3+i*.075,.3,-1.05+(i%2?.14:-.1)));add(g,new T.TubeGeometry(new T.CatmullRomCurve3(pts,false,'catmullrom',0),40,.022,5),glow(c,3));g.add(flare(c,1.2,0,.5,-1.05,.9));greeb(g,10,.45,.2,.95,.44);return g}
};
const foes={
 drone(c='#ff3d6e'){const g=new T.Group();for(let i=0;i<3;i++)add(g,slab([[0,1.2],[.32,.3],[.16,-.5],[-.16,-.2]],.16),M.foe,Math.sin(i*2.1)*.25,.05*i,Math.cos(i*2.1)*.2,0,i*2.1);add(g,new T.IcosahedronGeometry(.28),glow(c,2),0,.3,0);g.add(flare(c,1.5,0,.6,0,.8));return g},
 cruiser(c='#ff3d6e'){const g=new T.Group();add(g,slab([[0,1.5],[.35,1.0],[.5,.1],[.3,-1.1],[-.25,-1.2],[-.55,-.2],[-.3,.9]],.34),M.foe);for(const s of[-1,1])for(let i=0;i<3;i++)add(g,slab([[0,0],[s*(1.0-i*.18),.55],[s*(.9-i*.15),.15],[0,-.25]],.1),i%2?M.foe:M.foe2,s*.3,.08+i*.05,-.6+i*.55);for(let i=0;i<4;i++)add(g,new T.OctahedronGeometry(.13),glow(c,2),(i%2-.5)*.12,.45,-.8+i*.5);g.add(flare(c,1.6,0,.6,.7,.8));return g},
 boss(c='#ff3d6e'){const g=new T.Group();for(let i=0;i<7;i++){const a=(i-3)*.42;add(g,slab([[-.16,0],[.2,.1],[.1,1.25+((i*7)%3)*.14],[-.06,.9]],.16),i%2?M.foe:M.foe2,Math.sin(a)*.65,.05+((i*3)%4)*.05,Math.cos(a)*.3,0,a)}
  add(g,slab(mir([[0,-1.3],[.6,-1.0],[.95,-.2],[.6,.55],[.2,.7]]),.4),M.foe);add(g,new T.TorusGeometry(.48,.09,5,7),M.foe2,0,.5,-.1,Math.PI/2);add(g,new T.SphereGeometry(.34,14,10),glow(c,2.2),0,.45,-.1);add(g,slab([[0,-.34],[.07,0],[0,.34],[-.07,0]],.05),glow('#12020a',1),0,.79,-.1);g.add(flare(c,2.6,0,1,-.1,.75));for(const s of[-1,1])for(let i=0;i<3;i++)add(g,new T.OctahedronGeometry(.08),glow(c,2),s*(.68-i*.06),.45,-.55+i*.42);return g}
};
function mother(){const g=new T.Group(),c='#58d4ff';// 모함: 창끝 모양 뱃머리 + 층층 갑판 + 양쪽 날개 격납고
 add(g,slab(mir([[0,-7.4],[.35,-6.4],[.95,-3.6],[1.35,-.6],[1.3,2.8],[.85,3.9]]),.5,.12),M.hull,0,0,0);
 add(g,slab(mir([[0,-6.6],[.3,-5.6],[.8,-3.2],[1.05,-.4],[.9,3.2]]),.5,.1),M.dark,0,-.55,0);
 add(g,slab(mir([[0,-5.9],[.22,-5.2],[.72,-2.9],[.95,0],[.9,2.9]]),.32,.08),M.hull,0,.62,0);
 add(g,slab(mir([[0,-4.3],[.3,-3.6],[.62,-1.6],[.66,2.7]]),.22,.06),M.dark,0,1.0,0);
 add(g,slab(mir([[0,-7.0],[.2,-6.3],[.34,-5.5],[0,-5.9]]),.08),M.trim,0,.6,0);
 add(g,slab(mir([[0,-5.6],[.12,-5.0],[.16,-4.3],[0,-4.0]]),.05),glow(c,1.4),0,1.0,0);
 for(const s of[-1,1]){
  add(g,slab([[s*1.5,-.9],[s*1.9,-2.6],[s*2.15,-2.4],[s*2.75,1.2],[s*2.55,3.5],[s*1.9,3.9],[s*1.45,2.6]],.42,.1),M.hull,0,-.12,0);
  add(g,slab([[s*1.7,-.6],[s*2.0,-1.9],[s*2.45,1.0],[s*2.25,2.6],[s*1.75,2.4]],.14,.05),M.dark,0,.4,0);
  add(g,slab([[s*1.87,-2.55],[s*2.12,-2.4],[s*2.3,-1.2],[s*2.05,-1.5]],.1),M.trim,0,.4,0);
  add(g,slab([[s*2.6,.9],[s*3.5,2.5],[s*3.4,3.3],[s*2.6,2.7]],.12),M.hull,0,0,0);add(g,slab([[s*3.25,2.2],[s*3.55,2.6],[s*3.45,3.35],[s*3.2,3.1]],.16),M.trim,0,0,0);
  for(let i=0;i<4;i++)add(g,new T.BoxGeometry(.9,.18,.3),M.gold,s*1.5,.12,-.4+i*.85);
  for(let i=0;i<3;i++)add(g,new T.BoxGeometry(.05,.2,.55),glow('#ffb45c',1.6),s*(2.47+i*.1),.12,-.55+i*.72,0,s*-.15);
  jet(g,s*2.1,.05,3.8,.3,c);jet(g,s*.55,.2,3.9,.34,c);
  for(let i=0;i<34;i++)if(rnd()<.75){const z=-4.6+i*.2,x=z<-3.6?.55+(z+5.2)*.28:z<-.6?.95+(z+3.6)*.135:1.35;add(g,new T.BoxGeometry(.05,.05,.1),glow(rnd()<.8?'#ffd28a':c,1.5),s*(x+.115),.14+.16*(i%3),z,0,s*-.13)}
  for(let i=0;i<5;i++){const t=new T.Group();add(t,new T.CylinderGeometry(.14,.19,.15,6),M.deck);for(const d of[-.05,.05])add(t,new T.BoxGeometry(.045,.045,.55),M.hull,d,.07,-.28);t.position.set(s*(.5+i*.07),1.0,-2.9+i*1.0);t.rotation.y=-s*.15;g.add(t)}
  add(g,slab([[s*.3,1.7],[s*.55,1.9],[s*.5,3.1],[s*.3,3.1]],.9,.05),M.hull,0,1.1,0)}
 add(g,new T.CylinderGeometry(.42,.62,.5,6),M.hull,0,1.5,1.4);add(g,new T.CylinderGeometry(.3,.42,.45,6),M.hull,0,1.95,1.5);add(g,new T.CylinderGeometry(.44,.44,.09,6),glow(c,1.6),0,1.76,1.45);add(g,new T.CylinderGeometry(.32,.32,.05,6),glow('#ffb45c',1.6),0,2.08,1.5);add(g,new T.CylinderGeometry(.015,.03,1.1,5),M.gold,.12,2.65,1.6);add(g,new T.CylinderGeometry(.015,.02,.7,5),M.gold,-.14,2.5,1.65);
 for(let i=0;i<2;i++){add(g,new T.CylinderGeometry(.3,.34,.1,6),M.gold,0,1.3,-2.1+i*1.35);add(g,new T.CylinderGeometry(.2,.2,.13,6),glow(['#ff7a45',c][i],1.5),0,1.3,-2.1+i*1.35)}
 greeb(g,70,1.15,-2.6,2.5,1.28,M.deck,.1);greeb(g,46,1.9,-.5,2.6,.98,M.deck,.09);for(const s of[-1,1])for(let i=0;i<24;i++)add(g,new T.BoxGeometry(.06+rnd()*.14,.08,.1+rnd()*.2),M.deck,s*(1.85+rnd()*.5),.56,-.7+rnd()*3);return g}
function lights(s,warm='#ffd2b0',cool='#6fa8ff',k=1){s.environment=ENV;s.environmentIntensity=.55*k;const a=new T.DirectionalLight(warm,3.4*k);a.position.set(-5,7,-3);s.add(a);const b=new T.DirectionalLight(cool,2.2*k);b.position.set(6,2,5);s.add(b)}
const N=`float h(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}float fb(vec2 p){float a=.5,s=0.;for(int i=0;i<7;i++){s+=a*n(p);p=mat2(1.6,1.2,-1.2,1.6)*p;a*=.5;}return s;}`;
function space(w,hh,o={}){const s=new T.Scene(),cam=new T.OrthographicCamera(-1,1,1,-1,0,1);const m=new T.ShaderMaterial({toneMapped:false,uniforms:{a:{value:new T.Vector2(w/hh,1)},pc:{value:new T.Vector3(...(o.planet||[9,9,.1]))},c1:{value:new T.Color(o.c1||'#1b3f8f')},c2:{value:new T.Color(o.c2||'#ff6a4a')},p1:{value:new T.Color(o.p1||'#2a5f8e')},p2:{value:new T.Color(o.p2||'#f0b48c')},k:{value:o.k??1}},
 vertexShader:'varying vec2 v;void main(){v=uv;gl_Position=vec4(position.xy,0.,1.);}',fragmentShader:`varying vec2 v;uniform vec2 a;uniform vec3 pc,c1,c2,p1,p2;uniform float k;${N}
 void main(){vec2 p=(v-.5)*a*2.;vec3 c=vec3(.012,.018,.05);vec2 q=p*1.1+vec2(fb(p*1.3+3.),fb(p*1.3+9.))*1.5;float d=fb(q);float e=fb(q*1.7+5.);c+=c1*pow(smoothstep(.35,.95,d),1.4)*.9*k;c+=c2*pow(smoothstep(.48,.92,e),2.)*1.1*k*smoothstep(-.9,1.1,p.y+p.x*.4);c*=mix(1.,.35,smoothstep(.45,.8,fb(q*2.3+20.)));
 for(int i=0;i<3;i++){float z=90.+float(i)*70.;vec2 g=p*z*.55;vec2 id=floor(g);float r=h(id+float(i)*17.);vec2 o=fract(g)-.5-(vec2(h(id+3.),h(id+7.))-.5)*.6;float st=smoothstep(.13,.0,length(o))*step(.955,r);c+=st*mix(vec3(.7,.85,1.),vec3(1.,.85,.7),h(id+1.))*(.5+h(id+2.)*1.1);}
 vec2 w=p-pc.xy;float r=length(w)/pc.z;if(r<1.){vec3 nn=vec3(w/pc.z,sqrt(1.-r*r));vec2 tx=nn.xy*1.4/(1.+nn.z*.6);float b=fb(vec2(tx.x*1.5+fb(tx*3.)*.5,tx.y*5.+tx.x));float l=smoothstep(-.15,1.,dot(nn,normalize(vec3(-.75,.5,.3))));vec3 pl=mix(p1,p2,smoothstep(.3,.72,b));pl*=.75+.5*fb(tx*14.);c=pl*l*1.25+vec3(.01,.015,.04);c+=vec3(.35,.7,1.)*pow(1.-nn.z,3.)*(l+.1)*1.3;}else{float l=max(0.,dot(normalize(w),normalize(vec2(-.75,.5)))*.6+.5);c+=vec3(.25,.55,1.)*exp(-(r-1.)*16.)*.55*l;}
 gl_FragColor=vec4(pow(c,vec3(.8)),1.);}`});s.add(new T.Mesh(new T.PlaneGeometry(2,2),m));return{s,cam}}
function shot(w,h,passes){R.setSize(w,h,false);R.autoClear=false;R.setClearColor(0,0);R.clear();for(const p of passes){R.clearDepth();R.render(p.s,p.cam)}return R.domElement.toDataURL('image/png')}
const persp=(f,w,h,p,t)=>{const c=new T.PerspectiveCamera(f,w/h,.1,200);c.position.set(...p);c.lookAt(...t);return c};
const api=window.ART={
 sprite(kind,id,S=512,c){seed=11+id.length*97;const s=new T.Scene();lights(s,'#fff0e0','#8fb8ff',1.05);const g=kind==='foe'?foes[id](c):ships[id](c||COL[id]);s.add(g);const k=kind==='foe'?{drone:1.3,cruiser:1.55,boss:1.72}[id]:1.58;const cam=new T.OrthographicCamera(-k,k,k,-k,.1,50);const t=kind==='foe'?.55:.5;cam.position.set(0,10,10*t);cam.lookAt(0,0,.12);return shot(S,S,[{s,cam}])},
 lobby(w=1170,h=1950,o={}){seed=5;if(o.trim){const t=mat(o.trim,{m:.75,r:.35});M.trim.map=t.map;M.trim.bumpMap=t.bumpMap;M.trim.metalness=.75}const bg=space(w,h,{planet:[.3,.36,.5],...o});const s=new T.Scene();lights(s,'#ffd0a8','#5c9cff',1.1);const m=mother();m.rotation.set(.0,-.0,.0);s.add(m);
  const cam=persp(o.f||42,w,h,o.cp||[-9.2,6.6,-18.5],o.ct||[.25,.35,-1.6]);cam.updateMatrixWorld();
  for(const[i,nx,ny,d,k]of[['guard',-.66,-.24,15.5,1],['archer',.66,-.30,15,1],['storm',-.08,-.42,14,1],['mage',-.74,.30,21,1],['rogue',.1,.36,27,1],['cleric',.80,-.03,20,1]]){const v=new T.Vector3(nx,ny,.5).unproject(cam).sub(cam.position).normalize().multiplyScalar(d).add(cam.position);const g=ships[i](COL[i]);g.position.copy(v);g.scale.setScalar(.95*k);g.rotation.z=nx<0?.2:-.2;s.add(g)}
  return shot(w,h,[bg,{s,cam}])},
 arena(w=1440,h=1200){seed=9;const bg=space(w,h,{planet:[-.62,.72,.42],k:1.25,c1:'#2c55b5',c2:'#e0508a',p1:'#5a3a7a',p2:'#f2a07c'});
  const s=new T.Scene();lights(s,'#ffd8b8','#6fa8ff',1);const m=new T.Group();// 모함 앞갑판이 화면 아래를 지켜요
  add(m,slab(mir([[0,-1.5],[1.6,-1.35],[3.0,-.95],[5.4,-.85],[6.2,.2],[6.4,3]]),.5),M.hull);add(m,slab(mir([[0,-1.2],[1.3,-1.1],[2.6,-.6],[5.2,-.5],[5.8,3]]),.14),M.dark,0,.55,0);add(m,slab(mir([[0,-1.1],[.8,-1.0],[1.1,-.6],[.5,-.45]]),.06),M.trim,0,.76,0);
  add(m,new T.CylinderGeometry(.5,.56,.14,6),M.gold,0,.78,.25);add(m,new T.CylinderGeometry(.36,.36,.18,6),glow('#7fe3ff',1.7),0,.78,.25);m.add(flare('#7fe3ff',2.2,0,1,.25,.6));
  for(const k of[-1,1])for(const x of[1.9,3.5,4.9]){const t=new T.Group();add(t,new T.CylinderGeometry(.3,.36,.26,6),M.deck);add(t,new T.BoxGeometry(.09,.09,.95),M.hull,-.1,.16,-.5);add(t,new T.BoxGeometry(.09,.09,.95),M.hull,.1,.16,-.5);add(t,new T.BoxGeometry(.3,.05,.05),glow('#ff8a5c',2),0,.2,-.2);t.position.set(k*x,.75,-.15);t.rotation.y=-k*.12;m.add(t)}
  greeb(m,90,10.5,-.3,1.6,.74,M.deck,.15);for(let i=0;i<40;i++)add(m,new T.BoxGeometry(.1,.03,.04),glow('#ffe0a8',1.7),(rnd()-.5)*10.5,.72,-.45+rnd()*1.4);m.position.z=4.75;s.add(m);
  // 항로 표지등
  for(const k of[-1,1])for(let i=0;i<4;i++){const b=new T.Group();add(b,new T.OctahedronGeometry(.16),M.deck);add(b,new T.TorusGeometry(.26,.03,5,6),glow('#7fe3ff',1.4),0,0,0,Math.PI/2);b.add(flare('#7fe3ff',1.3,0,.1,0,.55));b.position.set(k*(5.1-i*.28),0,2.1-i*2.2);b.scale.setScalar(1-i*.13);s.add(b)}
  for(let i=0;i<9;i++){const k=i%2?1:-1,a=add(s,new T.IcosahedronGeometry(.28+rnd()*.5),M.deck,k*(5.4+rnd()*1.1),-1,-5+i*.95,rnd()*3,rnd()*3);a.scale.y=.7}
  const cam=persp(44,w,h,[0,13.2,5.4],[0,0,-.15]);return shot(w,h,[bg,{s,cam}])},
 dock(w=1672,h=941,o={}){seed=21;const bg=space(w,h,{planet:[.5,.55,.5],k:.9});const s=new T.Scene();lights(s,'#ffc79a','#5c9cff',.75);
  add(s,new T.BoxGeometry(14,.3,9),M.dark,0,-1.9,0);
  for(const k of[-1,1]){for(let i=0;i<3;i++){const x=k*(5.4-i*.35),z=.6-i*2.1;add(s,new T.BoxGeometry(.85,7.5,.7),M.dark,x,1,z);add(s,new T.BoxGeometry(.1,5,.1),glow(i?'#7fe3ff':'#ff9a5c',1.6),x-k*.46,1,z+.36);add(s,new T.BoxGeometry(1.1,.3,.9),M.gold,x,-.6,z)}
   const p=new T.PointLight('#ff9a5c',16,9);p.position.set(k*4,1.2,2.2);s.add(p)}
  for(let i=0;i<3;i++)add(s,new T.BoxGeometry(11.5,.45,.5),M.deck,0,4-i*.1,.3-i*2.1);
  const t=new T.Group();add(t,slab(mir([[0,-1.5],[3.3,-1.35],[4.5,-.1],[3.5,1.35],[0,1.55]]),.42,.12),M.hull);add(t,slab(mir([[0,-1.3],[3.1,-1.15],[4.1,-.1],[3.2,1.1],[0,1.25]]),.05),M.dark,0,.55,0);add(t,slab(mir([[0,-.9],[2.4,-.9],[3,.9],[2.2,1.3]]),1.1),M.deck,0,-1.25,0);
  for(let i=0;i<3;i++){add(t,new T.CylinderGeometry(.82,.82,.06,6),M.gold,(i-1)*2.1,.63,.0);add(t,new T.CylinderGeometry(.7,.7,.08,6),glow('#244d7a',.8),(i-1)*2.1,.63,0)}
  add(t,new T.BoxGeometry(6.4,.07,.06),glow('#7fe3ff',2),0,.12,1.72);add(t,new T.CylinderGeometry(.34,.34,.14,6),M.gold,0,-.35,1.55,Math.PI/2);add(t,new T.CylinderGeometry(.22,.22,.2,6),glow('#ff8a5c',1.8),0,-.35,1.56,Math.PI/2);for(const k of[-1,1])for(let i=0;i<4;i++)add(t,new T.BoxGeometry(.5,.09,.05),M.trim,k*(1+i*.62),-.3,1.5,0,0,k*.5);
  t.position.set(0,-1.2,1.2);s.add(t);
  if(o.arm!==false)for(const k of[-1,1]){const j=(x1,y1,x2,y2,r)=>{const L=Math.hypot(x2-x1,y2-y1);add(s,new T.BoxGeometry(r,L,r),M.hull,(x1+x2)/2,(y1+y2)/2,.2,0,0,Math.atan2(y2-y1,x2-x1)-Math.PI/2);add(s,new T.CylinderGeometry(r*.85,r*.85,r*1.5,8),M.trim,x2,y2,.2,Math.PI/2)};j(k*3.9,3.9,k*3.1,2.2,.34);j(k*3.1,2.2,k*1.1,2.55,.26);j(k*1.1,2.55,k*.28,1.55,.18);add(s,new T.ConeGeometry(.09,.5,6),M.gold,k*.2,1.3,.2,0,0,Math.PI+k*.4);}
  if(o.arm!==false){s.add(flare('#7fe3ff',3.4,0,1.05,.6,1));s.add(flare('#ffffff',1.2,0,1.05,.7,1));for(let i=0;i<46;i++){const a=rnd()*6.28,r=.3+rnd()*1.9;const q=add(s,new T.BoxGeometry(.018,.12+rnd()*.16,.018),glow(rnd()<.6?'#ffb070':'#9fe9ff',2.5),Math.cos(a)*r,1.05+Math.sin(a)*r*.75,.7,0,0,a-Math.PI/2)}const p=new T.PointLight('#7fe3ff',26,7);p.position.set(0,1.1,1.6);s.add(p)}
  const cam=persp(36,w,h,[0,2.5,10.2],[0,.35,0]);return shot(w,h,[bg,{s,cam}])}
};
window.READY=1;
