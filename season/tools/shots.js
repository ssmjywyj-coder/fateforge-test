// 시안 찍기: 저장소 폴더에서 python3 -m http.server 8801 을 켠 뒤 node season/tools/shots.js
// 게임 파일(index.html)은 바꾸지 않고, 열린 화면에만 season.js 를 얹어요.
const {chromium}=require('playwright');const path=require('path');const O=path.join(__dirname,'../mockups/');
(async()=>{const b=await chromium.launch();
const open=async(s='fleet')=>{const c=await b.newContext({viewport:{width:390,height:844},deviceScaleFactor:2,isMobile:true,hasTouch:true,locale:'ko-KR'});const p=await c.newPage();p.on('pageerror',e=>console.log('오류',e.message.slice(0,200)));await p.goto('http://localhost:8801/index.html?season='+s);await p.waitForTimeout(2500);await p.addScriptTag({url:'/season/season.js'});await p.waitForFunction(()=>document.documentElement.classList.contains('ffFleetReady'));await p.waitForTimeout(1500);return p};
let p=await open();await p.screenshot({path:O+'1-lobby.png'});
p=await open('fleetB');await p.screenshot({path:O+'4-lobby-B.png'});
p=await open();await p.click('#homeForge');await p.waitForTimeout(1200);/* 보기용: 시험 브라우저 안에서만 정비 기회 3번 */await p.evaluate(()=>{const m=game.s.meta;const f=m.forge||window.ffForgeState?.();console.log(JSON.stringify(f));if(f){f.hits=3;f.lv.guard=4}});await p.click('.ffSmithCard');await p.waitForTimeout(2000);await p.screenshot({path:O+'3-dock.png'});
p=await open();await p.click('#expedition');await p.waitForTimeout(2000);await p.click('#spin');await p.waitForTimeout(4500);await p.screenshot({path:O+'t0.png'});
for(let i=1;i<(process.env.ONLY?0:9);i++){await p.evaluate(()=>{const f=document.querySelector('#fight'),s=document.querySelector('#spin');const v=e=>e&&!e.disabled&&e.getClientRects().length;if(v(f))f.click();else if(v(s))s.click()});await p.waitForTimeout(1400);console.log(i,await p.evaluate(()=>game.s.phase+' w'+game.s.wave+' hp'+game.s.hp+' e'+game.s.enemyHp));await p.screenshot({path:O+'t'+i+'.png'})}
await b.close()})()
