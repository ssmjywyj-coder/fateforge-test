# 우주 배경 20곳 (numpy) — 성운·별·행성·소행성을 계산으로 그리고 모함 갑판을 앞에 놓아요. python3 space.py <장면 폴더> <나올 폴더>
import numpy as np,sys,colorsys
from PIL import Image,ImageFilter
def noise(h,w,sc,rng,oc=6,warp=None):
    out=np.zeros((h,w));amp=1;tot=0
    Y,X=np.mgrid[0:h,0:w].astype(float);X=X/w*sc*(w/h);Y=Y/h*sc
    if warp is not None:X=X+warp[0];Y=Y+warp[1]
    for o in range(oc):
        g=rng.random((64,64));xi=np.floor(X).astype(int);yi=np.floor(Y).astype(int);fx=X-xi;fy=Y-yi;fx=fx*fx*(3-2*fx);fy=fy*fy*(3-2*fy)
        a=g[yi%64,xi%64];b=g[yi%64,(xi+1)%64];c=g[(yi+1)%64,xi%64];d=g[(yi+1)%64,(xi+1)%64]
        out+=amp*((a*(1-fx)+b*fx)*(1-fy)+(c*(1-fx)+d*fx)*fy);tot+=amp;amp*=.52;X*=2.03;Y*=2.03
    return out/tot
H=lambda s:np.array([int(s[i:i+2],16)/255 for i in(1,3,5)])**2.0
def space(w,h,cols,seed,planet=None,extra=None,dens=1,contrast=1):
    r=np.random.default_rng(seed);a=noise(h,w,2.2,r);b=noise(h,w,2.2,r);wr=((a-.5)*3.0,(b-.5)*3.0);n=noise(h,w,2.6,r,7,wr);m=noise(h,w,1.5,r,5,wr);d=noise(h,w,4.5,r,7,wr)
    base,c1,c2,c3=[H(c) for c in cols];img=np.zeros((h,w,3))+base
    g=np.clip((n-.42)*3.6*contrast,0,1)[...,None]**1.5;q=np.clip((m-.45)*3.4,0,1)[...,None];img+=g*(c1*(1-q)+c2*q)*.95;img+=(np.clip((n-.60)*5,0,1)[...,None]**2)*c3*.8
    img*=(1-np.clip((d-.52)*4.2,0,.82)[...,None]*.85)
    st=np.zeros((h,w))
    for k,(num,v) in enumerate([(int(w*h/420*dens),.4),(int(w*h/2600*dens),.9)]):st[r.integers(0,h,num),r.integers(0,w,num)]=r.random(num)*v
    img+=st[...,None]*np.array([.85,.92,1])
    for _ in range(int(7*dens)):
        x,y=r.integers(0,w),r.integers(0,int(h*.75));Y,X=np.mgrid[0:h,0:w];R=np.hypot(X-x,Y-y)/h;s=r.uniform(.5,1);img+=(np.exp(-R*260/s)*1.3+np.exp(-R*46/s)*.16+np.exp(-np.abs(X-x)/h*170-np.abs(Y-y)/h*700)*.6+np.exp(-np.abs(Y-y)/h*170-np.abs(X-x)/h*700)*.6)[...,None]*(c3*.5+.5)
    if planet:
        for px,py,pr,kind,pc,lx in planet:img=ball(img,px*w,py*h,pr*h,kind,[H(c) for c in pc],lx,r)
    if extra:img=extra(img,r)
    return img
