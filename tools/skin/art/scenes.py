# 모함·갑판·제어기·첫 화면 그림 (Blender) — python3 scenes.py <나올 폴더> [이름]
import sys,math,random
from ships import *
import ships
def carrier(k):
    k.loft([(-3.2,.5,.35,0),(-2.8,.95,.5,0),(-1,1.15,.55,0),(1.2,1.0,.45,0),(2.6,.6,.3,0),(3.4,.18,.12,0)],greeb=70)
    k.loft([(-2.9,.3,.25,0),(-.5,.42,.32,0),(1.4,.3,.24,0),(2.1,.08,.1,0)],k.T,x=1.45,mir=True,greeb=26)
    k.box((1.15,-.6,0),(.35,1.3,.14),k.D,.03,mir=True)
    k.box((0,1.1,.47),(.42,1.5,.05),k.D,.02);[k.box((.36,.0+.28*i,.53),(.02,.07,.01),k.G,0,mir=True) for i in range(9)]
    k.box((0,-1.3,.75),(.42,.55,.3),k.M,.05);k.box((0,-1.35,1.12),(.3,.36,.16),k.T,.04);k.box((0,-1.3,1.38),(.2,.22,.12),k.M,.03);k.box((0,-1.06,1.38),(.16,.02,.05),k.G,0);k.box((0,-.74,.82),(.3,.015,.04),k.G,0);k.box((0,-.98,1.12),(.24,.015,.04),k.G,0)
    k.ring((0,-1.45,1.75),.26,.03,k.T,(.5,0,0));k.cyl((0,-1.45,1.9),.015,1.0,k.D,'z',n=8)
    for x in(.35,.95):k.engine(x,-3.35,0,.28,.5)
    k.engine(1.5,-3.0,0,.2,.45)
    for y in(-1.9,-.2,.8,1.6):k.turret((.72,y,.48 if y<1 else .38),1.7)
    for y in(-2.1,-1.2,-.3,.6):k.turret((1.5,y,.3),1.3)
    k.lights([(1.0,-2.4+.33*i,.3) for i in range(13)],.03);k.lights([(1.82,-2.3+.3*i,.05) for i in range(11)],.025)
    k.wing([(1.5,-.9),(2.6,-2.1),(2.6,-2.9),(1.5,-2.5)],0,.08,k.M,.12)
def place(objs,loc,rot,sc):
    e=bpy.data.objects.new('p',None);bpy.context.collection.objects.link(e)
    for o in objs:
        if not o.parent:o.parent=e
    e.location=loc;e.rotation_euler=rot;e.scale=(sc,)*3
def cam(loc,look,lens,res,ortho=None):
    sc=bpy.context.scene;cd=bpy.data.cameras.new('c');c=bpy.data.objects.new('c',cd);bpy.context.collection.objects.link(c);sc.camera=c;cd.lens=lens;c.location=loc;c.rotation_euler=(Vector(loc)-Vector(look)).to_track_quat('Z','Y').to_euler();sc.render.resolution_x,sc.render.resolution_y=res
    if ortho:cd.type='ORTHO';cd.ortho_scale=ortho
def area(loc,look,e,col,s=3):
    L=bpy.data.lights.new('l','AREA');L.energy=e;L.size=s;L.color=hexc(col)[:3];o=bpy.data.objects.new('l',L);o.location=loc;o.rotation_euler=(Vector(loc)-Vector(look)).to_track_quat('Z','Y').to_euler();bpy.context.collection.objects.link(o)
def fleet(parts):
    for name,cls,v,loc,rot,sc in parts:
        a=ALLY[cls][v];k=K(a[1],a[2],a[3],random.Random(name));ally(cls,v,k);place(k.obs,loc,rot,sc)
def lobby(res,camloc,look,lens):
    reset();bpy.context.scene.cycles.samples=48;k=K('#dfe5f0','#2c4f9e','#6fd6ff',random.Random('lobby'),q=2.6);carrier(k);place(k.obs,(0,0,0),(0,0,0),1)
    fleet([('l1','storm',0,(-.9,4.0,-1.25),(.05,.12,.06),.5),('l2','rogue',0,(2.0,3.2,1.25),(0,-.25,-.05),.5),('l3','archer',2,(-2.5,1.2,1.5),(0,.2,.1),.42),('l4','mage',0,(2.3,1.6,-1.5),(0,0,-.1),.42)])
    cam(camloc,look,lens,res);area((-7,8,7),(0,0,0),2600,'#ffe9cf',5);area((8,2,1),(0,0,0),1300,'#4f8dff',5);area((-2,-9,5),(0,0,0),2400,'#ff8a4a',4);area((0,6,-5),(0,0,0),420,'#7a5cff',5)
def sc_lobby():lobby((1228,1538),(-4.6,11.6,4.0),(.1,.75,.0),42)
def sc_lobbyw():lobby((1400,941),(-6.2,10.6,3.2),(.35,.5,.1),47)
def sc_icon():
    reset();k=K('#eef2fa','#2c5ab8','#7fe0ff',random.Random('icon'),q=2);carrier(k);place(k.obs,(0,0,0),(0,.16,0),1);bpy.context.scene.cycles.samples=64
    cam((-3.9,9.0,3.9),(.15,.35,.28),58,(1024,1024));area((-6,7,7),(0,0,0),2300,'#fff0dc',4);area((8,1,1),(0,0,0),1500,'#4f8dff',5);area((-1,-9,5),(0,0,0),2600,'#ff8a4a',4)
