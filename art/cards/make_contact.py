"""Rebuild contact.png (3x3, half size, 10px gutters on grey) and contact_before_after.png (_v1 vs current).
Run: cd art/cards && python3 -I make_contact.py"""
import os
from PIL import Image, ImageDraw, ImageFont
HERE=os.path.dirname(os.path.abspath(__file__))
NAMES=["card_title","card_ch1","card_ch2","card_ch3","card_ch4","card_ch5","ending_full_truth","ending_tidy_story","ending_voices"]
TW,TH,G,BG=528,396,10,(128,128,128)
def sheet(dirn,out,cols=3):
    rows=(len(NAMES)+cols-1)//cols
    im=Image.new("RGB",(cols*TW+(cols+1)*G,rows*TH+(rows+1)*G),BG)
    for i,n in enumerate(NAMES):
        t=Image.open(os.path.join(dirn,n+".png")).convert("RGB").resize((TW,TH),Image.LANCZOS)
        im.paste(t,(G+(i%cols)*(TW+G),G+(i//cols)*(TH+G)))
    im.save(out); return out
print(sheet(HERE,os.path.join(HERE,"contact.png")))
# before/after: one row per card, v1 left, new right, small label strip
s=.5; tw,th=int(1056*s),int(792*s); lab=24
font=None
try: font=ImageFont.truetype("/usr/share/fonts/truetype/freefont/FreeMonoBold.ttf",18)
except Exception: font=ImageFont.load_default()
im=Image.new("RGB",(2*tw+3*G,len(NAMES)*(th+lab+G)+G),(40,40,40))
d=ImageDraw.Draw(im)
for i,n in enumerate(NAMES):
    y=G+i*(th+lab+G)
    d.text((G,y+2),f"{n}  BEFORE (_v1)",fill=(230,230,230),font=font)
    d.text((2*G+tw,y+2),f"{n}  AFTER (noir)",fill=(230,230,230),font=font)
    for j,p in enumerate((os.path.join(HERE,"_v1",n+".png"),os.path.join(HERE,n+".png"))):
        im.paste(Image.open(p).convert("RGB").resize((tw,th),Image.LANCZOS),(G+j*(tw+G),y+lab))
out=os.path.join(HERE,"contact_before_after.png"); im.save(out); print(out)
