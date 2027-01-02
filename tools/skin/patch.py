# 코드 손질: 글이 아닌 것들. 기능·확률·가격·밸런스는 건드리지 않아요.
import re,base64,io,os,sys
sys.path.insert(0,H+'/art')
def r(a,b,n=None):
    global s
    c=s.count(a);assert c>=1 and (n is None or c==n),(c,a[:90]);s=s.replace(a,b)
def uri(p,t):return f'data:{t};base64,'+base64.b64encode(open(p,'rb').read()).decode()
# ── 메모(주석) 지우기: 옛 이름과 만든 과정 메모가 남지 않게
import json,subprocess
open('/tmp/c.html','w',encoding='utf8').write(s)
js='''const fs=require('fs'),a=require('acorn');let s=fs.readFileSync('/tmp/c.html','utf8');const re=/<script>([\\s\\S]*?)<\\/script>/g;let m,cut=[];while(m=re.exec(s)){const b=m.index+8;a.parse(m[1],{ecmaVersion:'latest',allowReturnOutsideFunction:true,onComment:(k,t,x,y)=>cut.push([b+x,b+y,t.includes('\\n')])})}let o='',p=0;for(const [x,y,n] of cut){o+=s.slice(p,x)+(n?'\\n':' ');p=y}fs.writeFileSync('/tmp/c.html',o+s.slice(p));console.log(cut.length)'''
print('지운 메모',subprocess.check_output(['node','-e',js],cwd=H).decode().strip());s=open('/tmp/c.html',encoding='utf8').read()
s=re.sub(r'/\*(?:(?!\*/).)*\*/','',s,flags=re.S) if 0 else re.sub(r'(<style[^>]*>)(.*?)(</style>)',lambda m:m[1]+re.sub(r'/\*.*?\*/','',m[2],flags=re.S)+m[3],s,flags=re.S)
s=re.sub(r'\n[ \t]*(?=\n)','',s)
# ── 저장 이름과 안쪽 이름
s=s.replace('fateforge','astravane').replace('FATE_','NOVA_').replace('Fate','Nova').replace('fateW','novaW').replace('fate','nova')
# ── 그림
for i in range(3,73):
    f=f'{H}/art/out/{i}.webp'
    if i<70:s=s.replace(f'@@IMG{i}@@',uri(f,'image/webp'))
s=re.sub(r"window\.ffLocalAssets=\{[^}]*\}","window.ffLocalAssets={}",s)
# ── 글꼴 (Chakra Petch · Do Hyeon, 둘 다 OFL)
from fontTools import subset
from fontTools.ttLib import TTFont
N=H+'/node_modules/@fontsource/'
def sub(f,chars):
    o=subset.Options();o.flavor='woff2';o.layout_features=['*'];ft=TTFont(f);q=subset.Subsetter(o);q.populate(text=chars);q.subset(ft);b=io.BytesIO();ft.flavor='woff2';ft.save(b);return 'data:font/woff2;base64,'+base64.b64encode(b.getvalue()).decode()
ko=''.join(sorted(set(re.findall('[가-힣]',s))|set('가각간갇갈감갑값갓강갖같개객거건걸검것게격견결경계고곡곤골공과관광교구국군굴권귀규균그극근글금급기긴길김나날남내너네년노농누는능니다단달담당대더도독동두드득든들등따때또라락란람랑래량러런레려력련렬령로록론료루류르른를름리린림마막만많말망매머먼메면명모목몫못무문물미민밀바박반발방배백버번벌범법벽변별병보복본봉부북분불붙비빈빛사산살삼상새색생서석선설성세소속손송수숙순술스습시식신실심싸쓰아안알암압앞애액야약양어언얼업없에여역연열염영예오온올와완왕외요용우운울움원월위유육은을음응의이익인일임입있자작잔잘잠장재저적전절점접정제조족존종좋주준줄중즉증지직진질집차착찬참창찾채책처천철첫청체초촉총최추축출충취측층치친칠침카코크타탄탈태택터테토통투특파판패페편평폐포폭표품풍프플피필하학한할함합항해행향허험현혈형호혹화확환활황회획효후훈휴흐희히힘')))
s=s.replace('@@IMG0@@',uri(N+'chakra-petch/files/chakra-petch-latin-600-normal.woff2','font/woff2')).replace('@@IMG1@@',uri(N+'chakra-petch/files/chakra-petch-latin-700-normal.woff2','font/woff2'))
u=sub(N+'do-hyeon/files/do-hyeon-korean-400-normal.woff2',ko);s=s.replace('@@IMG2@@',u)
s=s.replace("src:local('Georgia'),","src:").replace("local('Georgia Bold'),local('Georgia-Bold'),","")
assert '@@IMG' not in s,s.count('@@IMG')
s=re.sub(r'Georgia,\s*serif','AstraUI,system-ui,sans-serif',s).replace('Georgia','AstraUI')
# ── 한국어 글자가 그림에 박혀 있던 곳: 이제 모든 언어가 살아 있는 글자를 써요
s=s.replace('html:not(:lang(ko))','html').replace('.hallLoaded:not(:lang(ko))','.hallLoaded').replace('html.hallLoaded:lang(ko)','html.hallLoaded:lang(xx)').replace('.originalPlates:lang(ko)','.originalPlates:lang(xx)')
m=re.search(r'let tl="";function titleArt\(\)\{.*?\n',s).group(0)
a=m.index('t.classList.remove("ffOwn")');e=m.index('i.onload');print(m[a:e+260])
s=s.replace(m,m[:a]+'t.classList.remove("ffOwn");i.alt={en:"ASTRAVANE",ja:"アストラヴェイン"}[l.slice(0,2)]||(l.startsWith("zh")?"星帆舰队":"아스트라베인");'+m[e:])
s=re.sub(r"for\(const \[selector,caption\] of Object\.entries\(\{.*?\}\)\)","for(const [selector,caption] of [])",s,flags=re.S)
# ── 장치 무늬
import importlib.util
RP=dict(re.findall(r"'(guard|archer|mage|rogue|cleric|storm)':\('#[0-9a-f]+','([^']+)'\)",open(H+'/art/ui.py').read()))
def sc(d):
    out=[]
    for c,a in re.findall(r'([A-Za-z])([^A-Za-z]*)',d):
        v=re.findall(r'-?[\d.]+',a)
        if c=='A':v=[v[i] if i%7 in(2,3,4) else '%g'%(float(v[i])*.48) for i in range(len(v))]
        else:v=['%.4g'%(float(x)*.48) for x in v]
        out.append(c+' '.join(v))
    return ''.join(out)
