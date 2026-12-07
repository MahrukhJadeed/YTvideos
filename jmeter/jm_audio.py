"""Soft music + transition whooshes for JMeter lessons. Run in the build folder (reads timing.json)."""
import json, numpy as np, soundfile as sf, sys
SR = 44100; T = json.load(open("timing.json")); INTRO = float(sys.argv[1]) if len(sys.argv) > 1 else 0.0
total = INTRO + sum(T["durs"]); N = int(total * SR); rng = np.random.default_rng(3)
sfx = np.zeros(N + SR, dtype=np.float32)
def add(sig, at): i = int(at * SR); sfx[i:i + len(sig)] += sig[: len(sfx) - i]
def whoosh():
    n = int(0.45 * SR); t = np.arange(n) / SR
    s = np.convolve(rng.standard_normal(n), np.ones(30) / 30, mode="same"); return (s * np.sin(np.pi * t / 0.45) ** 2 * 0.35).astype(np.float32)
def pop_():
    n = int(0.12 * SR); t = np.arange(n) / SR; return (np.sin(2 * np.pi * (700 + 900 * t / 0.12) * t) * np.exp(-t * 30) * 0.10).astype(np.float32)
st = INTRO
for i, d in enumerate(T["durs"]):
    if i > 0: add(whoosh(), st - 0.15)
    add(pop_(), st + 0.35); st += d
sf.write("sfx.wav", sfx[:N], SR)
t = np.arange(N) / SR; beat = 60 / 84
chords = [(220, 261.6, 329.6), (174.6, 220, 261.6), (196, 246.9, 293.7), (164.8, 207.7, 246.9)]
idx = (t / (beat * 8)).astype(int) % 4
pad = np.zeros(N, dtype=np.float32)
for k, ch in enumerate(chords):
    m = idx == k
    for f in ch: pad[m] += (np.sin(2 * np.pi * f * t[m]) * 0.035).astype(np.float32)
ph = np.mod(t, beat)
kick = np.sin(2 * np.pi * (50 + 60 * np.exp(-ph * 30)) * ph) * np.exp(-ph * 9) * 0.22
hat = np.convolve(rng.standard_normal(N), [1, -1], mode="same") * np.exp(-np.mod(t + beat / 2, beat) * 70) * 0.025
mus = (pad + kick + hat).astype(np.float32)
fade = np.minimum(1, np.minimum(t / 1.5, (total - t) / 3.0))
sf.write("music.wav", (mus * fade).astype(np.float32), SR)
