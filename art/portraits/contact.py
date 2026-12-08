from PIL import Image, ImageDraw
import glob,os
d="/home/user/janghwa-project/art/portraits/"
names=["family_photo","rose_press_pass","lily_school_photo","helen_1976_courier","pete_lund_byline","walter_kemp_obit","richard_marlow","dana_ortiz_id"]
cw,ch=360,440; cols=4; rows=2
sheet=Image.new("RGB",(cols*cw,rows*(ch+20)),(239,233,216))
for k,n in enumerate(names):
    if not os.path.exists(d+n+".png"): continue
    im=Image.open(d+n+".png").convert("RGB"); im.thumbnail((cw-12,ch-12),Image.LANCZOS)
    x=(k%cols)*cw+(cw-im.width)//2; y=(k//cols)*(ch+20)+4
    sheet.paste(im,(x,y)); ImageDraw.Draw(sheet).text(((k%cols)*cw+6,y+ch-8),n,fill=(13,12,11))
sheet.save(d+"contact.png")
