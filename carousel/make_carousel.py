"""Instagram carousel generator (MI, Dec 14): 1080x1350 slides from a JSON spec, rendered with HTML + Playwright.
Usage: python3 make_carousel.py spec.json out_dir
Spec: {"id": "...", "cover": {"kicker", "big", "sub", "img"}, "slides": [{"n", "title", "says", "sign", "do", "color"}],
       "cta": {"title", "line1", "line2", "img"}}
Optional: "style": "dark" (default) | "light" (clean white post2all-like look), "keyword": "SAFE" (comment word on the
last slide), tip slides {"n", "title", "prompt", "use"} instead of scam slides, "|" in cover big = line break.
Rules: huge readable words (cover title >= 150 px), 1 idea per slide, last slide = follow + comment KEYWORD CTA."""
import json, os, sys, html
from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
CSS = """
*{box-sizing:border-box} body{margin:0;width:1080px;height:1350px;font-family:Poppins,Arial,sans-serif;color:#fff;
background:radial-gradient(circle at 20% 10%,#2b1d5c 0,#0b0f1d 55%) ,#0b0f1d;overflow:hidden;position:relative}
.brand{position:absolute;top:44px;left:56px;display:flex;align-items:center;gap:12px;font-weight:800;font-size:40px}
.brand img{width:62px}.brand b{color:#34ff8c}
.page{position:absolute;top:52px;right:56px;font:700 30px 'DejaVu Sans Mono',monospace;color:#94a3b8}
.kicker{position:absolute;top:170px;left:0;right:0;text-align:center}
.kicker span{display:inline-block;background:#dc2626;border:4px solid #fff;border-radius:60px;padding:10px 34px;font-weight:800;font-size:44px}
.big{position:absolute;top:270px;left:40px;right:40px;text-align:center;font-weight:900;font-size:190px;line-height:1;
color:#fbbf24;-webkit-text-stroke:10px #000;paint-order:stroke fill;text-shadow:0 12px 0 rgba(0,0,0,.35)}
.sub{position:absolute;top:470px;left:60px;right:60px;text-align:center;font-weight:800;font-size:64px;line-height:1.15}
.chars{position:absolute;bottom:130px;left:184px;width:712px}
.swipe{position:absolute;bottom:56px;left:0;right:0;text-align:center;font-weight:800;font-size:42px;color:#34ff8c}
.num{position:absolute;top:150px;left:56px;width:150px;height:150px;border-radius:40px;display:flex;align-items:center;justify-content:center;
font-weight:900;font-size:96px;color:#0b0f1d}
.title{position:absolute;top:150px;left:236px;right:50px;font-weight:900;font-size:76px;line-height:1.05}
.says{position:absolute;top:400px;left:56px;right:56px;background:#eef1f6;color:#14161f;border-radius:34px;padding:30px 36px;
font-weight:700;font-size:50px;line-height:1.3}
.says small{display:block;font-size:28px;color:#64748b;font-weight:600;margin-bottom:6px}
.row{position:absolute;left:56px;right:56px;border-radius:30px;padding:28px 34px;font-size:48px;line-height:1.3;font-weight:600}
.row b{display:block;font-size:32px;letter-spacing:2px;margin-bottom:6px}
.sign{top:740px;background:#3b0d16;border:4px solid #f43f5e}.sign b{color:#fb7185}
.do{top:990px;background:#0d2e1d;border:4px solid #34ff8c}.do b{color:#34ff8c}
.ctat{position:absolute;top:170px;left:50px;right:50px;text-align:center;font-weight:900;font-size:110px;line-height:1.02;
color:#fbbf24;-webkit-text-stroke:8px #000;paint-order:stroke fill}
.step{position:absolute;left:80px;right:80px;background:#141b2e;border:4px solid #34ff8c;border-radius:34px;padding:24px 30px;
font-size:50px;font-weight:800;text-align:center}
.tipcard{position:absolute;top:380px;left:56px;right:56px;background:#eef1f6;color:#14161f;border-radius:30px;padding:30px 34px;
font:600 44px/1.42 'DejaVu Sans Mono',monospace}
.tipcard small{display:block;font:700 28px Poppins,Arial,sans-serif;color:#64748b;margin-bottom:10px;letter-spacing:2px}
.use{position:absolute;left:56px;right:56px;bottom:150px;border-radius:30px;padding:24px 32px;font-size:44px;font-weight:700;
background:#0d2e1d;border:4px solid #34ff8c}.use b{display:block;font-size:30px;letter-spacing:2px;color:#34ff8c}
body.light{background:#f8fafc;color:#0f172a}
.light .brand b{color:#16a34a}.light .page{color:#64748b}
.light .kicker span{background:#0f172a;border:none;color:#fff}
.light .big{color:#2563eb;-webkit-text-stroke:0;text-shadow:none;letter-spacing:-6px;font-size:170px}
.light .sub,.light .title{color:#0f172a}
.light .swipe{color:#2563eb}
.light .tipcard{background:#fff;border:3px solid #cbd5e1}
.light .use{background:#eff6ff;border-color:#2563eb;color:#0f172a}.light .use b{color:#2563eb}
.light .ctat{color:#2563eb;-webkit-text-stroke:0}
.light .step{background:#fff;border-color:#2563eb;color:#0f172a}
.light .says{background:#fff;border:3px solid #cbd5e1}
.light .sub span{color:#15803d !important}
"""

