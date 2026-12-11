import os, sys
os.environ["LAYOUT"] = sys.argv[1]
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from jm_engine import *
im = BGIM.copy(); c = Canvas(W, H)
if LAYOUT == "long":
    c.chip("LESSON 3", 250, 120, 44, ORANGE, fill=(60, 30, 10))
    c.glow("AVERAGES", 560, 300, 170, WHITE, blur=24)
    c.glow("LIE!", 560, 480, 190, RED, blur=30)
    c.rr([130, 620, 560, 740], (40, 32, 10), 1, r=30, outline=GOLD, width=6); c.text("90% LINE", 345, 680, 64, GOLD, BOLD)
    c.rr([600, 620, 1030, 740], (20, 30, 50), 1, r=30, outline=CYAN, width=6); c.text("MEDIAN", 815, 680, 64, CYAN, BOLD)
    c.text("Read JMeter results like a pro", 580, 840, 52, (220, 224, 236), SEMI)
    # mini bar chart
    for j, v in enumerate([200, 210, 220, 230, 240, 250, 260, 270, 280, 3000]):
        h = max(14, 280 * v / 3000); x = 1150 + j * 34
        c.d.rounded_rectangle([x, 470 - h, x + 24, 470], 5, fill=A(RED if j == 9 else GREEN, 1))
    rayan(c, 1330, 1130, 1.25, 1.0, (0.5, 0.3), 0.8)
    cyrukh(c, 1690, 1130, 1.25, 1.0, (0, 0), -0.8)
    im.alpha_composite(LOGO.resize((90, 90), Image.LANCZOS), (1180, 40))
    c.text("Cy", 1290, 85, 60, WHITE, BOLD, anchor="lm"); c.text("Rukh", 1290 + c.tw("Cy", 60), 85, 60, GREEN, BOLD, anchor="lm")
    im.alpha_composite(c.im); im = im.convert("RGB")
    im.save("JMeter Lesson 3 thumbnail full.jpg", quality=92); im.resize((1280, 720), Image.LANCZOS).save("JMeter Lesson 3 thumbnail.jpg", quality=92)
