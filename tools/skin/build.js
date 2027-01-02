// 해구의 등불 만들기: 바탕 완성본(legal 0919f55 의 index.html)을 읽어 글·색·그림·저장 이름을 바꿔요.
// 쓰는 법: cd tools/skin && npm i && node build.js   (그림은 먼저 art/ 에 만들어 둬요: node art/render.js)
const fs=require('fs'),path=require('path'),cp=require('child_process'),acorn=require('acorn'),walk=require('acorn-walk');
const T=require('./terms.js'),REPO=path.resolve(__dirname,'../..'),BASE='0919f5517f69d44d2ebb17a44df3f114d4a61452',LOG=process.env.SKINLOG;
let s=cp.execFileSync('git',['-C',REPO,'show',BASE+':index.html'],{maxBuffer:1<<28}).toString();
const must=(c,m)=>{if(!c)throw new Error(m)};
const rep=(a,b,n=1)=>{const k=s.split(a).length-1;must(k>=1&&(n===0||k===n),'못 찾음/개수 다름('+k+'): '+a.slice(0,80));s=s.split(a).join(b)};

// 1) 안에 박힌 그림·글꼴은 잠깐 빼 둬요
const data=[];s=s.replace(/data:([\w/+.-]+);base64,[A-Za-z0-9+/=]+/g,m=>{data.push(m);return '@@D'+(data.length-1)+'@@'});