def esc(s): return html.escape(s)

def page(body, n, total, style="dark"):
    logo = os.path.join(HERE, "..", "freebies", "logo.png")
    return f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body class="{style}">
<div class="brand"><img src="file://{os.path.abspath(logo)}">Cy<b>Rukh</b></div><div class="page">{n}/{total}</div>{body}</body></html>"""

def build(spec, out):
    os.makedirs(out, exist_ok=True)
    total = len(spec["slides"]) + 2
    pages = []
    c = spec["cover"]
    img = os.path.abspath(os.path.join(HERE, c.get("img", "sara_worry.png")))
    pages.append(f"""<div class="kicker"><span>{esc(c['kicker'])}</span></div><div class="big">{esc(c['big']).replace('|', '<br>')}</div>
<div class="sub">{esc(c['sub'])}</div><img class="chars" src="file://{img}"><div class="swipe">SWIPE &rarr; and SAVE this</div>""")
    for s in spec["slides"]:
        col = s.get("color", "#fbbf24")
        if "prompt" in s:
            pages.append(f"""<div class="num" style="background:{col}">{s['n']}</div><div class="title">{esc(s['title'])}</div>
<div class="tipcard"><small>COPY THIS PROMPT</small>{esc(s['prompt'])}</div><div class="use"><b>&#10003; USE IT FOR</b>{esc(s['use'])}</div>
<div class="swipe" style="color:#94a3b8;font-size:34px">SAVE this &middot; send it to a friend in cyber</div>""")
            continue
        pages.append(f"""<div class="num" style="background:{col}">{s['n']}</div><div class="title">{esc(s['title'])}</div>
<div class="says"><small>The message / call says:</small>{esc(s['says'])}</div>
<div class="row sign"><b>&#9888; THE SIGN</b>{esc(s['sign'])}</div><div class="row do"><b>&#10003; WHAT TO DO</b>{esc(s['do'])}</div>
<div class="swipe" style="color:#94a3b8;font-size:34px">SAVE this &middot; send it to your family</div>""")
    t = spec["cta"]; img = os.path.abspath(os.path.join(HERE, t.get("img", "sara_smile.png")))
    pages.append(f"""<div class="ctat">{esc(t['title'])}</div>
<div class="step" style="top:520px">1 · FOLLOW @m.cyrukh</div><div class="step" style="top:660px">2 · COMMENT &ldquo;{esc(spec.get('keyword', 'SAFE'))}&rdquo;</div>
<div class="sub" style="top:800px;font-size:46px">{esc(t['line1'])}<br><span style="color:#34ff8c">{esc(t['line2'])}</span></div>
<img class="chars" src="file://{img}" style="bottom:10px;width:520px;left:280px">""")
    files = []
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1080, "height": 1350})
        for i, body in enumerate(pages):
            tmp = os.path.join(out, "_slide.html"); open(tmp, "w").write(page(body, i + 1, total, spec.get("style", "dark")))
            pg.goto("file://" + os.path.abspath(tmp)); pg.wait_for_timeout(200)
            f = os.path.join(out, f"{spec['id']}-{i + 1:02d}.jpg"); pg.screenshot(path=f, type="jpeg", quality=90); files.append(f)
        b.close()
    os.remove(os.path.join(out, "_slide.html"))
    return files

if __name__ == "__main__":
    print("\n".join(build(json.load(open(sys.argv[1])), sys.argv[2])))
