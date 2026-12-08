# H02  Rose 01:40 "There was a car on the road, in October."
# County Road 9 at night from ditch level: two headlights blow out the frame, rain is white streaks (black inside the
# glare), wet-road reflections break into stripe light, and Rose (coat, bob) is a black cut-out in the glare.
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from hlib import *
import random
from PIL import ImageFont
random.seed(9)
SS=2; w,h=FW*SS,FH*SS
yy,xx=np.mgrid[0:h,0:w].astype(np.float32); X=xx/SS; Y=yy/SS
ROAD=556                    # far road surface line (car sits on it)
CREST=735                   # crest of the ditch bank, nearest the eye
L1=(652,482); L2=(992,486) # headlights

# ---------------- light field ----------------
def lamp(cx,cy,core,halo,streak):
    r=np.hypot(X-cx,(Y-cy)*1.35)
    a=np.exp(-(r/core)**2)*3 + np.exp(-r/halo)*1.25
    a+=np.exp(-((Y-cy)/(5+0.010*np.abs(X-cx)))**2)*np.exp(-np.abs(X-cx)/streak)*1.3   # horizontal lens streak
    th=np.arctan2(Y-cy,X-cx)
    rays=(np.abs(np.sin(th*9+0.4))**30+np.abs(np.sin(th*5+1.3))**50*0.8)*np.exp(-r/(halo*1.6))*0.8
    return a+rays
light=lamp(*L1,46,190,800)+lamp(*L2,46,190,800)
light+=0.95*np.exp(-np.hypot((X-820)/560,(Y-420)/300)**1.6)
# beams thrown toward the camera, low over the road
light+=0.55*np.exp(-((Y-ROAD+10)/90)**2)*np.exp(-np.abs(X-820)/520)
light*=np.where(Y>ROAD+4,0.75,1.0)
tone=1-fl.smoothstep(0.32,0.95,light+0.10*anoise(h,w,30,30,4))       # 1 = ink; narrow grainy transition
ink=hk_grain_dither(tone,5,0.9,0.22)
cores=np.zeros((h,w),bool)
for cx,cy in (L1,L2):
    cores|=((X-cx)/40)**2+((Y-cy)/26)**2<1
ink&=~cores
# grille slot between the lamps and the bumper's shadow: the only trace of the car
car=hk_draw([('poly',[(640,372),(1004,376),(1046,438),(1112,446),(1126,470),(1126,560),(514,556),(514,466),(528,442),(596,434)],1,False)])
fl_=sum(np.exp(-np.hypot(X-cx,(Y-cy)*1.3)/80)*1.9+np.exp(-((Y-cy)/7)**2)*np.exp(-np.abs(X-cx)/420)*1.6 for cx,cy in (L1,L2))
ink|=(car>0.5)&hk_grain_dither(np.clip(1-fl_,0,1),17,0.8,0.25)   # the lamps' own flare eats the body around them
ink|=hk_draw([('poly',[(516,520),(1124,524),(1124,532),(516,528)],1,False)])>0.5   # bumper shadow line
ink&=~cores
# chrome glints: windshield top edge and hood line catch the haze (thin paper cuts)
ink&=~(hk_draw([('line',[(648,378),(998,382)],1.6,1),('line',[(600,438),(1042,442)],1.4,1)])>0.5)
# wet road: below the car the lamps fall toward us as broken horizontal stripe light
road=(Y>ROAD+14)
refl=np.zeros((h,w),np.float32)
for cx,_ in (L1,L2):
    refl+=np.exp(-((X-cx)/(34+0.5*np.clip(Y-ROAD,0,None)))**2)
ph=np.clip(Y-ROAD-14,0,None)
stripes=np.sin(ph**1.15*0.42+anoise(h,w,60,3,7)*1.4)>0.05
ink=np.where(road,~((refl>0.22)&stripes),ink)
# ---------------- Rose (absolute coords; back three-quarter, she faces the car) ----------------
RX=822
def rose():
    # bob: rounded crown, full at the ears, cut straight at the jaw with a slight flip; wind pushes it right
    hair=[(RX-6,148),(RX+30,156),(RX+50,180),(RX+58,214),(RX+60,246),(RX+70,262),(RX+52,266),(RX+30,258),(RX+14,262),(RX-14,262),(RX-34,258),
          (RX-50,264),(RX-58,254),(RX-56,214),(RX-48,178),(RX-30,156)]
    neck=[(RX-16,250),(RX+16,250),(RX+19,290),(RX-19,290)]
    # coat: turned-up collar, sloped shoulders, belted, flaring; hem blown a little to the right
    coat=[(RX-30,276),(RX-22,268),(RX+24,268),(RX+34,278),(RX+70,292),(RX+98,306),(RX+108,330),(RX+104,380),(RX+92,470),(RX+86,500),
          (RX+104,600),(RX+128,690),(RX+150,716),(RX+120,740),(RX-110,740),(RX-120,700),(RX-102,600),(RX-86,500),(RX-90,470),(RX-102,380),
          (RX-106,330),(RX-96,306),(RX-68,292)]
    # arms hang a little off the body: slim gaps of glare between sleeve and coat
    armL=[(RX-100,316),(RX-120,340),(RX-132,420),(RX-136,500),(RX-132,560),(RX-140,590),(RX-128,606),(RX-114,598),(RX-112,560),(RX-110,500),(RX-108,420),(RX-96,350)]
    armR=[(RX+96,316),(RX+118,340),(RX+130,420),(RX+136,500),(RX+134,556),(RX+142,586),(RX+130,602),(RX+116,594),(RX+112,556),(RX+106,500),(RX+102,420),(RX+92,350)]
    ops=[('poly',coat,1,True),('poly',neck,1,False),('poly',hair,1,True),('poly',armL,1,True),('poly',armR,1,True)]
    gaps=[[(RX-104,392),(RX-108,394),(RX-112,500),(RX-108,546),(RX-100,500)],[(RX+100,392),(RX+104,394),(RX+108,500),(RX+104,540),(RX+96,500)]]
    ops+=[('poly',g_,0,True) for g_ in gaps]
    for k in range(0):     # loose strands of the bob lifted by the wind
        y0=200+k*9; x0=RX+54+random.uniform(-3,3)
        ops.append(('line',[(x0,y0),(x0+12+k*1.5,y0-6+random.uniform(-3,3)),(x0+22+k*2.6,y0-2+random.uniform(-5,5))],1.4,1))
    ops.append(('line',[(RX-40,470),(RX+40,470)],0.1,1))
    return hk_draw(ops)>0.5
