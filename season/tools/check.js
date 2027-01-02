// 시즌이 저장·확률·가격·능력치를 건드리지 않는지 확인해요 (8801 서버를 켠 뒤 node season/tools/check.js)
const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const res={};
for(const mode of['없음','꺼짐','켜짐']){const c=await b.newContext({viewport:{width:390,height:844},isMobile:true,hasTouch:true,locale:'ko-KR'});const p=await c.newPage();let err=0,bad=0;p.on('pageerror',()=>err++);p.on('requestfailed',()=>bad++);
await p.goto('http://localhost:8801/index.html'+(mode==='켜짐'?'?season=fleet':''));await p.waitForTimeout(2500);if(mode!=='없음'){await p.addScriptTag({url:'/season/season.js'});await p.waitForTimeout(2000)}
const r=await p.evaluate(()=>({numbers:JSON.stringify([FORGE_ODDS,FORGE_STEP,FORGE_SAFE,TUNE,SHOP_PRICES,FATE_ROULETTE,HEROES,VARIANT_HEROES,BOSS_CATALOG,SLOT_SPECIALS,PERKS.map(x=>[x.id,x.desc]),[1,5,12,18,40].map(w=>waveInfo(w,'campaignFull')),slotWeights(createGame(7,undefined,'campaignFull',undefined,true).s)]),keys:Object.keys(localStorage).sort().join(),save:(localStorage.getItem(FF_SAVE_KEY)||'').length,on:document.documentElement.classList.contains('ffFleet')}));
res[mode]=r;console.log(mode,'| 시즌 화면',r.on,'| 저장 칸',r.keys,'| 저장 길이',r.save,'| 오류',err,'| 못 받은 파일',bad)}
console.log('숫자표 같음(없음=켜짐):',res['없음'].numbers===res['켜짐'].numbers,'길이',res['없음'].numbers.length,'| 저장 칸 같음:',res['없음'].keys===res['켜짐'].keys);await b.close()})()
