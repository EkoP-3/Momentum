"""Tanıtım Short'unun kurgusu: 3D kareler + 2D etiket + geçişler + altyazı + ses (720x1280, 24 kare/sn).
VERT=1 python compose.py <kare klasörü> <çalışma klasörü> <çıktı.mp4> [önizleme saniyeleri]"""
import importlib.util, json, math, os, subprocess, sys
from concurrent.futures import ProcessPoolExecutor
assert os.environ.get("VERT"), "VERT=1 gerekli"
HERE = os.path.dirname(os.path.realpath(__file__)); MK = os.path.join(HERE, "../market-tricks"); sys.path[:0] = [HERE, os.path.join(HERE, "../../..")]
def mod(n, f): s = importlib.util.spec_from_file_location(n, f); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
import glob, skia
import tempo as X
sys.path.insert(1, MK); C = mod("mkcompose", MK + "/compose.py"); G = C.G
from paper import W, H, sm, lin, pt, RED, INK, LIN, Page
import edit_lib as E, psound
FPS = 24; FR = ""; _I = {}
TR = {"p_47": ("whip", .30, "r"), "p_17": ("whip", .26, "l"), "p_fell": ("whip", .30, "r"), "h_hat": ("tag", .60, None), "p_shelf": ("push", .46, "d"), "p_box": ("whip", .30, "r"), "p_beat": ("wipe", .55, None), "p_you": ("cut", 0, None), "p_full": ("whip", .30, "d")}
STEP = int(os.environ.get("STEP", 1))


def src(n, t):
    fps = 24 if n in X.FPS24 else 12; i = max(0, int((t - X.start(n)) * fps + 1e-4)) + 1
    if n not in _I: _I[n] = sorted(int(os.path.basename(f)[:-4]) for f in glob.glob("%s/%s/frames/*.png" % (FR, n)))
    j = max([q for q in _I[n] if q <= i] or _I[n][:1]); k = (n, j)
    if k not in _I:
        for o in [q for q in _I if isinstance(q, tuple)][:-5]: _I.pop(o)
        _I[k] = skia.Image.open("%s/%s/frames/%04d.png" % (FR, n, j))
    return _I[k]


def hat(c, t):
    """$4.99 flips to $5.00, then a tiny hat lands on it."""
    n, f, h, h2 = X.at(4, "fourninetynine") if False else X.at(4, "four"), X.at(4, "five"), X.at(4, "tiny"), X.at(4, "hat"); P = Page(c, t); P.bg("#f3b6c4", "dots", "#ffffff"); cx, y = W / 2, 640 + 12 * math.sin(t * 5); u = lin(t, f - 0.22, f + 0.12); sx = abs(math.cos(math.pi * u)); five = u > 0.5
    P.legs(cx, y + 160, 100, 150, t); arm = pt(INK, stroke=15); tip = sm(t, h2 + 0.05, h2 + 0.25) * (1 - sm(t, h2 + 0.55, h2 + 0.75)); hx, hy = cx + 292, y - 40 - 200 * tip; c.drawLine(cx - 230, y + 20, cx - 300, y + 120, arm); c.drawLine(cx + 230, y + 20, hx, hy, arm)
    no = 6 * math.sin(t * 22) if n < t < n + 0.6 else 0; G.price(P, cx, y, 520, "5" if five else "4", "00" if five else "99", rot=no + 2 * math.sin(t * 3), sx=max(0.04, sx))
    if sx > 0.8: P.eyes(cx, y - 131, 30, (0.6 * math.sin(t * 2), 0.2), 0.0)
    k = sm(t, h - 0.10, h + 0.16)
    if k: G.hat(P, cx + 250 * tip, -120 + (y - 178 + 120) * k - 80 * tip, 1.05, 24 * tip + (1 - k) * 40)


def layer(n, t):
    t = min(max(t, X.start(n)), X.start(n) + X.dur(n) - 0.001); s = skia.Surface(W, H); c = s.getCanvas()
    if n[0] == "h": hat(c, t)
    else:
        c.drawImageRect(src(n, t), skia.Rect(0, 0, W, H), LIN)
        if n == "p_you":                                                           # dükkân kararır, ışık Kubo'da kalır; "You" ile geri gelir
            y = X.at(9, "you"); v = sm(t, X.start(n), X.at(9, "sneakiest") + 0.35) * (1 - 0.55 * sm(t, y - 0.04, y + 0.12)); a = int(205 * v); z = lambda q: skia.Color(8, 8, 22, q)  # noqa: E731
            c.drawRect(skia.Rect(0, 0, W, H), skia.Paint(Shader=skia.GradientShader.MakeRadial((W * 0.42, H * 0.58), 760, [z(0), z(0), z(int(a * .8)), z(a)], [0, .30, .72, 1])))
        if n == "p_full": arrow(c, t - X.at(10, "full") + 0.10)
    return s.makeImageSnapshot()


