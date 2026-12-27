"""python srt.py <çıktı.srt>: anlatımdan altyazı. En çok 2 satır, satır başına 42 harf; cümle sonunda ve uzun duraklarda bölünür."""
import json, os, re, sys, textwrap
HERE = os.path.dirname(os.path.realpath(__file__)); VO = json.load(open(os.path.join(HERE, "../../../stories/market-tricks/audio/vo_intro.json"))) + json.load(open(os.path.join(HERE, "../../../stories/market-tricks/audio/vo.json")))
def ts(t): m = int(round(t * 1000)); return "%02d:%02d:%02d,%03d" % (m // 3600000, m // 60000 % 60, m // 1000 % 60, m % 1000)
C = []
for L in VO:
    cur = []; T = L["text"].split(); W = [list(w) for w in L["words"]]
    assert len(T) == len(W), (L["i"], T, [w[0] for w in W])
    for w, t in zip(W, T): w[0] = t
    def flush():
        if cur: C.append([cur[0][1], cur[-1][2], " ".join(w[0] for w in cur)]); cur.clear()
    for w in W:
        if cur and (len(" ".join(x[0] for x in cur)) + 1 + len(w[0]) > 78 or w[1] - cur[-1][2] > 0.6): flush()
        cur.append(w)
        if re.search(r"[.!?]$", w[0]) and len(" ".join(x[0] for x in cur)) > 14: flush()
    flush()
for i, c in enumerate(C):
    nxt = C[i + 1][0] if i + 1 < len(C) else c[1] + 1; c[1] = max(c[1], min(nxt - 0.04, max(c[1] + 0.25, c[0] + 1.0)))
with open(sys.argv[1], "w") as f:
    for i, (a, b, t) in enumerate(C): f.write("%d\n%s --> %s\n%s\n\n" % (i + 1, ts(a), ts(b), "\n".join(textwrap.wrap(t, 42))))
print(len(C), "satır; en kısa %.2f sn; en uzun metin %d" % (min(b - a for a, b, _ in C), max(len(t) for *_, t in C)), "3 satır:", sum(len(textwrap.wrap(t, 42)) > 2 for *_, t in C))
