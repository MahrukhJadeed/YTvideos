import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from jm_engine import *
from lesson2 import gui, form, user_icon, callout, GX0, GY0, GX1, GY1, TREE_W, DK, MID, BORD

def q0(p, t):
    c = CUES[0]
    if t < c[1]:
        gui(p, 1, [(0, "plan", "Test Plan", 1)], sel=0)
        form(p, 1, "Test Plan", [("Name:", "Test Plan", 1, False), ("Comments:", "", 0, False)])
        a, dy = pop(t, 0.6)
        p.glow("?", 760, 520 + dy, 220, ORANGE, a, blur=20)
        p.text("now what?", 990, 560 + dy, 46, (200, 90, 20), BOLD, a)
        return
    ti = clamp((t - c[1]) / 0.4)
    p.rr([0, 60, PW, PH], PANEL, ti, r=0)
    p.glow("Your FIRST", 600, 190, 110, WHITE, ti, blur=16)
    p.glow("JMeter test", 600, 320, 120, ORANGE, ti, blur=22)
    for j in range(10):
        pj = clamp((t - c[1] - 1.0 - j * 0.15) / 0.3)
        user_icon(p, 195 + j * 90, 470, 34, ORANGE if j % 2 else CYAN, pj * ti)
    pc, dc = pop(t, c[1] + 2.8)
    p.chip("10 VIRTUAL USERS  ·  4 STEPS", 600, 600 + dc, 40, CYAN, pc * ti)

def stepbadge(p, k, t, st):
    a, dy = pop(t, st)
    p.chip(f"STEP {k + 1} / 4", 1040, GY0 + 125 + dy, 34, ORANGE, a, fill=(60, 30, 10))

def q1(p, t):
    c = CUES[1]
    k = max(0, active(1, t))
    items = [(0, "plan", "Test Plan" if k < 3 else "first-test", 1), (1, "tg", "Thread Group", 1)]
    if k >= 1: items.append((2, "samp", "HTTP Request", 1))
    if k >= 2:
        items.append((2, "lis", "View Results Tree", clamp((t - c[2] - 2.0) / 0.3) if k == 2 else 1))
        items.append((2, "lis", "Summary Report", clamp((t - c[2] - 3.2) / 0.3) if k == 2 else 1))
    v = lambda st: clamp((t - st) / 0.3)
    if k == 0:
        gui(p, 1, items, sel=1)
        form(p, 1, "Thread Group", [("Number of Threads (users):", "10", v(c[0] + 2.6), True),
                                   ("Ramp-up period (seconds):", "10", v(c[0] + 3.6), False),
                                   ("Loop Count:", "1", v(c[0] + 4.4), False)], valx=GX0 + TREE_W + 450)
        callout(p, "= 1 new user every second", 760, 610, CYAN, pop(t, c[0] + 4.8)[0], 38)
    elif k == 1:
        gui(p, 1, items, sel=2)
        form(p, 1, "HTTP Request", [("Server Name or IP:", "localhost", v(c[1] + 3.0), True),
                                   ("Port Number:", "8000", v(c[1] + 5.5), False),
                                   ("Method:", "GET", v(c[1] + 6.2), False),
                                   ("Path:", "/", v(c[1] + 6.7), False)], y0=GY0 + 110, valx=GX0 + TREE_W + 300)
        callout(p, "ONLY servers you own", 760, 640, GREEN, pop(t, c[1] + 1.2)[0], 38)
    elif k == 2:
        gui(p, 1, items, sel=4 if t > c[2] + 3.2 else 3)
        for j, (lab, sub, col) in enumerate([("View Results Tree", "every single request", PURPLE), ("Summary Report", "the totals", GOLD)]):
            pj, dj = pop(t, c[2] + 2.0 + j * 1.2)
            y0 = GY0 + 170 + j * 220 + dj
            p.rr([GX0 + TREE_W + 30, y0, GX1 - 30, y0 + 190], (255, 255, 255), pj, r=16, outline=col, width=4)
            p.text(lab, GX0 + TREE_W + 60, y0 + 60, 40, DK, BOLD, pj, anchor="lm")
            p.text("= " + sub, GX0 + TREE_W + 60, y0 + 130, 34, (120, 70, 200) if j == 0 else (190, 120, 0), SEMI, pj, anchor="lm")
    else:
        running = t > c[3] + 3.2
        n = int(clamp((t - c[3] - 3.2) / 0.9) * 10 + 0.999) if running else 0
        gui(p, 1, items, sel=0, title="first-test.jmx", start_hi=1 if c[3] + 2.4 < t else 0, counter=f"{n} / 10")
        pa, da = pop(t, c[3] + 1.0)
        p.chip("first-test.jmx", 750, GY0 + 230 + da, 40, GOLD, pa)
        sx = GX0 + 16 + 9 * 44 + 20
        if t > c[3] + 2.4: callout(p, "START", sx, GY0 + 140, GREEN, pop(t, c[3] + 2.4)[0], 32)
        for j in range(n): user_icon(p, 520 + (j % 5) * 120, GY0 + 380 + (j // 5) * 110, 38, ORANGE if j % 2 else (20, 150, 190))
    stepbadge(p, k, t, c[k] if k > 0 else c[0] + 0.3)

def q2(p, t):
    c = CUES[2]
    if t < c[1]:
        items = [(0, "plan", "first-test", 1), (1, "tg", "Thread Group", 1), (2, "samp", "HTTP Request", 1),
                 (2, "lis", "View Results Tree", 1), (2, "lis", "Summary Report", 1)]
        gui(p, 1, items, sel=3, title="first-test.jmx", counter="0 / 10")
        x0 = GX0 + TREE_W + 20
        p.rr([x0, GY0 + 100, GX1 - 16, GY1 - 16], (255, 255, 255), 1, r=6, outline=BORD, width=2)
        for j in range(10):
            a = clamp((t - 0.2 - j * 0.12) / 0.2)
            y = GY0 + 135 + j * 46
            p.d.ellipse([x0 + 20, y - 13, x0 + 46, y + 13], fill=A((40, 170, 70), a))
            p.text("HTTP Request", x0 + 62, y, 26, DK, SEMI, a, anchor="lm")
        pa, da = pop(t, 1.6)
        p.rr([x0 + 360, GY0 + 220 + da, GX1 - 40, GY0 + 400 + da], (14, 60, 30), pa, r=20, outline=GREEN, width=5)
        p.text("10 / 10", (x0 + 360 + GX1 - 40) / 2, GY0 + 280 + da, 60, WHITE, BOLD, pa)
        p.text("GREEN", (x0 + 360 + GX1 - 40) / 2, GY0 + 350 + da, 44, GREEN, BOLD, pa)
        return
    a, dy = pop(t, c[1])
    pul = 1 + 0.03 * math.sin(t * 7)
    p.rr([90, 150 + dy, 1110, 600 + dy], (60, 30, 10), a, r=30, outline=ORANGE, width=6)
    p.text("FULL LESSON 2", 600, 250 + dy, 84 * pul, WHITE, BOLD, a)
    p.text("every step + reading your results", 600, 340 + dy, 42, (255, 210, 170), SEMI, a)
    p.d.polygon([(330, 440 + dy), (330, 510 + dy), (388, 475 + dy)], fill=A(ORANGE, a))
    p.text("link in the description", 410, 475 + dy, 46, ORANGE, BOLD, a, anchor="lm")

PANELS = [("first-test.jmx", q0), ("4 steps", q1), ("results", q2)]
KEYS = [("", [])] * 3
if __name__ == "__main__":
    main(PANELS, KEYS, "LESSON 2", ["a", "b", "c"])
