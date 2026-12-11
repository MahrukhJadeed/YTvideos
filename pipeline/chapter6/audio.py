import json, numpy as np, soundfile as sf
SR = 44100
T = json.load(open("timing.json"))
INTRO = 0.4
total = INTRO + sum(T["durs"])
N = int(total * SR)
rng = np.random.default_rng(5)
sfx = np.zeros(N + SR, dtype=np.float32)
def add(sig, at):
    i = int(at * SR); sfx[i:i + len(sig)] += sig[: len(sfx) - i]
def whoosh():
    n = int(0.4 * SR); t = np.arange(n) / SR
    s = np.convolve(rng.standard_normal(n), np.ones(25) / 25, mode="same")
    return (s * np.sin(np.pi * t / 0.4) ** 2 * 0.45).astype(np.float32)
def blip(f=1200, dur=0.09, v=0.14):
    n = int(dur * SR); t = np.arange(n) / SR
    return (np.sign(np.sin(2 * np.pi * f * t)) * np.exp(-t * 35) * v).astype(np.float32)
def alarm():
    out = []
    for k in range(3):
        n = int(0.16 * SR); t = np.arange(n) / SR
        out.append(np.sin(2 * np.pi * (880 if k % 2 == 0 else 660) * t) * 0.16 * np.minimum(1, (0.16 - t) * 40))
        out.append(np.zeros(int(0.05 * SR)))
    return np.concatenate(out).astype(np.float32)
def thud():
    n = int(0.5 * SR); t = np.arange(n) / SR
    s = np.sin(2 * np.pi * (90 * np.exp(-t * 6) + 40) * t) * np.exp(-t * 7) * 0.7
    s += np.convolve(rng.standard_normal(n), np.ones(8) / 8, mode="same") * np.exp(-t * 25) * 0.35
    return s.astype(np.float32)
start = INTRO
for i, (d, cues) in enumerate(zip(T["durs"], T["cues"])):
    if i > 0: add(whoosh(), start - 0.12)
    for j, c in enumerate(cues): add(blip(900 + 150 * j), start + c + 0.04)
    if i == 0: add(thud(), start + cues[1] + 0.2); add(alarm(), start + cues[1] + 2.3)
    if i == 1: add(thud(), start + cues[0] + 1.6)
    if i == 3: add(thud(), start + cues[1] + 1.0)
    if i == 99:
        add(thud(), start + cues[4] + 0.7)
        n = int(0.5 * SR); tt = np.arange(n) / SR
        ding = (np.sin(2*np.pi*1318*tt) + 0.5*np.sin(2*np.pi*1975*tt)) * np.exp(-tt * 8) * 0.18
        add(ding.astype(np.float32), start + cues[2])
        vb = (np.sign(np.sin(2*np.pi*150*tt[:int(0.5*SR)])) * 0.05 * (np.sin(2*np.pi*8*tt) > 0)).astype(np.float32)
        add(vb, start + cues[2])
    if i == 5:
        n = int(0.5 * SR); tt = np.arange(n) / SR
        ding = (np.sin(2*np.pi*1318*tt) + 0.5*np.sin(2*np.pi*1975*tt)) * np.exp(-tt * 8) * 0.18
        add(ding.astype(np.float32), start + cues[0] + 1.0)
    start += d
sf.write("sfx.wav", sfx[:N], SR)
# music: dark synth pulse
t = np.arange(N) / SR
bpm = 100; beat = 60 / bpm
ph = np.mod(t, beat / 2)
bass = np.sin(2 * np.pi * 55 * t) * np.exp(-ph * 9) * 0.35
pad = (np.sin(2 * np.pi * 110 * t) + 0.7 * np.sin(2 * np.pi * 130.81 * t) + 0.6 * np.sin(2 * np.pi * 164.81 * t)) * 0.06 * (0.7 + 0.3 * np.sin(2 * np.pi * 0.2 * t))
tick = np.convolve(rng.standard_normal(N), [1, -1], mode="same") * np.exp(-np.mod(t, beat) * 60) * 0.05
mus = (bass + pad + tick).astype(np.float32)
fade = np.minimum(1, np.minimum(t / 1.0, (total - t) / 2.0))
sf.write("music.wav", (mus * fade).astype(np.float32), SR)
