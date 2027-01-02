#!/usr/bin/env python3
"""아스트라베인 만들기: 바탕(legal 가지 index.html) → 이 가지의 index.html
쓰는 법: cd tools/skin && npm i && python3 build.py
바탕 커밋과 그림(art/out), 글(words.py), 색(아래 hue), 덧대는 것(extra.css, extra.js)만 고치면 다시 만들어져요."""
import re,json,subprocess,base64,colorsys,os,sys,io
H=os.path.dirname(os.path.abspath(__file__));ROOT=os.path.dirname(os.path.dirname(H));os.chdir(H)
from words import *
BASE='0919f5517f69d44d2ebb17a44df3f114d4a61452'
src=subprocess.check_output(['git','show',BASE+':index.html'],cwd=ROOT).decode('utf8')
# 1) 그림·글꼴 떼어 내기
imgs=[]
def cut(m):
    if m.group(0) not in imgs:imgs.append(m.group(0))
    return f'@@IMG{imgs.index(m.group(0))}@@'
s=re.sub(r'data:[a-z0-9/+\-.]+;base64,[A-Za-z0-9+/=]{100,}',cut,src)
HAN=re.compile('[가-힣]');KANA=re.compile('[ぁ-んァ-ヶ]');CJ=re.compile('[一-鿿]')
# 2) 이름표
a=s.index('const FF_LOCALE_ROWS=`')+len('const FF_LOCALE_ROWS=`');b=s.index('`',a)
rows=[r.split('|') for r in s[a:b].strip().split('\n') if r.count('|')==3]
old={r[0]:r for r in rows}
names=[];NK={}
for l in NAMES.split('\n'):
    k,*n=l.split('|');assert len(n)==4,l
    NK[k]=n;o=old.get(k,[k,None,None,None]);names.append((o,n))
def sub(t,pairs,word=False):
    for x,y in pairs:
        if x in t:t=t.replace(x,y)
    return t
lst=[sorted({(o[i],n[i]) for o,n in names if o[i] and len(o[i])>=[4,8,4,4][i]},key=lambda p:-len(p[0])) for i in range(4)]
whole=[{o[i]:n[i] for o,n in reversed(names) if o[i]} for i in range(4)]
enre=[(re.compile((r'(?<![A-Za-z])' if x[0].isalpha() else '')+re.escape(x)+(r'(?![a-z])' if x[-1].isalpha() else '')),y) for x,y in EN]
def ko(t):return whole[0].get(t) or sub(sub(t,lst[0]),KO)
def en(t):
    if t in whole[1]:return whole[1][t]
    t=sub(t,lst[1])
    for r,y in enre:t=r.sub(y.replace('\\','\\\\'),t)
    return t
def ja(t):return whole[2].get(t) or sub(sub(t,lst[2]),JA)
def zh(t):return whole[3].get(t) or sub(sub(t,lst[3]),ZH)
F={'ko':ko,'en':en,'ja':ja,'zh':zh}
exec(open('fix.py',encoding='utf8').read()) # 사람이 직접 고른 마무리 글 (FIX)
def done(l,t):return FIX.get(t) or t
new=[]
for r in rows:
    if r[0] in NK:new.append('|'.join(NK[r[0]]));continue
    new.append('|'.join(done(l,F[l](v)) for l,v in zip(('ko','en','ja','zh'),r)))
new+=ADD_ROWS
s=s[:a]+'\n'+'\n'.join(dict.fromkeys(new))+'\n'+s[b:]
# 3) 코드 안 글 (acorn 으로 문자열만 골라서)
open('/tmp/skin_code.html','w',encoding='utf8').write(s);subprocess.check_call(['node',H+'/seg.js','/tmp/skin_code.html'],cwd='/tmp',stdout=subprocess.DEVNULL)
seg=json.load(open('/tmp/seg.json'))
bb=s.encode('utf-16-le')  # JS 위치는 UTF-16 기준
out=[];p=0;left=[]
css=lambda t:bool(re.search(r'\{[^{}]*[a-z-]+\s*:|!important|url\(',t))
for x in sorted(seg,key=lambda x:x['a']):
    t=x['t']
    if len(t)>20000 or not t.strip():continue
    l=x['l'];n=t
    if HAN.search(t):n=done('ko',ko(t))
    elif KANA.search(t) and l in('ja',''):n=done('ja',ja(t))
    elif CJ.search(t):
        if l in('ja','zh'):n=done(l,F[l](t))
        else:
            z=zh(t);n=done('zh',ja(t) if z==t or '問' in t else z)
    elif l=='en' and re.search('[A-Za-z]{2}',t) and not css(t) and not re.fullmatch(r'[a-z][A-Za-z0-9_-]*',t):n=done('en',en(t))
    elif l!='en' and t in EXTRA:n=EXTRA[t]
    if n!=t:out.append(bb[p*2:x['a']*2]);out.append(n.encode('utf-16-le'));p=x['b']
