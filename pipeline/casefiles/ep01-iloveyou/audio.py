"""Cinematic sound bed for Case Files: dark drone pad, sub 'braam' hits on scene cuts,
whooshes, CRT hum + mouse clicks + mail ding, glitch on the .vbs reveal, pulse while it spreads, stamp hit."""
import json, numpy as np, soundfile as sf
SR = 44100
T = json.load(open("timing.json")); D = T["durs"]; C = T["cues"]
total = sum(D); N = int(total * SR)
S = np.cumsum([0] + D[:-1])
rng = np.random.default_rng(3)
sfx = np.zeros(N + SR * 3, np.float32)
def add(sig, at, v=1.0):
    i = int(at * SR)
    if i < 0: sig = sig[-i:]; i = 0
    sfx[i:i + len(sig)] += (sig * v)[: len(sfx) - i]
def tt(d): return np.arange(int(d * SR)) / SR
def braam(d=2.2):
    t = tt(d); f = 41
    s = sum(np.sin(2 * np.pi * f * h * t + h) / h for h in (1, 2, 3, 4.01, 6))
    return (np.tanh(s * 1.6) * np.exp(-t * 1.6) * np.minimum(1, t * 40) * 0.55).astype(np.float32)
def whoosh(d=0.7):
    t = tt(d); n = rng.standard_normal(len(t))
    k = np.ones(30) / 30; s = np.convolve(n, k, "same")
    return (s * np.sin(np.pi * t / d) ** 3 * 0.9).astype(np.float32)
def click():
    t = tt(0.03); return (rng.standard_normal(len(t)) * np.exp(-t * 400) * 0.35).astype(np.float32)
def ding():
    t = tt(0.9); return ((np.sin(2 * np.pi * 988 * t) + 0.6 * np.sin(2 * np.pi * 1318 * t)) * np.exp(-t * 5) * 0.16).astype(np.float32)
def glitch(d=0.6):
    t = tt(d); s = np.sign(np.sin(2 * np.pi * (200 + 1800 * rng.random(len(t)) * (np.sin(t * 90) > 0)) * t))
    return (s * (np.sin(t * 70) > 0) * 0.12 * np.exp(-t * 3)).astype(np.float32)
def thud():
    t = tt(0.8); return (np.sin(2 * np.pi * (70 * np.exp(-t * 5) + 35) * t) * np.exp(-t * 5) * 0.9).astype(np.float32)
def riser(d=1.2):
    t = tt(d); return (np.sin(2 * np.pi * (200 + 900 * (t / d) ** 2) * t) * (t / d) ** 2 * 0.06 + np.convolve(rng.standard_normal(len(t)), np.ones(8) / 8, "same") * (t / d) ** 3 * 0.25).astype(np.float32)
for i, s in enumerate(S):
    if i > 0: add(whoosh(), s - 0.45, 0.7); add(braam(), s, 0.8 if i in (1, 3, 4) else 0.45)
add(braam(3.0), 0.0, 1.0)
# scene 1: office - hum, typing-ish clicks, ding on new mail, mouse clicks
hum = np.sin(2 * np.pi * 60 * tt(D[1] + D[2])) * 0.025 + np.sin(2 * np.pi * 15734 * tt(D[1] + D[2])) * 0.004
add(hum.astype(np.float32), S[1])
add(ding(), S[1] + C[1][1] - 0.1)
add(click(), S[1] + C[1][1] + 0.9); add(click(), S[1] + C[1][1] + 1.0)
add(click(), S[2] + C[2][1] - 0.4); add(click(), S[2] + C[2][1] - 0.3)
add(riser(1.0), S[2] + C[2][1] - 0.2); add(glitch(), S[2] + C[2][1] + 0.9); add(thud(), S[2] + C[2][1] + 1.2, 0.8)
# scene 3: spreading pulses
for k in range(int(D[3] / 0.5)):
    add((np.sin(2 * np.pi * 120 * tt(0.12)) * np.exp(-tt(0.12) * 30) * 0.25).astype(np.float32), S[3] + 0.3 + k * 0.5)
for k in range(3): add(whoosh(0.5), S[3] + C[3][2] + 0.1 + k * 1.55, 0.5)
# scene 4: stamp
add(thud(), S[4] + C[4][1] + 0.02, 1.2)
# scene 5: warning blip
add(glitch(0.3), S[5] + 1.3, 0.8)
for k in range(2): add(click(), S[5] + C[5][1] + k * 1.6)
sf.write("sfx.wav", sfx[:N], SR)
# music: dark pad + slow pulse, tension rising in scene 3
t = np.arange(N) / SR
pad = sum(np.sin(2 * np.pi * f * t + p) * a for f, p, a in [(55, 0, 0.16), (82.4, 1, 0.08), (110, 2, 0.06), (130.8, 3, 0.05), (164.8, 1.5, 0.03)])
pad *= 0.7 + 0.3 * np.sin(2 * np.pi * 0.11 * t)
beat = 60 / 84
tension = np.clip((t - S[3]) / D[3], 0, 1) * (t < S[4])
pulse = np.sin(2 * np.pi * 49 * t) * np.exp(-np.mod(t, beat) * 7) * (0.18 + 0.25 * tension)
tick = np.convolve(rng.standard_normal(N), [1, -1], "same") * np.exp(-np.mod(t + beat / 2, beat / 2) * 80) * 0.03 * (t > S[1])
mus = pad + pulse + tick
fade = np.minimum(1, np.minimum(t / 0.6, (total - t) / 1.8))
sf.write("music.wav", (mus * fade).astype(np.float32), SR)
print("ok", total)