def ball(img,cx,cy,R,kind,pc,lx,r):
    h,w=img.shape[:2];Y,X=np.mgrid[0:h,0:w];x=(X-cx)/R;y=(Y-cy)/R;d2=x*x+y*y;d=np.sqrt(d2)
    at=np.exp(-np.clip(d-1,0,9)*9)*(d>=1);L=np.array([lx,-.55,.55]);L=L/np.linalg.norm(L)
    img=img+at[...,None]*pc[2]*.55*np.clip(.55+(x*L[0]+y*L[1])/np.maximum(d,.01)*.8,0,1)[...,None]
    z=np.sqrt(np.clip(1-d2,0,1));lam=np.clip(x*L[0]+y*L[1]+z*L[2],0,1)
    u=x/(1.0+z*.75);v=y/(1.0+z*.75);wv=noise(h,w,1,r,1)*0
    def nz(s,o,ax=1,ay=1):
        g=np.random.default_rng(int(r.integers(1e9)));XX=(u+3)*s*ax;YY=(v+3)*s*ay;out=0;am=1;t=0
        for _ in range(o):
            q=g.random((64,64));xi=np.floor(XX).astype(int);yi=np.floor(YY).astype(int);fx=XX-xi;fy=YY-yi;fx=fx*fx*(3-2*fx);fy=fy*fy*(3-2*fy);out=out+am*((q[yi%64,xi%64]*(1-fx)+q[yi%64,(xi+1)%64]*fx)*(1-fy)+(q[(yi+1)%64,xi%64]*(1-fx)+q[(yi+1)%64,(xi+1)%64]*fx)*fy);t+=am;am*=.55;XX=XX*2.07;YY=YY*2.07
        return out/t
    emi=0
    if kind=='gas':t=nz(2,4)*.9+v*3.4;k=(.5+.5*np.sin(t*5.2+nz(5,4)*2.6));col=pc[0]*(1-k[...,None])+pc[1]*k[...,None]
    elif kind=='lava':k=nz(3.2,6);c=np.clip(1-np.abs(k-.5)*16,0,1);col=np.zeros((h,w,3))+pc[0]*(.5+k[...,None]);emi=c[...,None]**1.5*pc[1]*1.9
    elif kind=='sun':k=nz(4,6);col=pc[0]*0;emi=(pc[0]*(.7+.7*k[...,None])+np.clip((k-.55)*5,0,1)[...,None]*pc[1])*1.2*(.35+.65*z[...,None])
    else:k=np.clip((nz(2.6,7)-.47)*7,0,1);e=nz(7,5);col=(pc[0]*(1-k[...,None])+pc[1]*k[...,None])*(.6+.8*e[...,None])
    P=col*(lam[...,None]**.8*1.5+.015)+emi+pc[2]*(np.clip(1-z,0,1)**3)[...,None]*lam[...,None]*1.2
    M=np.clip((1-d)*R/1.2,0,1)[...,None];return img*(1-M)+P*M
def ringp(cx,cy,R,tilt,col,wd=.5):
    def f(img,r):
        h,w=img.shape[:2];Y,X=np.mgrid[0:h,0:w];x=(X-cx*w)/(R*h);y=(Y-cy*h)/(R*h);c,s=np.cos(-.25),np.sin(-.25);u=x*c-y*s;v=(x*s+y*c)/tilt;d=np.hypot(u,v);g=np.random.default_rng(5).random(400);b=g[np.clip((d*120).astype(int),0,399)]*.6+.4
        m=((d>1.25)&(d<1.25+wd)).astype(float)*b*np.where((v<0)&(np.hypot(x,y)<1),0,1);return img*(1-m[...,None]*.75)+m[...,None]*H(col)*.9
    return f
