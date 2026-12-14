"""Cyber Case Files #1 - ILOVEYOU (2000). Cinematic, code-made look (no cartoon characters).
Shots: night drone city, dark office CRT push-in, opened email + hidden .vbs, night globe spread,
headlines (dramatization), the mistake, modern phone lesson, CTA.
Run in this folder after tts_gen.py:  python3 render.py  -> video.mp4 (no audio)."""
import json, math, subprocess, sys, os
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from global_land_mask import globe as landmask

W, H, FPS = 1080, 1920, 30
T = json.load(open("timing.json"))
DURS, LINES = T["durs"], T["lines"]
STARTS = list(np.cumsum([0] + DURS[:-1]))
TOTAL = sum(DURS)
TEXT = [l for l in json.load(open("lines.json"))]
TEXT = [[x.split(":", 1)[1].strip() if x.lower().startswith("cyrukh:") else x for x in sc] for sc in TEXT]
ONLY = os.environ.get("ONLY")          # e.g. ONLY=3 renders just scene 3 (preview)
STILLS = os.environ.get("STILLS")      # e.g. STILLS=1 writes a few stills instead of video

GF = "/usr/share/fonts/truetype/google-fonts/"
ANTON = GF + "ofl/anton/Anton-Regular.ttf"
SERIF = GF + "ofl/crimsontext/CrimsonText-Bold.ttf"
POP = GF + "Poppins-Bold.ttf"; POPM = GF + "Poppins-Medium.ttf"
UI = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"; UIB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
MONO = GF + "ofl/anonymouspro/AnonymousPro-Bold.ttf"
_fc = {}
def F(p, s):
    if (p, s) not in _fc: _fc[(p, s)] = ImageFont.truetype(p, s)
    return _fc[(p, s)]

GOLD = (255, 196, 40); RED = (235, 40, 52); WHITE = (255, 255, 255)
def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def ease(x): x = clamp(x); return 1 - (1 - x) ** 3
def inout(x): x = clamp(x); return x * x * (3 - 2 * x)
rng = np.random.default_rng(7)