R=rose()
Rb=fl.blur(R.astype(np.float32),1.0*SS)
ink|=R&(Rb>0.5+0.3*np.clip(light-1.8,0,1))   # the glare eats a hair of her edge (halation)

# ---------------- rain ----------------
rain=np.zeros((h,w),np.float32)
ops=[]
ang=math.radians(100)
for _ in range(1100):
    x=random.uniform(-100,1700); y=random.uniform(-60,900); l=random.uniform(30,110)*(1.6 if random.random()<0.1 else 1)
    ops.append(('line',[(x,y),(x+math.cos(ang)*l,y+math.sin(ang)*l)],random.uniform(0.7,1.9),1))
rainm=hk_draw(ops)>0.5
bright=fl.blur((~ink).astype(np.float32),3*SS)>0.5
# white streaks in the dark, black streaks inside the glare; none in the burnt cores
rainm&=~fl.blur(R.astype(np.float32),2*SS).__gt__(0.3)
ink=np.where(rainm&~bright,False,ink)
ink=np.where(rainm&bright&~cores,True,ink)

# ---------------- ditch bank + grass (nearest, black) ----------------
bank=[(-10,CREST+10)]
for i in range(0,1621,20):
    bank.append((i,CREST+14*math.sin(i/160)+8*math.sin(i/47+1)+ (40 if i<200 else 0)*(1-i/200)))
bank+=[(1610,910),(-10,910)]
ops=[('poly',bank,1,False)]
for k in range(520):
    x=random.uniform(-20,1620)
    base=CREST+14*math.sin(x/160)+8*math.sin(x/47+1)+10
    hgt=random.uniform(40,150)*(1.7 if random.random()<0.15 else 1)
    lean=random.uniform(-0.5,0.5)+0.25
    tip=(x+lean*hgt,base-hgt)
    mid=(x+lean*hgt*0.35,base-hgt*0.55)
    wd=random.uniform(2.5,6)
    ops.append(('poly',[(x-wd,base),(mid[0]-wd*0.5,mid[1]),tip,(mid[0]+wd*0.4,mid[1]),(x+wd,base)],1,False))
# a few seed heads (foxtail) bent over
for k in range(14):
    x=random.uniform(100,1550); base=CREST+5; hgt=random.uniform(110,190)
    pts=[(x,base),(x+hgt*0.15,base-hgt*0.6),(x+hgt*0.38,base-hgt*0.92),(x+hgt*0.6,base-hgt*0.88)]
    ops.append(('line',pts,2.2,1))
    ex,ey=pts[-1]; ops.append(('ell',(ex+8,ey+8,7,14),1))
# County Road 9 marker post (left), a dark shape against the rain
ops+=[('poly',[(258,CREST+20),(266,CREST+20),(266,380),(258,380)],1,False),('poly',[(232,316),(292,316),(292,388),(232,388)],1,False)]
fg=hk_draw(ops)>0.5
ink|=fg
# marker plate is reflective: it flares back paper-white with a black "9"
plate=hk_draw([('poly',[(236,320),(288,320),(288,384),(236,384)],1,False)])>0.5
fnt=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",44*SS)
fs=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",9*SS)
tim=Image.new("L",(w,h),0); td=ImageDraw.Draw(tim); td.text((262*SS,360*SS),"9",font=fnt,fill=255,anchor="mm"); td.text((262*SS,330*SS),"COUNTY",font=fs,fill=255,anchor="mm")
nine=np.asarray(tim)>128
ink=np.where(plate,nine,ink)
# rim of light on grass blades facing the lamps (thin paper edge on the top of blades near the glare)
hk_finish(ink,"H02_county_road",SS,seed=11,fleck=(3.0,3.8))
