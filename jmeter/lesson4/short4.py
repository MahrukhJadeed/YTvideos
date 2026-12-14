import os, sys
os.environ.setdefault("LAYOUT", "short")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "lesson2"))
import jm_engine
from jm_engine import *
from lesson4 import server, timeline, lane
from lesson2 import user_icon

TT = 1.8   # big cover title from frame 1 (Instagram / Shorts cover = this frame)
COVER = ("ROBOT", "USERS?", "MAKE JMETER REALISTIC")
LAST = (len(DURS) - 1, 1)   # the follow + comment line -> end card instead of a caption

_cap = jm_engine.caption_chunk
def caption_chunk(i, t):
    if i == 0 and t < TT: return None, None
    if i == LAST[0] and t >= CUES[LAST[0]][LAST[1]] - 0.05: return None, None
    return _cap(i, t)
jm_engine.caption_chunk = caption_chunk

def q0(p, t):
    c = CUES[0]
    if t < TT: return
    if t < c[1] + 1.2:
        p.text("YOUR TEST: ALL AT ONCE, NO PAUSE", 600, 110, 30, RED, MONO)
        server(p, 1000, 380, 1, RED)
        for j in range(10):
            y = 190 + j * 40
            user_icon(p, 110, y + 10, 16, ORANGE if j % 2 else CYAN, 1)
            for k in range(3):
                u = ((t * 1.6 + k / 3) % 1); x = 150 + u * 750
                p.d.rounded_rectangle([x, y, x + 34, y + 12], 5, fill=A(RED, 0.9))
        pb, db = pop(t, TT + 0.6)
        p.chip("10 users  ·  same second  ·  nonstop", 520, 640 + db, 32, RED, pb, font=BOLD, fill=(60, 14, 20))
    else:
        p.text("REAL PEOPLE", 600, 110, 30, GREEN, MONO)
        server(p, 1000, 380, 1, GREEN)
        u0 = t - c[1] - 1.2
        for j in range(10):
            st = j * 0.35
            if u0 < st: continue
            y = 190 + j * 40
            user_icon(p, 110, y + 10, 16, ORANGE if j % 2 else CYAN, clamp((u0 - st) / 0.3))
            ph = ((u0 - st) * 0.5 + j * 0.13) % 1
            if ph < 0.45:
                x = 150 + ph / 0.45 * 750
                p.d.rounded_rectangle([x, y, x + 34, y + 12], 5, fill=A(GREEN, 0.9))
            else:
                p.text("reading...", 230, y + 6, 22, MUTED, MONOR, 1, anchor="lm")
        pb, db = pop(t, c[1] + 1.6)
        p.chip("a few at a time  ·  pause to read", 520, 640 + db, 32, GREEN, pb, font=BOLD, fill=(10, 50, 25))

def q1(p, t):
    c = CUES[1]
    p.text("RAMP-UP = seconds to start ALL users", 600, 110, 32, MUTED, MONO)
    pb, db = pop(t, c[0] + 1.0)
    p.chip("10 users  ·  ramp-up 10 s", 600, 210 + db, 40, CYAN, pb, font=BOLD, fill=(10, 40, 50))
    timeline(p, t, c[1] + 0.2, y=500)
    if t > c[1] + 2.2:
        pc, dc = pop(t, c[1] + 2.2)
        p.chip("1 new user every second", 600, 310 + dc, 36, GREEN, pc, font=BOLD, fill=(10, 50, 25))

def q2(p, t):
    c = CUES[2]
    if t < c[2]:
        p.text("ONE USER OVER TIME", 600, 100, 30, MUTED, MONO)
        lane(p, 230, t, c[0] + 0.6, 0, 1, RED, "JMeter default: no pause")
        if t > c[1]:
            lane(p, 420, t, c[1] + 0.4, 150, 1, GREEN, "with a timer: request, think, request...")
            pt, dt = pop(t, c[1] + 2.6)
            p.chip("Uniform Random Timer: 1 to 3 s", 600, 560 + dt, 38, GREEN, pt, font=BOLD, fill=(10, 50, 25))
        return
    pa, da = pop(t, c[2])
    p.glow("TIMERS ADD UP", 600, 170 + da, 92, RED, pa, blur=16)
    for j, (s, col, st) in enumerate([("Constant Timer: 2 s", ORANGE, c[2] + 0.6), ("+ Uniform Random: 1 to 3 s", CYAN, c[2] + 1.1), ("= 3 to 5 s pause", RED, c[2] + 1.6)]):
        pj, dj = pop(t, st)
        p.text(s, 600, 320 + j * 100 + dj, 50 if j < 2 else 58, col, BOLD, pj)

