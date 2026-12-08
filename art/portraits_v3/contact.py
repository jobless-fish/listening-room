import os; from PIL import Image
H=os.path.dirname(os.path.abspath(__file__))
n=["rose_press_pass","lily_school_photo","helen_1976_courier","dana_ortiz_id","pete_lund_byline","walter_kemp_obit","richard_marlow"]
ims=[Image.open(f"{H}/{x}.png").convert("RGB").resize((280,350)) for x in n]
C=Image.new("RGB",(280*4+50,350*2+30),(239,233,216))
for i,im in enumerate(ims): C.paste(im,(10+(i%4)*290,10+(i//4)*360))
C.save(f"{H}/contact.png")
