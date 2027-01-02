"""GPT가 그린 첫 화면 그림(hall.webp)을 완성본에 끼워요. 쓰는 법: python3 gptart.py ../../index.html"""
import sys,re,base64,io,os
from PIL import Image
p=sys.argv[1];s=open(p,encoding='utf8').read();H=os.path.dirname(os.path.abspath(__file__))+'/gpt/hall.webp';W=Image.open(H).size;n=0
def f(m):
  global n
  if Image.open(io.BytesIO(base64.b64decode(m[2]))).size!=W:return m[0]
  n+=1;return 'data:image/webp;base64,'+base64.b64encode(open(H,'rb').read()).decode()
s=re.sub(r'data:image/(webp|png|jpeg);base64,([A-Za-z0-9+/=]{20000,})',f,s);assert n==1,n;open(p,'w',encoding='utf8').write(s);print('그림 끼움',p)
