/* 별바다 함대 시즌 (시안) — 완성본 index.html 맨 뒤에 붙는 별도 파일이에요.
   하는 일: 그림 바꿔 끼우기 · 글자 바꾸기 · 색. 저장 기록, 확률, 가격, 능력치는 읽지도 쓰지도 않아요.
   켜기: 기간(FROM~TO) 안이거나, 주소 뒤에 ?season=fleet. 지금은 기간이 비어 있어서 저절로 켜지지 않아요. */
(function(){"use strict";
 const FROM=null,TO=null,OFF_KEY="fateforge.season.off";
 const q=new URLSearchParams(location.search).get("season"),now=Date.now();
 let off=false;try{off=localStorage.getItem(OFF_KEY)==="1"}catch(e){}
 const inTime=FROM&&TO&&now>=Date.parse(FROM)&&now<Date.parse(TO);
 if(q==="off"||!(q==="fleet"||q==="fleetB"||inTime&&!off))return;
 const BASE=new URL(".",document.currentScript.src).href,root=document.documentElement,B=document.body;
 const link=document.createElement("link");link.rel="stylesheet";link.href=BASE+"season.css";document.head.insertBefore(link,document.head.firstChild);
 root.classList.add("ffFleet");if(q==="fleetB")root.classList.add("fleetB");
 const CLS=["guard","archer","mage","rogue","cleric","storm"],DEV=CLS.concat(["bomb","heal","skull","star"]);
 const img=n=>new Promise((ok,no)=>{const i=new Image();i.onload=()=>ok(i);i.onerror=no;i.src=BASE+"art/"+n+".webp"});
 /* 1) 글자: 게임의 번역 함수(ffText)가 지나가는 길에 시즌 낱말을 얹어요. 시안은 한국어만 넣었어요. */
 const WORDS=[["운명의 대장간","운명의 정비창"],["룬 제련소","장치 정비창"],["룬 제련기","장치 정비대"],["룬 제련","장치 가동"],["지금 제련","지금 가동"],["제련","가동"],["영웅 룬","함선 장치"],["대장간","정비창"],["제련기","정비대"],["영웅 도감","함장 도감"],["원정 시작","출항"],["첫 영웅 3명을 소환하세요","첫 함선 3척을 부르세요"],["시작 영웅 소환","첫 함선 부르기"],["원정대 소환","함대 합류"],["성벽","모함"],["출정","출격"],
  ["철벽 기사","방벽함"],["은빛 사수","저격함"],["화염술사","화염함"],["그림자 검사","잠행함"],["별빛 사제","수리함"],["폭풍술사","전격함"],
  ["좋은 숯","고급 냉각제"],["튼튼한 집게","안전 고정대"],["두드리기","정비"],["두드려요","정비해요"],["두드리","정비하"],["천둥 연쇄","연쇄 방전"],["화염 폭풍","불꽃 포격"],["별빛 축복","수리 물결"],["수호의 맹세","방벽 전개"],["관통 화살","관통포"],["그림자 참격","위상 절단"],
  ["황혼의 숲","황혼 성운"],["빙결 성채","얼음 고리"],["화산 요새","불꽃 행성"],["지역","구역"],["영웅","함장"],["해골","고장"],["폭탄","기뢰"]];
 const JOSA={"을":"를","은":"는","이":"가","과":"와"};
 const GEAR={"검":"방벽판","활":"관통포","지팡이":"불꽃 노심","쌍검":"위상 날","철퇴":"수리 고리","도끼":"방전 코일"},RANK={"낡은":"기본","벼린":"정비된","빛나는":"빛나는","명장의":"명장의","전설의":"전설의"};
 const say=s=>{s=s.replace(/(낡은|벼린|빛나는|명장의|전설의) ([가-힣]+)(?= \+|$)/g,(m,r,g)=>GEAR[g]?RANK[r]+" "+GEAR[g]:m);for(const[a,b]of WORDS)if(s.includes(a))s=s.split(a).join(b);return s.replace(/룬(을|은|과|이(?![가-힣]))?/g,(m,j)=>"장치"+(j?JOSA[j]:""))};
 if(typeof ffText==="function"){const base=ffText;ffText=function(v,l){const r=base.apply(this,arguments);return (l||ffLanguage)==="ko"&&typeof r==="string"?say(r):r}}
 /* 2) 아이콘: 직접 그린 선 그림 */
 const ICO={coin:'<circle cx="12" cy="12" r="8"/><path d="M12 7l4 5-4 5-4-5z"/>',gift:'<path d="M4 9h16v11H4zM3 6h18v3H3zM12 6v14M12 6C9 1 5 4 8 6M12 6c3-5 7-2 4 0"/>',cap:'<path d="M5 13a7 7 0 0114 0v4l-3 3H8l-3-3zM7 13h10v3H7zM12 6V3"/>',tool:'<path d="M3 20h18M7 20v-5l4-5 5 3M11 10l-1-3M16 13l2 3M9 4l2 3-3 1z"/>',go:'<path d="M12 2l4 8v7l-4-3-4 3v-7zM8 20l1-2M16 20l-1-2M12 22v-4"/>',home:'<path d="M12 2l3 7 6 7v3l-7-2-2 4-2-4-7 2v-3l6-7z"/>',map:'<path d="M5 18L9 7l7 4 3-6"/><circle cx="5" cy="18" r="2"/><circle cx="9" cy="7" r="2"/><circle cx="16" cy="11" r="2"/><circle cx="19" cy="5" r="1.5"/>',shop:'<path d="M12 3l8 4.5v9L12 21l-8-4.5v-9zM4 7.5l8 4.5 8-4.5M12 12v9"/>',more:'<circle cx="5" cy="12" r="1.3"/><circle cx="12" cy="12" r="1.3"/><circle cx="19" cy="12" r="1.3"/>',rock:'<path d="M9 5l6-1 5 5-1 7-6 4-7-2-3-6zM10 10l3 2-1 3M15 8l1 2"/>',atk:'<path d="M12 3l3 8-3-2-3 2zM5 12l2 6-2-1-2 1zM19 12l2 6-2-1-2 1zM12 14v6"/>',def:'<path d="M4 14a8 8 0 0116 0M7 15a5 5 0 0110 0M3 19h18"/>',bal:'<path d="M12 4v16M5 8h14M5 8l-2 6h4zM19 8l-2 6h4zM8 20h8"/>'};
 const svg=(k,c="")=>'<svg class="'+c+'" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round" aria-hidden="true">'+ICO[k]+'</svg>';
 const cap=(el,k,t)=>{if(!el||el.querySelector(".fleetCap"))return;const s=document.createElement("span");s.className="fleetCap";s.innerHTML=svg(k)+(t?"<span>"+t+"</span>":"");el.appendChild(s)};
 const H=document.getElementById("homeScreen");
 function lobby(){const t=H.querySelector(".ffTitle");if(t){t.dataset.fleet="별바다 함대";t.dataset.fleetSub="운명 원정대 시즌 1"}
  cap(document.getElementById("homeMissions"),"gift","임무 · 항해 보상");cap(document.getElementById("homeHero"),"cap","함장 도감");cap(document.getElementById("homeForge"),"tool","정비창");cap(document.getElementById("expedition"),"go","출항");
  const cur=H.querySelectorAll(".lobbyHead>.cCur,.lobbyHead>.lobbyCurrency");cur.forEach((c,i)=>{if(!c.querySelector(".fleetIco"))c.insertAdjacentHTML("afterbegin",svg(i?"coin":"gift","fleetIco"))});
  const N={home:["home","함교"],heroes:["cap","함장"],forge:["tool","정비"],codex:["map","항해도"]};H.querySelectorAll(".nav button").forEach(b=>{const v=N[b.dataset.nav]||(b.id==="cMore"?["more","더보기"]:["shop","상점"]);cap(b,v[0],v[1])});
  if(!H.querySelector(".fleetPlay")){const p=document.createElement("button");p.type="button";p.className="fleetPlay";p.innerHTML=svg("rock")+"<span>소행성 길<small>한 손가락으로 피하는 30초 항해</small></span><em>항해</em>";H.appendChild(p);const h=document.createElement("div");h.className="fleetHint";h.textContent="장치 셋을 맞춰 모함을 지켜요";H.appendChild(h)}}
 lobby();
 const ATTR=["data-verb","data-first-label","data-cap","data-h","data-summon"];
 const attrs=()=>{if(ffLanguage!=="ko")return;document.querySelectorAll("#battleScreen "+ATTR.map(a=>"["+a+"]").join(",#battleScreen ")).forEach(e=>ATTR.forEach(a=>{const v=e.getAttribute(a);if(v){const n=say(v);if(n!==v)e.setAttribute(a,n)}}))};
 const marks=()=>{attrs();document.querySelectorAll("#battleScreen .cForm").forEach(b=>{if(b.querySelector(".fleetIco"))return;b.insertAdjacentHTML("beforeend",svg({assault:"atk",fortress:"def",balanced:"bal"}[b.dataset.f]||"bal","fleetIco"))})};
 /* 3) 그림: 게임이 쓰는 그림 묶음의 칸에 맞춰 시즌 그림을 넣어 줘요 */
 Promise.all(["devices","ships","foes","arena"].map(img)).then(([dev,ships,foes,arena])=>{
  const sheet=(w,h,fn)=>{const c=document.createElement("canvas");c.width=w;c.height=h;const g=c.getContext("2d");g.imageSmoothingQuality="high";fn(g);return c.toDataURL()};
  battleArtV078.src=sheet(512,768,g=>CLS.forEach((c,r)=>{for(let k=0;k<4;k++){g.filter=k?"hue-rotate("+[0,18,-22,40][k]+"deg)":"none";g.drawImage(ships,r*384,0,384,384,k*128+2,r*128+2,124,124)}}));
  enemyArtV080.src=sheet(1600,960,g=>{for(let i=0;i<60;i++){const role=i<30?0:i<40?1:2;g.filter="brightness(1.5) saturate(1.25) "+(i%10?"hue-rotate("+(i%10)*-9+"deg) ":"")+"drop-shadow(0 0 5px #ff5c8acc)";g.drawImage(foes,role*384,0,384,384,i%10*160,Math.floor(i/10)*160,160,160)}});
  const put=(cv,id)=>{const k=DEV.indexOf(id);if(k<0)return false;const g=cv.getContext("2d"),w=cv.width,h=cv.height,dh=Math.min(h,w*190/240),dw=dh*240/190;g.save();g.setTransform(1,0,0,1,0,0);g.clearRect(0,0,w,h);g.imageSmoothingQuality="high";g.drawImage(dev,k%5*240,Math.floor(k/5)*190,240,190,(w-dw)/2,(h-dh)/2,dw,dh);g.restore();cv.classList.add("forgeIcon");return true};
  const draw0=ForgeArt.draw;ForgeArt.draw=(cv,id,kind)=>{if(kind==="rune"&&cv&&put(cv,id))return true;if(kind==="mark"&&typeof id==="number"&&cv&&(cv.closest(".ffSmith .slot")&&cv.width<200&&(cv.width=216,cv.height=171),true)&&put(cv,["star","heal","skull","bomb"][id]||"star"))return true;return draw0(cv,id,kind)};
  const tiles={};ForgeSolids.tile=id=>{if(!DEV.includes(id))return null;if(!tiles[id]){const c=document.createElement("canvas");c.width=228;c.height=180;put(c,id);tiles[id]=c}return tiles[id]};
  ForgeSolids.courtyard=(c,w,h)=>{c.imageSmoothingEnabled=true;c.drawImage(arena,0,0,w,h);return true};
  const reels=document.getElementById("reels"),fix=()=>reels.querySelectorAll(".reel:not(.turning):not(.spin)").forEach(r=>{const t=ForgeSolids.tile(r.dataset.stamp),c=r.querySelector("canvas");if(t&&c&&c.dataset.fleet!==r.dataset.stamp){c.width=228;c.height=180;c.getContext("2d").drawImage(t,0,0);c.dataset.fleet=r.dataset.stamp}});
  new MutationObserver(fix).observe(reels,{childList:true,subtree:true,attributes:true,attributeFilter:["class","data-stamp"]});fix();
  root.classList.add("ffFleetReady")});
 const smith=()=>{const s=document.querySelector(".ffSmith");if(!s)return;const on=s.querySelector(".who button.on");if(on){const v=String(CLS.indexOf(on.dataset.c));if(s.style.getPropertyValue("--fltShip")!==v)s.style.setProperty("--fltShip",v)}};
 new MutationObserver(()=>{marks();smith()}).observe(B,{childList:true,subtree:true});marks();
 if(typeof ffSetLanguage==="function")ffSetLanguage(ffLanguage);
})();
