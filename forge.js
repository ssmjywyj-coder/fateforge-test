// FATE FORGE • presentation only. The combat engine owns all outcomes.
const AnvilView = (() => {
  const marks = {
    guard:['#63fff1','M24 4L41 10Q42 31 24 44Q6 31 7 10Z M24 10V36 M15 15H33'],
    archer:['#abff8f','M11 5Q44 24 11 43L19 24Z M4 24H44M37 18L44 24L37 30'],
    mage:['#ff9843','M23 4Q42 18 38 32Q35 43 23 43Q3 42 11 19L16 24Q25 16 23 4Z M20 40Q17 34 25 25Q34 37 26 42'],
    rogue:['#da92ff','M39 4L42 7L37 17L18 34L13 29L31 10Z M8 24L24 40M14 34L6 42'],
    cleric:['#ffda79','M23 23L10 44M29 8A9 9 0 1 1 28.9 8M29 3V7M15 17H19M39 17H43M29 27V31M29 12V22M24 17H34'],
    storm:['#87c6ff','M29 3L8 28H22L18 45L41 18H27Z']
  };
  function engrave(el,id,rolling) {
    const key = rolling ? 'heat' : id;
    el.dataset.stamp=key;
    const m=marks[key];
    if(!m)return;
    el.style.setProperty('--fire',m[0]);
    el.insertAdjacentHTML('beforeend','<svg class="glyph" aria-hidden="true" viewBox="0 0 48 48"><path d="'+m[1]+'" stroke="currentColor" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round" fill="none"/></svg>');
  }
  function accent(c,id,t,x,y,reduced) {
    if(!marks[id]||t<0||t>=1)return;
    const p=reduced?.48:t, a=reduced?.55:Math.sin(Math.PI*t);
    c.save();
    const col=marks[id][0];
    c.lineJoin='round';c.lineCap='round';c.globalAlpha=a;
    c.strokeStyle=col;c.fillStyle=col;c.shadowColor=col;c.shadowBlur=reduced?0:6;
    const line=(points,w=2)=>{c.beginPath();points.forEach(([u,v],i)=>i?c.lineTo(u,v):c.moveTo(u,v));c.lineWidth=w;c.stroke()};
    if(id==='guard'){
      const h=55+28*p;
      const g=c.createLinearGradient(0,245-h,0,258);
      g.addColorStop(0,'#42ffe684');g.addColorStop(1,'#00afaa08');
      c.fillStyle=g;c.beginPath();c.moveTo(9,236);c.quadraticCurveTo(180,236-h*1.6,351,236);
      c.lineWidth=2.7;c.stroke();c.lineTo(351,262);c.lineTo(9,262);c.fill();
      for(let i=1;i<8;i++){let u=i/8,xx=9+342*u;line([[xx,237-3.2*h*u*(1-u)],[xx,249]],.8)}
      c.translate(45,183);c.scale(.82,.82);c.strokeStyle='#fff3bd';c.lineWidth=2.5;c.stroke(new Path2D(marks.guard[1]));
    } else if(id==='cleric'){
      for(let i=0;i<6;i++){let u=35+i*57,v=252-46*((p+i*.24)%1);line([[u-4,v],[u+4,v]]);line([[u,v-5],[u,v+5]])}
    } else if(id==='mage'){
      c.beginPath();c.ellipse(x,y,15+50*p,6+23*p,0,0,7);c.stroke();
      for(let i=0;i<10;i++){let u=i*2.4;c.fillRect(x+Math.sin(u)*41*p,y+Math.cos(u)*14-32*p,2,5)}
    } else if(id==='storm'){
      for(let i of [-1,1])line([[x,y],[x+10*i,y-16],[x+6*i,y-20],[x+25*i,y-36]],1.6);
    } else if(id==='rogue'){
      for(let i of [-1,1])line([[x-i*28,y-25],[x+i*10,y+5],[x+i*25,y+23]],3);
    } else {
      for(let i of [-1,0,1])line([[x-23+i*6,y+36],[x+i*6,y]],1.6);
    }
    c.restore();
  }
  function danger(c,boss,progress,blocked,reduced){
    if(!boss)return;
    c.save();c.translate(boss.x,boss.y);
    c.strokeStyle=blocked?'#6dffdd':'#ff993d';c.shadowColor=c.strokeStyle;
    c.shadowBlur=reduced?0:7;c.lineWidth=2.6;c.setLineDash([]); c.globalAlpha=.85;c.beginPath();c.ellipse(0,0,boss.size*.72,15,0,0,Math.PI*2);c.stroke();c.strokeStyle="#fff1ab";c.lineWidth=1.6;
    c.globalAlpha=.85;c.beginPath();c.ellipse(0,0,boss.size*.72,15,0,-Math.PI/2,Math.PI*(2*Math.min(1,progress)-.5));c.stroke();
    for(let j=0;j<12;j++){const v=j*Math.PI/6;c.beginPath();c.moveTo(Math.cos(v)*boss.size*.64,Math.sin(v)*13);c.lineTo(Math.cos(v)*boss.size*.79,Math.sin(v)*20);c.stroke()}
    c.restore();
  }
  const arena=new Image();arena.src='arena.png';return {engrave,accent,danger,arena};
})();
window.AnvilView=AnvilView;
(() => {
 const get=id=>document.getElementById(id);
 const lobby=get('homeScreen'), board=get('battleScreen'), press=get('spin');
 const title=document.createElement('div');
 title.className='ffTitle';
 title.innerHTML='<img alt="FATE FORGE" src="crest.png"><small></small>';
 lobby.append(title);
 const labels={
  ko:['운명 원정대','세 룬을 맞춰 성벽을 지켜요','룬 제련','첫 소환','제련 중','룬 제련기'],
  en:['FATE EXPEDITION','Match three runes to defend the wall','Forge','Summon','Forging','Rune forge'],
  ja:['運命の遠征隊','ルーンを揃えて城壁を守ろう','鍛造','初召喚','鍛造中','ルーン鍛造'],
  zh:['命运远征队','匹配三个符文，守卫城墙','锻造','首次召唤','锻造中','符文锻造']
 };
 const machine=board.querySelector('.forgeMechanical');
 const heading=document.createElement('div');heading.className='anvilHeading';machine.prepend(heading);
 const words=()=>labels[document.documentElement.lang.slice(0,2)]||labels.ko;
 function repaint(){
   const w=words();
   title.lastChild.textContent=w[0];
   lobby.querySelector('.lobbyActions').dataset.goal=w[1];
   heading.textContent=w[5];
   press.dataset.verb=w[2];
 }
 repaint();
 new MutationObserver(repaint).observe(document.documentElement,{attributes:true,attributeFilter:['lang']});
 const update=()=>{
   const w=words(),first=board.classList.contains('starterMode');
   const rolling=!!machine.querySelector('.reel.spin');
   const label=rolling?w[4]:first?w[3]:w[2];
   if(press.dataset.verb!==label)press.dataset.verb=label;
   if(press.getAttribute('aria-label')!==label)press.setAttribute('aria-label',label);
   machine.toggleAttribute('data-quiet',!!prefs.reduced || matchMedia('(prefers-reduced-motion:reduce)').matches);
   machine.classList.toggle('striking',rolling);
 };
 new MutationObserver(update).observe(get('reels'),{childList:true});
 new MutationObserver(update).observe(board,{attributes:true,attributeFilter:['class']});

 // Keep the real formation effects available even on narrow screens.
 const inspect=document.createElement('button');
 inspect.className='formationInfo';
 inspect.type='button';
 inspect.textContent='ⓘ';
 const sheet=document.createElement('dialog');
 sheet.className='formationTable';
 const caption=document.createElement('strong');
 const close=document.createElement('button');
 close.type='button';
 close.textContent='×';
 close.onclick=()=>sheet.close();
 sheet.append(caption,close);
 document.body.append(sheet);
 machine.append(inspect);
 const nameInfo=()=>{
   const [name,exit]=({ko:['진형 효과','닫기'],ja:['陣形効果','閉じる'],zh:['阵型效果','关闭'],en:['Formation effects','Close']})[document.documentElement.lang.slice(0,2)]||['Formation effects','Close'];
   inspect.setAttribute('aria-label',name);inspect.title=name;caption.textContent=name;
   sheet.setAttribute('aria-label',name);close.setAttribute('aria-label',exit);
 };
 nameInfo();
 new MutationObserver(nameInfo).observe(document.documentElement,{attributes:true,attributeFilter:['lang']});
 inspect.onclick=()=>{
   sheet.querySelectorAll('p').forEach(row=>row.remove());
   board.querySelectorAll('.cForm .ffFn').forEach(label=>{
     const row=document.createElement('p');
     for(const part of label.childNodes){
       const col=document.createElement('span');col.textContent=part.textContent;row.append(col);
     }
     sheet.append(row);
   });
   sheet.showModal();
 };
 sheet.onclick=e=>{if(e.target===sheet)sheet.close()};

 const stage=board.querySelector('.stage');
 function pinWarning(){
   const r=stage.ffRect ? stage.ffRect() : stage.getBoundingClientRect();
   if(!r.width)return;
   const style=document.body.style;
   style.setProperty('--warn-left',r.left+'px');
   style.setProperty('--warn-top',(r.top+37)+'px');
   style.setProperty('--warn-width',r.width+'px');
 }
 new ResizeObserver(pinWarning).observe(stage);
 window.addEventListener('resize',pinWarning);
 // Keep only whole bond labels in the compact strip. The row opens the full list.
 const bonds=document.querySelector('.ffBondRow');
 if(bonds){
   let id;
   const fit=()=>{
     cancelAnimationFrame(id);
     id=requestAnimationFrame(()=>{
       if(!bonds.clientWidth)return;
       const chips=[...bonds.querySelectorAll('.ffBond')];
       chips.forEach(n=>n.hidden=false);
       const available=bonds.clientWidth;
       let used=0,more=0;
       for(const item of bonds.children){
         if(!item.matches('.ffBond'))used+=item.offsetWidth+4;
       }
       const sizes=chips.map(n=>n.offsetWidth+4);
       chips.forEach((n,i)=>{
         if(more||used+sizes[i]>available-(i===chips.length-1?0:30)){n.hidden=true;more++}
         else used+=sizes[i];
       });
       if(more)bonds.dataset.more='+'+more;else delete bonds.dataset.more;
     });
   };
   new ResizeObserver(fit).observe(bonds);
   new MutationObserver(fit).observe(bonds,{childList:true});
   fit();
 }
 update();
})();

