import os, sys
os.environ.setdefault("LAYOUT", "short")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "lesson2"))
from jm_engine import *
from lesson3 import bars, hline, VALS, BX0, BASE, BW, BSP, BH

def q0(p, t):
    c = CUES[0]
    if t < c[1]:
        a, dy = pop(t, 0.4)
        p.rr([250, 150 + dy, 950, 470 + dy], CARD, a, r=28, outline=GREEN, width=5)
        p.text("AVERAGE RESPONSE TIME", 600, 210 + dy, 30, MUTED, MONO, a)
        p.glow("516 ms", 600, 320 + dy, 120, GREEN, a, blur=18)
        p.text("about half a second", 600, 420 + dy, 32, WHITE, SEMI, a)
        pb, db = pop(t, 2.0)
        p.glow("Great... right?", 600, 580 + db, 64, GOLD, pb, blur=14)
        return
    bars(p, t, c[1] + 0.1)
    pq, dq = pop(t, c[1] + 1.8)
    if pq > 0: p.chip("1 user: 3 SECONDS", 860, 120 + dq, 30, RED, pq, font=BOLD, fill=(60, 14, 20))
    ph, dh = pop(t, c[1] + 3.2)
    if ph > 0: p.glow("the AVERAGE hid it", 470, 300 + dh, 56, GOLD, ph, blur=12)

HEAD = [("1 · AVERAGE", GOLD), ("2 · MEDIAN", CYAN), ("3 · 95% LINE", RED), ("4 · ERROR %", RED)]
def q1(p, t):
    c = CUES[1]
    k = max(0, active(1, t))
    if k < 3:
        lab, col = HEAD[k]
        p.chip(lab, 600, 100, 30, col, 1, font=BOLD, fill=(col[0] // 5, col[1] // 5, col[2] // 5))
        if k == 0:
            bars(p, t, c[0] + 0.1)
            hline(p, 516, GOLD, clamp((t - c[0] - 4.8) / 0.4), "AVERAGE 516 ms", 520)
            pn, dn = pop(t, c[0] + 6.5)
            if pn > 0: p.chip("nobody waited 516 ms", 500, 380 + dn, 30, WHITE, pn, font=BOLD, fill=(40, 40, 56))
        elif k == 1:
            bars(p, 99, 0, 1, hi={4, 5})
            x = BX0 + 5 * BSP - (BSP - BW) / 2
            pm, dm = pop(t, c[1] + 0.6)
            p.d.line([(x, 180), (x, BASE)], fill=A(CYAN, pm), width=4)
            p.chip("middle", x, 170 + dm, 26, CYAN, pm, font=BOLD, fill=(10, 40, 50))
            hline(p, 240, CYAN, clamp((t - c[1] - 1.8) / 0.4), "MEDIAN ≈ 240 ms", 500)
            pk, dk = pop(t, c[1] + 3.4)
            if pk > 0: p.chip("the slow one can't drag it up", 500, 330 + dk, 30, GREEN, pk, font=BOLD, fill=(10, 50, 25))
        else:
            bars(p, 99, 0, 1, hi={9})
            pr, dr = pop(t, c[2] + 2.0)
            if pr > 0: p.chip("95% LINE = 3000 ms", 700, 200 + dr, 32, RED, pr, font=BOLD, fill=(60, 14, 20))
            ps, ds = pop(t, c[2] + 3.6)
            if ps > 0: p.glow("your SLOWEST users", 470, 320 + ds, 56, WHITE, ps, blur=12)
        return
    lab, col = HEAD[3]
    p.chip(lab, 600, 100, 30, col, 1, font=BOLD, fill=(60, 14, 20))
    pa, da = pop(t, c[3] + 0.4)
    p.rr([200, 170 + da, 1000, 420 + da], CARD, pa, r=28, outline=RED, width=5)
    p.text("ERROR %", 600, 230 + da, 34, MUTED, MONO, pa)
    p.glow("CHECK FIRST", 600, 330 + da, 96, RED, pa, blur=16)
    pb, db = pop(t, c[3] + 2.6)
    p.rr([200, 470 + db, 1000, 600 + db], (40, 24, 12), pb, r=24, outline=GOLD, width=4)
    p.text("fast + FAILED = still bad", 600, 535 + db, 44, GOLD, BOLD, pb)

def q2(p, t):
    c = CUES[2]
    if t < c[1]:
        a, dy = pop(t, 0.3)
        p.glow("NEVER report", 600, 200 + dy, 90, WHITE, a, blur=14)
        p.glow("just the average", 600, 320 + dy, 90, GOLD, a, blur=18)
        for j, (s, col) in enumerate([("MEDIAN", CYAN), ("95% LINE", RED), ("ERROR %", RED)]):
            pj, dj = pop(t, 0.9 + j * 0.3)
            p.chip(s, 330 + j * 270, 500 + dj, 34, col, pj * a, font=BOLD)
        return
    a, dy = pop(t, c[1])
    pul = 1 + 0.03 * math.sin(t * 7)
    p.rr([90, 150 + dy, 1110, 600 + dy], (60, 30, 10), a, r=30, outline=ORANGE, width=6)
    p.text("FULL LESSON 3", 600, 250 + dy, 84 * pul, WHITE, BOLD, a)
    p.text("which numbers go in your report", 600, 340 + dy, 42, (255, 210, 170), SEMI, a)
    p.d.polygon([(330, 440 + dy), (330, 510 + dy), (388, 475 + dy)], fill=A(ORANGE, a))
    p.text("link in the description", 410, 475 + dy, 46, ORANGE, BOLD, a, anchor="lm")

PANELS = [("results.jtl", q0), ("average vs median vs 95%", q1), ("your report", q2)]
KEYS = [("", [])] * 3
if __name__ == "__main__":
    main(PANELS, KEYS, "LESSON 3", ["a", "b", "c"])
