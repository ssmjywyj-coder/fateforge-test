# Do Hyeon 글꼴에서 쓰는 글자만 남겨요: python3 font.py <글꼴 폴더> <글자 파일> <나갈 폴더>
import sys,glob
from fontTools.ttLib import TTFont
from fontTools import subset
d,t,o=sys.argv[1:]
txt=open(t,encoding='utf8').read()
def cut(src,text,out,uni=None):
    op=subset.Options();op.flavor='woff2';op.layout_features=['*']
    f=subset.load_font(src,op);s=subset.Subsetter(op);s.populate(text=text,unicodes=uni or []);s.subset(f);subset.save_font(f,out,op)
k=[x for x in glob.glob(d+'do-hyeon-korean-400-normal.woff2')]
cut(k[0],txt,o+'/ko.woff2')
cut(d+'do-hyeon-latin-400-normal.woff2','',o+'/latin.woff2',list(range(0x20,0x250))+list(range(0x2000,0x2070)))
