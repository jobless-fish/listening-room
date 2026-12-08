# Copies and resizes art from ../art into godot/assets. Run from godot/: python3 -I tools/import_art.py
import os, json, shutil
from PIL import Image, ImageDraw, ImageFilter
import random
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); ART = os.path.join(ROOT, "..", "art"); A = os.path.join(ROOT, "assets")
game = json.load(open(os.path.join(ROOT, "data", "game.json")))
scenes = set()
for r in game["rooms"].values():
    scenes.add(r["art"]); [scenes.add(a) for _, a in r.get("art_if", [])]
SW, SH = 1584, 1188
for s in sorted(scenes):
    o = os.path.join(A, "scenes", s); os.makedirs(o, exist_ok=True)
    for l in ("bg", "mid", "props", "fg"):
        Image.open(os.path.join(ART, "scenes", s, f"layer_{l}.png")).resize((SW, SH), Image.LANCZOS).save(os.path.join(o, f"{l}.png"), optimize=True)
    print("scene", s)
closeups = set()
def walk(x):
    if isinstance(x, dict):
        if "closeup" in x: closeups.add(x["closeup"])
        for v in x.values(): walk(v)
    elif isinstance(x, list):
        for v in x: walk(v)
walk(game)
os.makedirs(os.path.join(A, "closeups"), exist_ok=True)
for c in sorted(closeups):
    src = os.path.join(ART, "portraits_v3", "family_photo.png") if c == "family_photo" else os.path.join(ART, "scenes", c, "preview.png")
    im = Image.open(src).convert("RGB"); im.thumbnail((1400, 1050), Image.LANCZOS); im.save(os.path.join(A, "closeups", c + ".png"), optimize=True)
    print("closeup", c, im.size)
os.makedirs(os.path.join(A, "cards"), exist_ok=True)
for c in ("card_ch1", "card_ch2", "card_ch3", "card_ch4", "card_ch5", "ending_full_truth", "ending_tidy_story", "ending_voices"):
    shutil.copy(os.path.join(ART, "cards", c + ".png"), os.path.join(A, "cards", c + ".png"))
os.makedirs(os.path.join(A, "haunt"), exist_ok=True)
for f in os.listdir(os.path.join(ART, "haunt")):
    if f[:1] == "H" and f.endswith(".png") and f[1:3].isdigit():
        shutil.copy(os.path.join(ART, "haunt", f), os.path.join(A, "haunt", f))
os.makedirs(os.path.join(A, "items"), exist_ok=True)
for it in ("keys", "tape_recorder"):
    im = Image.open(os.path.join(ART, "props", "v2", it + ".png")); im.thumbnail((256, 256), Image.LANCZOS); im.save(os.path.join(A, "items", it + ".png"))
# window pole icon: stencil black rod with a brass hook and one paper highlight
im = Image.new("RGBA", (256, 256), (0, 0, 0, 0)); d = ImageDraw.Draw(im); INK = (16, 14, 12, 255); PAP = (239, 233, 216, 255)
d.line([(40, 230), (196, 44)], fill=INK, width=14)
d.arc([176, 18, 236, 78], 160, 400, fill=INK, width=12)
d.line([(56, 214), (180, 66)], fill=PAP, width=2)
d.ellipse([186, 36, 204, 54], fill=(200, 150, 40, 255))
random.seed(3)
for _ in range(90):
    x, y = random.randint(30, 236), random.randint(20, 236)
    if im.getpixel((x, y))[3] > 0: d.point((x, y), fill=PAP)
im.save(os.path.join(A, "items", "pole.png"))
# forged copy icon: a photocopied sheet, the gray pasted rectangle at the top, typed lines
im = Image.new("RGBA", (256, 256), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
d.polygon([(58, 22), (206, 30), (198, 238), (50, 230)], fill=(222, 218, 206, 255), outline=INK)
d.rectangle([66, 36, 190, 70], outline=(120, 116, 108, 255), width=3)
d.line([(80, 50), (176, 52)], fill=INK, width=5)
for k in range(6):
    y = 92 + k * 20; d.line([(72, y), (72 + random.randint(70, 112), y + 1)], fill=INK, width=4)
d.line([(74, 214), (120, 200), (140, 214)], fill=INK, width=3)
im.save(os.path.join(A, "items", "forged_copy.png"))
print("done")