// 2) 개발 메모(주석)를 지워요
const SC=/<(script|style)([^>]*)>([\s\S]*?)<\/\1>/g;
const parse=(b,c)=>acorn.parse(b,{ecmaVersion:'latest',onComment:c?(bl,t,a,e)=>c.push([a,e,bl]):undefined});
s=s.replace(SC,(m,tag,at,b)=>{if(tag==='script'){const c=[];parse(b,c);for(const [a,e,bl] of c.reverse())b=b.slice(0,a)+(bl&&b.slice(a,e).includes('\n')?'\n':' ')+b.slice(e);
  const q=[];walk.full(parse(b),n=>{if(n.type==='TemplateElement'&&/\/\*/.test(n.value.raw)&&/[{;]/.test(n.value.raw))q.push(n)});
  q.sort((x,y)=>y.start-x.start).forEach(n=>{b=b.slice(0,n.start)+b.slice(n.start,n.end).replace(/\/\*[\s\S]*?\*\//g,'')+b.slice(n.end)})}
 else b=b.replace(/\/\*[\s\S]*?\*\//g,'');
 return '<'+tag+at+'>'+b.replace(/[ \t]+\n/g,'\n').replace(/\n{2,}/g,'\n')+'</'+tag+'>'});

// 3) 이름표
const L=['ko','en','ja','zh'],exact={ko:new Map,en:new Map,ja:new Map,zh:new Map};
const rowsM=s.match(/const FF_LOCALE_ROWS=`\n?([\s\S]*?)`/);must(rowsM,'번역표');
const rows=rowsM[1].split('\n').filter(x=>x.trim()).map(r=>r.split('|')),rowBy=new Map(rows.map(r=>[r[0],r]));
for(const line of fs.readFileSync(__dirname+'/names.txt','utf8').split('\n')){if(!line.trim()||line[0]==='#')continue;
 const [a,b]=line.split(' => '),n=b.split('|');let o=a.split('|');must(n.length===4,line);
 if(o.length===1){const r=rowBy.get(a);if(!r){console.error('번역표에 없음:',a);o=[a]}else o=r}
 o.forEach((x,i)=>x&&x!==n[i]&&!exact[L[i]].has(x)&&exact[L[i]].set(x,n[i]))}
const exactOnly=new Set(['룬 공명','Rune Resonance','Expedition relic','ルーン共鳴','符文共鸣','Ambush','Armor','Barrage','Reinforce']);
const longOK={ko:x=>x.length>=4||(x.length===3&&/ /.test(x)),en:x=>/ /.test(x)&&x.length>7,ja:x=>x.length>=4,zh:x=>x.length>=4||x==='炎术师'};
const inner={};for(const l of L)inner[l]=[...exact[l]].filter(([x])=>!exactOnly.has(x)&&longOK[l](x)).sort((a,b)=>b[0].length-a[0].length);

// 4) 한국어 조사 맞추기
const jong=c=>{const k=c.charCodeAt(0)-0xAC00;return k<0||k>11171?-1:k%28};
const J=[['을','를'],['이','가'],['은','는'],['과','와'],['으로','로'],['이에요','예요'],['이나','나'],['이라','라']];
const esc=x=>x.replace(/[.*+?^${}()|[\]\\]/g,'\\$&');
const reK=new Map;function koRep(t,a,b){if(!t.includes(a))return t;let r=reK.get(a);if(!r)reK.set(a,r=new RegExp((a[0]==='벽'?'(?<!방)':'')+esc(a)+'(으로|로|이에요|예요|이나|나|을|를|이|가|은|는|과|와)?(?![가-힣])|'+(a[0]==='벽'?'(?<!방)':'')+esc(a),'g'));
 return t.replace(r,(m,j)=>{if(!j)return b;const k=jong(b.slice(-1));if(k<0)return b+j;const p=J.find(p=>p.includes(j));let w=k===0?p[1]:p[0];if(p[0]==='으로'&&k===8)w='로';return b+w})}
// 안 겹치게: 이름은 자리표로 바꿔 두고 마지막에 풀어요
function tr(t,l){if(!t)return t;const core=t.trim();if(exact[l].has(core))return t.replace(core,()=>exact[l].get(core));
 const hold=[];for(const [a,b] of inner[l])if(t.includes(a)){hold.push(b);const mark='\uE000'+String.fromCharCode(0xE100+hold.length-1);
   t=l==='ko'?t.replace(new RegExp(esc(a)+'(으로|로|을|를|이|가|은|는|과|와)?(?![가-힣])|'+esc(a),'g'),(m,j)=>{if(!j)return mark;const k=jong(b.slice(-1)),p=J.find(p=>p.includes(j));return mark+(k===0?p[1]:p[0]==='으로'&&k===8?'로':p[0])}):t.split(a).join(mark)}
 for(const [a,b] of T[l])t=l==='ko'?koRep(t,a,b):l==='en'?t.replace(new RegExp((/^\w/.test(a)?'(?<![A-Za-z])':'')+esc(a)+(/\w$/.test(a)?'(?![a-z])':''),'g'),()=>b):t.split(a).join(b);
 return t.replace(/\uE000(.)/g,(m,c)=>hold[c.charCodeAt(0)-0xE100])}

// 5) 번역표 바꾸기 (칸마다 자기 말 규칙)
const seenRow=new Set,newRows=[];for(const r of rows){const n=r.map((c,i)=>i<4?tr(c,L[i]):c);if(seenRow.has(n[0]))continue;seenRow.add(n[0]);newRows.push(n.join('|'))}
for(const x of fs.readFileSync(__dirname+'/extra-rows.txt','utf8').split('\n')){if(!x.trim()||x[0]==='#')continue;const k=x.split('|')[0],i=newRows.findIndex(r=>r.split('|')[0]===k);if(i>=0)newRows[i]=x;else newRows.push(x)}
s=s.replace(rowsM[0],()=>'const FF_LOCALE_ROWS=`\n@@ROWS@@\n`');

// 6) 글자 조각마다 말 알아내기
const log=[],unsure=[];const HG=/[가-힣]/,KN=/[\u3040-\u30ff]/,CJ=/[\u4e00-\u9fff]/;
const SIMP=/[这们说请点击无选择开关战败胜时间风护队员进远险锁动报领继续释个张术观续结与为华钱买购卖资东车马鸟鱼龙绪达过还边运图页题复币级务击损坏环绕级满标顶项颗双盾测试验证显]/;
const isEn=w=>{const v=w.replace(/\{\w\}/g,'5');return !/^[A-Z0-9]+_/.test(v)&&/[A-Za-z]{2}/.test(v)&&!/[{};#]|px\b|^[.#\[]|url\(|\bvar\(|^https?:|xmlns|:not\(|^[a-z]+([A-Z][a-z]+)+|slotFx|ffDmg|\bbtn\b|\bpill\b|^bn |canvas|data-|^on $|sepia|brightness|cubic-bezier/.test(v)&&(/^[^a-zA-Z]*[A-Z]/.test(v)||/^[\d+%{(][^<>]* [a-z]/.test(v)||/^ /.test(v)||/^(today's|new in|vs |outside main|active now|forge energy|skill charge|no bitmap|train )/.test(v))};
function mark(raw,l){if(l!=='en'||!/</.test(raw))return tr(raw,l);return raw.split(/(<[^>]*>)/).map((x,i)=>i%2?x:tr(x,l)).join('')}
function doScript(b){const ast=parse(b),ed=[];
 walk.fullAncestor(ast,(n,_,anc)=>{anc=arguments.length?anc:anc;let v;if(n.type==='Literal'&&n.regex&&HG.test(n.regex.pattern)&&!/가-힣/.test(n.regex.pattern)){const o=b.slice(n.start,n.end).split(/([|()^])/).map(x=>HG.test(x)?tr(x,'ko'):x).join('');ed.push([n.start,n.end,o]);log.push('re\t'+n.raw+'\t'+o);return}if(n.type==='Literal'&&typeof n.value==='string')v=n.value;else if(n.type==='TemplateElement')v=n.value.cooked;else return;
  if(!v||v==='@@ROWS@@'||v.includes('@@ROWS@@'))return;let raw=b.slice(n.start,n.end),l;
  const pa=anc[anc.length-2];
  if(pa&&pa.type==='Property'&&pa.key===n&&!pa.computed&&!/^[A-Z ]+$/.test(v)&&!HG.test(v))return;
  if(HG.test(v))l='ko';else if(CJ.test(v)||KN.test(v)){
    if(KN.test(v))l='ja';
    for(let i=anc.length-2;i>=0&&!l;i--){const a=anc[i],c=anc[i+1];if(a.type==='Property'){const k=a.key.name||a.key.value;if(k==='ja')l='ja';else if(/^zh/.test(k||''))l='zh'}
      else if(a.type==='ArrayExpression'&&a.elements.length===4&&HG.test(b.slice(a.elements[0].start,a.elements[0].end))&&!CJ.test(b.slice(a.elements[1].start,a.elements[1].end))){const k=a.elements.indexOf(c);l=k===2?'ja':k===3?'zh':l}}
    if(!l&&SIMP.test(v))l='zh';
    if(!l){const box=anc.slice(0,-1).reverse().find(a=>/ArrayExpression|ObjectExpression|CallExpression/.test(a.type)),x=box?b.slice(box.start,box.end):'';l=KN.test(x)&&!SIMP.test(x)?'ja':'zh';unsure.push(l+' '+v.slice(0,40))}}
  else if(isEn(v))l='en';else return;
  const q0=n.type==='Literal'?raw[0]:'';let out=q0+mark(q0?raw.slice(1,-1):raw,l)+q0;if(out===raw)return;const q=raw[0];
  if(n.type==='Literal'&&(q==="'"||q==='"')){let body=out.slice(1,-1);const old=raw.slice(1,-1);body=body.replace(q==="'"?/(?<!\\)'/g:/(?<!\\)"/g,m=>'\\'+m);out=q+body+q}
  log.push(l+'\t'+raw.replace(/\n/g,'⏎').slice(0,300)+'\t'+out.replace(/\n/g,'⏎').slice(0,300));ed.push([n.start,n.end,out])});
 ed.sort((x,y)=>y[0]-x[0]);for(const [a,e,o] of ed)b=b.slice(0,a)+o+b.slice(e);parse(b);return b}
let out='',i=0,m;SC.lastIndex=0;const html=x=>x.split(/(<[^>]*>)/).map((p,k)=>k%2?p.replace(/(aria-label|title|content)="([^"]*[가-힣][^"]*)"/g,(z,a,v)=>/한국어|언어/.test(v)?z:a+'="'+tr(v,'ko')+'"'):HG.test(p)?tr(p,'ko'):/[A-Z]{3}/.test(p)?tr(p,'en'):p).join('');
while(m=SC.exec(s)){out+=html(s.slice(i,m.index))+'<'+m[1]+m[2]+'>'+(m[1]==='script'?doScript(m[3]):HG.test(m[3])?m[3].replace(/"([^"]*[가-힣][^"]*)"/g,(z,v)=>'"'+tr(v,'ko')+'"'):m[3])+'</'+m[1]+'>';i=SC.lastIndex}
s=out+html(s.slice(i));s=s.replace('@@ROWS@@',()=>newRows.join('\n'));

// 조합 이름은 게임 이름과 달라야 해요
for(const[a,b]of[['海溝の灯火','灯火の探査隊'],['海沟灯火','灯火深潜队']])s=s.replace(new RegExp('((?:fated|company|fate)\\w*:")'+a+'"'),'$1'+b+'"');
// 7) 영어 이름, 저장 이름
const NAMES={KAEL:'HOLGER',ELARA:'TESS',LYRIA:'IRIS',NOX:'WREN',SEREN:'AMELIE',RYDEN:'OTTO',ISOLDE:'MAREN',FYNN:'TAVI',NERIA:'YLVA',KIRA:'SENA',MIRA:'ELIN',ZEPHYR:'NILO',ORIN:'DORSAN',VALEN:'CORVIN',VERA:'OONA',SABLE:'KELDA',MEREK:'TOBIN',SOL:'BRAM',VEX:'MORRA',RIVEN:'LUCAN',AURELIA:'ODETTE',EON:'PIERS',VOLTA:'VIKA',TEMPEST:'MARLOW'};
for(const k in NAMES)s=s.replace(new RegExp('(["\'>])'+k+'(?=["\'<])','g'),'$1'+NAMES[k]);
s=s.replace(/FATE_FORGE/g,'LANTERN_TRENCH').replace(/FATE ?FORGE/g,'LANTERN TRENCH').replace(/fateforge/g,'lanterntrench').replace(/FateForge/g,'LanternTrench');

// 8) 나머지(색·그림·글꼴·화면 고침)는 look.js
require('./look.js')({get:()=>s,set:v=>{s=v},rep,data,must,REPO});
s=s.replace(/@@D(\d+)@@/g,(z,k)=>data[k]);
fs.writeFileSync(REPO+'/index.html',s);
if(LOG){fs.writeFileSync(LOG+'/log.tsv',log.join('\n'));fs.writeFileSync(LOG+'/rows.new',newRows.join('\n'));fs.writeFileSync(LOG+'/unsure.txt',unsure.join('\n'))}
console.log('완성',s.length,'바꾼 조각',log.length,'번역표',newRows.length,'애매',unsure.length);
require('child_process').execFileSync('python3',[__dirname+'/fixlang.py',REPO+'/index.html'],{stdio:'inherit'}); // 휴대폰 언어로 열기, 화면 제목 번역
require('child_process').execFileSync('python3',[__dirname+'/gptart.py',REPO+'/index.html'],{stdio:'inherit'});
require('child_process').execFileSync('python3',[__dirname+'/gpthall.py'],{stdio:'inherit'});
require('child_process').execFileSync('python3',[__dirname+'/gptface.py'],{stdio:'inherit'});
