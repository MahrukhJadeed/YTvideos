import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engine import *
im = background(5.0, 0.0)
fr = Frame(); d = fr.d
fr.rrect([330, 150, 750, 236], (10, 24, 36), 1, r=14, outline=ACC, width=4)
fr.text("CHAPTER 8", 193, 50, ACC, MONO)
fr.glow("Still tapping", 345, 92, WHITE, blur=10)
fr.glow("\"LATER\"?", 470, 118, GOLD, blur=22)
fr.rrect([110, 580, 970, 840], (236, 240, 246), 1, r=34)
fr.text("Software Update", 650, 56, (20, 24, 40), BOLD)
fr.text("Security fixes inside", 705, 40, (90, 100, 120), SEMI)
fr.rrect([160, 750, 520, 820], RED, 1, r=20); fr.text("Remind Me Later", 785, 36, WHITE, SEMI, x=340)
fr.rrect([560, 750, 920, 820], (40, 120, 255), 1, r=20); fr.text("Install Now", 785, 42, WHITE, BOLD, x=740)
fr.rrect([250, 880, 830, 980], (60, 10, 22), 1, r=50, outline=RED, width=5)
fr.text("BIG MISTAKE?", 930, 58, RED, BOLD)
sara(fr, 260, 1250, 1, "worry", True, 1.0, 2.0)
mentor(fr, 800, 1230, 1, 0.92, 2.0, talk=(0, 0), look="girl")
fr.rrect([70, 1530, 1010, 1650], (10, 24, 36), 1, r=60, outline=ACC, width=5)
fr.text("3 reasons updates matter", 1590, 50, ACC, BOLD)
fbb = F(BOLD, 56); tw = fbb.getlength("CyRukh") + 84
x0 = W / 2 - tw / 2
bdg = Image.open('cyrukh-watermark.png').convert('RGBA').resize((74, 74), Image.LANCZOS)
fr.ov.alpha_composite(bdg, (int(x0), 1730))
fr.text("Cy", 1768, 56, WHITE, BOLD, x=x0 + 84, anchor="lm")
fr.text("Rukh", 1768, 56, GREEN, BOLD, x=x0 + 84 + fbb.getlength("Cy"), anchor="lm")
im.alpha_composite(fr.ov)
im = im.convert("RGB"); im.save("Chapter 8 thumbnail.jpg", quality=92)
im.resize((540, 960)).save("thumb_preview.jpg", quality=85)