def q3(p, t):
    c = CUES[3]
    a, dy = pop(t, 0.2)
    pul = 1 + 0.03 * math.sin(t * 7)
    p.rr([90, 110 + dy, 1110, 380 + dy], (60, 30, 10), a, r=30, outline=ORANGE, width=6)
    p.text("FULL LESSON 4", 600, 200 + dy, 84 * pul, WHITE, BOLD, a)
    p.d.polygon([(330, 290 + dy), (330, 350 + dy), (380, 320 + dy)], fill=A(ORANGE, a))
    p.text("link in the description", 400, 320 + dy, 46, ORANGE, BOLD, a, anchor="lm")
    pb, db = pop(t, c[1])
    if pb > 0:
        p.rr([90, 430 + db, 1110, 650 + db], CARD, pb, r=30, outline=GREEN, width=5)
        p.text("FREE JMeter Cheat Sheet", 600, 500 + db, 56, GREEN, BOLD, pb)
        p.text("comment JMETER", 600, 585 + db, 50, WHITE, BOLD, pb)

PANELS = [("think-time.jmx", q0), ("ramp-up", q1), ("think time + timers", q2), ("Lesson 4", q3)]
KEYS = [("", [])] * 4
ARROW = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

def frame(i, t):
    im = jm_engine.render(PANELS, KEYS, i, t, "LESSON 4", ["a"] * 4).convert("RGBA")
    c = Canvas(W, H)
    if i == 0 and t < TT:
        out = 1 - clamp((t - TT + 0.25) / 0.25)
        c.rr([30, 290, 1050, 920], BG, out, r=26)
        pul = 1 + 0.025 * math.sin(t * 9)
        l1, l2, pill = COVER
        for txt, y, col in ((l1, 420, WHITE), (l2, 590, GOLD)):
            c.d.text((W / 2, y), txt, font=F(BOLD, int(150 * pul)), fill=A(col, out), anchor="mm", stroke_width=12, stroke_fill=A((10, 8, 16), out))
        w = F(BOLD, 62).getlength(pill) + 80
        c.rr([W / 2 - w / 2, 700, W / 2 + w / 2, 792], (210, 20, 40), out, r=46, outline=WHITE, width=6)
        c.text(pill, W / 2, 746, 62, WHITE, BOLD, out)
    li, lk = LAST
    if i == li and t >= CUES[li][lk] - 0.05:
        p, dy = pop(t, CUES[li][lk])
        pul = 1 + 0.03 * math.sin(t * 7)
        c.rr([60, 940 + dy, 1020, 1120 + dy], GREEN, p, r=40, outline=WHITE, width=5)
        s1 = int(54 * pul); fb = F(BOLD, s1); a1, b1 = "FOLLOW + COMMENT ", "JMETER"
        x0 = 540 - (fb.getlength(a1) + fb.getlength(b1)) / 2
        c.text(a1, x0, 990 + dy, s1, BG, BOLD, p, anchor="lm"); c.text(b1, x0 + fb.getlength(a1), 990 + dy, s1, WHITE, BOLD, p, anchor="lm")
        s2 = int(52 * pul); fa = F(ARROW, s2); t2 = " FREE CHEAT SHEET"; tw = fa.getlength("→") + F(BOLD, s2).getlength(t2); x1 = 540 - tw / 2
        c.d.text((x1, 1068 + dy), "→", font=fa, fill=A(BG, p), anchor="lm")
        c.text(t2, x1 + fa.getlength("→"), 1070 + dy, s2, BG, BOLD, p, anchor="lm")
    im.alpha_composite(c.im)
    return im.convert("RGB")

if __name__ == "__main__":
    if sys.argv[1] == "sheet":
        pts = [(int(a), float(b)) for a, b in (x.split(":") for x in sys.argv[2:])]
        sheet = Image.new("RGB", (360 * len(pts), 640))
        for j, (i, t) in enumerate(pts): sheet.paste(frame(i, t).resize((360, 640), Image.LANCZOS), (360 * j, 0))
        sheet.save(f"{OUT}/sheet.jpg", quality=88)
    else:
        i = int(sys.argv[2]); n = int(round(DURS[i] * FPS)); tmp = f"{OUT}/short_scene{i}.tmp.mp4"
        cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
               "-c:v", "libx264", "-preset", "veryfast", "-crf", "23", "-pix_fmt", "yuv420p", tmp]
        pr = subprocess.Popen(cmd, stdin=subprocess.PIPE)
        for f in range(n): pr.stdin.write(frame(i, f / FPS).tobytes())
        pr.stdin.close()
        if pr.wait() == 0: os.replace(tmp, f"{OUT}/short_scene{i}.mp4")
