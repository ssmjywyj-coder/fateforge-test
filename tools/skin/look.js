// 색·그림·글꼴·장비·약관 링크 바꾸기 (build.js 가 불러요)
const fs=require('fs'),cp=require('child_process'),path=require('path'),OUT=__dirname+'/art/out/';
const hsl=(r,g,b)=>{r/=255;g/=255;b/=255;const M=Math.max(r,g,b),m=Math.min(r,g,b),l=(M+m)/2,d=M-m;if(!d)return[0,0,l];const s=l>.5?d/(2-M-m):d/(M+m);let h=M===r?(g-b)/d+(g<b?6:0):M===g?(b-r)/d+2:(r-g)/d+4;return[h*60,s,l]};
const rgb=(h,s,l)=>{const f=n=>{const k=(n+h/30)%12,a=s*Math.min(l,1-l);return Math.round(255*(l-a*Math.max(-1,Math.min(k-3,9-k,1))))};return[f(0),f(8),f(4)]};
// 초록 강조 → 등불 호박색, 금색 테두리 → 바닷물빛, 어두운 바탕 → 깊은 청록
function shift(r,g,b){let[h,s,l]=hsl(r,g,b);if(s<.06)return l<.3?rgb(194,.42,l*1.02):[r,g,b];
 if(l<.24){if(h<22||h>335)return rgb(8,s,l);return rgb(192,Math.max(.5,Math.min(.72,s*1.2)),Math.min(.25,l*1.12+.008))}
 if(h>=75&&h<=200){if(s<.2)return l>.6?rgb(178,s*1.3,l):rgb(192,.34,l*.92);return rgb(l>.72?44:36,Math.min(.95,s*1.15),l)}
 if(h>=20&&h<75){if(l>.8)return rgb(174,Math.min(.55,s*.75),l);return rgb(174,Math.min(.52,s*.85),l)}
 if(h<20||h>335)return rgb(h>335?4:Math.min(h,14),s,l);if(h<262)return rgb(s<.35?196:204,s,l);return[r,g,b]}
