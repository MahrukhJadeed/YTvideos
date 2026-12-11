import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engine import *
im = background(5.0, 0.0)
fr = Frame(); d = fr.d
def wifi(fr, cx, cy, s, a, col=ACC, bars=3):
    for k in range(bars):
        r = (22 + 20 * k) * s
        fr.d.arc([cx - r, cy - r, cx + r, cy + r], 225, 315, fill=A(col, a), width=int(9 * s))
    fr.d.ellipse([cx - 7*s, cy - 7*s, cx + 7*s, cy + 7*s], fill=A(col, a))
fr.rrect([330, 150, 750, 236], (14, 18, 50), 1, r=14, outline=ACC, width=4)
fr.text("CHAPTER 6", 193, 50, ACC, MONO)
fr.glow("Free Wi-Fi...", 350, 96, WHITE, blur=10)
fr.glow("SAFE for your bank?", 480, 92, GOLD, blur=22)
fr.rrect([90, 590, 990, 820], (10, 16, 40), 1, r=24, outline=ACC, width=5)
wifi(fr, 190, 740, 1.8, 1, ACC)
fr.text("Free Airport WiFi", 665, 52, WHITE, BOLD, x=300, anchor="lm")
fr.text("Free Airport WiFi", 755, 52, RED, BOLD, x=300, anchor="lm")
fr.text("FAKE?", 755, 40, RED, BOLD, x=960, anchor="rm")
fr.rrect([340, 860, 740, 960], (60, 10, 22), 1, r=50, outline=RED, width=5)
fr.text("SAME NAME!", 910, 52, RED, BOLD)
sara(fr, 260, 1250, 1, "worry", True, 1.0, 2.0)
mentor(fr, 800, 1230, 1, 0.92, 2.0, talk=(0, 0), look="girl")
fr.rrect([70, 1530, 1010, 1650], (14, 18, 50), 1, r=60, outline=ACC, width=5)
fr.text("3 rules for public Wi-Fi", 1590, 50, ACC, BOLD)
fbb = F(BOLD, 56); tw = fbb.getlength("CyRukh") + 84
x0 = W / 2 - tw / 2
bdg = Image.open('cyrukh-watermark.png').convert('RGBA').resize((74, 74), Image.LANCZOS)
fr.ov.alpha_composite(bdg, (int(x0), 1730))
fr.text("Cy", 1768, 56, WHITE, BOLD, x=x0 + 84, anchor="lm")
fr.text("Rukh", 1768, 56, GREEN, BOLD, x=x0 + 84 + fbb.getlength("Cy"), anchor="lm")
im.alpha_composite(fr.ov)
im = im.convert("RGB"); im.save("Chapter 6 thumbnail.jpg", quality=92)
im.resize((540, 960)).save("thumb_preview.jpg", quality=85)
