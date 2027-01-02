const {chromium}=require('playwright'),fs=require('fs');(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const p=await b.newPage();p.on('console',m=>/error/i.test(m.type())&&console.log(m.text().slice(0,400)));p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto('http://localhost:8802/index.html');await p.waitForFunction('window.READY',null,{timeout:60000});fs.mkdirSync('out',{recursive:true});
const only=process.argv[2];const sv=async(n,e)=>{if(only&&!n.match(only))return;const d=await p.evaluate(e);fs.writeFileSync('out/'+n+'.png',Buffer.from(d.split(',')[1],'base64'))};
for(const i of['guard','archer','mage','rogue','cleric','storm'])await sv('ship-'+i,`ART.sprite('ship','${i}')`);
for(const i of['drone','cruiser','boss'])await sv('foe-'+i,`ART.sprite('foe','${i}')`);
await sv('lobby','ART.lobby()');await sv('arena','ART.arena()');await sv('dock','ART.dock()');await sv('dock-empty','ART.dock(1672,941,{arm:false})');await sv('dock-wide','ART.dock(1881,836)');await sv('lobby-b',`ART.lobby(1170,1950,{trim:'#c9953a',p1:'#0c4a44',p2:'#e0c98a',c1:'#0f6a5a',c2:'#b9862f'})`);await b.close()})()