// Reuse the same artwork for inventory canvases, tutorials, forge rolls and call chips.
window.ForgeArt=(()=>{
 const runes=['guard','archer','mage','rogue','cleric','storm'], extra=['bomb','heal','skull','star'];
 const items=['home','heroes','forge','codex','coin','supply','rune','trophy','wall','sword','map','settings'];
 const pending=new WeakMap();
 const sources={};
 function load(file){
   const image=new Image();image.src=file+'.png';sources[file]=image;
 }
 ['emblems','marks','stones','specials'].forEach(load);
 function draw(cv,id,kind){
   if(!cv)return false;
   const nav=cv.closest('.nav button');
   if(nav)id=nav.dataset.nav|| (nav.id==='cMore'?'settings':id);
   if(cv.closest('#homeHero'))id='heroes';
   if(cv.closest('#homeForge'))id='forge';
   const isItem=kind==='item'&&items.includes(id);
   const file=kind==='mark'?'marks':isItem?'emblems':extra.includes(id)?'specials':'stones';
   const k=kind==='mark'?id:(isItem?items:extra.includes(id)?extra:runes).indexOf(id);
   if(k<0){pending.delete(cv);return false}
   const img=sources[file];
   if(!img.naturalWidth){
     const token=file+k;
     if(!img.complete&&pending.get(cv)!==token){
       pending.set(cv,token);
       img.addEventListener('load',()=>{if(pending.get(cv)===token)draw(cv,id,kind)},{once:true});
     }
     return false;
   }
   pending.delete(cv);
   const ctx=cv.getContext('2d'),w=cv.width,h=cv.height;
   let cols=file==='emblems'?4:file==='stones'?3:2;
   let sw=img.naturalWidth/cols,sh=img.naturalHeight/(file==='emblems'?3:2),sx=k%cols*sw,sy=Math.floor(k/cols)*sh;
   const hex=file==='stones'||file==='specials';
   if(file==='stones'){sx=48+k%3*480;sy=k<3?49:529;sw=480;sh=416}
   if(file==='specials'){sx=18+k%2*618;sy=k<2?41:658;sw=600;sh=527}
   ctx.save();ctx.setTransform(1,0,0,1,0,0);ctx.clearRect(0,0,w,h);ctx.imageSmoothingEnabled=true;ctx.imageSmoothingQuality='high';
   if(hex){
     ctx.beginPath();for(const [x,y] of [[0,.5],[.25,.065],[.75,.065],[1,.5],[.75,.935],[.25,.935]])ctx.lineTo(x*w,y*h);ctx.closePath();ctx.clip();
   }
   ctx.drawImage(img,sx,sy,sw,sh,0,hex?h*.065:0,w,hex?h*.87:h);ctx.restore();cv.classList.add('forgeIcon');return true;
 }
 document.querySelectorAll('.nav canvas, .lobbyHead canvas,.lobbyMenu canvas').forEach(c=>draw(c,c.dataset.item||c.dataset.ff||'supply','item'));
 return {draw};
})();

