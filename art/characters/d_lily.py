import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from dlib import *
FIELD="#cdcbc3"; DARK="#aeaca4"
def build():
    # head tilted down a little; long straight centre-parted hair falling in two curtains, blunt ends
    head=smooth([(528,196),(598,216),(626,296),(614,376),(584,432),(528,458),(472,432),(442,376),(430,296),(458,216)])
    hair=("M420,340 C396,214 450,152 528,152 C608,152 660,214 636,340 "
          "L670,520 C676,590 680,650 676,712 L632,722 C628,650 632,590 628,520 C624,470 622,420 616,370 L440,370 C434,420 432,470 428,520 C424,590 428,650 424,722 L380,712 C376,650 380,590 386,520 Z")
    # hair curtains continue past the shoulder line
    neck=poly([(490,420),(566,420),(574,530),(482,530)])
    collar=(poly([(486,548),(446,488),(458,432),(494,500)])+poly([(570,548),(610,488),(598,432),(562,500)]))
    sh=("M484,520 C430,534 370,552 318,580 C258,614 232,690 224,792 L832,792 C824,690 798,614 738,580 C686,552 626,534 572,520 Z")
    body=f'<g transform="rotate(-2 528 520)">{sil(head)+sil(hair)+sil(neck)}</g>'+sil(sh)+f'<path d="{collar}" fill="{INK}"/>'
    eyes=(f'<g transform="rotate(-2 528 520)">'
          +eye(486,356,74,44,rot=4,px=-0.55,py=1,pr=0.5,lid=0.22,lidtilt=3)
          +eye(578,356,74,44,rot=-1,px=-0.55,py=1,pr=0.5,lid=0.22,lidtilt=3)
          +'</g>')
    return svg(FIELD,DARK,body,eyes)
if __name__=="__main__": render(build(),"d_lily")
