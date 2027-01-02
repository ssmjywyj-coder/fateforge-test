// 해구의 등불 그림 도구: 3D 도형을 직접 쌓아 그려요. 밖에서 가져온 그림은 없어요.
import * as THREE from 'three';
import {RoundedBoxGeometry} from 'three/addons/geometries/RoundedBoxGeometry.js';
import {RoomEnvironment} from 'three/addons/environments/RoomEnvironment.js';
export {THREE};
export const C=h=>new THREE.Color(h);
const cache=new Map();
export function mat(color,o={}){const k=color+JSON.stringify(o);if(cache.has(k))return cache.get(k);
 const m=new THREE.MeshPhysicalMaterial({color,metalness:o.m??.05,roughness:o.r??.55,emissive:o.e?C(o.e):C('#000'),emissiveIntensity:o.ei??1,clearcoat:o.c??.25,clearcoatRoughness:.35,transparent:o.o!=null,opacity:o.o??1,side:o.d?THREE.DoubleSide:THREE.FrontSide,depthWrite:o.o==null||o.o>.9,flatShading:!!o.f,sheen:o.s??0});cache.set(k,m);return m}
export const metal=(c,r=.32)=>mat(c,{m:.85,r,c:.1});
export const glow=(c,i=1.6)=>mat(c,{e:c,ei:.25+i*.42,r:.5,c:0});
export const glass=(c='#bff4ff',o=.2)=>mat(c,{o,r:.05,c:1,m:0,e:c,ei:.22});
export function add(g,geo,m,p=[0,0,0],r=[0,0,0],s=1){const x=new THREE.Mesh(geo,m);x.position.set(...p);x.rotation.set(...r);Array.isArray(s)?x.scale.set(...s):x.scale.setScalar(s);g.add(x);return x}
export const G=()=>new THREE.Group();
export const sph=(r=1,w=40,h=28)=>new THREE.SphereGeometry(r,w,h);
export const cap=(r,l)=>new THREE.CapsuleGeometry(r,l,10,24);
export const cyl=(a,b,h,n=36)=>new THREE.CylinderGeometry(a,b,h,n);
export const cone=(r,h,n=28)=>new THREE.ConeGeometry(r,h,n);
export const tor=(R,r,a=Math.PI*2)=>new THREE.TorusGeometry(R,r,16,56,a);
export const box=(x,y,z,r=.05)=>new RoundedBoxGeometry(x,y,z,4,Math.min(r,x/2.01,y/2.01,z/2.01));
export const ico=(r,d=0)=>new THREE.IcosahedronGeometry(r,d);
export const octa=r=>new THREE.OctahedronGeometry(r);
export const V=(...a)=>new THREE.Vector3(...a);
export function tube(pts,r,taper,n=60){const cv=new THREE.CatmullRomCurve3(pts.map(p=>V(...p)));const g=new THREE.TubeGeometry(cv,n,1,18,false),pos=g.attributes.position,rad=19;
 for(let i=0;i<=n;i++){const t=i/n,c=cv.getPointAt(t),k=(typeof taper==='function'?taper(t):taper?1-t*(taper===true?.85:taper):1)*r;for(let j=0;j<rad;j++){const q=i*rad+j;pos.setXYZ(q,c.x+(pos.getX(q)-c.x)*k,c.y+(pos.getY(q)-c.y)*k,c.z+(pos.getZ(q)-c.z)*k)}}g.computeVertexNormals();return g}
