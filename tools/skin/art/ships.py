# 함선 그림 만들기 (Blender bpy, 모두 코드로 만든 도형) — 아스트라베인 스킨판
# 쓰는 법: python3 ships.py <나올 폴더> [이름 일부]
import warnings;warnings.filterwarnings('ignore')
import bpy,bmesh,math,random,sys,os
from mathutils import Vector,Euler,Matrix
OUT=sys.argv[1] if len(sys.argv)>1 else '.';PICK=sys.argv[2] if len(sys.argv)>2 else ''
os.makedirs(OUT,exist_ok=True)
def hexc(h,k=1):
    h=h.lstrip('#');f=lambda c:(c/12.92 if c<=.04045 else ((c+.055)/1.055)**2.4)
    return tuple(f(int(h[i:i+2],16)/255)*k for i in (0,2,4))+(1,)
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s=bpy.context.scene;s.render.engine='CYCLES';c=s.cycles;c.samples=28;c.use_denoising=True;c.max_bounces=4;c.device='CPU'
    s.render.film_transparent=True;s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast';s.view_settings.exposure=.15
    s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA'
    w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.10,.15,.30,1);w.node_tree.nodes['Background'].inputs[1].default_value=.55
def hullmat(col,metal=.55,rough=.38,scale=3.2,line=.022,dirt=.25):
    m=bpy.data.materials.new('hull');m.use_nodes=True;n=m.node_tree.nodes;l=m.node_tree.links;b=n['Principled BSDF']
    t=n.new('ShaderNodeTexCoord');mp=n.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1,.62,1.4);l.new(t.outputs['Object'],mp.inputs[0])
    sp=n.new('ShaderNodeSeparateXYZ');l.new(t.outputs['Object'],sp.inputs[0]);ad=n.new('ShaderNodeMath');ad.operation='MULTIPLY_ADD';ad.inputs[1].default_value=.83;l.new(sp.outputs[2],ad.inputs[0]);l.new(sp.outputs[0],ad.inputs[2]);cb=n.new('ShaderNodeCombineXYZ');l.new(sp.outputs[1],cb.inputs[0]);l.new(ad.outputs[0],cb.inputs[1])
    def brick(sc,mort,off):
        q=n.new('ShaderNodeTexBrick');q.offset=off;q.inputs['Scale'].default_value=sc;q.inputs['Mortar Size'].default_value=mort;q.inputs['Mortar Smooth'].default_value=.2;q.inputs['Color1'].default_value=(1,1,1,1);q.inputs['Color2'].default_value=(.42,.46,.55,1);q.inputs['Mortar'].default_value=(.08,.09,.13,1);q.inputs['Brick Width'].default_value=.62;q.inputs['Row Height'].default_value=.34;l.new(cb.outputs[0],q.inputs['Vector']);return q
    q1=brick(scale*.62,.012,.37);q2=brick(scale*1.9,.02,.5)
    mx=n.new('ShaderNodeMixRGB');mx.blend_type='MULTIPLY';mx.inputs[0].default_value=.35;l.new(q1.outputs[0],mx.inputs[1]);l.new(q2.outputs[0],mx.inputs[2])
    d=n.new('ShaderNodeMixRGB');d.blend_type='MULTIPLY';d.inputs[0].default_value=.8;d.inputs[1].default_value=hexc(col);l.new(mx.outputs[0],d.inputs[2]);l.new(d.outputs[0],b.inputs['Base Color']);r=mx
    b.inputs['Metallic'].default_value=metal;b.inputs['Roughness'].default_value=rough
    bp=n.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.35;bp.inputs['Distance'].default_value=.03;l.new(r.outputs[0],bp.inputs['Height']);l.new(bp.outputs[0],b.inputs['Normal'])
    return m
def glow(col,k=7):
    m=bpy.data.materials.new('glow');m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=hexc(col);b.inputs['Emission Color'].default_value=hexc(col);b.inputs['Emission Strength'].default_value=k;return m
def glass(col,al=.28):
    m=bpy.data.materials.new('glass');m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=hexc(col);b.inputs['Emission Color'].default_value=hexc(col);b.inputs['Emission Strength'].default_value=1.1;b.inputs['Alpha'].default_value=al;b.inputs['Roughness'].default_value=.1;return m
def plasma(a,b):
    m=bpy.data.materials.new('pl');m.use_nodes=True;n=m.node_tree.nodes;l=m.node_tree.links;p=n['Principled BSDF'];x=n.new('ShaderNodeTexNoise');x.inputs['Scale'].default_value=3.4;x.inputs['Detail'].default_value=7;x.inputs['Distortion'].default_value=1.6
    r=n.new('ShaderNodeValToRGB');e=r.color_ramp.elements;e[0].position=.36;e[0].color=tuple(c*.25 for c in hexc(a)[:3])+(1,);e[1].position=.68;e[1].color=(1,.97,.9,1);q=e.new(.52);q.color=hexc(b);l.new(x.outputs[0],r.inputs[0]);l.new(r.outputs[0],p.inputs['Emission Color']);p.inputs['Emission Strength'].default_value=1.5;p.inputs['Base Color'].default_value=(0,0,0,1);return m
