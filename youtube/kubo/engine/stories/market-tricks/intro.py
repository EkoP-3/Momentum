"""Anlatımın başına konuyu söyleyen giriş cümlelerini ekler, geri kalanını tam N saniye kaydırır (çekim süreleri değişmez).
python intro.py <kokoro_long çıktı klasörü> <eski vo.flac> <eski vo.json> <çıktı klasörü>"""
import json, sys
import numpy as np, soundfile as sf
N, LEAD, GAP, SR = 6, 0.35, 0.25, 24000
if __name__ == "__main__":
    src, fl, js, dst = sys.argv[1:5]; V = json.load(open(js)); old, sr = sf.read(fl, dtype="float32"); assert sr == SR and V[0]["start"] < 2, "giriş zaten eklenmiş"
    au = np.zeros(N * SR, "float32"); t = LEAD; M = []
    for i, txt in enumerate(l.split("|", 1)[1].strip() for l in open(src + "/script.txt") if "|" in l):
        a, _ = sf.read("%s/%03d.wav" % (src, i), dtype="float32"); a = a * min(4.0, 0.085 / float(np.sqrt(np.mean(a[np.abs(a) > 0.01] ** 2)))); k = int(t * SR); au[k:k + len(a)] += a
        M.append(dict(i="i%d" % i, sec="intro", who="K", text=txt, start=round(t, 3), end=round(t + len(a) / SR, 3), words=[[w, round(t + s, 3), round(t + e, 3)] for w, s, e in json.load(open("%s/%03d.json" % (src, i)))])); t += len(a) / SR + GAP
    assert t - GAP < N, t
    for l in V: l["start"] = round(l["start"] + N, 3); l["end"] = round(l["end"] + N, 3); l["words"] = [[w, round(a + N, 3), round(b + N, 3)] for w, a, b in l["words"]]
    sf.write(dst + "/vo.flac", np.clip(np.concatenate([au, old]), -1, 1), SR); json.dump(V, open(dst + "/vo.json", "w"), indent=0); json.dump(M, open(dst + "/vo_intro.json", "w"), indent=0); print([(m["start"], m["end"]) for m in M], V[0]["start"], V[-1]["end"])