def arrow(c, u):
    """Store-sign arrow that drops in and bounces, pointing at the related-video link YouTube shows at the lower left."""
    if u <= 0: return
    k = min(1.0, u / 0.22); y = -420 * (1 - k) ** 3 + (26 * abs(math.sin((u - 0.22) * math.pi * 1.9)) * -1 if u > 0.22 else 0); P = skia.Path(); c.save(); c.translate(185, 945 + y)   # ucu (185, 945)
    for i, q in enumerate([(0, 0), (-105, -118), (-46, -118), (-46, -270), (46, -270), (46, -118), (105, -118)]): (P.lineTo if i else P.moveTo)(*q)
    P.close(); J = dict(AntiAlias=True, StrokeJoin=skia.Paint.kRound_Join)
    c.drawPath(P, skia.Paint(Color=skia.Color(0, 0, 0, 110), ImageFilter=skia.ImageFilters.Blur(9, 9), Style=skia.Paint.kStrokeAndFill_Style, StrokeWidth=26, **J))
    for col, w in ((0xFFFFD52E, 30), (0xFFE0231C, 0)): c.drawPath(P, skia.Paint(Color=col, Style=skia.Paint.kStrokeAndFill_Style, StrokeWidth=w or 1, **J))
    c.restore()


def frame(t):
    i = max(j for j, n in enumerate(X.ORDER) if X.start(n) <= t + 1e-6 or j == 0); O = X.ORDER
    for j in (i, i + 1):
        if 0 < j < len(O) and O[j] in TR and TR[O[j]][1]:
            kd, d, k = TR[O[j]]; a = X.start(O[j]) - d / 2
            if a <= t < a + d:
                u = (t - a + 0.5 / FPS) / d; s = skia.Surface(W, H); c = s.getCanvas(); A, B = layer(O[j - 1], t), layer(O[j], t)
                if kd == "whip": C.t_whip(c, A, B, u, {"d": k, "dur": d})
                elif kd == "push": C.t_push(c, A, B, u, {"d": k, "dur": d})
                elif kd == "wipe": C.t_wipe(c, A, B, u, {"ob": "can", "dur": d})
                elif kd == "tag": C.t_iris(c, A, B, u, {"a": (W * .5, H * .62, 30), "dur": d})
                return s.makeImageSnapshot()
    return layer(O[i], t)


def job(a):
    global FR
    FR, out, L = a
    for f in L: frame(f / FPS).save("%s/%04d.png" % (out, f + 1), skia.kPNG)


def main():
    global FR
    FR, work, out = sys.argv[1:4]; fr = work + "/frames"; os.makedirs(fr, exist_ok=True); N = round(X.TOTAL * FPS); only = [round(float(x) * FPS) for x in sys.argv[4].split(",")] if len(sys.argv) > 4 else None; L = only or list(range(N))
    with ProcessPoolExecutor(4) as e: list(e.map(job, [(FR, fr, L[i::4]) for i in range(4)]))
    json.dump([w for l in X.VO for w in l["words"]], open(work + "/words.json", "w"))
    if not only: psound.build(work + "/voice.wav")
    subprocess.check_call(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-t", "%.2f" % (X.TOTAL + 1), work + "/silence.wav"])
    cfg = dict(fps=FPS, duration=N / FPS, speed=1.0, frames=fr, frame_fmt=fr + "/%04d.png", shots=[], words=work + "/words.json", narration=work + "/voice.wav", music=work + "/silence.wav", music_vol=0.0, caption_y=205, caption_size=62, caption_mode="word", caption_case="lower", titles=[], cutaways=[], overlays=[], bubbles=[], hide_captions=[], grades=[], punch=[], flash=[], shake=[], sfx=[])
    tmp = work + "/raw.mp4"; E.render(cfg, None if only else tmp, work, only=only)
    if not only: subprocess.check_call(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", tmp, "-i", work + "/voice.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", out])
    print("%.2f sn, %d kare" % (X.TOTAL, len(L)))


if __name__ == "__main__": main()