class K:
    def __init__(s,main,trim,light,rng,dark='#2a3144',q=1):
        s.M=hullmat(main,scale=3.2*q);s.T=hullmat(trim,.5,.34,4.5*q);s.D=hullmat(dark,.8,.42,5*q);s.G=glow(light,1.5);s.E=glow(light,1.9);s.S=glass(light);s.r=rng;s.light=light;s.trim=trim;s.obs=[]
    def add(s,o,m,bevel=.03,smooth=False):
        o.data.materials.clear();o.data.materials.append(m);s.obs.append(o)
        if bevel:
            b=o.modifiers.new('b','BEVEL');b.width=bevel;b.segments=2;b.limit_method='ANGLE';b.angle_limit=.6
        if smooth:
            for p in o.data.polygons:p.use_smooth=True
        return o
    def mesh(s,vs,fs):
        me=bpy.data.meshes.new('m');me.from_pydata(vs,[],fs);me.validate();o=bpy.data.objects.new('m',me);bpy.context.collection.objects.link(o)
        bm=bmesh.new();bm.from_mesh(me);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(me);bm.free();return o
    # 단면을 이어 만든 선체: (y, 반폭, 반높이, z)
    def loft(s,secs,m=None,n=8,x=0,pw=.62,bevel=.03,mir=False,rot=0,greeb=0):
        for sx in ((1,-1) if mir else (1,)):
            vs=[];fs=[]
            for y,w,h,z in secs:
                for i in range(n):
                    a=(i+.5)/n*math.tau;c,q=math.cos(a),math.sin(a)
                    vs.append((sx*x+w*math.copysign(abs(c)**pw,c),y,z+h*math.copysign(abs(q)**pw,q)))
            for j in range(len(secs)-1):
                for i in range(n):fs.append((j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i))
            fs.append(tuple(range(n)));fs.append(tuple((len(secs)-1)*n+i for i in range(n)))
            s.add(s.mesh(vs,fs),m or s.M,bevel)
            if greeb:
                for _ in range(greeb*2):
                    k=s.r.randrange(len(secs)-1);t=s.r.random();a,b=secs[k],secs[k+1];y,w,h,z=[a[i]+(b[i]-a[i])*t for i in range(4)]
                    u=s.r.uniform(-.55,.55);e=s.r.uniform(.025,.075)
                    s.box((sx*x+u*w,y,z+h*.9),(e*1.3,e*s.r.uniform(1,2.8),s.r.uniform(.03,.10)),s.r.choice([s.M,s.D,s.D,s.T]),.008)
    def box(s,p,d,m=None,bevel=.02,rot=(0,0,0),mir=False):
        for sx in ((1,-1) if mir else (1,)):
            R=Euler((rot[0],sx*rot[1],sx*rot[2])).to_matrix();q=Vector((sx*p[0],p[1],p[2]))
            vs=[tuple(R@Vector((i*d[0],j*d[1],l*d[2]))+q) for i in(-1,1) for j in(-1,1) for l in(-1,1)]
            s.add(s.mesh(vs,[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]),m or s.M,bevel)
    def cyl(s,p,r,L,m=None,axis='y',n=20,mir=False,r2=None,bevel=.015,rot=None):
        for sx in ((1,-1) if mir else (1,)):
            R={'y':(math.pi/2,0,0),'z':(0,0,0),'x':(0,math.pi/2,0)}[axis] if rot is None else (rot[0],sx*rot[1],sx*rot[2])
            bpy.ops.mesh.primitive_cone_add(vertices=n,radius1=r,radius2=r if r2 is None else r2,depth=L,location=(sx*p[0],p[1],p[2]),rotation=R);s.add(bpy.context.object,m or s.D,bevel)
    def ball(s,p,r,m=None,sc=(1,1,1),mir=False,ico=False):
        for sx in ((1,-1) if mir else (1,)):
            if ico:bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2,radius=r,location=(sx*p[0],p[1],p[2]))
            else:bpy.ops.mesh.primitive_uv_sphere_add(segments=32,ring_count=18,radius=r,location=(sx*p[0],p[1],p[2]))
            o=bpy.context.object;o.scale=sc;s.add(o,m or s.M,0,not ico)
    def ring(s,p,R,r,m=None,rot=(0,0,0),n=48):
        bpy.ops.mesh.primitive_torus_add(major_radius=R,minor_radius=r,major_segments=n,minor_segments=10,location=p,rotation=rot);s.add(bpy.context.object,m or s.T,0,n>20)
    # 날개: 평면 다각형을 두께 있게
    def wing(s,pts,z=0,th=.05,m=None,dz=0,mir=True,bevel=.02):
        for sx in ((1,-1) if mir else (1,)):
            n=len(pts);x0=min(p[0] for p in pts);x1=max(p[0] for p in pts)or 1
            f=lambda x:z+dz*(x-x0)/max(.01,x1-x0);tk=lambda x:th*(1-.6*(x-x0)/max(.01,x1-x0))
            vs=[(sx*x,y,f(x)+tk(x)) for x,y in pts]+[(sx*x,y,f(x)-tk(x)) for x,y in pts]
            fs=[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)]
            s.add(s.mesh(vs,fs),m or s.M,bevel)
    def engine(s,x,y,z,r,L=.4,mir=True):
        mir=mir and x!=0
        s.cyl((x,y,z),r,L,s.D,mir=mir,r2=r*.82,rot=(math.pi/2,0,0));s.cyl((x,y-L*.5,z),r*.8,.05,s.E,mir=mir);s.ring((x,y-L*.45,z),r*.95,r*.14,s.T,(math.pi/2,0,0))
        if mir:s.ring((-x,y-L*.45,z),r*.95,r*.14,s.T,(math.pi/2,0,0))
    def lights(s,pts,d=.022,mir=True):
        for p in pts:s.box(p,(d,d*2.2,d*.6),s.G,0,mir=mir)
    def turret(s,p,k=1,mir=True):
        s.cyl((p[0],p[1],p[2]),.1*k,.09*k,s.D,'z',mir=mir);s.box((p[0],p[1],p[2]+.08*k),(.075*k,.1*k,.045*k),s.M,.01,mir=mir);s.cyl((p[0],p[1]+.2*k,p[2]+.09*k),.018*k,.28*k,s.D,mir=mir,n=8)
    def bridge(s,y,z,k=1):
        s.box((0,y,z),(.15*k,.22*k,.1*k),s.M,.03);s.box((0,y-.03*k,z+.14*k),(.1*k,.13*k,.06*k),s.T,.02);s.box((0,y+.215*k,z+.03*k),(.11*k,.012,.025*k),s.G,0);s.cyl((.05*k,y-.1*k,z+.3*k),.008*k,.24*k,s.D,'z',n=6);s.cyl((-.05*k,y-.14*k,z+.26*k),.006*k,.16*k,s.D,'z',n=6)
