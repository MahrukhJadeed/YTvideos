"""Sound design + mix for Human Firewall Ep1. Needs voices/<KEY>.mp3 (ElevenLabs) -> mix.m4a"""
import json, os, subprocess, numpy as np, soundfile as sf
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE)
SR = 44100
TL = json.load(open("timeline.json")); T = TL["total"]; N = int(T * SR)
rng = np.random.default_rng(7)
def noise(n): return rng.standard_normal(n).astype(np.float32)
def lp(x, k): return np.convolve(x, np.ones(k) / k, mode="same").astype(np.float32)
bed = np.zeros(N + SR, np.float32); fx = np.zeros(N + SR, np.float32)
def add(buf, sig, at, g=1.0):
    i = int(at * SR); j = min(len(buf), i + len(sig)); buf[i:j] += sig[: j - i] * g
t = np.arange(N) / SR
# music bed: low drone + slow minor pad + sub pulse, swelling with tension
drone = 0.10 * np.sin(2 * np.pi * 43.65 * t) + 0.05 * np.sin(2 * np.pi * 87.3 * t + 0.3 * np.sin(2 * np.pi * 0.1 * t))
pad = sum(0.025 * np.sin(2 * np.pi * f * t + k) for k, f in enumerate([174.6, 207.7, 261.6, 311.1]))
pad *= 0.6 + 0.4 * np.sin(2 * np.pi * 0.07 * t)
tension = np.clip((t - 15) / 20, 0, 1) * (t < 39.5) + (t >= 39.5) * 0.5
pulse = np.sin(2 * np.pi * 55 * t) * np.exp(-np.mod(t, 0.75) * 7) * 0.18 * tension
music = (drone + pad + pulse).astype(np.float32)
music *= np.clip(np.minimum(t / 1.5, (T - t) / 2.5), 0, 1).astype(np.float32)
bed[:N] += music
# rain ambience (filtered noise) in bedroom scenes
rain = lp(noise(N), 6) * 0.05
rain_env = ((t < 27.5) | ((t > 56.3) & (t < 65.4))).astype(np.float32)
bed[:N] += rain * lp(rain_env, 4000)
# phone vibration buzz
def buzz(d=0.45):
    n = int(d * SR); tt = np.arange(n) / SR
    return (np.sign(np.sin(2 * np.pi * 150 * tt)) * 0.10 * (0.6 + 0.4 * np.sin(2 * np.pi * 30 * tt))).astype(np.float32) * np.minimum(1, (d - tt) * 30)
for at in [0.0, 0.9, 1.8, 6.0, 6.9, 7.8, 8.7, 9.6, 10.5]: add(fx, buzz(), at)
# heartbeat
def beat():
    n = int(0.35 * SR); tt = np.arange(n) / SR
    s = np.sin(2 * np.pi * 55 * tt) * np.exp(-tt * 16)
    return np.concatenate([s, np.zeros(int(0.12 * SR)), s * 0.7]).astype(np.float32) * 0.6
k = 17.5
while k < 36.0:
    add(fx, beat(), k); k += 0.95 - 0.35 * min(1, (k - 17.5) / 15)
# cough (shaped noise bursts)
def cough():
    """two realistic-ish coughs: noisy burst shaped by vocal formants, sharp attack, short decay"""
    out = []
    for g, d in ((1.0, 0.30), (0.8, 0.26)):
        n = int(d * SR); tt = np.arange(n) / SR
        x = noise(n)
        X = np.fft.rfft(x); f = np.fft.rfftfreq(n, 1 / SR)
        shape = (np.exp(-((f - 550) / 260) ** 2) + 0.8 * np.exp(-((f - 1300) / 400) ** 2) + 0.4 * np.exp(-((f - 2600) / 600) ** 2))
        x = np.fft.irfft(X * shape, n).astype(np.float32); x /= np.abs(x).max() + 1e-9
        env = np.minimum(1, tt / 0.008) * np.exp(-tt * 9) + 0.25 * np.exp(-((tt - 0.12) / 0.05) ** 2)
        voiced = 0.35 * np.sin(2 * np.pi * 190 * tt) * np.exp(-tt * 12)
        out += [(x * env + voiced * env) * g * 0.9, np.zeros(int(0.18 * SR), np.float32)]
    c = np.concatenate(out).astype(np.float32)
    return lp(c, 3)   # slightly muffled: through a door
add(fx, cough(), 28.6, 1.8)
# hits / whooshes
def whoosh(d=0.6):
    n = int(d * SR); tt = np.arange(n) / SR
    return (lp(noise(n), 30) * np.sin(np.pi * tt / d) ** 2 * 0.5).astype(np.float32)
def boom(d=1.8, f=40):
    n = int(d * SR); tt = np.arange(n) / SR
    return (np.sin(2 * np.pi * (f + 60 * np.exp(-tt * 8)) * tt) * np.exp(-tt * 2.2) * 0.9 + lp(noise(n), 4) * np.exp(-tt * 18) * 0.3).astype(np.float32)
for s in TL["segs"][1:]: add(fx, whoosh(), s["a"] - 0.3, 0.8)
add(fx, boom(), 0.0, 0.7); add(fx, boom(), 17.0, 0.8); add(fx, boom(2.5, 32), 34.6, 1.0); add(fx, boom(), 44.6, 0.9); add(fx, boom(3, 30), 66.27, 1.0)
# message ping
n = int(0.5 * SR); tt = np.arange(n) / SR
add(fx, ((np.sin(2 * np.pi * 1318 * tt) + 0.5 * np.sin(2 * np.pi * 1976 * tt)) * np.exp(-tt * 7) * 0.2).astype(np.float32), 59.7)
sf.write("bed.wav", bed[:N], SR); sf.write("fx.wav", fx[:N], SR)
# voices: phone filter for M/X, softer filter for S (voice message)
V = TL["voice"]; ins = []; filt = []
for i, (key, st) in enumerate(V.items()):
    ins += ["-i", f"voices/{key}.mp3"]
    chain = f"[{i+2}]aresample={SR},aformat=channel_layouts=mono"
    if key[0] in "MX": chain += ",highpass=f=320,lowpass=f=3300,acompressor=threshold=0.2:ratio=4,volume=1.5"
    if key[0] == "S": chain += ",highpass=f=180,lowpass=f=6500,acompressor=threshold=0.15:ratio=4,volume=4.2"
    if key[0] == "K": chain += ",acompressor=threshold=0.2:ratio=3,volume=2.1"
    chain += f",adelay={int(st*1000)}:all=1[v{i}]"
    filt.append(chain)
n = len(V)
mixin = "".join(f"[v{i}]" for i in range(n))
fc = ";".join(filt) + f";[0]volume=0.45[b];[1]volume=0.9[f];{mixin}amix=inputs={n}:normalize=0:duration=longest,apad=whole_dur={T}[vv];[vv]asplit[vk][vs];[b][vs]sidechaincompress=threshold=0.05:ratio=6:attack=20:release=300[bd];[bd][f][vk]amix=inputs=3:normalize=0:duration=first,alimiter=limit=0.95,apad[a]"
subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", "bed.wav", "-i", "fx.wav"] + ins + ["-filter_complex", fc, "-map", "[a]", "-t", str(T), "-c:a", "aac", "-b:a", "192k", "mix.m4a"], check=True)
print("mix ok")