def rocks(n,col,lo=.01,hi=.05,ymax=.62,lit=None):
    def f(img,r):
        h,w=img.shape[:2]
        for _ in range(n):
            s=r.uniform(lo,hi)**1.0*h;cx,cy=r.uniform(0,w),r.uniform(0,h*ymax)
            if abs(cx/w-.5)<.3 and s>.025*h:continue
            R=int(s*1.5);x0,y0=int(cx)-R,int(cy)-R;yy,xx=np.mgrid[max(0,y0):min(h,y0+2*R),max(0,x0):min(w,x0+2*R)]
            if not yy.size:continue
            x=(xx-cx)/s;y=(yy-cy)/s;a=np.arctan2(y,x);ph=r.uniform(0,6,4);rad=.78+.13*np.sin(2*a+ph[0])+.09*np.sin(3*a+ph[1])+.05*np.sin(7*a+ph[2]);d=np.hypot(x,y)/rad;z=np.sqrt(np.clip(1-d*d,0,1));g=r.random((16,16));tx=g[((y+2)*3).astype(int)%16,((x+2)*3).astype(int)%16]
            lam=np.clip(-.55*x-.6*y+.5*z+(tx-.5)*.28,0.03,1);M=np.clip((1-d)*s/1.3,0,1)[...,None];c=H(col)*lam[...,None]*1.5
            if lit:c=c+(np.clip(1-np.abs(tx-.5)*9,0,1)*z)[...,None]*H(lit)
            sl=(slice(yy[0,0],yy[-1,0]+1),slice(xx[0,0],xx[0,-1]+1));img[sl]=img[sl]*(1-M)+c*M
        return img
    return f
def bolts(n,col):
    def f(img,r):
        h,w=img.shape[:2];L=np.zeros((h,w))
        for _ in range(n):
            x,y=r.uniform(0,w),0.0
            for _ in range(int(h*.5/3)):
                nx=x+r.normal(0,4.5);y+=3
                if 0<=nx<w-2:L[int(y)%h,int(min(x,nx)):int(max(x,nx))+2]=1
                x=nx
        m=Image.fromarray((L*255).astype('uint8'));a=sum(np.asarray(m.filter(ImageFilter.GaussianBlur(k))).astype(float)/255*g for k,g in((1,1.3),(5,1.6),(16,2)));return img+a[...,None]*H(col)*1.2
    return f
