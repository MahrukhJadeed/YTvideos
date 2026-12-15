"""New JMeter thumbnail style (MI, Dec 13): 2-4 HUGE words, one simple visual, bright contrast, big faces.
Usage (in a folder with any timing.json/captions.json, or VID_DIR set): python3 thumbs_v2.py <lesson number>"""
import os, sys
os.environ["LAYOUT"] = "long"
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from jm_engine import *

YEL = (255, 206, 0); INK = (14, 14, 22)
def big(c, s, x, y, size, col=WHITE, stroke=12):
    c.d.text((x, y), s, font=F(BOLD, size), fill=A(col, 1), anchor="lm", stroke_width=stroke, stroke_fill=A(INK, 1))

def users(c, x, y, n, r, cols, step):
    for j in range(n):
        xx = x + j * step; col = cols[j % len(cols)]
        c.d.ellipse([xx - r * .45, y - r, xx + r * .45, y - r * .1], fill=A(col, 1), outline=A(INK, 1), width=4)
        c.d.pieslice([xx - r * .8, y - r * .05, xx + r * .8, y + r * 1.4], 180, 360, fill=A(col, 1), outline=A(INK, 1), width=4)

def make(n):
    im = Image.new("RGBA", (W, H), (20, 22, 34, 255)); c = Canvas(W, H)
    # bright diagonal colour block behind the words
    c.d.polygon([(0, 0), (1250, 0), (1050, H), (0, H)], fill=A(YEL, 1))
    c.d.polygon([(1250, 0), (1290, 0), (1090, H), (1050, H)], fill=A(INK, 1))
    c.d.rounded_rectangle([60, 50, 420, 150], 24, fill=A(INK, 1)); c.text(f"LESSON {n}", 240, 100, 58, YEL, BOLD)
    if n == 1:
        big(c, "LEARN", 70, 330, 230); big(c, "JMETER", 70, 560, 230, (255, 120, 30))
        c.d.rounded_rectangle([70, 720, 640, 860], 30, fill=A(INK, 1)); c.text("100% FREE", 355, 790, 86, (64, 222, 128), BOLD)
        c.text("from ZERO", 70, 960, 80, INK, BOLD, anchor="lm")
    elif n == 2:
        big(c, "FIRST", 70, 330, 240); big(c, "TEST", 70, 570, 240, (255, 120, 30))
        users(c, 110, 800, 10, 46, [(56, 210, 240), (255, 138, 52)], 92)
        c.text("10 virtual users", 70, 940, 64, INK, BOLD, anchor="lm")
    elif n == 3:
        big(c, "AVERAGES", 70, 330, 200); big(c, "LIE!", 70, 570, 260, (255, 70, 80))
        for j, v in enumerate([200, 210, 220, 230, 240, 250, 260, 270, 280, 3000]):
            h = max(24, 300 * v / 3000); x = 90 + j * 88
            c.d.rounded_rectangle([x, 1000 - h, x + 62, 1000], 10, fill=A((255, 70, 80) if j == 9 else (40, 160, 90), 1), outline=A(INK, 1), width=4)
    elif n == 4:
        big(c, "REAL", 70, 330, 240); big(c, "USERS", 70, 570, 240, (255, 120, 30))
        for j in range(6):
            users(c, 110 + j * 150, 940 - j * 40, 1, 46, [[(56, 210, 240), (255, 138, 52)][j % 2]], 0)
    elif n == 5:
        big(c, "200 OK", 70, 330, 230); big(c, "WRONG?", 70, 570, 230, (255, 70, 80))
        # the page behind the green status: an error page
        c.d.rounded_rectangle([90, 730, 760, 1010], 26, fill=A((250, 250, 252), 1), outline=A(INK, 1), width=6)
        c.d.rounded_rectangle([90, 730, 760, 790], 26, fill=A((210, 214, 222), 1))
        c.d.ellipse([120, 745, 150, 775], fill=A((40, 170, 70), 1)); c.text("200 OK", 170, 760, 34, (40, 140, 60), BOLD, anchor="lm")
        c.text("ERROR", 425, 880, 110, (220, 40, 50), BOLD)
        c.text("something went wrong", 425, 965, 40, (90, 96, 114), SEMI)
    else:
        raise SystemExit("add a layout for lesson %d" % n)
    # big characters on the dark side
    cyrukh(c, 1640, 1120, 1.7, 1.0, (0.3, 0.2), -0.6)
    rayan(c, 1270, 1150, 1.15, 1.0, (0.6, 0.4), 0.8)
    im.alpha_composite(LOGO.resize((96, 96), Image.LANCZOS), (1390, 40))
    c.text("Cy", 1500, 88, 64, WHITE, BOLD, anchor="lm"); c.text("Rukh", 1500 + c.tw("Cy", 64), 88, 64, GREEN, BOLD, anchor="lm")
    im.alpha_composite(c.im)
    out = f"JMeter Lesson {n} thumbnail.jpg"
    im.convert("RGB").resize((1280, 720), Image.LANCZOS).save(out, quality=90)
    return out

if __name__ == "__main__":
    for a in sys.argv[1:]: print(make(int(a)))
