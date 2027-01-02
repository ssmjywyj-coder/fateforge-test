"""GPT가 그린 초상 24장(gpt/p00~p23.webp)을 완성본에 끼워요. 쓰는 법: python3 gptface.py"""
import re,base64,io,os
from PIL import Image
H=os.path.dirname(os.path.abspath(__file__));p=H+'/../../index.html';s=open(p,encoding='utf8').read();n=0
def f(m):
  global n
  w,h=Image.open(io.BytesIO(base64.b64decode(m[2]))).size
  if w!=768 or h==512:return m[0]
  q=f'{H}/gpt/p{n:02d}.webp';assert Image.open(q).size==(w,h);n+=1;return 'data:image/webp;base64,'+base64.b64encode(open(q,'rb').read()).decode()
s=re.sub(r'data:image/(webp|png|jpeg);base64,([A-Za-z0-9+/=]+)',f,s);assert n==24,n;open(p,'w',encoding='utf8').write(s);print('초상 24장 끼움')
