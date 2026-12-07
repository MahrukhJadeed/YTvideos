import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engine import *
im = background(5.0, 0.0)
fr = Frame(); d = fr.d
fr.rrect([330, 150, 750, 236], (6, 26, 40), 1, r=14, outline=ACC, width=4)
fr.text("CHAPTER 3", 193, 50, ACC, MONO)
fr.glow("Same password", 360, 96, WHITE, blur=10)
fr.glow("EVERYWHERE?", 490, 124, RED, blur=24)
# one key -> many doors
fr.rrect([250, 610, 830, 720], (20, 26, 36), 1, r=24, outline=GOLD, width=5)
cx, cy, s = 320, 665, 0.6
d.ellipse([cx-34*s, cy-34*s, cx+34*s, cy+34*s], outline=GOLD+(255,), width=int(14*s)); d.line([(cx+30*s, cy), (cx+110*s, cy)], fill=GOLD+(255,), width=int(14*s))
for dx in (70, 95): d.line([(cx+dx*s, cy), (cx+dx*s, cy+26*s)], fill=GOLD+(255,), width=int(12*s))
fr.text("Sunshine#99", 665, 56, WHITE, MONO, x=590)
for j, kind in enumerate(["bank", "chat", "photo"]):
    x = 300 + j * 240
    d.line([(540, 722), (x, 790)], fill=RED+(220,), width=6)
    icon(fr, kind, x, 850, 62, 1); d.ellipse([x-62, 788, x+62, 912], outline=RED+(255,), width=7)
sara(fr, 300, 1150, 1, "worry", False, 1.05, 0.3)
mentor(fr, 790, 1185, 1, 0.92, 0.3)
fr.rrect([70, 1530, 1010, 1650], (6, 26, 40), 1, r=60, outline=ACC, width=5)
fr.text("The mistake almost everyone makes", 1590, 42, ACC, BOLD)
fbb = F(BOLD, 56); tw = fbb.getlength("CyRukh") + 84
x0 = W / 2 - tw / 2
bdg = Image.open('cyrukh-watermark.png').convert('RGBA').resize((74, 74), Image.LANCZOS)
fr.ov.alpha_composite(bdg, (int(x0), 1730))
fr.text("Cy", 1768, 56, WHITE, BOLD, x=x0 + 84, anchor="lm")
fr.text("Rukh", 1768, 56, GREEN, BOLD, x=x0 + 84 + fbb.getlength("Cy"), anchor="lm")
im.alpha_composite(fr.ov)
im = im.convert("RGB"); im.save("Chapter 3 thumbnail.jpg", quality=92)
im.resize((540, 960)).save("thumb_preview.jpg", quality=85)
