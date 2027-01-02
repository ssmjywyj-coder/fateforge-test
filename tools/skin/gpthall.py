"""첫 화면 판(hall-mobile.webp)의 가운데 그림만 GPT 그림으로 바꿔요. 위 제목과 아래 단추는 그대로 둬요"""
import sys,re,base64,io,os
from PIL import Image
R=os.path.abspath(os.path.dirname(__file__)+'/../..');p=R+'/index.html';s=open(p,encoding='utf8').read()
m=re.search(r"('hall-mobile\.webp':'data:image/webp;base64,)([A-Za-z0-9+/=]+)'",s);im=Image.open(io.BytesIO(base64.b64decode(m[2]))).convert('RGB')
W,H=im.size;g=Image.open(os.path.dirname(os.path.abspath(__file__))+'/gpt/hall.webp').convert('RGB');g=g.resize((W,g.height*W//g.width),Image.LANCZOS);Y=95
a=Image.new('RGB',(W,H),(4,22,28));a.paste(g,(0,Y))
k=Image.new('L',(W,H),0);px=[0 if y<262 else min(255,(y-262)*255//70) if y<1000 else max(0,255-(y-1000)*255//55) for y in range(H)];c=Image.new('L',(1,H));c.putdata(px);k=c.resize((W,H))
im.paste(a,(0,0),k);b=io.BytesIO();im.save(b,'WEBP',quality=90,method=6);open(R+'/hall-mobile.webp','wb').write(b.getvalue())
open(p,'w',encoding='utf8').write(s[:m.start(2)]+base64.b64encode(b.getvalue()).decode()+s[m.end(2):]);print('첫 화면 그림 바꿈')