out.append(bb[p*2:]);s=b''.join(out).decode('utf-16-le')
# 4) 남은 한국어(HTML·CSS·정규식·주석)
s=''.join(x if x.startswith('<script') else '\n'.join(ko(l) if HAN.search(l) else l for l in x.split('\n')) for x in re.split(r'(<script>.*?</script>)',s,flags=re.S))
s='\n'.join(ko(l) if re.search(r'/[^/\n"`]*[가-힣][^/\n"`]*/[gimu.,)]',l) and not re.search(r'//|/\*',l) else l for l in s.split('\n'))
# 5) 색: 금색→얼음빛, 초록→주황, 어두운 곳→남색
KEEP=re.compile(r'const (HEROES|ALPHA_HEROES)')
def hue(r,g,b):
    h,l,c=colorsys.rgb_to_hls(r/255,g/255,b/255);d=h*360
    if c<.04:return r,g,b
    if l<.27 and 20<=d<=265:d,c=228,min(.55,max(c,.28))
    elif 70<=d<=190:d,c=(26,min(1,c*1.15)) if c>.28 else (212,c)
    elif 18<=d<70:d,c=208,min(.9,c*.95)
    r,g,b=colorsys.hls_to_rgb(d/360,l,c);return tuple(round(v*255) for v in(r,g,b))
def recolor(t):
    def hx(m):
        v=m.group(1)
        if len(v) in(3,4):q=''.join(c*2 for c in v)
        elif len(v) in(6,8):q=v
        else:return m.group(0)
        return '#%02x%02x%02x'%hue(*[int(q[i:i+2],16) for i in(0,2,4)])+q[6:]
    t=re.sub(r'(?<![&\w%-])#([0-9a-fA-F]{3,8})\b(?![-\w])(?=[^{]*?[;},!)\s"\'0-9])',hx,t)
    t=re.sub(r'%23([0-9a-fA-F]{6}|[0-9a-fA-F]{3})\b',lambda m:'%23'+hx(re.match('(.*)',m.group(1)))[1:],t)
    return re.sub(r'rgba?\((\d+),\s*(\d+),\s*(\d+)',lambda m:m.group(0).split('(')[0]+'(%d,%d,%d'%hue(*map(int,m.groups())),t)
parts=re.split(r'(<style[^>]*>.*?</style>)',s,flags=re.S);s=''.join(recolor(x) if x.startswith('<style') else x for x in parts)
open('/tmp/skin_code.html','w',encoding='utf8').write(s);subprocess.check_call(['node',H+'/seg.js','/tmp/skin_code.html'],cwd='/tmp',stdout=subprocess.DEVNULL)
bb=s.encode('utf-16-le');out=[];p=0
for x in sorted(json.load(open('/tmp/seg.json')),key=lambda x:x['a']):
    t=x['t']
    if x['a']<p or len(t)<12 or not (css(t) or 'style=' in t):continue
    n=recolor(t)
    if n!=t:out.append(bb[p*2:x['a']*2]);out.append(n.encode('utf-16-le'));p=x['b']
out.append(bb[p*2:]);s=b''.join(out).decode('utf-16-le')
# 6) 코드 손질 (patch.py), 그림 끼우기
ns={'s':s,'imgs':imgs,'H':H,'ROOT':ROOT};exec(open('patch.py',encoding='utf8').read(),ns);s=ns['s']
open(ROOT+'/index.html','w',encoding='utf8').write(s);print('완료',len(s.encode()),'바이트')
subprocess.check_call(['python3',H+'/fixlang.py',ROOT+'/index.html'])  # 휴대폰 언어로 열기
subprocess.check_call(['python3',H+'/gptart.py',ROOT+'/index.html'])
subprocess.check_call(['python3',H+'/gptface.py'])
