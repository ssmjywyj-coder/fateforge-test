#!/usr/bin/env python3
# 약관 세 쪽 만들기: python3 build.py → 저장소 맨 위 privacy.html terms.html support.html
# 출처: ops-hub skins 가지 docs/skins/legal/build.py 를 이 게임 하나에 맞게 줄이고 고쳤어요
# 이 판에 없는 것(광고·결제·순위·다른 게임 알림)은 글에서도 뺐어요. 변호사 검토는 받지 않았어요.
import os,re
from text import T
OP='락스타개러지';MAIL='<a href="mailto:ssmjywyj@gmail.com">ssmjywyj@gmail.com</a>';EFF='2027-01-15'
LN=dict([('ko','한국어'),('en','English'),('ja','日本語'),('zh-Hans','简体中文'),('zh-Hant','繁體中文')])
CSS='body{margin:0;background:#0a1028;color:#dfe8fa;font:16px/1.75 system-ui,-apple-system,"Apple SD Gothic Neo","Noto Sans KR","Hiragino Sans","PingFang TC","Microsoft YaHei",sans-serif}html[lang=ko] main{word-break:keep-all}main{max-width:680px;margin:auto;padding:22px 20px 70px}h1{font-size:24px;line-height:1.35;color:#f2f8ff}h2{font-size:18px;margin:28px 0 4px;color:#8fd0ff}h3{font-size:16px;margin:14px 0 0}p{margin:6px 0}a{color:#ffb878}nav{display:flex;flex-wrap:wrap;gap:6px 16px}nav a{padding:8px 0}nav.l{border-bottom:1px solid #2f4478;padding-bottom:8px;margin-bottom:8px}a[aria-current]{color:#f2f8ff;font-weight:700;text-decoration:none}table{width:100%;border-collapse:collapse;font-size:14.5px;margin:10px 0}td,th{border:1px solid #2f4478;padding:8px 9px;text-align:left;vertical-align:top;overflow-wrap:anywhere}th{background:#16214a}section[hidden]{display:none}'
JS='(()=>{const L=["ko","en","ja","zh-Hans","zh-Hant"],q=new URLSearchParams(location.search).get("lang")||location.hash.slice(1),n=(navigator.language||"").toLowerCase();let c=L.find(l=>l===q)||(q==="zh"?"zh-Hans":"")||(/^zh/.test(n)?(/tw|hk|mo|hant/.test(n)?"zh-Hant":"zh-Hans"):L.find(l=>n.startsWith(l)))||"en";const s=l=>{c=l;document.documentElement.lang=l;for(const e of document.querySelectorAll("section[data-l]"))e.hidden=e.dataset.l!==l;for(const a of document.querySelectorAll("nav.l a"))a.hash==="#"+l?a.setAttribute("aria-current","true"):a.removeAttribute("aria-current");document.title=document.querySelector("section[data-l=\\""+l+"\\"] h1").textContent};s(c);addEventListener("hashchange",()=>{const h=location.hash.slice(1);if(L.includes(h)){s(h);scrollTo(0,0)}})})()'
ROOT=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../..'))
tab=lambda h,r:'<table><tr>'+''.join(f'<th>{x}</th>' for x in h)+'</tr>'+''.join('<tr>'+''.join(f'<td>{c}</td>' for c in x)+'</tr>' for x in r)+'</table>'
K=('privacy','terms','support')
def page(kind):
  out=[]
  for l in LN:
    d=T[l];P=d['p'];n=d['name'];p=lambda s:f'<p>{s}</p>' if s else ''
    nav='<nav>'+''.join(f'<a href="{f}.html#{l}"'+(' aria-current="page"' if f==kind else '')+f'>{t}</a>' for f,t in zip(K,d['nav']))+'</nav>'
    b=[nav,f'<h1>{n} {d["nav"][K.index(kind)]}</h1>']+([] if kind=='support' else [f'<p>{d["eff"]}: {EFF}</p>'])
    if kind=='privacy':
      S=[p(P['sum']),tab(P['th'],P['rows']),p(P['none'])+p(P['web'])+p(P['share']),p(P['noad']),p(P['noiap']),p(P['keep']),p(P['kid']),p(P['right']),p(P['safe']),''.join(f'<h3>{a}</h3>'+p(c) for a,c in P['reg'])+p(P['other']),p(P['contact']),p(P['chg'])]
      assert len(S)==len(P['h']);b+=[f'<h2>{h}</h2>{s}' for h,s in zip(P['h'],S)]
    elif kind=='support':b+=[f'<h2>{q}</h2>'+p(d['v'][a]) for q,a in d['sup']]+[f'<h2>{d["t"][-1][0]}</h2><p>{d["mail"]}: {{MAIL}}</p>'+p(d['note'])]
    else:b+=[f'<h2>{i}. {h}</h2>'+p(d['v'].get(s,s)) for i,(h,s) in enumerate(d['t'],1)]
    out.append(f'<section data-l="{l}" lang="{l}">'+''.join(b).replace('{N}',n).replace('{OP}',OP).replace('{MAIL}',MAIL)+'</section>')
  return f'<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{T["ko"]["name"]}</title><link rel="icon" type="image/png" href="favicon.png"><style>{CSS}</style></head><body><main><nav class="l">'+''.join(f'<a href="#{l}" lang="{l}">{t}</a>' for l,t in LN.items())+'</nav>'+'\n'.join(out)+f'</main><script>{JS}</script></body></html>\n'
for k in K:
  h=page(k);assert not re.search(r'\{[A-Z]+\}|\*(free|items|iap|save|del|slow)',h);open(f'{ROOT}/{k}.html','w',encoding='utf8').write(h)
print('ok')
