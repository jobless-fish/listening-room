import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from dlib import *
FIELD="#1e4f3b"; DARK="#153a2b"
def build():
    head=smooth([(528,176),(592,196),(618,266),(612,350),(588,420),(528,456),(468,420),(444,350),(438,266),(464,196)])
    bun=f'<ellipse cx="528" cy="150" rx="54" ry="46" fill="{INK}"/><ellipse cx="528" cy="172" rx="30" ry="14" fill="{INK}"/>'
    # high stand collar with a flared, pointed top edge
    collar=poly([(464,540),(452,440),(490,462),(528,470),(566,462),(604,440),(592,540)])
    neck=poly([(488,420),(568,420),(572,520),(484,520)])
    # squared shoulders with a little structure
    sh=("M464,524 C410,534 340,548 286,568 L236,586 C204,606 196,700 192,792 L864,792 C860,700 852,606 820,586 L770,568 C716,548 646,534 592,524 Z")
    body=sil(head)+bun+sil(neck)+sil(sh)+sil(collar)
    # three-quarter turn feel: eyes sit a touch toward the viewer's right, gaze past the viewer
    eyes=(eye(496,330,78,42,rot=2,px=0.8,py=0.2,pr=0.5,lid=0.4,lidtilt=-3)
         +eye(588,330,74,40,rot=-2,px=0.8,py=0.2,pr=0.5,lid=0.4,lidtilt=-3))
    return svg(FIELD,DARK,body,eyes)
if __name__=="__main__": render(build(),"d_helen")
