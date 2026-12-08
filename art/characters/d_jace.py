import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from dlib import *
FIELD="#e2711b"; DARK="#c25a10"
def build():
    head=smooth([(528,190),(596,204),(626,276),(618,360),(590,430),(528,462),(466,430),(438,360),(430,276),(460,204)])
    # short, uneven hair: ragged crown, a cowlick, hairline reaching ears
    hair=poly([(430,300),(424,232),(446,186),(470,168),(488,150),(506,160),(528,140),(548,158),(574,146),(590,166),(616,178),(640,214),(646,262),(634,306),(618,262),(560,236),(500,240),(444,262)])
    ears=f'<ellipse cx="428" cy="338" rx="16" ry="30" fill="{INK}"/><ellipse cx="628" cy="338" rx="16" ry="30" fill="{INK}"/>'
    neck=poly([(476,430),(580,430),(592,520),(464,520)])
    # upturned canvas collar: stiff wings with hard corners
    collar=poly([(470,548),(420,486),(404,438),(450,452),(500,490)])+poly([(586,548),(636,486),(652,438),(606,452),(556,490)])
    sh=("M470,516 C400,526 320,540 252,566 C190,590 150,640 118,792 L938,792 C906,640 866,590 804,566 C736,540 656,526 586,516 Z")
    body=sil(head)+sil(hair)+ears+sil(neck)+sil(sh)+f'<path d="{collar}" fill="{INK}"/>'
    return svg(FIELD,DARK,body,"")
if __name__=="__main__": render(build(),"d_jace")
