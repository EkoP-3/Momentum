"""python srt.py <çıktı.srt>: konuşmalardan altyazı. En çok 2 satır, satır başına 42 harf; kişi değişince, cümle sonunda ve uzun duraklarda bölünür."""
import json, os, re, sys, textwrap
HERE = os.path.dirname(os.path.realpath(__file__)); VO = json.load(open(os.path.join(HERE, "../../../stories/last-5000/audio/vo.json")))
def ts(t): m = int(round(t * 1000)); return "%02d:%02d:%02d,%03d" % (m // 3600000, m // 60000 % 60, m // 1000 % 60, m % 1000)
C = []
for L in VO:
    cur = []; W = [list(w) for w in L["words"]]; T = [x for x in L["text"].split() if re.search(r"\w", x)]
    for i in range(len(W) - 1, 0, -1):                                                         # "Kubo" + "'s" -> "Kubo's"
        if W[i][0].startswith("'"): W[i - 1][0] += W[i][0]; W[i - 1][2] = W[i][2]; del W[i]
    if len(T) != len(W): print("kelime sayısı farklı:", L["i"], T, [w[0] for w in W])
    else: [w.__setitem__(0, t) for w, t in zip(W, T)]
    def flush():
        if cur: C.append([cur[0][1], cur[-1][2], " ".join(w[0] for w in cur)]); cur.clear()
    for w in W:
        if cur and (len(" ".join(x[0] for x in cur)) + 1 + len(w[0]) > 78 or w[1] - cur[-1][2] > 0.6): flush()
        cur.append(w)
        if re.search(r"[.!?]$", w[0]) and len(" ".join(x[0] for x in cur)) > 14: flush()
    flush()
C.sort()
for i, c in enumerate(C):
    nxt = C[i + 1][0] if i + 1 < len(C) else c[1] + 1; c[1] = min(nxt - 0.04, max(c[1] + 0.25, c[0] + 1.0))
if __name__ == "__main__":
    with open(sys.argv[1], "w") as f:
        for i, (a, b, t) in enumerate(C): f.write("%d\n%s --> %s\n%s\n\n" % (i + 1, ts(a), ts(b), "\n".join(textwrap.wrap(t, 42))))
    print(len(C), "satır; en kısa %.2f sn; en uzun metin %d" % (min(b - a for a, b, _ in C), max(len(t) for *_, t in C)), "çakışan:", sum(C[i][1] > C[i + 1][0] + .001 for i in range(len(C) - 1)))