# ───────── 아군 24척: 6계열 × 4 ─────────
ALLY={
 'guard':[('guard','#dfe6ee','#2f78c4','#5fd4ff'),('isolde','#eef4fb','#79b8dc','#a5ecff'),('orin','#cfc6b2','#8a6a3c','#ffc46a'),('valen','#dce2ef','#34408e','#8ea4ff')],
 'archer':[('archer','#e6ece4','#3d9a63','#8dffb0'),('fynn','#eceddc','#8fae2f','#d4ff62'),('vera','#dfe9ea','#218f88','#55ffe6'),('sable','#c9d2cc','#3b5a4a','#7be6b0')],
 'mage':[('mage','#efe3da','#c8472c','#ff8a3c'),('neria','#e6f1fb','#3f8fd0','#7fdcff'),('merek','#e5e0f2','#6a4ec0','#b79bff'),('sol','#eadfd0','#8c3c1c','#ffb03c')],
 'rogue':[('rogue','#5a5670','#7a4ccc','#c48cff'),('kira','#6a5c80','#c04cc0','#ff8cf2'),('vex','#4f5f58','#4c9c3c','#a0ff5a'),('riven','#8a90a8','#4c5cb0','#b4c4ff')],
 'cleric':[('cleric','#f6f1e2','#d8a53a','#ffe08a'),('mira','#e9effa','#5f83c8','#bcd6ff'),('aurelia','#fbf3de','#e0b030','#fff0a0'),('eon','#efe4d6','#b07c48','#ffd0a0')],
 'storm':[('storm','#dbe6f2','#1f9ac0','#5cecff'),('zephyr','#e2f0ec','#1fa890','#6cffe0'),('volta','#d8def4','#3c58d8','#7ca4ff'),('tempest','#cfd6ea','#26348c','#6c8cff')]}