(()=>{const btn=document.getElementById('spin');
 const sync=()=>{
 const start=document.getElementById('battleScreen').classList.contains('starterMode');
 const txt=({ko:'룬 제련 · 첫 소환',en:'Forge · Summon',zh:'锻造 · 首次召唤',ja:'鍛造・初召喚'})[document.documentElement.lang.slice(0,2)];
 if(start&&txt)btn.dataset.firstLabel=txt;
 };
 sync();new MutationObserver(sync).observe(document.getElementById('battleScreen'),{attributes:true,attributeFilter:['class']});
 new MutationObserver(sync).observe(document.documentElement,{attributes:true,attributeFilter:['lang']});
})();

// The engine supplies the three outcomes. Only the stop callback can expose a result.
window.ForgeStroke=(()=>{
 const machine=document.querySelector('.forgeMechanical'),row=document.getElementById('reels');
 const head=document.createElement('div'),cover=document.createElement('div'),spark=document.createElement('div');
 head.className='strikeHead';cover.className='strikeCover';spark.className='strikeFlare';
 for(const el of [cover,head,spark]){el.setAttribute('aria-hidden','true');machine.appendChild(el)}
 const images=new Map(),pool=['guard','mage','storm','archer','rogue','cleric'];
 function stone(id){const slab=window.ForgeSolids?.tile(id);if(slab)return slab;
  if(images.has(id))return images.get(id);
  const cv=document.createElement('canvas');cv.width=cv.height=176;
  if(window.ForgeArt.draw(cv,id,'rune'))images.set(id,cv);
  return cv
 }
 const cap=t=>Math.min(1,Math.max(0,t)),smooth=t=>t*t*(3-2*t);
 let job=null,raf=0;
 function end(){cancelAnimationFrame(raf);job=null;machine.classList.remove('forgingNow');spark.getAnimations().forEach(a=>a.cancel())}
 function start(res,t,duration){
  end();
  const quiet=prefs.reduced||matchMedia('(prefers-reduced-motion:reduce)').matches;
  const cells=Array.from(row.children,(el,i)=>{
   const cv=document.createElement('canvas');cv.width=192;cv.height=164;cv.className='turnStone';cv.setAttribute('aria-hidden','true');el.appendChild(cv);
   const held=res.held===i;
   el.classList.add('turning');
   return {el,i,c:cv.getContext('2d'),id:res.reels[i],locked:held,period:[112,91,126][i],phase:[0,.37,.68][i]}
  });
  job={cells,quiet,owner:game,t,duration,contact:null};
  if(!quiet)machine.classList.add('forgingNow');
  frame()
 }
 function paint(cell,age){
  const {c,i,id,locked}=cell;c.clearRect(0,0,192,164);
  if(locked||job.quiet){c.drawImage(stone(locked?id:pool[i]),0,0,192,164);return}
  // Project adjacent faces onto the same rotating band. No blur over the glyphs.
  const p=age/cell.period+cell.phase;
  for(let k=Math.floor(p);k<=Math.floor(p)+1;k++){
   const d=p-k,theta=d*1.48,scale=Math.cos(theta),h=164*scale,w=192*(.84+.16*scale);
   const key=pool[(k+i*2)%pool.length];
   c.globalAlpha=.35+.65*scale;c.drawImage(stone(key),96-w/2,82+(i===1?-105:105)*Math.sin(theta)-h/2,w,h)
  }
  c.globalAlpha=1
 }
 function move(lift,angle,size){
   const wide=matchMedia('(max-width:899px),(orientation:portrait)').matches;
   const r=machine.getBoundingClientRect();
   const px=r.width*.54,py=r.height*(wide?.29:.38);
   const dx=0,dy=0;
   head.style.transform='translate('+dx+'px,'+(dy-lift*r.height)+'px) rotate('+angle+'deg) scale('+size+')';
   spark.style.left=px+'px';spark.style.top=py+'px';
 }
 function frame(){
   const j=job;if(!j)return;
   if(j.owner!==game||!row.isConnected){end();return}
   const now=performance.now(),age=now-j.t;
   if(j.contact===null){
     for(const cell of j.cells)if(!cell.locked||!cell.painted){paint(cell,age);cell.painted=true}
     if(!j.quiet){
       const rise=smooth(cap(age/(j.duration*.72)));
       const drop=cap(1-(j.duration-age)/Math.min(132,j.duration*.2))**2.1;
       move(.30*rise*(1-drop),22*rise*(1-drop),1.28);
     }
   }else return;
   raf=requestAnimationFrame(frame)
 }
 function lock(){
   const j=job;if(!j||j.contact!==null)return;
   j.contact=performance.now();
   for(const cell of j.cells){
     cell.locked=true;paint(cell,0);
     cell.el.dataset.stamp=cell.id
   }
   cancelAnimationFrame(raf);machine.classList.remove("forgingNow");
   if(j.quiet)return;
   move(0,0,1.28);
   spark.animate([{opacity:1,transform:'translate(-50%,-50%) scale(1.45)'},{opacity:1,offset:.14,transform:'translate(-50%,-50%) scale(1.34)'},{opacity:0,transform:'translate(-50%,-50%) scale(2.65)'}],{duration:320,easing:'ease-out'});
   row.animate([{filter:"brightness(1.35)"},{filter:"brightness(1)"}],{duration:155});
   for(let i=0;i<16;i++){
     const ember=document.createElement('i');
     ember.style.cssText='position:absolute;pointer-events:none;z-index:7;background:#fff6b1;box-shadow:0 0 5px 1px #ff8b16;border-radius:50%;width:3px;height:3px;left:'+spark.style.left+';top:'+spark.style.top;
     machine.appendChild(ember);
     const dx=(i%2?1:-1)*(9+(i*17)%30),dy=5+i*13%21;
     const path=(x,y,s)=>'translate('+x+'px,'+y+'px) scale('+s+')',w=machine.clientWidth/100;
     const anim=ember.animate([{transform:path(0,0,1)},{transform:path(dx*w*.65,-dy*w*.54,.85),offset:.43,opacity:1},{transform:path(dx*w,(10-dy*.38)*w,.25),opacity:0}],{duration:285+i%5*38,easing:'ease-out'});
     anim.onfinish=()=>ember.remove()
   }
 }
 return {start,lock,end};
})();

