import os, sys
os.environ["LAYOUT"] = sys.argv[1]
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from jm_engine import *
im = BGIM.copy(); c = Canvas(W, H)
if LAYOUT == "long":
    c.chip("LESSON 2", 250, 120, 44, ORANGE, fill=(60, 30, 10))
    c.glow("Your FIRST", 560, 300, 150, WHITE, blur=24)
    c.glow("JMeter Test", 560, 480, 170, ORANGE, blur=30)
    c.rr([130, 620, 560, 740], (14, 50, 30), 1, r=30, outline=GREEN, width=6); c.text("10 USERS", 345, 680, 64, GREEN, BOLD)
    c.rr([600, 620, 1030, 740], (20, 30, 50), 1, r=30, outline=CYAN, width=6); c.text("STEP BY STEP", 815, 680, 56, CYAN, BOLD)
    c.text("Build + run it in minutes (free tool)", 580, 840, 52, (220, 224, 236), SEMI)
    rayan(c, 1330, 1130, 1.25, 1.0, (0.5, 0.3), 0.8)
    cyrukh(c, 1690, 1130, 1.25, 1.0, (0, 0), -0.8)
    im.alpha_composite(LOGO.resize((90, 90), Image.LANCZOS), (1180, 40))
    c.text("Cy", 1290, 85, 60, WHITE, BOLD, anchor="lm"); c.text("Rukh", 1290 + c.tw("Cy", 60), 85, 60, GREEN, BOLD, anchor="lm")
    im.alpha_composite(c.im); im = im.convert("RGB")
    im.save("JMeter Lesson 2 thumbnail full.jpg", quality=92); im.resize((1280, 720), Image.LANCZOS).save("JMeter Lesson 2 thumbnail.jpg", quality=92)
