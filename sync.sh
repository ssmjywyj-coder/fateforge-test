#!/bin/bash
# 게임을 앱 안에 담아요: bash sync.sh <게임 폴더>
set -e; G=${1:-game}; rm -rf www; mkdir -p www
cp "$G"/index.html "$G"/*.webp "$G"/*.svg www/; cp privacy.html terms.html support.html www/
cp node_modules/@capacitor/core/dist/capacitor.js native/native.js www/
python3 - <<'P'
import re
s=open('www/index.html',encoding='utf8').read()
def r(a,b):
  global s
  assert s.count(a)>=1,a; s=s.replace(a,b)
assert 'const FF_RELEASE=true' in s,'출시 모드가 아니에요'
s,n=re.subn(r' · V[\d.]+-beta-prep','',s); assert n,'버전 글자를 못 찾았어요'
r('<head>','<head><style>#adReserve{display:none!important}</style><script src="capacitor.js"></script><script src="native.js"></script>')
s=re.sub(r'<link rel="manifest"[^>]*>|<meta name="robots"[^>]*>','',s)
open('www/index.html','w',encoding='utf8').write(s)
P
[ -n "$NOCAP" ] || npx cap sync
