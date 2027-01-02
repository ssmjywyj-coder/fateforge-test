import re,sys
p=sys.argv[1];s=open(p,encoding='utf8').read()
m=re.findall(r'if\(FF_LANGS\.includes\(saved\)\)ffLanguage=saved\}catch\(e\)\{\}',s);assert len(m)==1,len(m)
s=s.replace(m[0],'if(FF_LANGS.includes(saved))ffLanguage=saved;else{const n=(navigator.languages&&navigator.languages[0]||navigator.language||"ko").toLowerCase();ffLanguage=/^ko/.test(n)?"ko":/^ja/.test(n)?"ja":/^zh/.test(n)?"zh-Hans":"en"}}catch(e){}')
for a,b in (('HERO PROFILE','DIVER PROFILE'),('EXPEDITION REWARDS','DIVE REWARDS'),('REGION CODEX','ZONE CODEX'),('RUNE SKILL','CREW SKILL')):
  if f'<strong>{b}<' in s or f'>{b}<' in s: s=s.replace(f'"{a}":{{ko:',f'"{b}":{{ko:')
if 'ffPassPad' not in s: s=s.replace('</head>','<style id="ffPassPad">.passTierHead,.passHead{padding-left:8px;padding-right:8px}</style></head>',1)
open(p,'w',encoding='utf8').write(s);print('ok',p)
