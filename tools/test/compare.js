// 바탕 게임과 숫자 비교: 같은 씨앗, 같은 선택으로 게임 규칙만 돌려서 결과가 한 글자도 다르지 않은지 봐요
// node compare.js <바탕 폴더> <이 게임 폴더> [판 수]
const {open}=require('./lib'),crypto=require('crypto');
const sim=N=>{const F=k=>{try{return eval(k)}catch(e){return undefined}},opts=F('novaOptions')||F('fateOptions'),skip=F('skipNova')||F('skipFate'),re=F('rerollNova')||F('rerollFate');
 const num=o=>JSON.stringify(o,(k,v)=>typeof v==='string'&&/[가-힣]/.test(v)?'글':v).replace(/nova/g,'fate').replace(/Nova/g,'Fate');
 const out={};out.파도=num(Array.from({length:240},(_,i)=>waveInfo(i+1,'campaignFull',1,{wave:i+1,mode:'campaignFull',energyMode:true})));out.함선=num(allPlayableHeroes().map(h=>[h.id,h.classId,h.atk,h.def,h.type]));out.조정값=num(TUNE);
 out.성장값=num([COLLECTION_TEST,GEAR_TEST,FORGE_TICKETS,FORGE_AD_STRIKES,FORGE_AD_LIMIT,FORGE_MAX,FORGE_STOCK,FORGE_GOLD,DAILY_TASKS,ACHIEVEMENT_TASKS,WEEKLY_TASKS,PASS_TIERS,CHALLENGE_REWARD,REGION_FIRST_REWARD,ATTEND,HERO_MASTERY,VIDEO_MATERIALS]);
 out.튜닝확률=num(Array.from({length:FORGE_MAX},(_,i)=>forgeOdds(i)));out.조합=num([BONDS,OMENS,PATHS,RELIC_LINKS,WAVE_AFFIXES,PERKS.map(p=>[p.id,p.tier,p.w]),F('NOVA_ROULETTE')||F('FATE_ROULETTE'),(F('NOVA_RELICS')||F('FATE_RELICS')).map(r=>[r.id,r.unlock])]);
 const runs=[];let meta=null,waves=0,spins=0;
 for(let n=0;n<N;n++){let x=n*7919+13;const R=k=>{x=(x*1664525+1013904223)>>>0;return Math.floor(x/4294967296*k)};
  const g=createGame(n*104729+7,n%3===0?null:meta,'campaignFull',null,true),s=()=>g.s;let tr=[];let guard=0;
  while(guard++<6000&&!['win','lose'].includes(s().phase)){const p=s().phase;
   if(s().relicOffer){chooseRelic(g,s().relicOffer[R(s().relicOffer.length)]);continue}
   if(s().evoPending){const o=evolutionOptions(s(),s().evoPending);chooseEvolution(g,o[R(o.length)]||null);continue}
   if(s().roulettePending){spinRoulette(g);continue}
   if(p==='perk'){const c=s().choices||[];if(!c.length||R(9)===0){if(!skip(g))break}else{if(R(6)===0)re(g);choose(g,(s().choices)[R(s().choices.length)])}continue}
   if(p==='clear'||p==='regionClear'){if(s().pathOffer&&R(4))choosePath(g,s().pathOffer[R(s().pathOffer.length)]);waves++;if(!advance(g))break;continue}
   if(R(7)===0)setFormation(g,['balanced','assault','fortress'][R(3)]);
   if(canEngineSpin(s())&&(s().starterPending||R(5))){if(R(3)===0){const o=slotCallOptions(s());if(o&&o.length){const q=o[R(o.length)];setSlotCall(g,q.id||q)}}const r=spin(g);spins++;if(r)tr.push((r.reels||[]).join());if(r&&canNudge(s())&&R(2))nudge(g);continue}
   if(p==='prep'){if(!startBattle(g)&&s().phase==='prep'){if(!spin(g))break}continue}
   if(s().charge>=40&&R(3)===0)skill(g);tick(g)}
  settleRun(g);meta=JSON.parse(JSON.stringify(s().meta));runs.push(num({phase:s().phase,wave:s().wave,hp:s().hp,gold:s().gold,units:s().units,relics:s().relics,score:s().score,mat:meta.materials,forge:meta.forge,turn:s().allTurns,tr}))}
 out.판=runs;out.센것={waves,spins,phases:runs.map(r=>JSON.parse(r).phase+JSON.parse(r).wave)};return out};
(async()=>{const N=+process.argv[4]||60,r=[];for(const d of process.argv.slice(2,4)){const o=await open(d);r.push(await o.g.evaluate(`(${sim})(${N})`));await o.close()}
 let bad=0;for(const k of Object.keys(r[0])){if(k==='판')continue;const same=JSON.stringify(r[0][k])===JSON.stringify(r[1][k]);if(!same)bad++;console.log(same?'같음':'다름',k,k==='센것'?'':crypto.createHash('sha1').update(r[0][k]).digest('hex').slice(0,8)+' '+r[0][k].length+'글자')}
 const d=r[0].판.filter((x,i)=>x!==r[1].판[i]).length;bad+=d;console.log(`판 ${N}개 중 다른 판 ${d}개 · 막은 웨이브 ${r[0].센것.waves} · 가동 ${r[0].센것.spins}`);console.log([...new Set(r[0].센것.phases)].slice(0,14).join(' '));process.exit(bad?1:0)})()