def ally(cls,v,K0):
    k=K0;r=k.r
    if cls=='guard':
        w=[.52,.46,.66,.5][v];k.loft([(-1.25,.3,.2,0),(-1.0,w*.9,.3,0),(0,w,.34,0),(.7,w*.8,.28,0),(1.0,w*.5,.2,0)],greeb=22);k.loft([(-.9,.2,.16,0),(.2,.26,.2,0),(.75,.14,.12,0)],k.T,x=w+.18,mir=True,greeb=6)
        k.bridge(-.45,.42,1.15);k.engine(.28,-1.35,0,.17);k.turret((.3,.25,.33),1.1)
        if v==0:
            for sx in(1,-1):k.box((sx*.52,1.12,.02),(.5,.07,.42),k.T,.05,(0,0,-sx*.42));k.box((sx*.5,1.2,.02),(.34,.02,.03),k.G,0,(0,0,-sx*.42))
        if v==1:
            for a in range(7):
                t=(a-3)/3;k.loft([(0,.13,.05,0),(.5,.02,.02,0)],k.T,6);o=k.obs[-1];o.location=(t*.95,1.0-.38*t*t,0);o.rotation_euler=(0,0,-t*.7);o.scale=(1.5,1.2,2.2)
        if v==2:
            k.box((0,1.05,0),(.95,.16,.4),k.T,.08);k.box((.95,.5,0),(.14,.55,.34),k.M,.06,mir=True);k.box((0,1.22,0),(.7,.02,.04),k.G,0);k.box((.5,1.2,.2),(.1,.03,.1),k.D,.02,mir=True)
        if v==3:
            k.wing([(.4,-.2),(1.35,-.75),(1.35,-1.15),(.4,-.9)],.05,.07,k.T);k.box((0,1.1,.05),(.34,.1,.36),k.T,.05);k.cyl((0,-.5,1.0),.014,.7,k.D,'z',n=6);k.box((.0,-.72,1.12),(.01,.2,.13),k.G,0)
        if v in(0,1):k.ring((0,.95,0),1.0,.018,k.G,(math.pi/2*.97,0,0))
    if cls=='archer':
        L=[1.9,1.3,1.7,1.5][v];k.loft([(-1.2,.2,.15,0),(-.9,.34,.24,0),(0,.3,.22,0),(.55,.2,.16,0),(.8,.1,.1,0)],greeb=16);k.bridge(-.5,.3,.85);k.engine(.16,-1.3,0,.13)
        if v==0:k.cyl((0,.9,.0),.055,L,k.D);[k.ring((0,.5+i*.25,0),.11,.025,k.T if i%2 else k.G,(math.pi/2,0,0)) for i in range(6)];k.wing([(.25,.05),(1.15,-.85),(1.2,-1.2),(.3,-.75)],0,.05,k.T,.1)
        if v==1:
            for x in(.16,.42):k.cyl((x,.75,-.02),.04,1.0,k.D,mir=True);k.box((x,1.25,-.02),(.05,.04,.05),k.G,0,mir=True)
            k.wing([(.25,.3),(.95,.1),(1.25,-.7),(.3,-.6)],0,.05,k.T,-.15);k.box((.75,-.2,.05),(.12,.3,.08),k.M,.03,mir=True)
        if v==2:
            k.box((.13,.85,0),(.045,.85,.07),k.M,.02,mir=True);k.box((0,.85,0),(.03,.8,.02),k.G,0);k.cyl((0,1.55,0),.03,.3,k.E);k.wing([(.25,-.3),(1.0,-.35),(1.0,-.6),(.3,-1.0)],0,.07,k.T);k.cyl((1.0,-.45,0),.09,.7,k.D,mir=True)
        if v==3:
            k.cyl((0,.8,0),.05,1.3,k.D);k.wing([(.2,.5),(1.3,.0),(1.05,-.2),(.25,-.1)],.02,.04,k.T,.25);k.wing([(.2,-.4),(1.2,-1.1),(.95,-1.2),(.2,-.85)],-.02,.04,k.T,-.2);k.ring((0,1.3,0),.16,.03,k.G,(math.pi/2,0,0))
        k.lights([(.3,-.1-.2*i,.1) for i in range(4)])
    if cls=='mage':
        R=[.42,.38,.34,.46][v];k.loft([(-1.25,.22,.16,0),(-.95,.36,.24,0),(-.35,.3,.22,0),(-.1,.2,.18,0)],greeb=14);k.bridge(-.75,.32,.8);k.engine(.18,-1.35,0,.14);k.ball((0,.45,0),R,plasma(k.trim,k.light));k.ball((0,.45,0),R*1.16,k.S)
        if v==0:
            for a in range(3):k.ring((0,.45,0),.66,.045,k.T,(a*1.05,.5*a,0))
            k.wing([(.3,-.3),(1.05,.15),(1.15,-.35),(.35,-.95)],0,.06,k.T,.1)
        if v==1:
            for a in range(6):
                t=a/6*math.tau;k.loft([(0,.07,.05,0),(.28,.11,.07,0),(.75,.005,.005,0)],k.T,6);o=k.obs[-1];o.location=(math.cos(t)*.5,.35,math.sin(t)*.5);o.rotation_euler=(math.sin(t)*.35,0,-math.cos(t)*.35)
            k.ring((0,.3,0),.55,.05,k.M,(math.pi/2,0,0));k.wing([(.3,-.5),(.95,-.7),(.95,-1.0),(.3,-1.0)],0,.05,k.M)
        if v==2:
            k.ring((0,.45,0),.72,.05,k.M,(math.pi/2,0,0),8);k.ring((0,.45,0),.72,.05,k.T,(0,0,0),8);[k.box((math.cos(a)*.95,.45+math.sin(a)*.95,0),(.07,.07,.07),k.G,.01,(0,0,a)) for a in [i*math.tau/8 for i in range(8)]]
        if v==3:
            for sx in(1,-1):k.loft([(-.3,.1,.1,0),(.3,.16,.14,0),(1.1,.05,.06,0)],k.T,x=sx*.62);k.box((sx*.45,-.35,0),(.28,.1,.07),k.D)
            [k.cyl((.38,-.3-.25*i,.24),.05,.16,k.E,'z',mir=True) for i in range(3)]
    if cls=='rogue':
        P=[[(0,1.45),(.28,.5),(1.15,-.75),(.75,-.85),(.4,-.6),(0,-.95)],[(0,1.2),(.2,.3),(1.3,.35),(1.0,-.15),(.45,-.6),(0,-1.05)],[(0,1.1),(.42,.55),(.62,-.1),(1.2,-1.1),(.5,-.75),(0,-.9)],[(0,1.6),(.16,.5),(.5,.1),(.55,-.9),(.25,-1.05),(0,-1.0)]][v]
        k.wing(P,0,.13,k.M,0,True,.05);k.wing([(x*.62,y*.62-.1) for x,y in P],.1,.1,k.D,-.06,True,.03);k.loft([(-.8,.14,.1,.12),(0,.17,.13,.14),(.6,.04,.04,.06)],k.T,8);k.box((0,.25,.235),(.07,.14,.02),k.G,.01);k.engine(.2,-.85,.02,.09,.25)
        k.wing([(P[2][0]*.98,P[2][1]+.02),(P[2][0]*.55,P[2][1]+.35+.2),(P[2][0]*.52,P[2][1]+.45)],.1,.02,k.G,-.05,True,0)
        if v==0:k.wing([(.5,-.3),(.72,-.75),(.55,-.8),(.42,-.5)],.2,.03,k.T,.45)
        if v==1:
            for sx in(1,-1):k.loft([(0,.07,.03,0),(.6,.05,.02,0),(1.0,.002,.002,0)],k.T,6);o=k.obs[-1];o.location=(sx*.95,.2,0);o.rotation_euler=(0,0,sx*.25)
        if v==2:k.ball((.42,-.25,.14),.13,k.E,mir=True);k.ball((.42,-.25,.14),.16,k.S,mir=True)
        if v==3:k.wing([(.5,.2),(1.15,-.15),(1.15,-.35),(.52,-.4)],.02,.04,k.T,-.3);k.wing([(.5,-.4),(1.0,-.8),(.95,-1.0),(.5,-.75)],.02,.04,k.M,.35)
    if cls=='cleric':
        k.loft([(-1.15,.24,.18,0),(-.8,.38,.26,0),(.1,.36,.26,0),(.75,.24,.2,0),(1.05,.1,.1,0)],greeb=10);k.engine(.2,-1.25,0,.13)
        if v==0:k.ring((0,0,.12),1.0,.08,k.T);[k.box((.68,0,.1),(.32,.06,.05),k.M,.02,mir=True)];k.ball((0,.15,.28),.24,k.S);k.ball((0,.15,.28),.16,k.E);[k.box((math.cos(a)*1.0,math.sin(a)*1.0,.2),(.05,.05,.03),k.G,0,(0,0,a)) for a in [i*math.tau/12 for i in range(12)]]
        if v==1:
            bpy.ops.mesh.primitive_torus_add(major_radius=.95,minor_radius=.09,location=(0,-.1,.1));o=bpy.context.object;bm=bmesh.new();bm.from_mesh(o.data);bmesh.ops.delete(bm,geom=[q for q in bm.verts if q.co.y>.42],context='VERTS');bm.to_mesh(o.data);bm.free();k.add(o,k.T,0,True);k.ball((.88,.3,.1),.1,k.E,mir=True);k.ball((0,.1,.3),.26,k.S);k.box((.6,-.1,.05),(.35,.07,.05),k.M,mir=True)
        if v==2:k.box((.75,.05,0),(.55,.16,.07),k.M,.04,mir=True);k.box((1.25,.05,.02),(.12,.34,.12),k.T,.04,mir=True);k.box((0,.05,.28),(.07,.24,.03),k.G,.01);k.box((0,.05,.28),(.24,.07,.03),k.G,.01);k.wing([(.3,-.5),(.9,-.95),(.85,-1.15),(.3,-1.0)],0,.05,k.T)
        if v==3:
            [k.ring((0,-.75+.5*i,0),.62-.06*i,.045,[k.T,k.M,k.T,k.M][i],(math.pi/2,0,0)) for i in range(4)];[k.ball((math.cos(a)*.62,-.75,math.sin(a)*.62),.08,k.E) for a in [.3,math.pi-.3,-.9,math.pi+.9]];k.ball((0,1.0,0),.14,k.E)
        if v!=3:k.bridge(-.55,.34,.8)
    if cls=='storm':
        k.loft([(-1.2,.22,.16,0),(-.85,.38,.25,0),(-.1,.34,.24,0),(.2,.24,.18,0)],greeb=14);k.bridge(-.55,.34,.85);k.engine(.2,-1.3,0,.14)
        X=[.32,.55,.42,.5][v]
        if v<3:
            k.loft([(-.3,.1,.1,0),(.5,.11,.11,0),(1.25,.04,.05,0)],k.M,x=X,mir=True)
            for i in range(5):
                for sx in(1,-1):k.ring((sx*X,.25+.2*i,0),.15-.012*i,.03,k.T if i%2 else k.G,(math.pi/2,0,0))
            k.ball((X,1.32,0),.08,k.E,mir=True)
        if v==0:k.wing([(.35,-.2),(1.1,-.6),(1.1,-.95),(.35,-.85)],0,.06,k.T,.15);k.ball((0,.75,0),.1,k.E)
        if v==1:k.wing([(.3,.1),(1.35,.55),(1.1,-.1),(.35,-.6)],.03,.05,k.T,.25);k.wing([(.3,-.6),(1.1,-.95),(.95,-1.15),(.3,-1.0)],0,.04,k.M,-.15)
        if v==2:k.box((.85,-.2,0),(.2,.38,.2),k.T,.05,mir=True);k.box((.6,-.3,0),(.2,.1,.08),k.D,mir=True);[k.box((.85,-.4+.2*i,.21),(.13,.04,.02),k.G,0,mir=True) for i in range(3)]
        if v==3:
            k.ring((0,.5,0),.62,.08,k.M,(0,0,0));k.ring((0,.5,0),.62,.03,k.G,(.5,0,0));k.ball((0,.5,0),.2,k.E);k.ball((0,.5,0),.3,k.S)
            for a in(.5,math.pi-.5,-.5,math.pi+.5):k.cyl((math.cos(a)*.78,.5+math.sin(a)*.78,0),.05,.3,k.T,'x',rot=(0,math.pi/2,a))
            k.wing([(.35,-.3),(1.1,-.8),(1.0,-1.1),(.35,-.9)],0,.06,k.T)
    k.lights([(.24,-.95+.16*i,.25) for i in range(3)])