// Render the original button plates at their intended texture coordinates.
(()=>{
 const root=document.documentElement;
 const desktop=window.matchMedia('(min-width:900px) and (orientation:landscape)');
 const art={};
 function load(name,src,x,y,boxes){
  const image=new Image();
  image.onload=()=>{
   const sheet={};
   boxes.forEach(([left,top,w,h,start,end],idx)=>{
    const cv=document.createElement('canvas');cv.width=w;cv.height=h;
    const c=cv.getContext('2d');c.drawImage(image,x+left,y+top,w,h,0,0,w,h);
    const key=['assault','fortress','balanced','main'][idx];
    function save(suffix){sheet[key+suffix]='url('+cv.toDataURL()+')'}
    save('-ko');
    // Keep the edge, bevel and studs intact around translated text.
    const a=idx===3?.29:.19,b=idx===3?.71:.81;
    const yy=Math.round(a*h),hh=Math.round((b-a)*h);
    c.drawImage(image,x+left+start-12,y+top+yy,10,hh,start,yy,end-start,hh);
    save('');
    if(idx===3){
     // The shorter in-battle button uses the same finished surface.
     c.drawImage(image,x+left+start-12,y+top+yy,10,hh,Math.floor(w*.108),yy,end-w*.108,hh);
     save('-plain')
    }
   });
   art[name]=sheet;apply()
  };
  image.src=window.ffLocalAssets?.[src]||src
 }
 function apply(){
   const key=desktop.matches?'pc':'mobile',sheet=art[key];
   if(!sheet)return;
   for(const [k,url] of Object.entries(sheet))root.style.setProperty('--plate-'+k,url);
   root.classList.add('originalPlates')
 }
 desktop.addEventListener('change',apply);
 load('mobile','forge-mobile-reference.png',0,1470,[
  [26,13,264,96,129,217],[300,13,252,96,126,216],[562,12,264,97,136,223],[26,128,798,189,265,706]
 ]);
 load('pc','forge-pc-reference.png',1050,620,[
  [17,9,186,70,90,157],[211,9,186,70,92,156],[405,8,198,73,103,167],[16,96,588,164,195,523]
 ]);
})();