def sc_deck():
    reset();bpy.context.scene.cycles.samples=48;k=K('#8f9cb8','#33508f','#6fd6ff',random.Random('deck'),'#232a40',q=1.9)
    k.loft([(-1.5,7.6,.3,0),(.15,7.3,.32,0),(.62,6.6,.25,-.05),(.8,6.2,.12,-.1)],k.M,12,pw=.25,greeb=34)
    for i in range(7):
        x=(i-3)*1.9;k.box((x,.05,.36),(.62,.5,.05),k.D,.03);k.ring((x,.05,.42),.34,.022,k.G,n=40);k.box((x,.05,.42),(.1,.02,.01),k.G,0)
    for x in(.95,2.85,4.75):k.turret((x,.42,.34),2.3)
    for x in(5.95,):k.box((x,.1,.55),(.28,.4,.28),k.T,.05,mir=True);k.box((x,.1,.95),(.16,.22,.14),k.M,.04,mir=True);k.ball((x,.1,1.22),.1,k.E,mir=True)
    k.box((0,.74,-.02),(5.8,.015,.02),k.G,0);k.lights([(.45+.42*i,.58,.2) for i in range(14)],.035)
    place(k.obs,(0,0,0),(0,0,0),1);cam((0,-7.5,7.2),(0,-.08,.1),50,(1440,400),12.4);area((-5,-4,8),(0,0,0),1500,'#fff0dc',5);area((6,5,3),(0,0,0),900,'#5f9dff',5);area((-6,6,2),(0,0,0),700,'#ff8a5a',4)
def console(res,camloc,look,lens,arm=True):
    reset();sc=bpy.context.scene;sc.cycles.samples=56;sc.render.film_transparent=False;k=K('#76839f','#2b3f74','#ff9a3c',random.Random('con'),'#1a2136');b=K('#76839f','#2b3f74','#5fd4ff',random.Random('c2'),'#141a2c')
    # 뒷벽과 바닥
    b.box((0,3.2,1.6),(7,.15,4),b.D,0);[b.box(((i-4)*1.5,3.0,1.8),(.10,.14,3.2),b.M,.04) for i in range(9)];[b.box(((i-3.5)*1.5,3.02,1.0+.0*i),(.34,.04,.03),b.G,0) for i in range(8)];[b.box(((i-3.5)*1.5,3.02,2.9),(.5,.05,.2),b.T,.03) for i in range(8)];b.box((0,0,-1.9),(7,4,.1),b.D,0)
    # 제어기 책상
    k.loft([(-.9,3.1,.16,0),(.9,2.9,.16,0)],k.M,16,pw=.22);k.box((0,-.93,-.04),(2.75,.03,.03),k.G,0);k.box((0,0,-.55),(2.1,.62,.42),k.T,.1);k.box((0,-.64,-.5),(1.5,.03,.22),k.D,.03);[k.box(((i-5)*.26,-.68,-.5),(.07,.02,.05),k.G if i%3 else k.M,0) for i in range(11)];k.box((0,0,-1.2),(1.5,.5,.4),k.D,.06);k.box((2.35,-.1,-.7),(.18,.5,.7),k.M,.06,(0,.25,0),mir=True)
    for x in(-1.05,0,1.05):k.ring((x,-.05,.17),.47,.03,k.G,n=6 if 0 else 48);k.cyl((x,-.05,.15),.42,.04,k.D,'z')
    k.box((2.2,.1,.35),(.3,.3,.2),k.T,.05,mir=True);k.box((2.2,-.17,.42),(.2,.03,.08),b.G,0,mir=True);k.cyl((2.55,.3,.9),.03,1.0,k.M,'z',mir=True);k.ball((2.55,.3,1.45),.09,b.E,mir=True)
    if arm:
        k.cyl((.0,.25,2.75),.34,.5,k.M,'z',r2=.5);k.cyl((0,.25,2.42),.24,.2,k.D,'z',r2=.34);k.ring((0,.25,2.34),.24,.05,k.G);k.ball((0,.25,2.2),.15,k.E)
        for x in(-1,1):k.box((x*1.1,.5,3.1),(.9,.12,.1),k.M,.04,(0,x*.28,0));k.cyl((x*.62,.35,2.7),.05,.7,k.T,'z',rot=(0,x*.6,0))
        for x in(-1.05,0,1.05):k.cyl((x*.5,.1,1.18),.014,2.05*math.hypot(1,x*.5),k.E,'z',n=8,rot=(0,math.atan2(-x,-1.95) if 0 else -math.atan2(-x,1.95),0))
    cam(camloc,look,lens,res);area((-4,-4,5),(0,0,0),260,'#9fc4ff',3);area((4,-3,4),(0,0,0),200,'#ffb27a',3);area((0,-.5,3),(0,0,0),120,'#ff9a3c',1);area((0,2.4,3.4),(0,3,1),120,'#3f7cff',4)
def sc_conwide():console((1881,836),(0,-7.6,2.7),(0,0,.52),50)
def sc_consq():console((1254,1254),(0,-9.2,3.1),(0,0,.55),50)
def sc_condesk():console((1672,941),(0,-7.0,2.6),(0,0,-.05),46,False)
if __name__=='__main__':
    for n in['lobby','lobbyw','icon','deck','conwide','consq','condesk']:
        if len(sys.argv)>2 and sys.argv[2]!=n:continue
        globals()['sc_'+n]();import os;bpy.context.scene.render.filepath=os.path.join(ships.OUT,'s_'+n+'.png');bpy.ops.render.render(write_still=True);bloom(bpy.context.scene.render.filepath);print('ok',n,flush=True)