# ───────── 적 함대: 10계열 × 역할 ─────────
FAM=['beast','construct','drake','undead','plant','specter','crystal','knight','scorpion','fungus']
ECOL={'beast':('#4a3c46','#8c2f3a','#ff5a4c'),'construct':('#57606c','#a06a28','#ffb84c'),'drake':('#4c3434','#b0481f','#ff7a2c'),'undead':('#6c7068','#3c5048','#7cffc0'),'plant':('#46503a','#6c7c24','#c8ff4c'),'specter':('#40506a','#2c8c9c','#7cf0ff'),'crystal':('#4a4a78','#7c5ce0','#c0a0ff'),'knight':('#3a3c4c','#8c8c9c','#ff4c6c'),'scorpion':('#6a5440','#b08038','#ffd24c'),'fungus':('#4c3c5c','#a04c9c','#ff7cf0')}
def enemy(f,role,k,var=0):
    r=k.r;big=role>=2;B=role==3
    if f=='beast':
        k.loft([(-.9,.2,.16,0),(-.4,.42,.3,0),(.3,.36,.26,0),(.8,.16,.14,0)],greeb=10*(1+big))
        for i in range(2+big+B):
            for sx in(1,-1):k.loft([(0,.12,.1,0),(.45,.09,.08,0),(.95,.004,.004,0)],k.T,6);o=k.obs[-1];o.location=(sx*(.34+.16*i),.35-.38*i,0);o.rotation_euler=(0,0,sx*(.18-.35*i if i else .25))
        k.ball((.15,.62,.1),.07,k.E,mir=True)
    if f=='construct':
        k.box((0,0,0),(.55,.7,.28),k.M,.06);k.box((0,.05,.32),(.34,.4,.12),k.T,.04);[k.box((r.uniform(-.45,.45),r.uniform(-.6,.6),.3),(r.uniform(.04,.12),r.uniform(.04,.14),.05),k.D,.01) for _ in range(18)];k.box((.72,.1,0),(.14,.5,.2),k.T,.04,mir=True);k.box((0,.72,0),(.3,.02,.08),k.G,0)
        k.cyl((.3,.9,-.05),.09,.5,k.D,mir=True);k.cyl((.3,1.14,-.05),.07,.04,k.E,mir=True)
        if big:k.box((1.0,-.1,.05),(.16,.62,.26),k.M,.05,mir=True);k.turret((.7,.2,.3),1.6)
    if f=='drake':
        k.loft([(-1.1,.08,.08,0),(-.5,.26,.2,0),(.3,.24,.2,0),(.9,.12,.12,.02),(1.15,.03,.04,0)],greeb=8);k.wing([(.2,.35),(.85,.5),(1.45,-.1),(1.05,-.15),(.95,-.55),(.6,-.35),(.25,-.7)],0,.05,k.T,.28);k.wing([(.25,.3),(.84,.44),(.86,.38),(.26,.22)],.08,.012,k.G,.26);k.ball((.09,.85,.1),.05,k.E,mir=True)
        if big:k.wing([(.2,-.5),(1.0,-.85),(.7,-1.0),(.2,-.85)],0,.04,k.M,-.2)
    if f=='undead':
        k.loft([(-1.0,.1,.1,0),(0,.13,.12,0),(.7,.2,.16,0),(1.0,.1,.1,0)],k.M)
        for i in range(5+2*big):
            y=.5-.24*i;R=.62-.05*abs(i-2)
            for sx in(1,-1):k.loft([(0,.05,.05,0),(R*.7,.05,.05,0),(R*1.15,.012,.012,0)],k.T,6);o=k.obs[-1];o.location=(0,y,0);o.rotation_euler=(-.1,0,-sx*1.25)
        k.ball((0,.75,.12),.1,k.E);k.ball((0,-.1,0),.18,k.E,sc=(1,2,1))
    if f=='plant':
        k.ball((0,0,0),.42,k.M,(1,1.3,.8));n=9+3*big
        for i in range(n):
            a=i/n*math.tau;k.loft([(.3,.1,.06,0),(.62,.12,.05,.05),(1.05+.15*(i%2),.006,.006,.12)],k.T,6);o=k.obs[-1];o.rotation_euler=(0,0,a)
        k.ball((0,.15,.28),.2,k.E)
        if big:[k.ball((math.cos(a)*.55,math.sin(a)*.55,.15),.1,k.G) for a in [i*math.tau/5 for i in range(5)]]
    if f=='specter':
        k.ring((0,0,0),.7,.07,k.M,(0,0,0));k.ring((0,0,0),.5,.02,k.G,(.4,.2,0));k.loft([(-.9,.02,.02,0),(0,.2,.15,0),(1.1,.02,.02,0)],k.T,6);k.ball((0,0,.05),.17,k.E)
        if big:k.ring((0,0,0),.95,.05,k.T,(.25,0,0));k.wing([(.5,.5),(1.2,1.0),(.8,.1)],0,.03,k.M);k.wing([(.5,-.5),(1.2,-1.0),(.8,-.1)],0,.03,k.M)
    if f=='crystal':
        for i in range(8+4*big):
            a=i/(8+4*big)*math.tau+r.random()*.3;L=r.uniform(.5,1.05);k.loft([(0,.1,.1,0),(L*.7,.13,.11,0),(L,.004,.004,0)],k.T if i%3 else k.S,6,bevel=.01);o=k.obs[-1];o.rotation_euler=(r.uniform(-.1,.45),0,a)
        k.ball((0,0,.12),.28,k.M,ico=True);k.ball((0,0,.3),.15,k.E,ico=True)
    if f=='knight':
        k.loft([(-1.0,.22,.16,0),(-.5,.34,.24,0),(.5,.2,.2,0),(1.45,.01,.02,0)],greeb=10);k.wing([(.25,-.1),(.95,-.55),(1.05,-1.15),(.7,-.85),(.3,-.8)],0,.07,k.T,.1);k.box((0,.5,.18),(.02,.6,.02),k.G,0);k.bridge(-.55,.3,.8)
        if big:k.wing([(.3,.3),(.8,.95),(.75,.25),(.4,-.1)],0,.05,k.M);k.turret((.35,-.1,.2),1.2)
    if f=='scorpion':
        k.loft([(-.8,.2,.16,0),(-.1,.4,.24,0),(.45,.3,.2,0),(.7,.12,.12,0)],greeb=10)
        for sx in(1,-1):
            k.loft([(0,.07,.07,0),(.5,.08,.08,0)],k.D,6);o=k.obs[-1];o.location=(sx*.3,.3,0);o.rotation_euler=(0,0,-sx*.9)
            k.loft([(0,.13,.1,0),(.35,.12,.09,0),(.7,.01,.01,0)],k.T,6);o=k.obs[-1];o.location=(sx*.72,.55,0);o.rotation_euler=(0,0,sx*.3)
        for i in range(5):k.ball((0,-.85-.12*i+.1*max(0,i-2),.12+.2*i),.14-.015*i,k.M)
        k.loft([(0,.07,.07,0),(.4,.004,.004,-.1)],k.E,6);o=k.obs[-1];o.location=(0,-1.0,1.05);o.rotation_euler=(-.2,0,0)
        if big:[k.box((.55,-.1-.3*i,0),(.28,.05,.05),k.T,.02,(0,.2,.35),mir=True) for i in range(3)]
    if f=='fungus':
        bpy.ops.mesh.primitive_uv_sphere_add(segments=32,ring_count=16,radius=.8);o=bpy.context.object;o.scale=(1,1,.42);k.add(o,k.T,0,True);k.cyl((0,0,-.22),.42,.3,k.M,'z',r2=.6);k.ring((0,0,-.02),.82,.06,k.M);n=10
        [k.ball((math.cos(a)*.58,math.sin(a)*.58,.24),.075,k.G) for a in [i*math.tau/n for i in range(n)]];k.ball((0,0,.32),.17,k.E)
        if big:[k.loft([(.7,.06,.05,0),(1.25,.02,.02,-.1)],k.M,6) or setattr(k.obs[-1],'rotation_euler',(0,0,a)) for a in [i*math.tau/8 for i in range(8)]]
    if f not in('plant','crystal','fungus','specter'):k.engine(.2,-.95,0,.12,.3)
    if B:
        s=var%4;k.ring((0,-.15,0),1.18,.06,k.M if s%2 else k.T,(0,0,0),[48,8,6,48][s])
        m=[3,4,6,5][s]
        for i in range(m):
            a=i/m*math.tau+math.pi/2;k.box((math.cos(a)*1.18,-.15+math.sin(a)*1.18,0),(.17,.2,.15),k.T,.04,(0,0,a));k.ball((math.cos(a)*1.18,-.15+math.sin(a)*1.18,.17),.07,k.E)