def station(col,lit,seed=1):
    def f(img,r):
        from PIL import ImageDraw
        h,w=img.shape[:2];g=np.random.default_rng(seed);m=Image.new('RGBA',(w*2,h*2));d=ImageDraw.Draw(m);c=tuple(int(v*255) for v in H(col)**.5);l=tuple(int(v*255) for v in H(lit)**.5)
        for yy in(.30,.42):
            for X0,X1 in((0,.23),(.77,1)):d.rectangle((int(X0*w*2),int(yy*h*2),int(X1*w*2),int((yy+.022)*h*2)),fill=tuple(int(v*.55) for v in c)+(255,));d.line((int(X0*w*2),int(yy*h*2),int(X1*w*2),int(yy*h*2)),fill=c+(255,),width=3)
        for sx in(0,1):
            for i in range(16):
                bw=int(g.uniform(.02,.075)*w*2);bh=int(g.uniform(.05,.34)*h*2);x=int(g.uniform(-.02,.22)*w*2);x=x if sx==0 else 2*w-x-bw;y=int(h*2*g.uniform(.18,.4));sh=g.uniform(.45,1)
                d.rectangle((x,y,x+bw,y+bh),fill=tuple(int(v*sh) for v in c)+(255,));d.line((x,y,x+bw,y),fill=tuple(min(255,int(v*1.7)) for v in c)+(255,),width=3)
                for _ in range(int(bw*bh/900)):
                    if g.random()<.5:px,py=g.integers(x+4,max(x+5,x+bw-8)),g.integers(y+6,max(y+7,y+bh-6));d.rectangle((px,py,px+5,py+3),fill=l+(230,))
                if g.random()<.4:d.line((x+bw//2,y-int(.07*h*2),x+bw//2,y),fill=c+(255,),width=3)
        a=np.asarray(m.resize((w,h),Image.LANCZOS)).astype(float)/255;return img*(1-a[...,3:])+(a[...,:3]**2)*a[...,3:]
    return f
def both(*fs):
    def f(img,r):
        for q in fs:img=q(img,r)
        return img
    return f
R=[ # 구역 1~20 : (바탕, 구름1, 구름2, 빛), 행성, 더 그릴 것
(('#1a2048','#4a6ce0','#a050d0','#ffd0a0'),[(.74,.2,.2,'rock',('#3a5c9c','#9cc0e8','#7cb8ff'),-.6)],rocks(34,'#8088a0')),
(('#142848','#5cb0e0','#8ce0f0','#e0f8ff'),[(.5,.2,.17,'gas',('#9cd0f0','#e4f4ff','#a0e0ff'),-.6)],ringp(.5,.2,.17,.28,'#c8ecff',.9)),
(('#2c1018','#c04020','#e07830','#ffc070'),[(.5,.36,.52,'lava',('#3c1a18','#ff7c2c','#ff8040'),-.5)],None),
(('#1c1a28','#585068','#8c7090','#d0c0c8'),None,both(station('#4c4858','#ff9c6c',4),rocks(30,'#706878'))),
(('#14241c','#3c9050','#a0b040','#e8ffa0'),[(.22,.2,.1,'gas',('#40683c','#a8c860','#b0ff80'),.6)],rocks(20,'#5c7048',lit='#b0ff50')),
(('#1c2030','#5c6480','#c08040','#ffd090'),[(.5,.14,.13,'rock',('#4c4c58','#8c8c98','#c0c8e0'),-.6)],station('#58607c','#ffc060',9)),
(('#102848','#3090d0','#60d0d0','#ffffff'),[(.84,.14,.2,'sun',('#ffe0a0','#ffffff','#fff0c0'),-.5)],None),
(('#201840','#6040c0','#d060d0','#f0c0ff'),None,rocks(44,'#6858b0',hi=.07,lit='#d890ff')),
(('#101c38','#2860b0','#40c0e0','#c0f0ff'),[(.2,.22,.15,'gas',('#28508c','#60a0d0','#60c0ff'),.6)],bolts(4,'#80d8ff')),
(('#201838','#5848a0','#9078d0','#e0d0ff'),None,station('#5c5490','#b0a0ff',13)),
(('#301c14','#b06038','#d89858','#ffe0b0'),[(.5,.42,.56,'rock',('#8c4428','#d08850','#ffb078'),-.5)],None),
(('#201420','#803050','#a04060','#ffb0b0'),[(.5,.2,.1,'rock',('#40303c','#806070','#ff9090'),-.6)],station('#4c3444','#ff6070',21)),
(('#1c1430','#803c90','#50a080','#e0b0ff'),[(.8,.2,.12,'gas',('#60387c','#b070c0','#e090ff'),-.6)],rocks(26,'#704c84',lit='#80ffc0')),
(('#141838','#4050c0','#8070e0','#d0d8ff'),None,both(rocks(30,'#5860a0',hi=.07),bolts(6,'#a0a8ff'))),
(('#300c14','#b02030','#e05040','#ffb090'),[(.5,.2,.19,'sun',('#ff5030','#ffc080','#ff6040'),-.5)],rocks(22,'#6c3034')),
(('#08091c','#2c2870','#5040a8','#a0a0ff'),[(.5,.24,.15,'gas',('#04040c','#08081c','#8c70ff'),-.3)],ringp(.5,.24,.15,.3,'#b898ff',.7)),
(('#281410','#a04820','#d07028','#ffb060'),[(.3,.18,.14,'lava',('#3c3030','#ff9c3c','#ff9040'),.6)],station('#5c4038','#ff9c40',31)),
(('#0c0e24','#282c70','#604090','#c0b0ff'),[(.75,.15,.1,'rock',('#282c50','#5860a0','#8088ff'),-.6)],station('#30345c','#ff5470',37)),
(('#141c44','#4878e0','#c090ff','#ffffff'),None,None),
(('#102038','#30a0c0','#ffa050','#fff0d0'),[(.5,.2,.13,'sun',('#ffe8b0','#ffffff','#ffe0a0'),-.5)],None)]
def warp(img,r,c=(.5,.22)):
    h,w=img.shape[:2];Y,X=np.mgrid[0:h,0:w];x=(X/w-c[0])*w/h;y=Y/h-c[1];a=np.arctan2(y,x);d=np.hypot(x,y);g=r.random(900);k=g[((a/np.pi/2+.5)*900).astype(int)%900];s=(k>.8)*np.clip(np.sin(d*14-k*40),0,1)*np.clip(d*2.2,0,1);return img+s[...,None]*np.array([.5,.7,1.2])*.8+np.exp(-d*9)[...,None]*np.array([.8,.9,1.2])
def spiral(img,r):
    h,w=img.shape[:2];Y,X=np.mgrid[0:h,0:w];x=(X/w-.5)*w/h;y=(Y/h-.2)/.42;d=np.hypot(x,y)+1e-4;a=np.arctan2(y,x);k=np.clip(np.cos(2*a+7*np.log(d)),0,1)**2*np.exp(-d*3.2);return img+k[...,None]*np.array([.9,.7,.5])*1.1+np.exp(-d*8)[...,None]*np.array([1.2,.95,.7])
def grid(img,c):
    # 모함으로 이어지는 옅은 항로 선 (적이 내려오는 길)
    h,w=img.shape[:2];Y,X=np.mgrid[0:h,0:w].astype(float);hy=.22;t=np.clip((Y/h-hy)/(1-hy),1e-3,1);u=(X/w-.5)/(.16+.62*t);a=np.zeros((h,w))
    for i in range(-3,4):a+=np.exp(-np.abs(u-i/6)*(.16+.62*t)*w/.9)*.5
    z=1/(t+.07)
    a+=np.exp(-np.abs((z*1.6)%1-.5)*t*26)*.35*(np.abs(u)<.51);a*=np.clip(t*3,0,1)*(np.abs(u)<.56)*.26;return img+a[...,None]*c
def final(img,vig=.35):
    h,w=img.shape[:2];Y,X=np.mgrid[0:h,0:w];v=1-vig*np.clip(np.hypot((X/w-.5)*1.25,(Y/h-.5))*1.5-.3,0,1)
    img=img*v[...,None];img=img/(1+img*.35)*1.28;return Image.fromarray((np.clip(img,0,1)**(1/2.0)*255).astype('uint8'))
def region(i,w,h,deckimg=None):
    cols,pl,ex=R[i-1]
    if i==19:ex=warp
    if i==20:ex=spiral
    img=space(w,h,cols,100+i,pl,ex);Y,X=np.mgrid[0:h,0:w];img=img*(.62-.22*np.exp(-((X/w-.5)/.3)**2-((Y/h-.55)/.3)**2))[...,None];img=grid(img,H(cols[3]));m=final(img).convert('RGBA')
    if deckimg is not None:
        d=deckimg.resize((int(w*1.02),int(deckimg.height*w*1.02/deckimg.width)),Image.LANCZOS);tint=(H(cols[1])**.5*.35+.72);a=np.asarray(d).astype(float);a[...,:3]=np.clip(a[...,:3]*tint,0,255);d=Image.fromarray(a.astype('uint8'),'RGBA')
        m.alpha_composite(d,(-int(w*.01)if 0 else 0,0)) if 0 else m.paste(d,(-int(w*.01),h-int(d.height*.86)),d)
    return m.convert('RGB')
if __name__=='__main__':
    S,O=sys.argv[1:3];dk=Image.open(S+'/s_deck.png').convert('RGBA')
    for i in range(1,21):region(i,960,800,dk).save(f'{O}/g_{i:02d}.png')
    region(1,1448,1086,dk).save(O+'/g_arena.png')
    for n,w,h,cam in(('lobby',1228,1900,None),('lobbyw',1672,941,None),('icon',1024,1024,None)):
        pl={'lobby':[(.86,.80,.36,'rock',('#2c5cb0','#c8a878','#6cb8ff'),-.7)],'lobbyw':[(.74,.98,.55,'rock',('#2c5cb0','#c8a878','#6cb8ff'),-.7)],'icon':[(.9,1.0,.52,'rock',('#2c5cb0','#c8a878','#6cb8ff'),-.7)]}[n]
        final(space(w,h,('#141a44','#3c5cd0','#b04890','#ffb070'),77,pl,None),.25).save(f'{O}/g_{n}.png')
