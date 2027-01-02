// 글 조각 뽑기: 언어 상태를 따라가며 문자열을 모아요
const fs=require('fs'),acorn=require('acorn');const s=fs.readFileSync(process.argv[2]||'code.html','utf8');
const out=[];const re=/<script>([\s\S]*?)<\/script>/g;let m;
const hasC=t=>/[가-힣ぁ-んァ-ヶ一-鿿]/.test(t);
while(m=re.exec(s)){const base=m.index+8,src=m[1];let ast;try{ast=acorn.parse(src,{ecmaVersion:'latest',allowReturnOutsideFunction:true})}catch(e){console.error('PARSE',base,e.message);continue}
 (function w(n,lang){if(!n||typeof n!=='object')return;if(Array.isArray(n)){n.forEach(x=>w(x,lang));return}
  if(n.type==='Property'){const k=n.key.name||n.key.value;const L={ko:'ko',en:'en',ja:'ja',zh:'zh','zh-Hans':'zh'}[k];w(n.value,L||lang);if(n.computed)w(n.key,lang);return}
  if(n.type==='Literal'&&typeof n.value==='string'){out.push({a:base+n.start+1,b:base+n.end-1,l:lang,t:src.slice(n.start+1,n.end-1)});return}
  if(n.type==='TemplateElement'){out.push({a:base+n.start,b:base+n.end,l:lang,t:src.slice(n.start,n.end),tpl:1});return}
  for(const k in n)if(k!=='type'&&k!=='start'&&k!=='end')w(n[k],lang)})(ast,'')}
fs.writeFileSync('seg.json',JSON.stringify(out));console.log(out.length)
