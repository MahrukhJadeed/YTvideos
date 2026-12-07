import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from jm_engine import *

from lesson1 import user_icon, tree, server

def q0(p, t):
    c = CUES[0]
    x0, y0, x1, y1 = 90, 110, 1110, 520
    for k in range(4): p.d.line([(x0, y0 + k * 136), (x1, y0 + k * 136)], fill=A(LINE, 1), width=2)
    u = clamp((t - 0.2) / 2.2)
    pts = []
    for v in range(int(40 * u) + 1):
        x = v / 40; r = 0.08 + (0 if x < 0.5 else (x - 0.5) ** 2 * 4.5)
        pts.append((x0 + (x1 - x0) * x, y1 - (y1 - y0) * min(r, 1)))
    fa = 1 - clamp((t - c[1]) / 0.3)
    if len(pts) > 1: p.d.line(pts, fill=A(RED, fa), width=8)
    p.chip(f"USERS {int(1000 * u):,}", 300, 610, 34, CYAN, fa)
    fz = clamp((t - 2.3) / 0.3) * fa
    p.rr([300, 230, 900, 390], (60, 14, 22), fz, r=22, outline=RED, width=5)
    p.text("APP FROZE", 600, 310, 70, WHITE, BOLD, fz)
    ti, dy = pop(t, c[1])
    p.glow("JMeter", 600, 220 + dy, 150, ORANGE, ti, blur=22)
    p.glow("FREE · OPEN SOURCE", 600, 380 + dy, 64, GREEN, ti, blur=12)
    p.text("anyone can learn it", 600, 470 + dy, 44, WHITE, SEMI, ti)
    for j in range(5): user_icon(p, 400 + j * 100, 620, 34, ORANGE if j % 2 else CYAN, clamp((t - c[1] - 0.6 - j * 0.15) / 0.3))

def q1(p, t):
    c = CUES[1]
    p.rr([30, 80, 520, 700], (18, 20, 28), 1, r=16, outline=LINE, width=2)
    p.text("TEST TREE", 60, 115, 26, MUTED, MONO, anchor="lm")
    y = 185
    for (lvl, kind, label, st) in [(0, "plan", "Test Plan", c[0] + 2.5), (1, "tg", "Thread Group", c[1]), (2, "samp", "HTTP Request", c[2]), (2, "lis", "Results", c[3])]:
        a = clamp((t - st) / 0.3)
        if a > 0:
            xx = 60 + lvl * 44
            p.d.rounded_rectangle([xx, y - 16, xx + 32, y + 16], 7, fill=A(TREE_ICONS[kind], a))
            p.text(label, xx + 48, y, 36, WHITE, SEMI, a, anchor="lm")
        y += 80
    k = active(1, t)
    info = [("TEST PLAN", "RECIPE BOOK", GOLD), ("THREAD GROUP", "THE GUESTS", CYAN), ("SAMPLER", "THE ORDER", GREEN), ("LISTENER", "WAITER'S NOTEBOOK", PURPLE)]
    if k < 0: return
    lab, an, col = info[k]
    a, dy = pop(t, c[k] + (2.4 if k == 0 else 0))
    p.rr([550, 160 + dy, 1170, 560 + dy], CARD, a, r=24, outline=col, width=5)
    p.text(lab, 860, 240 + dy, 46, col, BOLD, a)
    p.text("=", 860, 330 + dy, 60, WHITE, BOLD, a)
    for m, ln_ in enumerate(p.wrap(an, 52, 560)): p.text(ln_, 860, 420 + m * 64 + dy, 52, WHITE, BOLD, a)
    p.text(f"{k + 1} / 4", 860, 640, 34, MUTED, MONO, a)

TREE_ICONS = {"plan": GOLD, "tg": CYAN, "samp": GREEN, "lis": PURPLE}

def q2(p, t):
    c = CUES[2]
    steps = [("1", "Install Java", CYAN), ("2", "Download", GREEN), ("3", "Unzip", GOLD), ("4", "Run JMeter", ORANGE)]
    st0 = c[1]
    for j, (n, s, col) in enumerate(steps):
        a, dy = pop(t, st0 + 0.2 + j * 0.55)
        x = 165 + j * 290
        p.d.ellipse([x - 60, 150 - 60 + dy, x + 60, 150 + 60 + dy], fill=A(PANEL, a), outline=A(col, a), width=6)
        p.text(n, x, 150 + dy, 60, col, BOLD, a)
        p.text(s, x, 250 + dy, 34, WHITE, SEMI, a)
    a, dy = pop(t, st0 + 3.0)
    pul = 1 + 0.03 * math.sin(t * 7)
    p.rr([110, 340 + dy, 1090, 620 + dy], (60, 30, 10), a, r=30, outline=ORANGE, width=6)
    p.text("FULL LESSON 1", 600, 410 + dy, 70 * pul, WHITE, BOLD, a)
    p.text("every step, start to finish", 600, 480 + dy, 40, (255, 210, 170), SEMI, a)
    p.d.polygon([(560, 530 + dy), (560, 590 + dy), (610, 560 + dy)], fill=A(ORANGE, a))
    p.text("link in the description", 640, 560 + dy, 36, ORANGE, BOLD, a, anchor="lm")
    p.text("", 0, 0, 10)

PANELS = [("production", q0), ("anatomy of a JMeter test", q1), ("get started", q2)]
KEYS = [("", [])] * 3
if __name__ == "__main__":
    main(PANELS, KEYS, "LESSON 1", ["a", "b", "c"])
