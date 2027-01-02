# 만든 그림(out/*.png)을 게임용 webp 로 묶어요: python3 pack.py <out 폴더> <season/art 폴더>
import sys
from PIL import Image
A,O=sys.argv[1]+'/',sys.argv[2]+'/';ids='guard archer mage rogue cleric storm'.split()
op=lambda n:Image.open(A+n+'.png').convert('RGBA')
def sv(im,n,q=90): im.save(O+n+'.webp',quality=q,method=6)
for n in ['lobby','lobby-b','arena','dock-wide','dock-empty']: sv(op(n).convert('RGB'),n,86)
def sheet(ns,w,h,cols):
    d=Image.new('RGBA',(cols*w,-(-len(ns)//cols)*h))
    for i,k in enumerate(ns): d.paste(op(k).resize((w,h),Image.LANCZOS),(i%cols*w,i//cols*h))
    return d
sv(sheet(['dev-'+i for i in ids+['bomb','heal','skull','star']],240,190,5),'devices')
sv(sheet(['ship-'+i for i in ids],384,384,6),'ships');sv(sheet(['foe-'+i for i in ['drone','cruiser','boss']],384,384,3),'foes')
