import glob,os
from PIL import Image,ImageDraw
d=sorted(glob.glob("art/scenes/cu_c*/preview.png")); cw,ch=528,396
cols=4; rows=(len(d)+cols-1)//cols
S=Image.new("RGB",(cols*cw,rows*ch),(30,30,30)); dr=ImageDraw.Draw(S)
for i,p in enumerate(d):
    im=Image.open(p).convert("RGB").resize((cw-6,ch-6)); S.paste(im,((i%cols)*cw+3,(i//cols)*ch+3))
    dr.text(((i%cols)*cw+8,(i//cols)*ch+6),os.path.basename(os.path.dirname(p))[3:],fill=(255,255,0))
S.save("art/scenes/cu_contact.png")
