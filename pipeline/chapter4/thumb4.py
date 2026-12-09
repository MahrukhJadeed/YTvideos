import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engine import *
im = background(5.0, 0.0)
fr = Frame(); d = fr.d
fr.rrect([330, 150, 750, 236], (40, 14, 24), 1, r=14, outline=ACC, width=4)
fr.text("CHAPTER 4", 193, 50, ACC, MONO)
fr.glow("They have your", 350, 84, WHITE, blur=10)
fr.glow("PASSWORD...", 470, 118, RED, blur=24)
fr.glow("still LOCKED OUT", 600, 86, GREEN, blur=14)
fr.rrect([250, 690, 830, 800], (20, 26, 36), 1, r=24, outline=GOLD, width=5)
cx, cy, s = 320, 745, 0.6
d.ellipse([cx-34*s, cy-34*s, cx+34*s, cy+34*s], outline=GOLD+(255,), width=int(14*s)); d.line([(cx+30*s, cy), (cx+110*s, cy)], fill=GOLD+(255,), width=int(14*s))
for dx in (70, 95): d.line([(cx+dx*s, cy), (cx+dx*s, cy+26*s)], fill=GOLD+(255,), width=int(12*s))
fr.text("Sunshine#99", 745, 56, WHITE, MONO, x=590)
d.ellipse([440, 830, 640, 1030], fill=(40, 14, 24, 255), outline=RED+(255,), width=8)
lock(fr, 540, 930, 1.3, 1, 1.0, ACC)
sara(fr, 260, 1250, 1, "smile", False, 1.0, 2.0)
mentor(fr, 800, 1230, 1, 0.92, 2.0, talk=(0, 0), look="girl")
fr.rrect([70, 1530, 1010, 1650], (40, 14, 24), 1, r=60, outline=ACC, width=5)
fr.text("The 2nd lock: 2FA in 3 rules", 1590, 46, ACC, BOLD)
fbb = F(BOLD, 56); tw = fbb.getlength("CyRukh") + 84
x0 = W / 2 - tw / 2
bdg = Image.open('cyrukh-watermark.png').convert('RGBA').resize((74, 74), Image.LANCZOS)
fr.ov.alpha_composite(bdg, (int(x0), 1730))
fr.text("Cy", 1768, 56, WHITE, BOLD, x=x0 + 84, anchor="lm")
fr.text("Rukh", 1768, 56, GREEN, BOLD, x=x0 + 84 + fbb.getlength("Cy"), anchor="lm")
im.alpha_composite(fr.ov)
im = im.convert("RGB"); im.save("Chapter 4 thumbnail.jpg", quality=92)
im.resize((540, 960)).save("thumb_preview.jpg", quality=85)
