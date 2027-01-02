# 다 그린 그림을 게임이 쓰는 모양으로 모아요 — python3 assemble.py <함선> <장면> <배경> <단추> → ../../../ 와 out/
import sys,os
from PIL import Image,ImageFilter,ImageEnhance,ImageDraw
SH,SC,BG,UI=sys.argv[1:5];H=os.path.dirname(os.path.abspath(__file__));ROOT=os.path.abspath(H+'/../../..');OUT=H+'/out';os.makedirs(OUT,exist_ok=True)
L=Image.LANCZOS;o=lambda d,n:Image.open(f'{d}/{n}.png').convert('RGBA')
def save(im,f,q=86,root=False,lossless=False):im.save((ROOT if root else OUT)+'/'+f+'.webp',quality=q,method=6,lossless=lossless,alpha_quality=92)
ORDER=["guard","isolde","orin","valen","archer","fynn","vera","sable","mage","neria","merek","sol","rogue","kira","vex","riven","cleric","mira","aurelia","eon","storm","zephyr","volta","tempest"]
SIX=ORDER[::4];ALPHA=["isolde","fynn","neria","kira","mira","zephyr"]
def crop(im,pad=.02):
    b=im.getchannel('A').point(lambda v:255 if v>36 else 0).getbbox();m=int(im.width*pad);return im.crop((max(0,b[0]-m),max(0,b[1]-m),min(im.width,b[2]+m),min(im.height,b[3]+m)))