def setup(objs,cam,size,yaw=0,pitch=0,roll=0,pad=1.08,key=(4,-3,6),rim='#ffffff',fill=1):
    sc=bpy.context.scene;e=bpy.data.objects.new('e',None);bpy.context.collection.objects.link(e)
    for o in objs:o.parent=e
    e.rotation_euler=Euler((pitch,roll,yaw),'ZXY' if False else 'XYZ');bpy.context.view_layer.update()
    cd=bpy.data.cameras.new('c');c=bpy.data.objects.new('c',cd);bpy.context.collection.objects.link(c);sc.camera=c;cd.lens=70
    d=Vector(cam).normalized();c.rotation_euler=d.to_track_quat('Z','Y').to_euler()
    sc.render.resolution_x,sc.render.resolution_y=size
    dg=bpy.context.evaluated_depsgraph_get();pts=[]
    for o in objs:
        ev=o.evaluated_get(dg);pts+=[o.matrix_world@Vector(b) for b in ev.bound_box]
    inv=c.rotation_euler.to_matrix().transposed();q=[inv@p for p in pts]
    cx=(min(p.x for p in q)+max(p.x for p in q))/2;cy=(min(p.y for p in q)+max(p.y for p in q))/2;w=max(p.x for p in q)-min(p.x for p in q);h=max(p.y for p in q)-min(p.y for p in q)
    cd.type='ORTHO' if size[0]==size[1] else 'PERSP';asp=size[0]/size[1]
    if cd.type=='ORTHO':cd.ortho_scale=max(w,h)*pad;dist=12
    else:
        fov=2*math.atan(18/cd.lens)
        dist=max(w,h*asp)*pad/2/math.tan(fov/2)+.5
    c.location=c.rotation_euler.to_matrix()@Vector((cx,cy,0))+d*dist
    def area(loc,e,col,s=3):
        L=bpy.data.lights.new('l','AREA');L.energy=e;L.size=s;L.color=hexc(col)[:3];o=bpy.data.objects.new('l',L);o.location=loc;o.rotation_euler=Vector(loc).to_track_quat('Z','Y').to_euler();bpy.context.collection.objects.link(o)
    area(key,400*fill,'#fff4e6');area((-key[0]*1.2,key[1]*.3,2),150*fill,rim,4);area((0,-key[1]*1.5,2.5),210*fill,rim,2)
