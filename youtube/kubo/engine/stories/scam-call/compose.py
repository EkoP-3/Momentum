"""Kurgu: çizilen kareler (ad_0001.png) + bölünmüş ekran + geçişler, 1280x720, 24 kare/sn.
python compose.py <kare klasörü> <çıktı.mp4> [t0 t1]     python compose.py sheet <klasör> <out.jpg> <çekim adı...>"""
import math, os, subprocess, sys
from concurrent.futures import ProcessPoolExecutor
import skia
import shots as X
W, H, FPS = 1280, 720, 24; FR = ""; GEN = os.path.expanduser("~/town-story-engine/assets/generated/"); LIN = skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear); CUB = skia.SamplingOptions(skia.CubicResampler.Mitchell()); _I = {}
LEFT = {"h", "p"}                                                                              # Kubo ekranın solu, Gary sağı


def hx(c, a=255): c = c.lstrip("#"); return skia.Color(int(c[:2], 16), int(c[2:4], 16), int(c[4:6], 16), a)
def io(u): return u * u * (3 - 2 * u)
def io5(u): return u ** 3 * (u * (6 * u - 15) + 10)
def lerp(a, b, u): return a + (b - a) * u


def src(p, t):
    s, d = X.SPAN[p]; n = max(1, round(d * X.FPS)); i = max(1, min(n, int((t - s) * X.FPS + 1e-4) + 1)); k = (p, i)
    if k not in _I:
        for o in [q for q in _I if isinstance(q, tuple)][:-8]: _I.pop(o)
        f = "%s/%s_%04d.png" % (FR, p, i)
        while not os.path.exists(f) and i > 1: i -= 1; f = "%s/%s_%04d.png" % (FR, p, i)
        _I[k] = skia.Image.open(f) if os.path.exists(f) else None
    return _I[k]


def bar(c, x, w=10): c.drawRect(skia.Rect(x - w / 2 - 7, 0, x + w / 2 + 7, H), skia.Paint(Color=hx("#000000", 90), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 8))); c.drawRect(skia.Rect(x - w / 2, 0, x + w / 2, H), skia.Paint(Color=hx("#fff6df")))


def layer(n, t):
    s = skia.Surface(W, H); c = s.getCanvas(); c.clear(hx("#20242c")); P = n.split("+")
    for j, p in enumerate(P):
        im = src(p, t)
        if im is None: continue
        if len(P) == 1: c.drawImageRect(im, skia.Rect(0, 0, W, H), CUB)
        else: w = im.width(); c.drawImageRect(im, skia.Rect(w * 0.25, 0, w * 0.75, im.height()), skia.Rect(j * W / 2, 0, (j + 1) * W / 2, H), CUB, skia.Paint(), skia.Canvas.kFast_SrcRectConstraint)
    if len(P) == 2: bar(c, W / 2)
    return s.makeImageSnapshot()


def put(c, im, m=None, blur=(0, 0)):
    sh = im.makeShader(skia.TileMode.kMirror, skia.TileMode.kMirror, LIN, m or skia.Matrix())
    if max(blur) > 0.4: c.saveLayer(None, skia.Paint(ImageFilter=skia.ImageFilters.Blur(blur[0], blur[1], skia.TileMode.kClamp, None))); c.drawPaint(skia.Paint(Shader=sh)); c.restore()
    else: c.drawPaint(skia.Paint(Shader=sh))


def t_sweep(c, A, B, u, k):
    """Telefon hattının öbür ucu: ayraç çizgisi ekranı süpürür, iki uç bir an yan yana görünür."""
    d, e = k["d"], io5(u); x = W * (1 - e) if d > 0 else W * e; L, R = (A, B) if d > 0 else (B, A); p = 0.34 * W; c.save(); c.clipRect(skia.Rect(0, 0, x, H)); c.drawImage(L, -p * (e if d > 0 else 1 - e), 0); c.restore(); c.save(); c.clipRect(skia.Rect(x, 0, W, H)); c.drawImage(R, p * (1 - e if d > 0 else e), 0); c.restore(); bar(c, x)
