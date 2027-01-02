"""Gömülü altyazı: python subs.py <çıktı.ass>. Altta tek satır, söylenen kelime renkli (Kubo sarı, diğerleri mavi). Zaman words.json (sherpa-onnx), yazı tipi Poppins (google/fonts), basan ffmpeg/libass."""
import json, os, sys
from PIL import ImageFont
HERE = os.path.dirname(os.path.realpath(__file__)); V = json.load(open(HERE + "/words.json")); SZ = 52; F = ImageFont.truetype(HERE + "/fonts/Poppins-ExtraBold.ttf", 34); MAXW = 790; C = []
wid = lambda q: F.getlength(" ".join(w[0] for w in q))  # noqa: E731


def split(W):
    """Cümleyi en çok bir satırlık, dengeli parçalara böler; noktalama yerlerini tercih eder."""
    S, cur = [], []
    for w in W:
        cur.append(w)
        if w[0][-1] in ".?!": S.append(cur); cur = []
    cur and S.append(cur); out = []
    for s in S:
        if out and wid(out[-1] + s) < MAXW * .62 and s[0][1] - out[-1][-1][2] < .45 and len(out[-1]) < 4: out[-1] = out[-1] + s; continue
        while wid(s) > MAXW:
            n = len(s); best = min((abs(wid(s[:i]) - min(MAXW * .8, wid(s) / 2 if wid(s) < 2 * MAXW * .95 else MAXW * .8)) - (170 if s[i - 1][0][-1] in ",;" else 0) + (120 if s[i - 1][0].lower() in ("a", "the", "of", "to", "my", "and", "in", "i", "for", "with", "our") else 0) + (9999 if wid(s[:i]) > MAXW else 0), i) for i in range(1, n)); out.append(s[:best[1]]); s = s[best[1]:]
        out.append(s)
    return out


for l in V:
    for q in split(l["words"]): C.append([l["who"], q])
ts = lambda t: "%d:%02d:%05.2f" % (t // 3600, t // 60 % 60, max(0, t) % 60)  # noqa: E731
E = []
for i, (who, q) in enumerate(C):
    nx = C[i + 1][1][0][1] if i + 1 < len(C) else 1e9; end = min(nx - .065, q[-1][2] + .35); hi = "&H3FD2FF&" if who == "K" else "&HFFC56E&"
    for j, w in enumerate(q):
        a = w[1] - .03 if j else w[1] - .06; b = q[j + 1][1] - .03 if j + 1 < len(q) else end
        if b - a < .01: continue
        E.append("Dialogue: 0,%s,%s,S,,0,0,0,,%s%s" % (ts(a), ts(b), "{\\fad(70,0)}" if j == 0 else "", " ".join("{\\1c%s}%s{\\1c&HFFFFFF&}" % (hi, x[0]) if k == j else x[0] for k, x in enumerate(q))))
if __name__ == "__main__":
    open(sys.argv[1], "w").write("[Script Info]\nScriptType: v4.00+\nPlayResX: 1280\nPlayResY: 720\nScaledBorderAndShadow: yes\nWrapStyle: 2\n\n[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\nStyle: S,Poppins ExtraBold,%d,&H00FFFFFF,&H00FFFFFF,&H00201A16,&H96000000,0,0,0,0,100,100,0.3,0,1,3.4,1.6,2,60,60,30,1\n\n[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n%s\n" % (SZ, "\n".join(E)))
    print(len(C), "satır,", len(E), "kelime anı; en geniş", round(max(wid(q) for _, q in C))); [print(" ", " ".join(w[0] for w in q)) for _, q in C[:14]]
