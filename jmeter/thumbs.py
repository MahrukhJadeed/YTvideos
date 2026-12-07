import os, sys
os.environ["LAYOUT"] = sys.argv[1]
sys.path.insert(0, "/home/claude/jm1")
from jm_engine import *
im = BGIM.copy(); c = Canvas(W, H)
if LAYOUT == "long":
    c.chip("LESSON 1", 250, 120, 44, ORANGE, fill=(60, 30, 10))
    c.glow("JMeter", 560, 330, 230, ORANGE, blur=30)
    c.text("for BEGINNERS", 560, 520, 110, WHITE, BOLD)
    c.rr([150, 620, 560, 740], (14, 50, 30), 1, r=30, outline=GREEN, width=6); c.text("100% FREE", 355, 680, 64, GREEN, BOLD)
    c.rr([600, 620, 1010, 740], (20, 30, 50), 1, r=30, outline=CYAN, width=6); c.text("INSTALL", 805, 680, 64, CYAN, BOLD)
    c.text("Performance testing from ZERO", 560, 840, 56, (220, 224, 236), SEMI)
    rayan(c, 1330, 1130, 1.25, 1.0, (0.5, 0.3), 0.8)
    cyrukh(c, 1690, 1130, 1.25, 1.0, (0, 0), -0.8)
    im.alpha_composite(LOGO.resize((90, 90), Image.LANCZOS), (1180, 40))
    c.text("Cy", 1290, 85, 60, WHITE, BOLD, anchor="lm"); c.text("Rukh", 1290 + c.tw("Cy", 60), 85, 60, GREEN, BOLD, anchor="lm")
    im.alpha_composite(c.im); im.convert("RGB").resize((1280, 720), Image.LANCZOS).save("JMeter Lesson 1 thumbnail.jpg", quality=92)
else:
    c.chip("LESSON 1", 540, 200, 44, ORANGE, fill=(60, 30, 10))
    c.glow("JMeter", 540, 420, 220, ORANGE, blur=30)
    c.text("in 4 blocks", 540, 590, 100, WHITE, BOLD)
    c.rr([240, 680, 840, 800], (14, 50, 30), 1, r=30, outline=GREEN, width=6); c.text("FREE TOOL", 540, 740, 66, GREEN, BOLD)
    rayan(c, 300, 1450, 1.35, 1.0, (0.5, 0.3), 0.8)
    cyrukh(c, 780, 1450, 1.35, 1.0, (0, 0), -0.8)
    c.rr([90, 1490, 990, 1610], (40, 24, 12), 1, r=60, outline=ORANGE, width=5); c.text("Full lesson linked", 540, 1550, 56, ORANGE, BOLD)
    fbb = F(BOLD, 56); tw = fbb.getlength("CyRukh") + 84; x0 = W / 2 - tw / 2
    im.alpha_composite(LOGO.resize((74, 74), Image.LANCZOS), (int(x0), 1720))
    c.text("Cy", x0 + 84, 1758, 56, WHITE, BOLD, anchor="lm"); c.text("Rukh", x0 + 84 + fbb.getlength("Cy"), 1758, 56, GREEN, BOLD, anchor="lm")
    im.alpha_composite(c.im); im.convert("RGB").save("JMeter Lesson 1 short thumbnail.jpg", quality=92)