def t_split(c, A, B, u, k):
    """Tek görüntüden bölünmüş ekrana: öteki uç kendi kenarından içeri kayar."""
    d, e = k["d"], io5(u); x = (W - W / 2 * e) if d > 0 else W / 2 * e; c.drawImage(A, (-W / 4 * e) if d > 0 else (W / 4 * e), 0)
    if d > 0: c.save(); c.clipRect(skia.Rect(0, 0, x, H)); c.drawImageRect(B, skia.Rect(0, 0, W, H), skia.Rect(0, 0, W, H), LIN, skia.Paint(Alphaf=io(max(0, min(1, (u - .35) / .45))))); c.restore(); c.save(); c.clipRect(skia.Rect(x, 0, W, H)); c.drawImage(B, x - W / 2, 0)
    else: c.save(); c.clipRect(skia.Rect(x, 0, W, H)); c.drawImageRect(B, skia.Rect(0, 0, W, H), skia.Rect(0, 0, W, H), LIN, skia.Paint(Alphaf=io(max(0, min(1, (u - .35) / .45))))); c.restore(); c.save(); c.clipRect(skia.Rect(0, 0, x, H)); c.drawImage(B, x - W / 2, 0)
    c.restore(); bar(c, x)
def t_open(c, A, B, u, k):
    """Bölünmüş ekrandan tek görüntüye: konuşan taraf açılır."""
    d, e = k["d"], io5(u); x = W / 2 * (1 - e) if d > 0 else W / 2 * (1 + e); c.drawImage(A, (x - W / 2), 0); c.save(); c.clipRect(skia.Rect(x, 0, W, H) if d > 0 else skia.Rect(0, 0, x, H)); c.drawImage(B, W / 4 * (1 - e) * (1 if d > 0 else -1), 0); c.restore(); bar(c, x, 10 * (1 - e) + 0.1)
def t_whip(c, A, B, u, k):
    dx, dy = {"r": (1, 0), "l": (-1, 0), "d": (0, 1), "u": (0, -1)}[k["d"]]; e = io5(u); b = 60 * (u * (1 - u) * 4) ** 2; s = skia.Surface(W, H); q = s.getCanvas(); q.drawImage(A, -dx * W * e, -dy * H * e); q.drawImage(B, dx * W * (1 - e), dy * H * (1 - e)); put(c, s.makeImageSnapshot(), blur=(b * abs(dx), b * abs(dy)))
def t_iris(c, A, B, u, k):
    x, y = k.get("a", (W / 2, H / 2)); r = math.exp(lerp(math.log(8), math.log(1500), io(u))); z = 1 + 0.25 * (1 - io5(u)); m = skia.Matrix(); m.setScale(z, z, x, y); c.drawImage(A, 0, 0); c.drawCircle(x, y, r + 16, skia.Paint(AntiAlias=True, Color=hx(k.get("c", "#e5322d")))); c.save(); q = skia.Path(); q.addCircle(x, y, r); c.clipPath(q, skia.ClipOp.kIntersect, True); put(c, B, m); c.restore()
def t_phone(c, A, B, u, k):
    """Dev bir telefon ekranın önünden geçer; içinde sonraki yer vardır, yaklaşınca ekranın tamamı olur."""
    e = io5(u); h = lerp(260, 1900, e ** 1.5); w = h * 0.5; x, y = W / 2, lerp(H + 260, H / 2, min(1, e * 1.5)); a = lerp(-14, 0, min(1, e * 1.25)); c.drawImage(A, 0, 0); c.save(); c.translate(x, y); c.rotate(a + 90 * io(max(0, min(1, (e - .15) / .6))))
    r = skia.Rect(-w / 2, -h / 2, w / 2, h / 2); c.drawRoundRect(r.makeOutset(w * .05, w * .05), w * .14, w * .14, skia.Paint(AntiAlias=True, Color=hx("#15171d"))); q = skia.Path(); q.addRoundRect(r, w * .1, w * .1); c.clipPath(q, skia.ClipOp.kIntersect, True); c.rotate(-(a + 90 * io(max(0, min(1, (e - .15) / .6))))); z = max(h / W, w / H) if e > .6 else max(h / H, w / W) ; z = lerp(z, 1, max(0, (e - .8) / .2)); c.scale(z, z); c.drawImageRect(B, skia.Rect(-W / 2, -H / 2, W / 2, H / 2), LIN); c.restore()


