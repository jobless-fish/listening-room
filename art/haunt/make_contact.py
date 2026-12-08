from PIL import Image
import os
HERE=os.path.dirname(os.path.abspath(__file__))
names=["h01_water_face","h02_contour_voice","h03_blinds_hand"]
tw,th,pad=360,480,14
c=Image.new("RGB",(pad+len(names)*(tw+pad),th+2*pad),(150,150,150))
for i,n in enumerate(names):
    c.paste(Image.open(f"{HERE}/{n}.png").convert("RGB").resize((tw,th),Image.LANCZOS),(pad+i*(tw+pad),pad))
c.save(f"{HERE}/contact.png"); print("contact")
