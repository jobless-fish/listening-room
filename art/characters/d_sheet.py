import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from PIL import Image
from dlib import HERE
names=["rose","lily","helen","jace"]
s=Image.new("RGB",(4*528+5*8,396+16),(13,12,11))
for i,n in enumerate(names): s.paste(Image.open(os.path.join(HERE,f"d_{n}.png")).convert("RGB").resize((528,396),Image.LANCZOS),(8+i*536,8))
s.save(os.path.join(HERE,"d_portrait_set.png"))