export const lathe=(pts,n=48)=>new THREE.LatheGeometry(pts.map(p=>new THREE.Vector2(...p)),n);
export function shape(pts,depth=.06,bevel=.02){const s=new THREE.Shape();pts.forEach((p,i)=>i?s.lineTo(...p):s.moveTo(...p));s.closePath();const g=new THREE.ExtrudeGeometry(s,{depth,bevelEnabled:bevel>0,bevelSize:bevel,bevelThickness:bevel,bevelSegments:3});g.translate(0,0,-depth/2);return g}
export function rng(seed){let a=seed*7919+13;return()=>{a|=0;a=a+0x6D2B79F5|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}
let R,env;
export function renderer(){if(R)return R;R=new THREE.WebGLRenderer({antialias:true,alpha:true,preserveDrawingBuffer:true});R.toneMapping=THREE.ACESFilmicToneMapping;R.toneMappingExposure=.95;R.outputColorSpace=THREE.SRGBColorSpace;const p=new THREE.PMREMGenerator(R);env=p.fromScene(new RoomEnvironment(),.04).texture;return R}
// 물체 하나를 투명 바탕에 찍어요. 카메라는 물체 크기에 맞춰요.
export function shoot(obj,w,h,o={}){const r=renderer(),S=new THREE.Scene();S.environment=env;S.environmentIntensity=o.env??.55;S.add(obj);
 const key=new THREE.DirectionalLight(o.key??'#fff1d8',o.ki??2.6);key.position.set(-3,5,6);S.add(key);
 const rim=new THREE.DirectionalLight(o.rim??'#4fe6ff',o.rii??3.2);rim.position.set(4,3,-5);S.add(rim);
 const low=new THREE.DirectionalLight(o.low??'#1d7fa0',1.1);low.position.set(0,-4,3);S.add(low);
 const ss=o.ss??2;r.setPixelRatio(1);r.setSize(w*ss,h*ss,false);r.setClearColor(0,0);
 obj.updateMatrixWorld(true);const b=o.box??new THREE.Box3().setFromObject(obj),c=b.getCenter(V()),z=b.getSize(V());
 const yaw=o.yaw??.0,pit=o.pitch??.12,fov=o.fov??22,cam=new THREE.PerspectiveCamera(fov,w/h,.1,200);
 const need=Math.max(z.y,(Math.max(z.x,o.xz?z.z:0))*h/w)*(o.pad??1.1),d=need/2/Math.tan(fov*Math.PI/360)+z.z/2;
 cam.position.set(c.x+Math.sin(yaw)*Math.cos(pit)*d,c.y+Math.sin(pit)*d,c.z+Math.cos(yaw)*Math.cos(pit)*d);cam.lookAt(c);
 if(o.fit!==false){ // 실제 화면에 꽉 차게 한 번 더 맞춰요
  const t=document.createElement('canvas');t.width=t.height=160;for(let k=0;k<2;k++){cam.updateMatrixWorld();r.setSize(160*w/h|0,160,false);r.render(S,cam);t.width=r.domElement.width;const x=t.getContext('2d',{willReadFrequently:true});x.drawImage(r.domElement,0,0);const a=x.getImageData(0,0,t.width,160).data;let x0=1e9,x1=-1,y0=1e9,y1=-1;for(let j=0;j<160;j++)for(let i=0;i<t.width;i++)if(a[(j*t.width+i)*4+3]>40){x0=Math.min(x0,i);x1=Math.max(x1,i);y0=Math.min(y0,j);y1=Math.max(y1,j)}
   if(x1<0)break;const vh=2*Math.tan(cam.fov*Math.PI/360)*cam.position.distanceTo(c),u=vh/160,cx=((x0+x1+1)/2-t.width/2)*u,cy=(80-(y0+y1+1)/2)*u,f=Math.max((y1-y0+1)/160,(x1-x0+1)/t.width)*(o.pad??1.1);
   const right=V().setFromMatrixColumn(cam.matrixWorld,0),up=V().setFromMatrixColumn(cam.matrixWorld,1);cam.position.addScaledVector(right,cx).addScaledVector(up,cy);c.addScaledVector(right,cx).addScaledVector(up,cy);cam.position.sub(c).multiplyScalar(f).add(c)}
  if(o.dy)cam.position.y+=o.dy,c.y+=o.dy;r.setSize(w*ss,h*ss,false);cam.updateMatrixWorld()}
 r.render(S,cam);return grab(w,h)}
export function grab(w,h){const c=document.createElement('canvas');c.width=w;c.height=h;const x=c.getContext('2d');x.imageSmoothingQuality='high';x.drawImage(R.domElement,0,0,w,h);return c}
export const envTex=()=>{renderer();return env};
export function canvas(w,h){const c=document.createElement('canvas');c.width=w;c.height=h;return[c,c.getContext('2d')]}
// 가장자리 선과 은은한 빛
export function outline(src,px=1.5,color='#031820',gl,gb=8){const[c,x]=canvas(src.width,src.height),[m,y]=canvas(src.width,src.height);y.drawImage(src,0,0);{const d=y.getImageData(0,0,m.width,m.height),q=C(color).convertLinearToSRGB();for(let i=0;i<d.data.length;i+=4){const a=d.data[i+3]/255;d.data[i]=q.r*255;d.data[i+1]=q.g*255;d.data[i+2]=q.b*255;d.data[i+3]=255*a**4}y.putImageData(d,0,0)}
 if(gl){x.save();x.shadowColor=gl;x.shadowBlur=gb;x.globalAlpha=.8;x.drawImage(src,0,0);x.restore()}
 for(let i=0;i<16;i++){const a=i/16*Math.PI*2;x.drawImage(m,Math.cos(a)*px,Math.sin(a)*px)}x.drawImage(src,0,0);return c}