const hx=v=>v.toString(16).padStart(2,'0');
const color=t=>t.replace(/(?<![&\w])(#|%23)([0-9a-fA-F]{8}|[0-9a-fA-F]{6}|[0-9a-fA-F]{3,4})(?![\w-])/g,(m,p,h)=>{let a='',q=h;if(q.length<6){a=q[3]?q[3]+q[3]:'';q=[...q.slice(0,3)].map(c=>c+c).join('')}else if(q.length===8){a=q.slice(6);q=q.slice(0,6)}const c=shift(...[0,2,4].map(i=>parseInt(q.slice(i,i+2),16)));return p+c.map(hx).join('')+a}).replace(/rgba?\((\d+),\s*(\d+),\s*(\d+)/g,(m,r,g,b)=>m.slice(0,m.indexOf('(')+1)+shift(+r,+g,+b).join(','));
module.exports=({get,set,rep,data,must,REPO})=>{let s=get();
 // 그림
 const uri=f=>'data:image/webp;base64,'+fs.readFileSync(OUT+f).toString('base64');
 for(let i=4;i<=70;i++)data[i]=uri('d'+i+'.webp');data[71]=uri('forge-mobile-reference.webp');data[72]=uri('forge-pc-reference.webp');data[73]=uri('hall-mobile.webp');
 for(const f of fs.readdirSync(OUT))if(!/^d\d+\.webp$/.test(f)&&f!=='icon-1024.png')fs.copyFileSync(OUT+f,path.join(REPO,f));fs.mkdirSync(REPO+'/store',{recursive:true});fs.copyFileSync(OUT+'icon-1024.png',REPO+'/store/icon-1024.png');
 // 색
 s=color(s);set(s);
 // 대원 색은 잠수복 색에 맞춰요
 const crew=fs.readFileSync(__dirname+'/art/crew.js','utf8'),K={};for(const m of crew.matchAll(/^ (\w+):\{c:'\w+',suit:'(#\w+)',acc:'(#\w+)'/gm))K[m[1]]=[m[2],m[3]];
 const pick=id=>{const[a,b]=K[id],L=h=>hsl(...[1,3,5].map(i=>parseInt(h.slice(i,i+2),16)));const[h,q,l]=L(a),v=q<.2?L(b):[h,q,l];return'#'+rgb(v[0],Math.max(.4,Math.min(.8,v[1])),.68).map(hx).join('')};
 s=s.replace(/(\bid"?\s*:\s*"(\w+)"(?:(?!\bid"?\s*:)[\s\S]){0,260}?\bcolor"?\s*:\s*")(#\w+)/g,(m,a,id)=>K[id]?a+pick(id):m);set(s);
 // 글꼴: Do Hyeon(SIL OFL 1.1)에서 게임에 나오는 글자만 담아요
 const used=new Set([...s.replace(/@@D\d+@@/g,'')].filter(c=>c>='\u1100'&&/[\u1100-\u11ff\u3130-\u318f\uac00-\ud7a3]/.test(c))),tmp=fs.mkdtempSync(require('os').tmpdir()+'/f');fs.writeFileSync(tmp+'/t.txt',[...used].join('')+' 가각간');const FD=__dirname+'/node_modules/@fontsource/do-hyeon/files/';
 cp.execFileSync('python3',[__dirname+'/font.py',FD,tmp+'/t.txt',tmp]);data[0]=data[1]='data:font/woff2;base64,'+fs.readFileSync(tmp+'/latin.woff2').toString('base64');data[2]=data[3]='data:font/woff2;base64,'+fs.readFileSync(tmp+'/ko.woff2').toString('base64');
 s=s.replace(/local\('Georgia[^']*'\),?/g,'').replace(/"Noto Serif (KR|CJK KR|JP|SC|CJK \w+)",?\s*/g,'').replace(/Georgia\s*,\s*(serif)?/g,(m,x)=>x?'LanternSign,system-ui,sans-serif':'LanternSign,').replace(/Georgia/g,'LanternSign').replace(/,serif\b/g,',sans-serif');
 // 도트가 아니라 부드러운 그림이에요
 s=s.replace(/imageSmoothingEnabled\s*=\s*false/g,'imageSmoothingEnabled=true').replace(/image-rendering:\s*pixelated/g,'image-rendering:auto');
 // 장치 문양
 const gl=JSON.parse(fs.readFileSync(__dirname+'/art/glyph.json','utf8'));let n=0;for(const id in gl)s=s.replace(new RegExp('(\\b'+id+":\\[')#\\w+(',')M[^']*(')"),(m,a,b,c)=>{n++;return a+gl[id][0]+b+gl[id][1]+c});must(n===6,'문양 '+n);set(s);
 // 장비 그림
 const fn=(name,head,code)=>{s=get();const i=s.indexOf('function '+name+'('+head);must(i>0,name);const j=s.indexOf('{',i);s=s.slice(0,j+1)+code+s.slice(j+1);set(s)};
 fn('paintGear','canvas,id','if(window.SeaGear&&SeaGear.draw(canvas,id))return;');s=get();
 fn('paintForgedRune','canvas,id','if(window.ForgeArt?.draw(canvas,id,"rune"))return;');s=get();
 // 정비소 가운데 큰 장비: 도트 칼 대신 새 장비 그림
 fn('weapon','c,cls,lv,cx,cy','if(window.SeaGear&&SeaGear.big(c,cls,lv,cx,cy))return;');s=get();
 fn('aidIcon','cv,k','if(window.SeaGear)return SeaGear.aid(cv,k);');s=get();
 rep('const c=cv.getContext("2d"),W=180,H=104,','if(cv.width!==540){cv.width=540;cv.height=312}const c=cv.getContext("2d"),W=180,H=104,');
 s=get();{const a='c.imageSmoothingEnabled=true;\n  c.clearRect(0,0,W,H);\n  if(cls)';must(s.includes(a),'정비소 장면');s=s.replace(a,()=>'c.setTransform(3,0,0,3,0,0);'+a)}
 set(s); rep('c.fillRect(44,38,88,25)','c.beginPath();c.ellipse(102,46,32,28,0,0,7);c.fill()');s=get();
 {const a='c.rotate(-.18);H2(-46,-3,48,6,';must(s.includes(a),'정비소 도구');s=s.replace(a,()=>'c.rotate(-.18);if(window.SeaGear&&SeaGear.tool(c)){c.restore();return rest()}H2(-46,-3,48,6,');
  // 도구를 그린 뒤 이어지는 불꽃 그리기를 함수로 묶어 두 길에서 함께 써요
  const b='  for(const q of parts){q.x+=q.vx;',e='anim.flash=Math.max(0,anim.flash-.02)}';const i=s.indexOf(b),j=s.indexOf(e,i);must(i>0&&j>i&&j-i<700,'불꽃');const body=s.slice(i,j+e.length);s=s.slice(0,i)+'rest()}'+s.slice(j+e.length);const h='c.setTransform(3,0,0,3,0,0);c.imageSmoothingEnabled=true;';must(s.includes(h),'자리');s=s.replace(h,()=>h+'const rest=()=>{'+body.slice(0,-1)+'};')}
 set(s);
 // 음악: 가락과 화음을 새로 지었어요 (빠르기와 소리 내는 방법은 그대로)
 {const m=s.match(/const FF_SCORE=\{[\s\S]*?\n\};/);must(m,'악보');s=s.replace(m[0],()=>'const FF_SCORE='+fs.readFileSync(__dirname+'/score.json','utf8').trim()+';')}
 // 첫 화면 이름
 s=s.replace(/ · V[\d.]+-beta-prep/g,'');
 // 머리말: 안 파는 상품·시험 안내 숨기기(app 가지 sync.sh 방식), 약관 창(app 가지 native.js 의 약관 보기에서 복사해 고침)
 must(s.includes('const FF_RELEASE=true'),'출시 모드');
 s=s.replace('<head>',()=>'<head><style>'+fs.readFileSync(__dirname+'/skin.css','utf8').replace(/\/\*[\s\S]*?\*\//g,'').replace(/\n+/g,'')+'</style><script>'+fs.readFileSync(__dirname+'/skin.js','utf8').replace(/^\s*\/\/.*$/gm,'').trim()+'</script>');
 set(s);
};