def render(name):
    bpy.context.scene.render.filepath=os.path.join(OUT,name+'.png');bpy.ops.render.render(write_still=True);bloom(bpy.context.scene.render.filepath);print('ok',name,flush=True)
def bloom(f):
    from PIL import Image,ImageFilter,ImageChops
    import numpy as np
    m=Image.open(f).convert('RGBA');a=np.asarray(m).astype(float)/255;rgb=a[...,:3]*a[...,3:];mx=rgb.max(2);mn=rgb.min(2);e=np.clip((mx-.84)/.16,0,1)*np.clip((mx-mn)*3.2,0.15,1)
    L=Image.fromarray((rgb*e[...,None]*255).astype('uint8'));w=m.size[0];acc=np.zeros(rgb.shape)
    for r,k in((w*.008,1.0),(w*.025,1.1),(w*.06,.8)):acc+=np.asarray(L.filter(ImageFilter.GaussianBlur(r))).astype(float)/255*k
    out=1-(1-rgb)*(1-np.clip(acc,0,1));al=np.clip(np.maximum(a[...,3],acc.max(2)),0,1);c=np.where(al[...,None]>.002,out/np.maximum(al[...,None],.002),0)
    Image.fromarray((np.dstack([np.clip(c,0,1),al])*255).astype('uint8'),'RGBA').save(f)
