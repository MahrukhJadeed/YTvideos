import os, sys
os.environ.setdefault("VID_DIR", os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engine import *
im = background(5.0, 0.0)
fr = Frame(); d = fr.d
fr.rrect([330, 150, 750, 236], (6, 30, 20), 1, r=14, outline=GREEN, width=4)
fr.text("CHAPTER 2", 193, 50, GREEN, MONO)
fr.glow("Is your PIN", 360, 100, WHITE, blur=10)
fr.glow("TOO EASY?", 490, 130, RED, blur=24)
# chips with X
for i, s in enumerate(["1234", "0000"]):
    y = 640 + i * 150
    fr.rrect([150, y, 520, y + 120], (20, 26, 36), 1, r=22, outline=RED, width=5)
    fr.text(s, y + 60, 70, WHITE, MONO, x=300)
    d.line([(430, y + 30), (490, y + 90)], fill=RED + (255,), width=12); d.line([(430, y + 90), (490, y + 30)], fill=RED + (255,), width=12)
box = sara(fr, 760, 1150, 1, "smile", True, 1.05, 0.3)
pcx, pcy = (box[0] + box[2]) / 2, (box[1] + box[3]) / 2
d.rounded_rectangle([box[0] - 12, box[1] - 12, box[2] + 12, box[3] + 12], 30, outline=GREEN + (220,), width=7)
lock(fr, pcx, pcy - 5, 1.0, 1, 1.0, GREEN)
fr.rrect([120, 1530, 960, 1650], (6, 40, 26), 1, r=60, outline=GREEN, width=5)
fr.text("4 steps to lock it down", 1590, 58, GREEN, BOLD)
fbb = F(BOLD, 56); tw = fbb.getlength("CyRukh") + 84
x0 = W / 2 - tw / 2
bdg = Image.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'cyrukh-watermark.png')).convert('RGBA').resize((74, 74), Image.LANCZOS)
fr.ov.alpha_composite(bdg, (int(x0), 1730))
fr.text("Cy", 1768, 56, WHITE, BOLD, x=x0 + 84, anchor="lm")
fr.text("Rukh", 1768, 56, GREEN, BOLD, x=x0 + 84 + fbb.getlength("Cy"), anchor="lm")
im.alpha_composite(fr.ov)
im = im.convert("RGB")
im.save("Chapter 2 thumbnail.jpg", quality=92)
im.resize((540, 960)).save("thumb_preview.jpg", quality=85)