# ------------------------------------------------------------------ CITY (drone at night)
def make_city():
    S = 4096
    img = np.zeros((S, S, 3), np.float32)
    r = np.random.default_rng(11)
    xs = np.cumsum(r.integers(110, 260, 40)); ys = np.cumsum(r.integers(110, 260, 40))
    xs = xs[xs < S]; ys = ys[ys < S]
    roads = np.zeros((S, S), np.uint8)
    for x in xs: cv2.line(roads, (int(x), 0), (int(x), S), 255, 12)
    for y in ys: cv2.line(roads, (0, int(y)), (S, int(y)), 255, 12)
    cv2.line(roads, (0, 3600), (4096, 900), 255, 22)
    # building roofs: dim grey-blue patches
    cell = 34
    gy, gx = np.mgrid[0:S // cell + 1, 0:S // cell + 1]
    lvl = r.random(gx.shape).astype(np.float32)
    lvl = cv2.resize(lvl, (S, S), interpolation=cv2.INTER_NEAREST)
    yy, xx = np.mgrid[0:S, 0:S]
    down = np.clip(1.25 - np.hypot(xx - 2300, yy - 1500) / 2000, 0.15, 1.0).astype(np.float32)
    roof = (0.004 + 0.012 * lvl) * down
    img += roof[..., None] * np.array([0.7, 0.8, 1.0], np.float32)
    # windows: many small lights, clustered by building (lvl) and downtown
    n = 700000
    px = r.integers(0, S, n); py = r.integers(0, S, n)
    p = np.clip(lvl[py, px] ** 2.2 * down[py, px] ** 1.5, 0, 1)
    keep = (r.random(n) < p) & (roads[py, px] == 0)
    px, py = px[keep], py[keep]
    warm = r.random(len(px)) < 0.65
    cols = np.where(warm[:, None], [1.0, 0.82, 0.55], [0.7, 0.85, 1.0]) * r.uniform(1.5, 5.0, (len(px), 1))
    np.add.at(img, (py, px), cols)
    # street lamps (orange dots) + faint asphalt glow
    img += (roads[..., None] > 0) * np.array([0.05, 0.03, 0.015], np.float32)
    for x in xs:
        for y in range(0, S, 20): img[y:y + 2, int(x) - 7:int(x) - 5] += np.array([2.2, 1.3, 0.5]); img[y:y + 2, int(x) + 5:int(x) + 7] += np.array([2.2, 1.3, 0.5])
    for y in ys:
        for x in range(0, S, 20): img[int(y) - 7:int(y) - 5, x:x + 2] += np.array([2.2, 1.3, 0.5]); img[int(y) + 5:int(y) + 7, x:x + 2] += np.array([2.2, 1.3, 0.5])
    # highway car streams: white one way, red the other
    for k in range(0, 4800, 9):
        x = int(k * 4096 / 4800); y = int(3600 - k * 2700 / 4800)
        if r.random() < 0.55: cv2.circle(img, (x - 4, y - 4), 2, (2.0, 2.0, 1.8), -1)
        if r.random() < 0.55: cv2.circle(img, (x + 4, y + 4), 2, (2.2, 0.3, 0.25), -1)
    # river
    river = np.zeros((S, S), np.uint8)
    pts = np.array([[int(-100 + k * 140), int(2600 + 420 * math.sin(k * 0.33))] for k in range(32)], np.int32)
    cv2.polylines(river, [pts], False, 255, 170)
    img[river > 0] = np.array([0.015, 0.02, 0.04])
    glow = cv2.GaussianBlur(img, (0, 0), 3) * 0.6 + cv2.GaussianBlur(img, (0, 0), 30) * 1.4
    out = img * 1.0 + glow
    out = 1 - np.exp(-out * 1.7)
    return (out * 255).astype(np.uint8)

CITY = None
SKY = None
def make_sky(hy):
    sky = np.zeros((H, W, 3), np.float32)
    y = np.arange(H)[:, None]
    t = np.clip(y / hy, 0, 1)
    top = np.array([6, 8, 18]); hor = np.array([52, 44, 62])
    sky[:] = (top * (1 - t ** 2.2) + hor * t ** 2.2)[:, :] if False else 0
    for c in range(3): sky[:, :, c] = top[c] * (1 - t[:, 0] ** 2.4)[:, None] + hor[c] * (t[:, 0] ** 2.4)[:, None]
    r = np.random.default_rng(3)
    for _ in range(140):
        x, yy = r.integers(0, W), r.integers(0, int(hy * 0.8))
        sky[yy, x] += r.uniform(60, 160)
    return sky

def city_frame(t, speed=110, yaw0=0.0, yawv=0.018, hy=560, desat=0.0):
    """Perspective view of the city texture: a drone gliding forward, slow yaw and roll."""
    global CITY, SKY
    if CITY is None: CITY = make_city(); SKY = make_sky(560)
    S = CITY.shape[0]
    cz = 3700 - speed * t; cx = 1900 + 40 * math.sin(t * 0.25)
    th = yaw0 + yawv * t
    wn, wf, D = 700, 3300, 2600
    loc = [(-wn / 2, 0), (wn / 2, 0), (wf / 2, -D), (-wf / 2, -D)]
    c, s = math.cos(th), math.sin(th)
    src = np.float32([[cx + x * c - y * s, cz + x * s + y * c] for x, y in loc])
    dst = np.float32([[0, H], [W, H], [W, hy], [0, hy]])
    M = cv2.getPerspectiveTransform(src, dst)
    g = cv2.warpPerspective(CITY, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT).astype(np.float32)
    y = np.arange(H)[:, None, None].astype(np.float32)
    fog = np.clip((y - hy) / (H - hy), 0, 1) ** 0.55
    haze = np.array([52, 44, 62], np.float32)
    g = g * fog + haze * (1 - fog) * (y > hy)
    out = np.where(y > hy, g, SKY)
    # soft horizon glow
    out += np.exp(-((y - hy) / 60) ** 2) * np.array([40, 30, 30], np.float32)
    if desat:
        l = out.mean(axis=2, keepdims=True); out = out * (1 - desat) + l * desat
    # roll
    roll = 1.6 * math.sin(t * 0.4)
    R = cv2.getRotationMatrix2D((W / 2, H / 2), roll, 1.06)
    out = cv2.warpAffine(np.clip(out, 0, 255).astype(np.uint8), R, (W, H), borderMode=cv2.BORDER_REFLECT)
    return out

# ------------------------------------------------------------------ GLOBE (night, dotted land)
def land_points():
    pts = []
    for lat in np.arange(-58, 78, 0.85):
        step = 0.85 / max(0.2, math.cos(math.radians(lat)))
        lons = np.arange(-180, 180, step)
        m = landmask.is_land(np.full_like(lons, lat), lons)
        for lo in lons[m]: pts.append((lat, lo))
    a = np.radians(np.array(pts))
    return np.stack([np.cos(a[:, 0]) * np.cos(a[:, 1]), np.cos(a[:, 0]) * np.sin(a[:, 1]), np.sin(a[:, 0])], 1)
LAND = None
LIGHTS = None
def xyz(lat, lon):
    a, b = math.radians(lat), math.radians(lon)
    return np.array([math.cos(a) * math.cos(b), math.cos(a) * math.sin(b), math.sin(a)])
def rotm(lon0, lat0):
    a, b = math.radians(lon0), math.radians(lat0)
    Rz = np.array([[math.cos(-a), -math.sin(-a), 0], [math.sin(-a), math.cos(-a), 0], [0, 0, 1]])
    Ry = np.array([[math.cos(b), 0, math.sin(b)], [0, 1, 0], [-math.sin(b), 0, math.cos(b)]])
    return Ry @ Rz
def proj(P, M, cx, cy, R):
    q = P @ M.T  # x toward viewer
    return cx + R * q[..., 1], cy - R * q[..., 2], q[..., 0]

CITIES = [  # (lat, lon, infection time in scene-3 seconds) - order follows the reported spread east -> west
    (14.6, 121.0, 0.3), (22.3, 114.2, 0.9), (1.35, 103.8, 1.2), (35.7, 139.7, 1.4), (37.5, 127.0, 1.6),
    (-33.9, 151.2, 2.0), (28.6, 77.2, 2.4), (24.7, 46.7, 2.8), (25.2, 55.3, 3.0),
    (51.5, -0.1, 3.4), (48.9, 2.35, 3.6), (50.1, 8.7, 3.8), (59.3, 18.1, 4.0), (40.4, -3.7, 4.2),
    (55.8, 37.6, 4.4), (41.9, 12.5, 4.5), (52.5, 13.4, 4.6), (-26.2, 28.0, 5.2), (30.0, 31.2, 4.9),
    (40.7, -74.0, 6.2), (38.9, -77.0, 6.4), (41.9, -87.6, 6.8), (43.7, -79.4, 6.9), (34.0, -118.2, 7.5),
    (37.8, -122.4, 7.7), (19.4, -99.1, 8.0), (-23.5, -46.6, 8.4), (-34.6, -58.4, 8.8), (4.7, -74.1, 8.6)]

EARTH = None
def make_earth():
    Wt, Ht = 2048, 1024
    lat = np.linspace(90, -90, Ht); lon = np.linspace(-180, 180, Wt)
    LO, LA = np.meshgrid(lon, lat)
    land = landmask.is_land(LA.ravel(), LO.ravel()).reshape(Ht, Wt).astype(np.float32)
    land = cv2.GaussianBlur(land, (0, 0), 1.0)
    tex = np.zeros((Ht, Wt, 3), np.float32)
    tex += (1 - land)[..., None] * np.array([6, 12, 26]) + land[..., None] * np.array([20, 26, 34])
    # coast line glow
    edge = np.abs(cv2.Laplacian(land, cv2.CV_32F)); tex += np.clip(edge, 0, 1)[..., None] * np.array([30, 60, 90])
    # night lights clustered around big cities + sparse rural
    r = np.random.default_rng(21)
    hubs = [(c[0], c[1]) for c in CITIES] + [(31.2, 121.5), (39.9, 116.4), (13.7, 100.5), (19.1, 72.9), (23.8, 90.4), (33.7, 73.0), (24.9, 67.0),
            (21.5, 39.2), (35.7, 51.4), (41.0, 29.0), (45.5, 9.2), (53.5, -2.2), (25.8, -80.2), (29.8, -95.4), (6.5, 3.4), (-6.2, 106.8), (-37.8, 145.0)]
    for la, lo in hubs:
        k = 900
        pl = r.normal(la, 3.2, k); po = r.normal(lo, 4.0, k)
        m = landmask.is_land(np.clip(pl, -89, 89), ((po + 180) % 360) - 180)
        yi = ((90 - pl[m]) / 180 * (Ht - 1)).astype(int).clip(0, Ht - 1); xi = (((po[m] + 180) % 360) / 360 * (Wt - 1)).astype(int)
        np.add.at(tex, (yi, xi), np.array([255, 190, 110]) * r.uniform(0.3, 1.0, (m.sum(), 1)))
    ys, xs = np.nonzero(land > 0.5)
    pick = r.random(len(ys)) < 0.012
    np.add.at(tex, (ys[pick], xs[pick]), np.array([200, 150, 90]) * 0.5)
    tex = tex + cv2.GaussianBlur(tex, (0, 0), 1.5) * 0.8
    return np.clip(tex, 0, 255).astype(np.uint8)

def globe_frame(t, lon0, lat0, cx=540, cy=760, R=440):
    global EARTH
    if EARTH is None: EARTH = make_earth()
    img = np.zeros((H, W, 3), np.float32)
    r = np.random.default_rng(9)
    sx, sy = r.integers(0, W, 300), r.integers(0, H, 300)
    img[sy, sx] = r.uniform(30, 150, (300, 1))
    M = rotm(lon0, lat0)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    u = (xx - cx) / R; v = -(yy - cy) / R
    rr2 = u * u + v * v
    inside = rr2 < 1
    w = np.sqrt(np.clip(1 - rr2, 0, 1))
    V = np.stack([w, u, v], -1) @ M          # view -> world (M orthonormal)
    lat = np.degrees(np.arcsin(np.clip(V[..., 2], -1, 1))); lon = np.degrees(np.arctan2(V[..., 1], V[..., 0]))
    mx = ((lon + 180) / 360 * (EARTH.shape[1] - 1)).astype(np.float32); my = ((90 - lat) / 180 * (EARTH.shape[0] - 1)).astype(np.float32)
    samp = cv2.remap(EARTH, mx, my, cv2.INTER_LINEAR).astype(np.float32)
    shade = (0.35 + 0.65 * w)[..., None]
    img = np.where(inside[..., None], samp * shade, img)
    rr = np.sqrt(rr2)
    atmo = np.exp(-((rr - 1.0) / 0.03) ** 2) * 0.9 + np.exp(-np.clip(rr - 1, 0, None) / 0.07) * 0.45 * (rr > 1) + (rr < 1) * np.clip(rr - 0.75, 0, 1) ** 2 * 1.6
    img += atmo[..., None] * np.array([40, 110, 200])
    hot = np.zeros((H, W, 3), np.float32)
    origin = xyz(14.6, 121.0)
    for (la, lo, ti) in CITIES:
        P = xyz(la, lo)
        if (la, lo) != (14.6, 121.0):
            k = clamp((t - (ti - 0.7)) / 0.7)
            if k > 0:
                steps = np.linspace(0, k, 40)
                om = math.acos(clamp(float(origin @ P), -1, 1))
                arc = np.array([(math.sin((1 - s_) * om) * origin + math.sin(s_ * om) * P) / math.sin(om) * (1 + 0.15 * math.sin(math.pi * s_)) for s_ in steps])
                ax, ay, az = proj(arc, M, cx, cy, R)
                pts = [(int(a), int(b)) for a, b, c in zip(ax, ay, az) if c > 0 or (a - cx) ** 2 + (b - cy) ** 2 > R * R]
                if len(pts) > 1: cv2.polylines(hot, [np.array(pts, np.int32)], False, (255, 70, 60), 2, cv2.LINE_AA)
        a = clamp((t - ti) / 0.4)
        if a > 0:
            x, y, z0 = proj(P[None], M, cx, cy, R)
            if z0[0] > 0:
                pulse = 1 + 0.25 * math.sin(t * 6 + lo)
                cv2.circle(hot, (int(x[0]), int(y[0])), max(1, int(8 * a * pulse)), (255, 60, 50), -1, cv2.LINE_AA)
                rad = int(12 + 50 * ((t - ti) % 1.4) / 1.4)
                cv2.circle(hot, (int(x[0]), int(y[0])), rad, (255, 80, 60), 2, cv2.LINE_AA)
                rr3 = np.random.default_rng(int(abs(lo * 10)))
                cnt = int(clamp((t - ti) / 2.5) * 40)
                if cnt:
                    off = rr3.normal(0, 3.5, (40, 2))[:cnt]
                    Q = np.array([xyz(la + o[0], lo + o[1]) for o in off])
                    qx, qy, qz = proj(Q, M, cx, cy, R)
                    for a2, b2, c2 in zip(qx, qy, qz):
                        if c2 > 0: cv2.circle(hot, (int(a2), int(b2)), 2, (255, 90, 60), -1, cv2.LINE_AA)
    img += hot * 0.9 + cv2.GaussianBlur(hot, (0, 0), 8) * 1.8
    return np.clip(img, 0, 255).astype(np.uint8)

# ------------------------------------------------------------------ OFFICE + CRT
def rounded(d, box, r, **kw): d.rounded_rectangle(box, r, **kw)
def office_bg():
    """Big dark office plate (2x size) with bokeh lights; the CRT screen region is filled per frame."""
    Wb, Hb = 2160, 3840
    im = Image.new("RGB", (Wb, Hb), (6, 8, 12))
    d = ImageDraw.Draw(im)
    r = np.random.default_rng(5)
    bok = Image.new("RGB", (Wb, Hb), (0, 0, 0)); bd = ImageDraw.Draw(bok)
    for _ in range(60):
        x, y, s = r.integers(0, Wb), r.integers(200, 1700), r.integers(30, 110)
        c = [(255, 170, 90), (120, 170, 255), (255, 230, 180)][r.integers(0, 3)]
        bd.ellipse((x - s, y - s, x + s, y + s), fill=tuple(int(v * r.uniform(0.15, 0.4)) for v in c))
    bok = bok.filter(ImageFilter.GaussianBlur(28))
    im = Image.fromarray(np.clip(np.asarray(im, np.int32) + np.asarray(bok, np.int32), 0, 255).astype(np.uint8))
    d = ImageDraw.Draw(im)
    # desk
    d.polygon([(0, 2650), (Wb, 2650), (Wb, Hb), (0, Hb)], fill=(22, 17, 14))
    # monitor (beige CRT), centered
    mx0, my0, mx1, my1 = 330, 1180, 1830, 2480
    rounded(d, (mx0 - 20, my0 - 20, mx1 + 20, my1 + 120), 60, fill=(120, 112, 96))
    rounded(d, (mx0, my0, mx1, my1 + 90), 50, fill=(168, 158, 136))
    rounded(d, (mx0 + 70, my0 + 70, mx1 - 70, my1 - 40), 36, fill=(52, 50, 44))
    d.ellipse((mx1 - 200, my1 + 20, mx1 - 170, my1 + 50), fill=(60, 200, 90))
    d.rectangle((900, my1 + 120, 1260, 2700), fill=(110, 102, 88))
    d.polygon([(700, 2700), (1460, 2700), (1560, 2780), (600, 2780)], fill=(130, 122, 104))
    # keyboard
    d.polygon([(420, 3000), (1740, 3000), (1880, 3330), (280, 3330)], fill=(140, 132, 114))
    for row in range(5):
        for k in range(15):
            x = 340 + k * 98 + row * 10; y = 3030 + row * 58
            d.rectangle((x, y, x + 80, y + 44), fill=(160, 152, 132))
    a = np.asarray(im).astype(np.float32)
    # screen light falling on desk/keyboard
    yy, xx = np.mgrid[0:Hb, 0:Wb]
    light = np.exp(-(((xx - 1080) / 900) ** 2 + ((yy - 2000) / 1300) ** 2))
    a = a * (0.35 + 0.9 * light[..., None]) + light[..., None] * np.array([8, 14, 22])
    return np.clip(a, 0, 255).astype(np.uint8), (mx0 + 110, my0 + 110, mx1 - 110, my1 - 80)

def crt(screen_rgb, w, h, t):
    """CRT look: barrel, scanlines, glow, flicker, glass reflection."""
    s = cv2.resize(screen_rgb, (w, h), interpolation=cv2.INTER_AREA).astype(np.float32)
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    nx, ny = (xx / w - 0.5) * 2, (yy / h - 0.5) * 2
    k = 0.06; r2 = nx * nx + ny * ny
    mx = ((nx * (1 + k * r2)) / 2 + 0.5) * w; my = ((ny * (1 + k * r2)) / 2 + 0.5) * h
    s = cv2.remap(s, mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT)
    s *= (1 - 0.28 * ((yy.astype(int) % 4) == 0))[..., None]
    s = s * 0.82 + cv2.GaussianBlur(s, (0, 0), 6) * 0.18
    s *= (1 - 0.35 * np.clip(r2 / 2, 0, 1))[..., None]
    s *= 0.96 + 0.04 * math.sin(t * 50)
    s += np.clip(0.18 - ((nx + 0.6) ** 2 + (ny + 0.7) ** 2) * 0.25, 0, 1)[..., None] * 70
    return np.clip(s, 0, 255).astype(np.uint8)

def inbox_ui(new_row=0.0, select=0.0):
    im = Image.new("RGB", (1000, 760), (212, 208, 200)); d = ImageDraw.Draw(im)
    for x in range(1000):
        c = (int(10 + 90 * x / 1000), int(36 + 110 * x / 1000), int(106 + 110 * x / 1000))
        d.line((x, 0, x, 40), fill=c)
    d.text((14, 8), "Inbox - Mail", font=F(UIB, 22), fill=WHITE)
    d.text((14, 50), "File   Edit   View   Tools   Message   Help", font=F(UI, 19), fill=(0, 0, 0))
    d.rectangle((8, 84, 992, 750), fill=WHITE, outline=(128, 128, 128))
    d.rectangle((8, 84, 992, 116), fill=(212, 208, 200))
    for x, lab in [(20, "From"), (300, "Subject"), (760, "Received")]: d.text((x, 88), lab, font=F(UI, 19), fill=(0, 0, 0))
    rows = [("Office Admin", "Meeting moved to 3pm", "03/05/2000"), ("Mum", "Sunday lunch?", "03/05/2000"),
            ("IT Helpdesk", "Password reminder", "02/05/2000"), ("Ahmed", "Photos from the trip", "01/05/2000"),
            ("Newsletter", "May offers", "30/04/2000"), ("Sarah", "Re: project files", "29/04/2000")]
    y0 = 122
    if new_row > 0:
        h = 38 * ease(new_row)
        if select > 0: d.rectangle((9, y0, 991, y0 + h), fill=(10, 36, 106))
        col = WHITE if select > 0 else (0, 0, 0)
        if h > 20:
            d.text((20, y0 + 6), "Sarah", font=F(UIB, 21), fill=col); d.text((300, y0 + 6), "ILOVEYOU", font=F(UIB, 21), fill=col)
            d.text((760, y0 + 6), "04/05/2000", font=F(UIB, 21), fill=col)
            d.text((262, y0 + 4), "@", font=F(UIB, 22), fill=(200, 40, 40) if not select else GOLD)
        y0 += h
    for a, b, c in rows:
        d.text((20, y0 + 6), a, font=F(UI, 21), fill=(0, 0, 0)); d.text((300, y0 + 6), b, font=F(UI, 21), fill=(0, 0, 0))
        d.text((760, y0 + 6), c, font=F(UI, 21), fill=(0, 0, 0)); y0 += 38
    return im

def email_ui(reveal=0.0, cursor=None, hover=0.0):
    im = Image.new("RGB", (1000, 760), (212, 208, 200)); d = ImageDraw.Draw(im)
    for x in range(1000):
        d.line((x, 0, x, 40), fill=(int(10 + 90 * x / 1000), int(36 + 110 * x / 1000), int(106 + 110 * x / 1000)))
    d.text((14, 8), "ILOVEYOU - Message", font=F(UIB, 22), fill=WHITE)
    d.rectangle((8, 52, 992, 200), fill=(212, 208, 200))
    for i, (k, v) in enumerate([("From:", "Sarah"), ("Date:", "Thursday, 4 May 2000"), ("Subject:", "ILOVEYOU")]):
        d.text((20, 60 + i * 34), k, font=F(UIB, 21), fill=(0, 0, 0)); d.text((140, 60 + i * 34), v, font=F(UI, 21), fill=(0, 0, 0))
    d.text((20, 162), "Attach:", font=F(UIB, 21), fill=(0, 0, 0))
    # attachment chip
    name = "LOVE-LETTER-FOR-YOU.TXT"
    bx = 140
    if hover: d.rectangle((bx - 4, 156, bx + 520 + 70 * reveal, 190), fill=(10, 36, 106))
    d.rectangle((bx, 160, bx + 22, 186), fill=WHITE, outline=(80, 80, 80))
    for k in range(4): d.line((bx + 4, 166 + k * 5, bx + 18, 166 + k * 5), fill=(90, 90, 90))
    col = WHITE if hover else (0, 0, 0)
    d.text((bx + 32, 162), name, font=F(UI, 21), fill=col)
    if reveal > 0:
        tw = d.textlength(name, font=F(UI, 21))
        ext = ".vbs"[: max(1, int(4 * ease(reveal)))]
        d.text((bx + 32 + tw, 162), ext, font=F(UIB, 21), fill=(255, 70, 70))
    d.rectangle((8, 208, 992, 750), fill=WHITE, outline=(128, 128, 128))
    d.text((24, 230), "kindly check the attached LOVELETTER coming from me.", font=F(UI, 23), fill=(0, 0, 0))
    if cursor:
        x, y = cursor
        d.polygon([(x, y), (x, y + 30), (x + 8, y + 23), (x + 14, y + 36), (x + 19, y + 34), (x + 13, y + 21), (x + 23, y + 21)], fill=WHITE, outline=(0, 0, 0))
    return im

OFFICE = None
def office_frame(t, screen, zoom, focus=(0.5, 0.48)):
    global OFFICE
    if OFFICE is None: OFFICE = office_bg()
    plate, (sx0, sy0, sx1, sy1) = OFFICE
    p = plate.copy()
    p[sy0:sy1, sx0:sx1] = crt(np.asarray(screen), sx1 - sx0, sy1 - sy0, t)
    # screen glow spill
    g = np.zeros_like(p, np.float32); g[sy0:sy1, sx0:sx1] = p[sy0:sy1, sx0:sx1]
    g = cv2.GaussianBlur(cv2.resize(g, (540, 960)), (0, 0), 30)
    p = np.clip(p + cv2.resize(g, (2160, 3840)) * 0.3, 0, 255).astype(np.uint8)
    Hb, Wb = p.shape[:2]
    fx, fy = focus[0] * Wb, focus[1] * Hb
    sc = (W / Wb) * zoom * 2  # zoom=0.5 shows the whole plate width
    M = np.float32([[sc, 0, W / 2 - fx * sc], [0, sc, H / 2 - fy * sc]])
    return cv2.warpAffine(p, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)

# ------------------------------------------------------------------ PHONE (modern lesson)
def phone_screen(t, warn):
    im = Image.new("RGB", (620, 1300), (246, 247, 250)); d = ImageDraw.Draw(im)
    d.text((40, 70), "9:41", font=F(POP, 30), fill=(20, 20, 20))
    d.text((40, 150), "< Inbox", font=F(POPM, 30), fill=(40, 110, 240))
    d.ellipse((40, 240, 130, 330), fill=(255, 180, 90)); d.text((70, 258), "A", font=F(POP, 44), fill=WHITE)
    d.text((150, 245), "Ali (friend)", font=F(POP, 34), fill=(20, 20, 20))
    d.text((150, 292), "Can you check this invoice?", font=F(POPM, 26), fill=(90, 90, 100))
    rounded(d, (40, 380, 580, 520), 22, fill=WHITE, outline=(220, 222, 228), width=3)
    rounded(d, (64, 404, 154, 494), 14, fill=(230, 60, 60)); d.text((76, 430), "PDF", font=F(POP, 30), fill=WHITE)
    d.text((176, 410), "Invoice_May.pdf", font=F(POP, 30), fill=(20, 20, 20))
    if warn > 0:
        tw = d.textlength("Invoice_May.pdf", font=F(POP, 30))
        d.text((176 + tw, 410), ".exe"[: max(1, int(4 * ease(warn)))], font=F(POP, 30), fill=(230, 30, 40))
    d.text((176, 458), "1.2 MB", font=F(POPM, 24), fill=(120, 120, 130))
    if warn > 0.5:
        a = ease((warn - 0.5) * 2)
        rounded(d, (40, 560, 580, 760), 22, fill=(255, int(235 + 10 * (1 - a)), int(235 + 10 * (1 - a))), outline=(230, 40, 50), width=4)
        d.text((70, 585), "! This is a PROGRAM,", font=F(POP, 36), fill=(200, 20, 30))
        d.text((70, 635), "  not a PDF.", font=F(POP, 36), fill=(200, 20, 30))
        d.text((70, 695), "Do not open it.", font=F(POPM, 30), fill=(60, 60, 70))
    return im

def phone_frame(t, warn):
    bg = np.zeros((H, W, 3), np.float32)
    yy, xx = np.mgrid[0:H, 0:W]
    bg += (np.exp(-(((xx - 540) / 700) ** 2 + ((yy - 900) / 900) ** 2)) * 38)[..., None] * np.array([0.6, 0.8, 1.0])
    r = np.random.default_rng(8)
    bok = np.zeros((H, W, 3), np.uint8)
    for _ in range(26):
        x, y, s = int(r.integers(0, W)), int(r.integers(0, H)), int(r.integers(30, 90))
        cv2.circle(bok, (x + int(20 * math.sin(t * 0.3 + x)), y), s, tuple(int(v) for v in r.integers(30, 90, 3)), -1, cv2.LINE_AA)
    bg += cv2.GaussianBlur(bok, (0, 0), 25)
    # phone body
    ph = Image.new("RGBA", (700, 1420), (0, 0, 0, 0)); d = ImageDraw.Draw(ph)
    rounded(d, (0, 0, 700, 1420), 90, fill=(18, 18, 22)); rounded(d, (8, 8, 692, 1412), 84, fill=(40, 40, 46))
    rounded(d, (24, 24, 676, 1396), 72, fill=(0, 0, 0))
    scr = phone_screen(t, warn).resize((620, 1340))
    mask = Image.new("L", (620, 1340), 0); ImageDraw.Draw(mask).rounded_rectangle((0, 0, 620, 1340), 60, fill=255)
    ph.paste(scr, (40, 40), mask)
    rounded(d, (270, 54, 430, 96), 21, fill=(0, 0, 0))
    pa = np.asarray(ph).astype(np.float32)
    # perspective drift = 3D tilt
    tilt = 0.06 * math.sin(t * 0.35) + 0.04
    sw, sh = 700, 1420
    src = np.float32([[0, 0], [sw, 0], [sw, sh], [0, sh]])
    cx, cy, s = 540, 900 - 5 * t, 0.96 + 0.012 * t
    dx = tilt * 300
    dst = np.float32([[cx - 330 * s + dx, cy - 690 * s], [cx + 330 * s - dx * 0.4, cy - 670 * s], [cx + 350 * s - dx * 0.4, cy + 690 * s], [cx - 350 * s + dx, cy + 670 * s]])
    M = cv2.getPerspectiveTransform(src, dst)
    warped = cv2.warpPerspective(pa, M, (W, H))
    al = warped[..., 3:4] / 255
    shadow = cv2.GaussianBlur(al, (0, 0), 40)
    shadow = shadow[..., None] if shadow.ndim == 2 else shadow
    bg = bg * (1 - 0.7 * shadow)
    out = bg * (1 - al) + warped[..., :3] * al
    return np.clip(out, 0, 255).astype(np.uint8)

# ------------------------------------------------------------------ GRADE / GRAIN / TEXT
VIG = None
def grade(a, warm=0.5):
    global VIG
    if VIG is None:
        yy, xx = np.mgrid[0:H, 0:W]
        VIG = (1 - 0.55 * np.clip(((xx - W / 2) / (W * 0.75)) ** 2 + ((yy - H / 2) / (H * 0.7)) ** 2, 0, 1))[..., None].astype(np.float32)
    f = a.astype(np.float32) / 255
    l = f.mean(axis=2, keepdims=True)
    teal = np.array([0.0, 0.05, 0.1], np.float32); orange = np.array([0.08, 0.03, -0.04], np.float32)
    f = f + teal * (1 - l) * 0.6 + orange * l * warm
    f = f * VIG
    f = np.clip(f, 0, 1) ** 1.05
    return (f * 255).astype(np.uint8)

GRAIN = [np.random.default_rng(i).normal(0, 9, (H // 2, W // 2, 1)).astype(np.float32) for i in range(8)]
def grain(a, i):
    g = cv2.resize(GRAIN[i % 8], (W, H))[..., None]
    return np.clip(a.astype(np.float32) + g, 0, 255).astype(np.uint8)

def stroke_text(d, xy, s, font, fill, sw=8, anchor="la"):
    d.text(xy, s, font=font, fill=fill, stroke_width=sw, stroke_fill=(0, 0, 0), anchor=anchor)

HILITE = {"ILOVEYOU": GOLD, "LOVE": GOLD, "SAFE": GOLD, "VBS.": (255, 80, 80), "PROGRAM.": (255, 80, 80),
          "BILLIONS": GOLD, "MILLIONS": GOLD, "EXTENSIONS.": GOLD, "FIRST.": GOLD, "E": GOLD}
def chunks(text, n=5):
    w = text.replace("Dot", "dot").split(); out = []
    while w: out.append(w[:n]); w = w[n:]
    return out
CAPFIX = {"two thousand.": "2000.", "three word": "3-word", "dot T X T.": ".TXT", "Dot V B S.": ".VBS.", "dot P D F dot E X E.": ".PDF.EXE",
          "I love you.": "I LOVE YOU."}
def caption(d, sc, tl):
    for (st, du), text in zip(LINES[sc], TEXT[sc]):
        if st - 0.05 <= tl <= st + du + 0.15:
            for k, v in CAPFIX.items(): text = text.replace(k, v)
            ch = chunks(text, 4)
            i = min(len(ch) - 1, int((tl - st) / du * len(ch)))
            words = ch[i]
            f = F(POP, 72)
            line = " ".join(words).upper()
            tw = d.textlength(line, font=f)
            if tw > 960: f = F(POP, int(72 * 960 / tw))
            x = (W - d.textlength(line, font=f)) / 2; y = 1560
            for wd in words:
                u = wd.upper()
                col = HILITE.get(u.strip(",?"), WHITE)
                stroke_text(d, (x, y), u, f, col, 9)
                x += d.textlength(u + " ", font=f)
            return

def label(d, sc):
    rounded(d, (40, 60, 330, 122), 10, fill=RED)
    d.text((58, 62), "CASE FILE #1", font=F(ANTON, 46), fill=WHITE)
    d.text((350, 70), "ILOVEYOU  ·  2000", font=F(ANTON, 40), fill=(235, 235, 235), stroke_width=3, stroke_fill=(0, 0, 0))
    if sc in (1, 2, 3):
        d.text((W - 40, 140), "DRAMATIZATION", font=F(POPM, 26), fill=(220, 220, 220), anchor="ra", stroke_width=2, stroke_fill=(0, 0, 0))
    if sc == 5:
        d.text((W - 40, 140), "ILLUSTRATION", font=F(POPM, 26), fill=(220, 220, 220), anchor="ra", stroke_width=2, stroke_fill=(0, 0, 0))

def headline_card(txt, sub):
    im = Image.new("RGBA", (900, 330), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rectangle((0, 0, 900, 330), fill=(236, 230, 214))
    d.text((30, 18), "WORLD NEWS  ·  5 MAY 2000", font=F(SERIF, 30), fill=(80, 70, 60))
    d.line((30, 60, 870, 60), fill=(60, 50, 40), width=3)
    d.text((30, 72), txt, font=F(SERIF, 78), fill=(15, 12, 10))
    d.text((30, 250), sub, font=F(SERIF, 34), fill=(60, 50, 40))
    a = np.asarray(im).astype(np.float32)
    n = np.random.default_rng(len(txt)).normal(0, 10, a.shape[:2])[..., None]
    a[..., :3] = np.clip(a[..., :3] + n, 0, 255)
    return Image.fromarray(a.astype(np.uint8))
HEADS = None

def paste_rot(base, card, cx, cy, ang, alpha=1.0):
    c = card.rotate(ang, expand=True, resample=Image.BICUBIC)
    if alpha < 1:
        a = c.split()[3].point(lambda v: int(v * alpha)); c.putalpha(a)
    base.paste(c, (int(cx - c.width / 2), int(cy - c.height / 2)), c)

def big_center(d, lines_, y, size, cols, sw=12, gap=0.96):
    for k, s in enumerate(lines_):
        f = F(ANTON, size)
        d.text((W / 2, y), s, font=f, fill=cols[k % len(cols)], anchor="ma", stroke_width=sw, stroke_fill=(0, 0, 0))
        y += int(size * gap)

# ------------------------------------------------------------------ SCENES
def scene(sc, tl, gi):
    global HEADS
    cue = [c for c, _ in LINES[sc]]
    if sc == 0:
        base = grade(city_frame(tl, speed=150), 0.6)
    elif sc == 1:
        z = 0.52 + 0.33 * inout(tl / 3.6) + 0.04 * tl / DURS[1]
        nr = clamp((tl - cue[1] + 0.25) / 0.4); sel = 1.0 if tl > cue[1] + 1.0 else 0.0
        base = grade(office_frame(tl, inbox_ui(nr, sel), z, (0.5, 0.47 - 0.02 * inout(tl / 3.6))), 0.3)
    elif sc == 2:
        rev = clamp((tl - cue[1] - 0.9) / 0.6)
        t0 = tl / max(0.1, cue[1])
        cur = (int(700 - 520 * ease(t0)), int(500 - 330 * ease(t0)))
        hov = 1.0 if t0 > 0.95 else 0.0
        z = 0.95 + 0.25 * inout((tl - cue[1]) / 1.4) + 0.02 * tl
        fy = 0.43 - 0.06 * inout((tl - cue[1]) / 1.4)
        fx = 0.5 - 0.08 * inout((tl - cue[1]) / 1.4)
        base = grade(office_frame(tl + 9, email_ui(rev, cur, hov), z, (fx, fy)), 0.3)
    elif sc == 3:
        lon0 = 120 - 190 * inout(tl / DURS[3]) if tl > 0 else 120
        base = grade(globe_frame(tl, lon0, 22 - 6 * tl / DURS[3]), 0.2)
    elif sc == 4:
        base = grade(city_frame(tl + 30, speed=40, yawv=-0.01, desat=0.85), 0.2)
        b = base.astype(np.float32); b[..., 0] *= 1.15; b *= 0.55
        base = np.clip(b, 0, 255).astype(np.uint8)
    elif sc == 5:
        base = grade(phone_frame(tl, clamp((tl - 1.2) / 0.8)), 0.3)
    else:
        base = grade(city_frame(tl + 12, speed=160, yawv=0.03), 0.7)
    im = Image.fromarray(base)
    d = ImageDraw.Draw(im)
    if sc == 0 and tl < 1.8:
        # COVER: huge, readable in the Instagram grid (safe area y 240-1680)
        rounded(d, (W / 2 - 230, 330, W / 2 + 230, 410), 14, fill=RED)
        d.text((W / 2, 334), "CASE FILE #1", font=F(ANTON, 62), fill=WHITE, anchor="ma")
        big_center(d, ["3 WORDS", "CRASHED", "THE WORLD"], 470, 230, [WHITE, GOLD, WHITE], 14)
        d.text((W / 2, 1210), "ILOVEYOU · MAY 2000", font=F(ANTON, 70), fill=(255, 90, 90), anchor="ma", stroke_width=6, stroke_fill=(0, 0, 0))
    else:
        label(d, sc)
        if sc == 0:
            a = ease((tl - 1.8) / 0.5)
            big_center(d, ["MAY 2000"], int(560 - 40 * a), 200, [WHITE], 12)
        if sc == 1 and tl < 2.6:
            d.text((W / 2, 300), "4 MAY 2000 · 9:14 AM", font=F(ANTON, 64), fill=WHITE, anchor="ma", stroke_width=6, stroke_fill=(0, 0, 0))
        if sc == 2 and tl > cue[1] + 1.2:
            a = ease((tl - cue[1] - 1.2) / 0.35)
            y = int(1310 + 60 * (1 - a))
            rounded(d, (110, y, 970, y + 200), 20, fill=(20, 4, 6), outline=(255, 60, 60), width=5)
            d.text((W / 2, y + 18), "HIDDEN ENDING: .VBS", font=F(ANTON, 86), fill=(255, 80, 80), anchor="ma")
            d.text((W / 2, y + 124), "a program, not a letter", font=F(POPM, 44), fill=WHITE, anchor="ma")
        if sc == 3:
            if tl < cue[1]:
                d.text((W / 2, 1290), "EMAILS ITSELF TO EVERY CONTACT", font=F(ANTON, 60), fill=(255, 110, 100), anchor="ma", stroke_width=5, stroke_fill=(0, 0, 0))
            elif tl < cue[2]:
                # files being overwritten
                n = int(clamp((tl - cue[1]) / 1.6) * 12)
                for k in range(12):
                    x = 120 + (k % 6) * 145; y = 1240 + (k // 6) * 140
                    bad = k < n
                    rounded(d, (x, y, x + 120, y + 120), 12, fill=(70, 10, 14) if bad else (40, 60, 90), outline=(255, 70, 70) if bad else (120, 150, 200), width=3)
                    d.text((x + 60, y + 22), ("JPG" if k % 2 == 0 else "MP3"), font=F(ANTON, 38), fill=WHITE, anchor="ma")
                    if bad: d.text((x + 60, y + 66), "GONE", font=F(ANTON, 32), fill=(255, 90, 90), anchor="ma")
            else:
                if HEADS is None:
                    HEADS = [headline_card("'LOVE BUG' HITS", "Virus spreads through e-mail worldwide"),
                             headline_card("E-MAIL SWITCHED OFF", "Offices shut systems to stop the worm"),
                             headline_card("'DON'T OPEN IT'", "Experts warn: delete ILOVEYOU messages")]
                for k, card in enumerate(HEADS):
                    ts = cue[2] + 0.15 + k * 1.55
                    a = ease((tl - ts) / 0.4)
                    out = ease((tl - ts - 1.45) / 0.35) if k < 2 else 0
                    if a <= 0 or out >= 1: continue
                    x = 540 + (1 - a) * 1000 - out * 1100; y = 1270
                    paste_rot(im, card, x, y, [-3, 2, -2][k], 1.0)
                d = ImageDraw.Draw(im)
        if sc == 4:
            if tl < cue[1]:
                a = ease(tl / 0.5)
                d.text((W / 2, 520), "ESTIMATED DAMAGE", font=F(ANTON, 70), fill=(220, 220, 220), anchor="ma", stroke_width=5, stroke_fill=(0, 0, 0))
                big_center(d, ["$ BILLIONS"], int(640 + 40 * (1 - a)), 210, [GOLD], 12)
            else:
                k = tl - cue[1]
                st = Image.new("RGBA", (860, 240), (0, 0, 0, 0)); sd = ImageDraw.Draw(st)
                sd.rounded_rectangle((6, 6, 854, 234), 18, outline=RED, width=14)
                sd.text((430, 18), "THE MISTAKE", font=F(ANTON, 170), fill=RED, anchor="ma")
                s = 1 + 1.2 * (1 - ease(k / 0.25))
                st = st.resize((int(860 * s), int(240 * s)))
                paste_rot(im, st, 540, 560, -7)
                d = ImageDraw.Draw(im)
                for j, (s1) in enumerate(["1. TRUSTED THE SENDER", "2. COULDN'T SEE THE FILE TYPE"]):
                    a = ease((k - 0.8 - j * 1.2) / 0.4)
                    if a > 0:
                        d.text((int(80 - 60 * (1 - a)), 820 + j * 130), s1, font=F(ANTON, 76), fill=WHITE, stroke_width=6, stroke_fill=(0, 0, 0))
        if sc == 5 and tl > cue[1]:
            for j, s1 in enumerate(["✓ SHOW FILE EXTENSIONS", "✓ ASK THE SENDER FIRST"]):
                a = ease((tl - cue[1] - j * 1.6) / 0.4)
                if a <= 0: continue
                y = 1000 + j * 150; x = int(60 + (1 - a) * -900)
                rounded(d, (x, y, x + 960, y + 120), 20, fill=(10, 120, 70))
                d.text((x + 30, y + 14), s1.replace("✓", "+"), font=F(ANTON, 80), fill=WHITE)
        if sc == 6:
            a = ease(tl / 0.5)
            big_center(d, ["FOLLOW"], int(420 + 40 * (1 - a)), 230, [WHITE], 14)
            d.text((W / 2, 690), "for Case File #2", font=F(POP, 60), fill=WHITE, anchor="ma", stroke_width=6, stroke_fill=(0, 0, 0))
            b = ease((tl - 1.6) / 0.4)
            if b > 0:
                rounded(d, (130, 880, 950, 1100), 40, fill=GOLD)
                d.text((W / 2, 902), "COMMENT \"SAFE\"", font=F(ANTON, 120), fill=(10, 10, 10), anchor="ma")
                d.text((W / 2, 1130), "free safety checklist", font=F(POP, 56), fill=WHITE, anchor="ma", stroke_width=6, stroke_fill=(0, 0, 0))
        if not (sc == 6):
            caption(d, sc, tl)
    a = np.asarray(im)
    # scene-start transition: quick zoom-in + flash
    if sc > 0 and tl < 0.2:
        k = 1 - tl / 0.2
        M = cv2.getRotationMatrix2D((W / 2, H / 2), 0, 1 + 0.08 * k)
        a = cv2.warpAffine(a, M, (W, H), borderMode=cv2.BORDER_REFLECT)
        a = np.clip(a.astype(np.float32) + 90 * k, 0, 255).astype(np.uint8)
    return grain(a, gi)

def main():
    if STILLS:
        os.makedirs("stills", exist_ok=True)
        for sc, tl in [(0, 0.8), (0, 3.0), (1, 1.0), (1, 4.8), (2, 2.0), (2, 7.5), (3, 2.0), (3, 5.0), (3, 9.5), (4, 1.5), (4, 5.5), (5, 3.0), (5, 8.5), (6, 3.0)]:
            if ONLY and str(sc) not in ONLY.split(","): continue
            Image.fromarray(scene(sc, tl, 0)).save(f"stills/s{sc}_{tl}.jpg", quality=88)
        return
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "veryfast", "-b:v", "5M", "-maxrate", "6M", "-bufsize", "10M", "-pix_fmt", "yuv420p", "video.mp4"], stdin=subprocess.PIPE)
    gi = 0
    for sc, du in enumerate(DURS):
        n = int(round(du * FPS))
        for i in range(n):
            p.stdin.write(scene(sc, i / FPS, gi).tobytes()); gi += 1
        print("scene", sc, "done", flush=True)
    p.stdin.close(); p.wait()

if __name__ == "__main__":
    main()