for k,d in RP.items():s,n=re.subn(r"(\b"+k+r":\['#[0-9a-f]{6}',')[^']+'",lambda m:m[1]+sc(d)+"'",s,count=1);assert n,k
# ── 함선은 몸을 구부리지 않아요: 앞으로 밀고 나가는 움직임만
r("const q=params(p),im=new ImageData(O,O)","const q=params(p);q.flap=q.arm=q.drag=q.br=0;q.lean*=.12;q.sx=1+(q.sx-1)*.35;q.sy=1+(q.sy-1)*.5;const im=new ImageData(O,O)")
r('c.save();c.globalAlpha*=al;c.imageSmoothingEnabled=false;','c.save();c.globalAlpha*=al;c.imageSmoothingEnabled=true;c.imageSmoothingQuality="high";')
r(' c.save();c.imageSmoothingEnabled=false;\n if(enemyArtV080Ready){',' c.save();c.imageSmoothingEnabled=true;c.imageSmoothingQuality="high";\n if(enemyArtV080Ready){')
r('const w=low()?0:Math.sin(e.stride||0)*(e.walk<1?1:0);','const w=low()?0:Math.sin(e.stride||0)*(e.walk<1?1:0)*.5;') if 'const w=low()?0:Math.sin(e.stride||0)*(e.walk<1?1:0);' in s else None
s=s.replace('#26D9B0','#59d0ff').replace('#26d9b0','#59d0ff').replace('#7fd8c4','#8ae6ff')
# ── 작은 점 그림은 새 그림이 준비되면 그려요
for f,k in(('paintItem','item'),('paintRune','rune')):
    a=f'function {f}(canvas,id){{if(window.ForgeArt?.draw(canvas,id,"{k}"))return;';r(a,f'function {f}(canvas,id){{if(!canvas)return;if(!window.ForgeArt){{setTimeout({f},250,canvas,id);return}}if(window.ForgeArt.draw(canvas,id,"{k}")||!/rune/.test("{k}")&&["home","heroes","forge","codex","coin","supply","rune","trophy","wall","sword","map","settings"].includes(id)||/rune/.test("{k}"))return;')
# ── 정비창 함포와 유물 그림
i=s.index(' function weapon(c,cls,lv,cx,cy){');j=s.index(' function symbol(cv,k)',i)
s=s[:i]+''' const gunArt=new Image();gunArt.src="guns.webp";
 function weapon(c,cls,lv,cx,cy){const k=["guard","archer","mage","rogue","cleric","storm"].indexOf(cls);if(k<0||!gunArt.naturalWidth)return;c.save();c.imageSmoothingEnabled=true;c.imageSmoothingQuality="high";if(lv>=3){c.shadowColor=lv>=9?"#ffb454":lv>=6?"#8ae6ff":"#5f8fe0";c.shadowBlur=lv>=9?9:lv>=6?7:4}c.drawImage(gunArt,0,k*200,600,200,Math.round(cx-48),Math.round(cy-16),96,32);c.restore();for(let i=0;i<Math.min(5,Math.floor(lv/2));i++){c.fillStyle=lv>=6?"#ffd08a":"#8ae6ff";c.fillRect(Math.round(cx-36+i*6),Math.round(cy+15),4,2)}}
'''+s[j:]
i=s.index(' window.ffPaintRelics=');j=s.index('window.ffRelicIds=',i)
s=s[:i]+''' const relicArt=new Image();relicArt.src="relics.webp";window.ffPaintRelics=root=>root.querySelectorAll("canvas.ffRelicIcon").forEach(c=>{const k=Object.keys(SP).indexOf(c.dataset.r);if(k<0)return;const go=()=>{c.width=c.height=96;c.getContext("2d").drawImage(relicArt,k*96,0,96,96,0,0,96,96)};relicArt.complete&&relicArt.naturalWidth?go():relicArt.addEventListener("load",go,{once:true})});'''+s[j:]
s=re.sub(r'("(?:skullBomb|starLure|callEdge|aegisMend|blastCore|pairSurge|twinHold|bloodForge|sharpEdge|masonHammer|bondSeal|luckyCoin|ultTome|quickHands|goldTooth|reaperMark)"): \[("[a-z.]{12}",? ?){12}\]',r'\1:1',s)
r('.ffRelicIcon{display:block;width:48px;height:48px;image-rendering:pixelated}','.ffRelicIcon{display:block;width:48px;height:48px}')
# ── 머리말
s=re.sub(r' · V[\d.]+-beta-prep','',s)
s=re.sub(r'<title>[^<]*</title>','<title>아스트라베인</title>',s)
css=open(H+'/extra.css',encoding='utf8').read();jsx=open(H+'/extra.js',encoding='utf8').read()
r('<head>','<head><style>'+css+'</style>')
i=s.rindex('</body>');s=s[:i]+'<script>'+jsx+'</script>'+s[i:]
