"""Sözsüz sahneler için sese boşluk ekler ve kelime zamanlarını kaydırır (vo_prep'ten sonra bir kez çalışır).
python add_gaps.py CLIP_DIR"""
import json, os, shutil, sys, wave
C = sys.argv[1]
A = os.path.join(C, "audio")
GAPS = [("gone.", 1, 1.35), ("years.", 1, 0.35), ("night...", 1, 0.25), ("it.", 1, 0.7)]
TAIL = 1.5
t = json.load(open(os.path.join(C, "timings.json")))
if t.get("gaps"):
    sys.exit("zaten eklenmiş")
src = os.path.join(A, "_vo_nogap.wav")
shutil.copy(os.path.join(A, "vo.wav"), src)
w = wave.open(src); pr = w.getparams(); data = w.readframes(w.getnframes()); w.close()
bpf = pr.sampwidth * pr.nchannels
out, last, shift = b"", 0, 0.0
times = [list(x) for x in t["times"]]
for word, nth, gap in GAPS:
    i = [k for k, w in enumerate(t["words"]) if w == word][nth - 1]
    end = min(t["times"][i][1], t["times"][i + 1][0]) if t["times"][i][1] > t["times"][i][0] else t["times"][i + 1][0]
    cut = max(end, t["times"][i + 1][0] - 0.04)
    c = int(cut * pr.framerate) * bpf
    out += data[last:c] + b"\0" * (int(gap * pr.framerate) * bpf)
    last = c
    for k in range(i + 1, len(times)):
        times[k] = [times[k][0] + gap, times[k][1] + gap]
    shift += gap
out += data[last:] + b"\0" * (int(TAIL * pr.framerate) * bpf); shift += TAIL
w = wave.open(os.path.join(A, "vo.wav"), "w"); w.setparams(pr); w.writeframes(out); w.close()
t.update(times=times, duration=t["duration"] + shift, gaps=GAPS)
json.dump(t, open(os.path.join(C, "timings.json"), "w"))
print("süre", t["duration"])