// Sample the approved illustrated stones as complete solids, including the front and side facets.
window.ForgeSolids=(()=>{
 const atlas={}, cache=new Map();
 const rects={
  guard:['forge-mobile-reference',178,992,176,135,[0,62,16,91,26,99,80,99,92,91,100,56,75,0,27,1]],
  archer:['forge-mobile-reference',335,1032,201,140,[0,62,5,92,23,99,78,99,94,92,100,61,72,1,26,1]],
  mage:['forge-mobile-reference',518,991,173,135,[0,58,10,93,23,99,79,99,93,91,100,58,73,1,26,1]],
  rogue:['stone-reference',156,976,178,143,[0,58,10,90,25,99,76,99,90,91,100,55,72,1,28,1]],
  cleric:['stone-reference',340,976,174,143,[0,57,10,90,25,99,76,99,90,91,100,57,72,1,28,1]]
 };
 for(const file of ['forge-mobile-reference','stone-reference','forge-pc-reference','specials','stones']){
  const img=new Image();atlas[file]=img;img.onload=()=>{cache.clear();display()};img.src=window.ffLocalAssets?.[file+'.png']||file+'.png'
 }
 function tile(id){
  if(cache.has(id))return cache.get(id);
  const [name,x,y,w,h,pts]=rects[id]||rects.rogue,img=atlas[name];if(!img.naturalWidth)return null;
  const cv=document.createElement("canvas");cv.width=228;cv.height=180;
  const c=cv.getContext("2d");c.beginPath();
  for(let i=0;i<pts.length;i+=2)c.lineTo(pts[i]*2.28,pts[i+1]*1.8);
  c.closePath();c.clip();c.drawImage(img,x,y,w,h,0,0,228,180);
  if(!rects[id]){
    const icon=document.createElement('canvas');icon.width=icon.height=192;
    if(!window.ForgeArt.draw(icon,id,'rune'))return null;
    c.beginPath();for(const [u,v] of [[.11,.485],[.29,.055],[.71,.055],[.89,.485],[.73,.855],[.27,.855]])c.lineTo(u*228,v*180);c.closePath();c.clip();
    c.fillStyle='#191819';c.fillRect(0,0,228,180);c.filter='brightness(.89) saturate(.85)';c.drawImage(icon,4,-12,220,182);
  }
  cache.set(id,cv);return cv
 }
 function display(){
  for(const el of document.querySelectorAll('#reels .reel:not(.turning):not(.spin)')){
    const id=el.dataset.stamp,src=tile(id);if(!src)continue;
    const cv=el.querySelector('canvas');if(!cv)continue;
    cv.width=228;cv.height=180;cv.getContext('2d').drawImage(src,0,0);el.classList.add('solidStone')
  }
 }
 new MutationObserver(display).observe(document.getElementById('reels'),{childList:true});
 display();
 function courtyard(c,w,h){
   const mobile=matchMedia('(max-width:899px),(orientation:portrait)').matches;
   const image=atlas[mobile?'forge-mobile-reference':'forge-pc-reference'];
   if(!image.naturalWidth)return false;
   c.drawImage(image,...(mobile?[3,83,846,510]:[2,83,1030,704]),0,0,w,h);return true
 }
 return {tile,courtyard}
})();
(()=>{const m=document.querySelector('.forgeMechanical');function title(){m.dataset.summon=({ko:"첫 영웅 3명을 소환하세요",en:"Summon your first 3 heroes",ja:"最初の英雄3人を召喚しよう",zh:"召唤首批3名英雄"})[document.documentElement.lang.slice(0,2)]||"Summon your first 3 heroes"}title();new MutationObserver(title).observe(document.documentElement,{attributes:true,attributeFilter:["lang"]})})();

