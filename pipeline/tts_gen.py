"""Generic narration builder. Reads lines.json (list of scenes, each a list of spoken lines)
from the current folder; writes voice.wav and timing.json there."""
import json, os, sys, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro

MODEL_DIR = os.environ.get("TTS_DIR", "/home/claude/tts")
LINES = json.load(open("lines.json"))
k = Kokoro(f"{MODEL_DIR}/kokoro-v1.0.onnx", f"{MODEL_DIR}/voices-v1.0.bin")
SR = 24000
LEAD, GAP, TAIL = 0.25, 0.22, 0.55
cues, durs, audio, lines_t = [], [], [], []
for lines in LINES:
    buf = [np.zeros(int(LEAD * SR), dtype=np.float32)]; t = LEAD; c = []; ld = []
    for line in lines:
        a, _ = k.create(line, voice="af_heart", speed=float(os.environ.get("TTS_SPEED", "1.08")), lang="en-us")
        c.append(round(t, 3)); ld.append((round(t, 3), round(len(a) / SR, 3)))
        buf.append(a.astype(np.float32)); t += len(a) / SR
        buf.append(np.zeros(int(GAP * SR), dtype=np.float32)); t += GAP
    t += TAIL - GAP
    n = int(round(t * 30)) / 30
    tot = np.concatenate(buf); tot = np.pad(tot, (0, max(0, int(n * SR) - len(tot))))[: int(n * SR)]
    audio.append(tot); cues.append(c); durs.append(n); lines_t.append(ld)
sf.write("voice.wav", np.concatenate(audio), SR)
json.dump({"cues": cues, "durs": durs, "lines": lines_t}, open("timing.json", "w"))
print([round(d, 2) for d in durs], round(sum(durs), 2))
