import os, sys
os.environ["LAYOUT"] = "short"
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from jm_engine import *
im = BGIM.copy(); c = Canvas(W, H)
c.chip("LESSON 4", 540, 200, 44, ORANGE, fill=(60, 30, 10))
for txt, y, col in (("ROBOT", 370, WHITE), ("USERS?", 535, GOLD)):
    c.d.text((540, y), txt, font=F(BOLD, 170), fill=A(col, 1), anchor="mm", stroke_width=14, stroke_fill=A(OUTL, 1))
c.rr([110, 625, 970, 735], (50, 14, 20), 1, r=30, outline=RED, width=6); c.text("10 users in 1 second", 540, 680, 56, RED, BOLD)
c.rr([110, 755, 970, 865], (10, 50, 25), 1, r=30, outline=GREEN, width=6); c.text("Fix: ramp-up + timers", 540, 810, 56, GREEN, BOLD)
rayan(c, 300, 1530, 1.35, 1.0, (0.5, 0.3), 0.8)
cyrukh(c, 780, 1530, 1.35, 1.0, (0, 0), -0.8)
c.rr([90, 1560, 990, 1670], (40, 24, 12), 1, r=60, outline=ORANGE, width=5); c.text("Full lesson linked", 540, 1615, 56, ORANGE, BOLD)
fbb = F(BOLD, 56); tw = fbb.getlength("CyRukh") + 84; x0 = W / 2 - tw / 2
im.alpha_composite(LOGO.resize((74, 74), Image.LANCZOS), (int(x0), 1745))
c.text("Cy", x0 + 84, 1782, 56, WHITE, BOLD, anchor="lm"); c.text("Rukh", x0 + 84 + fbb.getlength("Cy"), 1782, 56, GREEN, BOLD, anchor="lm")
im.alpha_composite(c.im); im = im.convert("RGB"); im.save("thumb.jpg", quality=92); im.resize((405, 720)).save("thumb_preview.jpg", quality=85)
