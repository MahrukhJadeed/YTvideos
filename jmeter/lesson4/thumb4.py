import os, sys
os.environ["LAYOUT"] = sys.argv[1] if len(sys.argv) > 1 else "long"
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from jm_engine import *
im = BGIM.copy(); c = Canvas(W, H)
c.chip("LESSON 4", 250, 120, 44, ORANGE, fill=(60, 30, 10))
c.glow("REAL USERS", 580, 300, 150, WHITE, blur=24)
c.glow("don't click nonstop", 580, 460, 96, ORANGE, blur=22)
c.rr([110, 600, 520, 720], (20, 30, 50), 1, r=30, outline=CYAN, width=6); c.text("RAMP-UP", 315, 660, 62, CYAN, BOLD)
c.rr([560, 600, 1050, 720], (14, 50, 30), 1, r=30, outline=GREEN, width=6); c.text("THINK TIME", 805, 660, 62, GREEN, BOLD)
c.text("Realistic virtual users in JMeter", 580, 830, 52, (220, 224, 236), SEMI)
# users arriving one by one
for j in range(6):
    x = 1160 + j * 52; y = 470 - j * 30
    c.d.ellipse([x - 12, y - 30, x + 12, y - 6], fill=A(ORANGE if j % 2 else CYAN, 1))
    c.d.pieslice([x - 20, y - 6, x + 20, y + 30], 180, 360, fill=A(ORANGE if j % 2 else CYAN, 1))
rayan(c, 1330, 1130, 1.25, 1.0, (0.5, 0.3), 0.8)
cyrukh(c, 1690, 1130, 1.25, 1.0, (0, 0), -0.8)
im.alpha_composite(LOGO.resize((90, 90), Image.LANCZOS), (1180, 40))
c.text("Cy", 1290, 85, 60, WHITE, BOLD, anchor="lm"); c.text("Rukh", 1290 + c.tw("Cy", 60), 85, 60, GREEN, BOLD, anchor="lm")
im.alpha_composite(c.im); im = im.convert("RGB")
im.resize((1280, 720), Image.LANCZOS).save("JMeter Lesson 4 thumbnail.jpg", quality=92)