Q = {"h_stole": ("whip", .36, {"d": "l"}), "q_robot": ("iris", .55, {"a": (864, 458)}), "h_couch": ("phone", .70, {}), "q_land": ("whip", .30, {"d": "d"}), "h_play": ("phone", .60, {}), "q_dance": ("iris", .50, {"a": (640, 420), "c": "#3fa66b"}), "h_love": ("whip", .36, {"d": "l"}), "q_moo": ("phone", .65, {}), "o_moo1": ("iris", .45, {"a": (640, 330), "c": "#fff6df"}), "q_sorry": ("whip", .32, {"d": "l"}), "o_moo2": ("whip", .30, {"d": "r"}), "q_thatsheep": ("iris", .50, {"a": (640, 360), "c": "#fff6df"}), "o_hour3": ("phone", .60, {}), "q_speak": ("whip", .36, {"d": "l"}), "o_fine": ("iris", .40, {"a": (560, 350)}), "j_steve": ("iris", .45, {"a": (610, 330), "c": "#e8742a"}), "h_press": ("whip", .32, {"d": "l"}), "p_menu": ("iris", .50, {"a": (777, 471)})}


def tr(n, prev):
    """Çekime hangi geçişle girilir: liste > bölme/açma > telefonun iki ucu arasında ayraç > aynı yerde düz kesme."""
    if n in Q: return Q[n]
    a, b = prev.split("+"), n.split("+")
    if len(b) == 2 and len(a) == 1: return "split", .34, {"d": 1 if a[0][0] in LEFT else -1}
    if len(a) == 2 and len(b) == 1: return "open", .30, {"d": -1 if b[0][0] in LEFT else 1}
    if len(a) == len(b) == 1 and (a[0][0] in LEFT) != (b[0][0] in LEFT) and "q" not in (a[0][0], b[0][0]): return "sweep", .26, {"d": -1 if b[0][0] in LEFT else 1}
    return None


TR = {n: tr(n, p) for p, n in zip(X.ORDER, X.ORDER[1:]) if tr(n, p)}


def frame(t):
    O = X.ORDER; i = max([j for j, n in enumerate(O) if X.T[n][0] <= t + 1e-6] or [0])
    for j in (i, i + 1):
        if 0 < j < len(O) and O[j] in TR:
            kd, d, k = TR[O[j]]; a = X.T[O[j]][0] - d * .5
            if a <= t < a + d: s = skia.Surface(W, H); globals()["t_" + kd](s.getCanvas(), layer(O[j - 1], t), layer(O[j], t), (t - a + .5 / FPS) / d, k); return s.makeImageSnapshot()
    return layer(O[i], t)


def part(a):
    global FR
    FR, f0, f1, out = a; p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", "%dx%d" % (W, H), "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-pix_fmt", "yuv420p", "-threads", "1", out], stdin=subprocess.PIPE)
    for f in range(f0, f1): p.stdin.write(frame(f / FPS).toarray(colorType=skia.kRGBA_8888_ColorType).tobytes())
    p.stdin.close(); assert p.wait() == 0; return out


if __name__ == "__main__":
    if sys.argv[1] == "sheet":
        FR = sys.argv[2]; N = 7; w, h = 300, 169; L = sys.argv[4:]; S = skia.Surface(N * w, h * len(L)); C = S.getCanvas()
        for j, n in enumerate(L):
            kd, d, _ = TR[n]; a = X.T[n][0] - d * .5; [C.drawImageRect(frame(a + d * i / (N - 1) * .98), skia.Rect.MakeXYWH(i * w, j * h, w, h), LIN) for i in range(N)]
        S.makeImageSnapshot().save(sys.argv[3], skia.kJPEG, 88)
    else:
        a = sys.argv; out = a[2]; f0, f1 = round((float(a[3]) if len(a) > 3 else 0) * FPS), round((float(a[4]) if len(a) > 4 else X.TOTAL) * FPS); N = max(4, (f1 - f0) // 240); c = [f0 + (f1 - f0) * i // N for i in range(N + 1)]; J = [(a[1], c[i], c[i + 1], "%s.p%03d.mp4" % (out, i)) for i in range(N)]
        with ProcessPoolExecutor(4) as e: P = list(e.map(part, J))
        open(out + ".txt", "w").write("".join("file '%s'\n" % os.path.abspath(p) for p in P)); subprocess.check_call(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", out + ".txt", "-c", "copy", out]); [os.remove(p) for p in P + [out + ".txt"]]; print("kurgu hazır", f1 - f0, "kare")
