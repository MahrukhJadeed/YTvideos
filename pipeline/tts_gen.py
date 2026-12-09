"""Generic narration builder. Reads lines.json (list of scenes, each a list of spoken lines)
from the current folder; writes voice.wav, one voice_<speaker>.wav per speaker, and timing.json.
Start a line with "Sara:" or "CyRukh:" to choose the speaker (default Sara). Sara = af_heart,
CyRukh (the mentor) = am_michael. Lip-sync: sara(talk=talk("sara")), mentor(talk=talk("cyrukh"))."""
import json, os, sys, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro

MODEL_DIR = os.environ.get("TTS_DIR", "/home/claude/tts")
# CyRukh is female from Chapter 4 (MI, Dec 9): af_bella (same voice as the JMeter CyRukh). Ch1-3 used am_michael.
VOICES = {"sara": "af_heart", "cyrukh": os.environ.get("CYRUKH_VOICE", "af_bella")}
LINES = json.load(open("lines.json"))
k = Kokoro(f"{MODEL_DIR}/kokoro-v1.0.onnx", f"{MODEL_DIR}/voices-v1.0.bin")
SR = 24000
LEAD, GAP, TAIL = 0.25, 0.22, 0.55
speed = float(os.environ.get("TTS_SPEED", "1.08"))
cues, durs, lines_t, speakers = [], [], [], []
tracks = {who: [] for who in VOICES}
for lines in LINES:
    bufs = {who: [np.zeros(int(LEAD * SR), dtype=np.float32)] for who in VOICES}
    t = LEAD; c = []; ld = []; sp = []
    for line in lines:
        who = "sara"
        if ":" in line.split(" ")[0] or line.lower().startswith(("sara:", "cyrukh:")):
            tag_, rest = line.split(":", 1)
            if tag_.strip().lower() in VOICES: who, line = tag_.strip().lower(), rest.strip()
        a, _ = k.create(line, voice=VOICES[who], speed=speed, lang="en-us")
        a = a.astype(np.float32)
        c.append(round(t, 3)); ld.append((round(t, 3), round(len(a) / SR, 3))); sp.append(who)
        for w2 in VOICES: bufs[w2].append(a if w2 == who else np.zeros_like(a))
        t += len(a) / SR
        for w2 in VOICES: bufs[w2].append(np.zeros(int(GAP * SR), dtype=np.float32))
        t += GAP
    t += TAIL - GAP
    n = int(round(t * 30)) / 30
    for w2 in VOICES:
        tot = np.concatenate(bufs[w2]); tot = np.pad(tot, (0, max(0, int(n * SR) - len(tot))))[: int(n * SR)]
        tracks[w2].append(tot)
    cues.append(c); durs.append(n); lines_t.append(ld); speakers.append(sp)
mix = sum(np.concatenate(tracks[w]) for w in VOICES)
sf.write("voice.wav", mix, SR)
for w in VOICES: sf.write(f"voice_{w}.wav", np.concatenate(tracks[w]), SR)
json.dump({"cues": cues, "durs": durs, "lines": lines_t, "speakers": speakers}, open("timing.json", "w"))
print([round(d, 2) for d in durs], round(sum(durs), 2))