(()=>{const board=document.getElementById('battleScreen'),h=board.querySelector('.anvilHeading');
const sync=()=>{const l=document.documentElement.lang.slice(0,2),caption=({ko:['룬 제련기','출정 준비'],en:['Rune forge','Deploy'],ja:['ルーン鍛造','出陣準備'],zh:['符文锻造','出征准备']})[l];if(!caption)return;
const text=caption[board.dataset.phase==='prep'&&!board.classList.contains('starterMode')?1:0];if(h.textContent!==text)h.textContent=text};
const ob=new MutationObserver(sync);ob.observe(board,{attributes:true,attributeFilter:['data-phase','class']});ob.observe(document.documentElement,{attributes:true,attributeFilter:['lang']});sync()})();

// Home artwork: retain live labels, counters, badges and original hit targets.
(() => {
 const sheet=new Image();
 sheet.onload=()=>{
   function plate(name,x,y,w,h,patches){
     const surface=document.createElement('canvas');
     surface.width=w; surface.height=h;
     const ctx=surface.getContext('2d');
     ctx.drawImage(sheet,x,y,w,h,0,0,w,h);
     for(const [left,top,width,height,source,strip] of patches)
       ctx.drawImage(sheet,x+source,y+top,strip,height,left,top,width,height);
     document.documentElement.style.setProperty('--hall-'+name,'url('+surface.toDataURL()+')');
   }
   plate('gate',59,1575,79,58,[]);
   plate('helmet',198,1575,76,58,[]);
   plate('anvil',337,1575,80,58,[]);
   plate('book',482,1575,78,58,[]);
   plate('reward',179,1073,542,112,[[199,22,302,68,196,8]]);
   plate('heroes',41,1198,398,101,[[170,19,184,62,163,10]]);
   plate('forge',459,1198,398,101,[[180,19,184,62,173,11]]);
   plate('go',28,1364,840,168,[[224,39,354,85,144,72]]);
   plate('tabs',16,1550,866,158,[74,221,362,505,650,789].map((cx,i)=>[cx-(i===5?62:46),82,i===5?124:92,42,[27,165,304,451,592,732][i],6]));
   plate('chest',575,14,112,65,[[67,15,32,36,61,7]]);
   plate('coins',707,14,181,65,[[72,14,54,38,65,7]]);
   document.documentElement.classList.add('hallLoaded');
 };
 sheet.src=window.ffLocalAssets?.['hall-mobile.png']||'hall-mobile.png';
})();
// Select Korean display lettering only while the live action matches it.
function bindHallLettering(){
 const home=document.getElementById('homeScreen');
 if(!home)return;
 for(const [selector,caption] of Object.entries({
   '#homeMissions':'미션 · 원정 보상','#homeHero':'영웅 도감','#homeForge':'룬 제련소',
   '#expedition':'원정 시작','.ffTitle':'운명 원정대'
 })){
   const element=home.querySelector(selector);
   if(!element)continue;
   const sync=()=>element.classList.toggle('hallLettering',element.textContent.trim()===caption);
   new MutationObserver(sync).observe(element,{childList:true,subtree:true,characterData:true});
   sync();
 }
}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',bindHallLettering);
else bindHallLettering();
