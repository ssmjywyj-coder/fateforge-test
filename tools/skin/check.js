// 기능 확인: 바탕과 새 파일의 코드에서 글자(문자열)만 빼고 똑같은지 견줘요. 다른 곳은 모두 적어요.
const fs=require('fs'),cp=require('child_process'),acorn=require('acorn'),path=require('path');const R=path.resolve(__dirname,'../..');
const sc=t=>[...t.replace(/data:[\w/+.-]+;base64,[A-Za-z0-9+/=]+/g,'D').matchAll(/<script[^>]*>([\s\S]*?)<\/script>/g)].map(m=>m[1]);
const tok=b=>{const o=[];for(const t of acorn.tokenizer(b,{ecmaVersion:'latest'}))o.push([/^(string|template|regexp)$/.test(t.type.label)?t.type.label:b.slice(t.start,t.end),t.start]);return o};
const A=sc(cp.execFileSync('git',['-C',R,'show','0919f5517f69d44d2ebb17a44df3f114d4a61452:index.html'],{maxBuffer:1<<28}).toString()),B=sc(fs.readFileSync(R+'/index.html','utf8')).slice(1);
console.log('코드 묶음',A.length,B.length);let same=0,n=0;A.forEach((a,i)=>{const x=tok(a),y=tok(B[i]);n+=x.length;if(x.length===y.length&&x.every((t,k)=>t[0]===y[k][0])){same++;return}let k=0;while(x[k]&&y[k]&&x[k][0]===y[k][0])k++;console.log('다름 #'+i,x.length,y.length,'|',B[i].slice(Math.max(0,y[k][1]-50),y[k][1]+70).replace(/\n/g,' '))});console.log('같은 묶음',same,'/',A.length,'낱말',n);
