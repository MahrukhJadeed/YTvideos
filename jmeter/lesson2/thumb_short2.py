import os, sys
os.environ["LAYOUT"] = "short"
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from jm_engine import *
im = BGIM.copy(); c = Canvas(W, H)
c.chip("LESSON 2", 540, 200, 44, ORANGE, fill=(60, 30, 10))
c.glow("Your FIRST", 540, 380, 140, WHITE, blur=24)
c.glow("JMeter test", 540, 540, 150, ORANGE, blur=30)
c.rr([200, 650, 880, 770], (14, 50, 30), 1, r=30, outline=GREEN, width=6); c.text("10 USERS · 4 STEPS", 540, 710, 60, GREEN, BOLD)
rayan(c, 300, 1450, 1.35, 1.0, (0.5, 0.3), 0.8)
cyrukh(c, 780, 1450, 1.35, 1.0, (0, 0), -0.8)
c.rr([90, 1490, 990, 1610], (40, 24, 12), 1, r=60, outline=ORANGE, width=5); c.text("Full lesson linked", 540, 1550, 56, ORANGE, BOLD)
fbb = F(BOLD, 56); tw = fbb.getlength("CyRukh") + 84; x0 = W / 2 - tw / 2
im.alpha_composite(LOGO.resize((74, 74), Image.LANCZOS), (int(x0), 1720))
c.text("Cy", x0 + 84, 1758, 56, WHITE, BOLD, anchor="lm"); c.text("Rukh", x0 + 84 + fbb.getlength("Cy"), 1758, 56, GREEN, BOLD, anchor="lm")
im.alpha_composite(c.im); im = im.convert("RGB"); im.save("thumb.jpg", quality=92); im.resize((540, 960)).save("thumb_preview.jpg", quality=85)