def fit(im,w,h,by='c'):
    k=min(w/im.width,h/im.height);im=im.resize((max(1,round(im.width*k)),max(1,round(im.height*k))),L);c=Image.new('RGBA',(w,h));c.alpha_composite(im,((w-im.width)//2,(h-im.height) if by=='b' else (h-im.height)//2));return c
def atlas(names,cols,cell,f,pad=2,by='c'):
    rows=-(-len(names)//cols);A=Image.new('RGBA',(cols*cell,rows*cell))
    for i,n in enumerate(names):A.alpha_composite(fit(crop(o(SH,n)),cell-2*pad,cell-2*pad,by),(i%cols*cell+pad,i//cols*cell+pad))
    return A
save(atlas(['b_'+n for n in ORDER],4,128,'battle',3),'33',90);save(atlas(['b_'+n for n in SIX],3,128,'h'),'3');save(atlas(['b_'+n for n in ALPHA],3,128,'h'),'4')
save(atlas([f'e_{i:02d}' for i in range(60)],10,160,'e',3),'54',90)
save(atlas([f'e_{i:02d}' for i in(0,28,37,40, 7,26,36,41, 2,22,32,42)],4,128,'e'),'5')
save(atlas(['p_'+n for n in SIX],3,256,'p'),'6');save(atlas(['p_'+n for n in ALPHA],3,256,'p'),'7')
# 함선 초상 24장: 함종 색 성운 위에
import numpy as np
sys.argv=['x'];sys.path.insert(0,H);import space
COL={'guard':('#14224c','#2c66b8','#5a5cd0','#a0dcff'),'archer':('#10281f','#2c8c5c','#40a0a0','#c0ffd0'),'mage':('#2a1420','#b84828','#c06ca0','#ffd0a0'),'rogue':('#1c1238','#6a3cb8','#b04cb0','#e8c8ff'),'cleric':('#26202c','#a8803c','#a06070','#fff0c0'),'storm':('#0e2038','#2494b4','#4c64d0','#c0f4ff')}
for i,n in enumerate(ORDER):
    im=o(SH,'p_'+n);h=572;cls=SIX[i//4]
    if not os.path.exists(f'{BG}/pb_{cls}_{i%4}.png'):space.final(space.space(768,h,COL[cls],300+i,None,None,.8)*.62,.5).save(f'{BG}/pb_{cls}_{i%4}.png')
    b=o(BG,f'pb_{cls}_{i%4}');s=fit(crop(im,.01),700,500);sh=Image.new('RGBA',b.size);sh.alpha_composite(s,(34,36));g=sh.filter(ImageFilter.GaussianBlur(26));g.putalpha(g.getchannel('A').point(lambda v:int(v*.5)));b.alpha_composite(g);b.alpha_composite(sh);save(b.convert('RGB'),str(8+i),84)
for i in range(1,21):
    g=Image.open(f'{BG}/g_{i:02d}.png').convert('RGB');save(g.resize((720,600),L),str(33+i),82 if i>1 else 86)
save(Image.open(BG+'/g_arena.png').convert('RGB'),'arena',84,True)
def lobby(bg,ship,W,Hh,sw,pos):
    b=o(BG,bg).resize((W,Hh),L);s=crop(o(SC,ship),.0);s=s.resize((sw,round(s.height*sw/s.width)),L);x,y=pos;y=Hh-s.height if y is None else y;g=Image.new('RGBA',b.size);g.alpha_composite(s,(max(0,x),max(0,y)),(max(0,-x),max(0,-y)));q=g.filter(ImageFilter.GaussianBlur(40));q.putalpha(q.getchannel('A').point(lambda v:int(v*.35)));b.alpha_composite(q);b.alpha_composite(g);return b
lob=lobby("g_lobby","s_lobby",1228,1900,1160,(50,330));save(lob.convert('RGB'),'lobby-tall',86,True);save(lob.crop((0,180,1228,1718)).convert('RGB'),'63',80)
wide=lobby('g_lobbyw','s_lobbyw',1672,941,1080,(-40,None))
save(wide.convert('RGB'),'lobby-wide',86,True)
# 제어기
for a,b in(('s_conwide','smith-wide'),('s_consq','smith'),('s_condesk','anvil')):save(Image.open(f'{SC}/{a}.png').convert('RGB'),b,84,True)
for n in'controls regalia stones specials emblems marks plate badges guns gear relics crest-ko crest-en crest-ja crest-zh-Hans'.split():save(o(UI,n),n,90,True)
# 단추를 떼어 쓰는 큰 그림들
def over(base,ui,f):
    base=base.convert('RGBA');base.alpha_composite(o(UI,ui));save(base.convert('RGB'),f,88,True)
def dark(w,h):
    y=np.linspace(0,1,h)[:,None,None];a=np.array([9,14,34])*(1-y)+np.array([5,8,22])*y;return Image.fromarray(np.broadcast_to(a,(h,w,3)).astype('uint8'))
over(dark(898,1752),'hall-ui','hall-mobile');save(wide.convert('RGB'),'hall-reference',80,True)
m=dark(852,1846);m.paste(Image.open(BG+'/g_01.png').convert('RGB').resize((846,705),L).crop((0,120,846,630)).resize((846,510)) if 0 else Image.open(BG+'/g_arena.png').convert('RGB').resize((846,510),L),(3,83));over(m,'forge-ui','forge-mobile-reference')
m=dark(1672,941);m.paste(Image.open(BG+'/g_arena.png').convert('RGB').resize((1030,704),L),(2,83));over(m,'forge-pc-ui','forge-pc-reference');over(dark(852,1846),'stone-ui','stone-reference')
import base64,io
x=io.BytesIO();o(UI,'hammer').save(x,'PNG');open(ROOT+'/hammer.svg','w').write('<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 240 120"><image width="240" height="120" href="data:image/png;base64,'+base64.b64encode(x.getvalue()).decode()+'"/></svg>')
for i,k in zip([55,56,57,58,59,60,61,62,64,65,66,67,68,69,32],'frame assault fortress balanced spin gem auto x2 plate tabA tabI drumGold drumIron drumFrost trim'.split()):save(o(UI,'k_'+k).convert('RGB'),str(i),88)
# 앱 아이콘
ic=lobby('g_icon','s_icon',1024,1024,1120,(-50,200)).convert('RGB')
ic.save(H+'/icon-1024.png')
for f,z in(('icon-512',512),('icon-192',192),('icon-180',180),('favicon',48)):ic.resize((z,z),L).save(f'{ROOT}/{f}.png',optimize=True)
print('ok')
