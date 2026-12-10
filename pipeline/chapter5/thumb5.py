import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engine import *
im = background(5.0, 0.0)
fr = Frame(); d = fr.d
fr.rrect([330, 150, 750, 236], (40, 14, 24), 1, r=14, outline=ACC, width=4)
fr.text("CHAPTER 5", 193, 50, ACC, MONO)
fr.glow("Real message...", 350, 88, WHITE, blur=10)
fr.glow("or a TRAP?", 480, 128, RED, blur=24)
fr.rrect([90, 590, 990, 820], (26, 14, 40), 1, r=24, outline=GOLD, width=5)
fr.text("PARCEL HELD! Pay 2 SAR", 650, 52, WHITE, BOLD)
fr.text("within 1 HOUR:", 715, 44, WHITE, SEMI)
fr.text("parcel-pay-now.example", 777, 42, CYAN, MONO)
d.line([(110, 830), (970, 580)], fill=RED+(255,), width=0)
fr.rrect([380, 860, 700, 960], (60, 10, 22), 1, r=50, outline=RED, width=5)
fr.text("DON'T TAP", 910, 52, RED, BOLD)
sara(fr, 260, 1250, 1, "worry", False, 1.0, 2.0)
mentor(fr, 800, 1230, 1, 0.92, 2.0, talk=(0, 0), look="girl")
fr.rrect([70, 1530, 1010, 1650], (40, 14, 24), 1, r=60, outline=ACC, width=5)
fr.text("3 signs of a FAKE message", 1590, 50, ACC, BOLD)
fbb = F(BOLD, 56); tw = fbb.getlength("CyRukh") + 84
x0 = W / 2 - tw / 2
bdg = Image.open('cyrukh-watermark.png').convert('RGBA').resize((74, 74), Image.LANCZOS)
fr.ov.alpha_composite(bdg, (int(x0), 1730))
fr.text("Cy", 1768, 56, WHITE, BOLD, x=x0 + 84, anchor="lm")
fr.text("Rukh", 1768, 56, GREEN, BOLD, x=x0 + 84 + fbb.getlength("Cy"), anchor="lm")
im.alpha_composite(fr.ov)
im = im.convert("RGB"); im.save("Chapter 5 thumbnail.jpg", quality=92)
im.resize((540, 960)).save("thumb_preview.jpg", quality=85)