jobs=[]
for cls,L in ALLY.items():
    for v,(id,a,b,c) in enumerate(L):
        for kind in('p','b'):jobs.append((f'{kind}_{id}',('ally',cls,v,a,b,c,kind)))
# 적: 번호는 게임의 enemyArtIndexV080 순서 그대로 (0~19 일반, 20~29 떼, 30~39 정예, 40~59 보스)
REG=['knight','construct','drake','undead','plant','construct','specter','crystal','beast','knight','scorpion','undead','fungus','construct','beast','specter','drake','knight','crystal','construct']
import colorsys
def shift(h,dh,dl=0):
    h=h.lstrip('#');r,g,b=[int(h[i:i+2],16)/255 for i in(0,2,4)];H,L,S=colorsys.rgb_to_hls(r,g,b);r,g,b=colorsys.hls_to_rgb((H+dh)%1,max(0,min(1,L+dl)),S);return '#%02x%02x%02x'%tuple(int(x*255) for x in(r,g,b))
for i in range(60):
    if i<20:f,role,dh=REG[i],0,(i%5-2)*.05
    elif i<30:f,role,dh=FAM[i-20],1,0
    elif i<40:f,role,dh=FAM[i-30],2,.03
    else:f,role,dh=REG[i-40],3,((i-40)%5-2)*.05
    jobs.append((f'e_{i:02d}',('enemy',f,role,dh,i)))
def main():
    for name,j in jobs:
        if PICK and PICK not in name:continue
        if os.path.exists(os.path.join(OUT,name+'.png')):continue
        reset();rng=random.Random(name[2:])
        if j[0]=='ally':
            _,cls,v,a,b,c,kind=j;k=K(a,b,c,rng);ally(cls,v,k)
            if kind=='p':setup(k.obs,(0,-10,4.2),(768,600),yaw=math.pi-.95,pitch=0,pad=1.16 if name=='p_archer' else 1.04,key=(3.5,-4.5,5),rim=c)
            else:bpy.context.scene.cycles.samples=40;setup(k.obs,(0,-6,6.5),(320,320),yaw=-.16,pad=1.05,key=(-3,-3,6),rim=c,fill=1.25)
        else:
            _,f,role,dh,i=j;a,b,c=ECOL[f];k=K(shift(a,dh,.05),shift(b,dh,.04),shift(c,dh),rng,'#26222c');enemy(f,role,k,i)
            setup(k.obs,(0,-6,6.0),(320,320),yaw=math.pi+.14,pad=1.04,key=(-3,-3,6),rim=c,fill=1.5)
        render(name)
if __name__=='__main__':main()
