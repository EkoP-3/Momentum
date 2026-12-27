"""Uzun videonun kurgusu: 3D kareler + kâğıt sahneler + geçişler (1280x720, 24 kare/sn).
python compose.py <3D kare klasörü> <çıktı.mp4> [t0 t1]      python compose.py sheet <3D> <out.jpg> <geçiş adı...>"""
import math, os, subprocess, sys, glob
from concurrent.futures import ProcessPoolExecutor
import numpy as np, skia
import shots as X, pages as G
from paper import W, H, sm, lin, lerp, pt, hx, sprite, LIN, RED, INK
FPS = 24; FR = ""; FULL = (0, 0, W, H); FPS24 = X.FPS24
_I = {}


def src3d(n, t):
    fps = 24 if n in FPS24 else 12; i = max(0, int((t - X.start(n)) * fps + 1e-4)) + 1; k = (n, "l")
    if k not in _I: _I[k] = sorted(int(os.path.basename(f)[:-4]) for f in glob.glob("%s/%s/frames/*.png" % (FR, n)))
    L = _I[k]
    if not L: return None
    j = max([q for q in L if q <= i] or L[:1]); key = (n, j)
    if key not in _I:
        for o in [q for q in _I if q[0] != n and q[1] != "l"][:-6]: _I.pop(o)
        _I[key] = skia.Image.open("%s/%s/frames/%04d.png" % (FR, n, j))
    return _I[key]


G.SRC = src3d


def layer(n, t):
    """Whole picture of shot n at time t (before its start: first frame; after its end: goes on / holds)."""
    s = skia.Surface(W, H); c = s.getCanvas()
    if n[:2] == "d_": G.draw(n, c, max(t, X.start(n) + 0.001))
    else:
        im = src3d(n, min(max(t, X.start(n)), X.start(n) + X.dur(n) - 0.001)); c.clear(hx("#c8c8c8"))
        if im: c.drawImageRect(im, skia.Rect(0, 0, W, H), LIN)
        else: G.text(c, n, W / 2, H / 2, 60, INK)
    return s.makeImageSnapshot()


def put(c, im, m=None, alpha=1.0, blur=(0, 0)):
    """Draw a picture with a transform; edges mirror so nothing empty shows."""
    p = skia.Paint(AntiAlias=True, Alphaf=alpha, Shader=im.makeShader(skia.TileMode.kMirror, skia.TileMode.kMirror, skia.SamplingOptions(skia.FilterMode.kLinear), m or skia.Matrix()))
    if blur[0] > 0.4 or blur[1] > 0.4: p.setImageFilter(skia.ImageFilters.Blur(blur[0], blur[1], skia.TileMode.kClamp, None)); c.saveLayer(None, skia.Paint(ImageFilter=skia.ImageFilters.Blur(blur[0], blur[1], skia.TileMode.kClamp, None))); p.setImageFilter(None); c.drawPaint(p); c.restore(); return
    c.drawPaint(p)


def io(u): return u * u * (3 - 2 * u)
def io5(u): return u ** 3 * (u * (6 * u - 15) + 10)


def rmap(a, b, uni=True):
    """Matrix taking rect a (cx, cy, w, h) onto rect b."""
    sx, sy = b[2] / a[2], b[3] / a[3]
    if uni: sx = sy = math.sqrt(sx * sy)
    m = skia.Matrix(); m.setScale(sx, sy); m.postTranslate(b[0] - a[0] * sx, b[1] - a[1] * sy); return m


F_ = (W / 2, H / 2, W, H)
# ------------------------------------------------------------------ geçişler: f(c, A, B, u, k)  u 0..1


def t_match(c, A, B, u, k):
    """Same object in both pictures: it travels from its place in A to its place in B."""
    a, b = k.get("a", F_), k.get("b", F_); e = io5(u); g = lambda i: math.exp(lerp(math.log(a[i]), math.log(b[i]), e)); w, h = g(2), g(3)  # noqa: E731
    q = (w - a[2]) / (b[2] - a[2]) if abs(b[2] - a[2]) > 1 else e; r = (lerp(a[0], b[0], q), lerp(a[1], b[1], q), w, h); d = abs(math.log(b[2] / a[2])) * 4 * u * (1 - u); bl = (d * 1.1, d * 1.1)
    inside = k.get("mode", "in" if b[2] >= W else "out" if a[2] >= W else "mix")
    if inside == "grow":                                                      # the thing itself steps out first, then its page opens around it
        put(c, A, rmap(a, r), blur=bl); m = rmap(b, r, False); f = m.mapRect(skia.Rect(0, 0, W, H)); v = io(lin(u, 0.40, 0.92)); q = skia.Rect(r[0] - w / 2, r[1] - h / 2, r[0] + w / 2, r[1] + h / 2); z = skia.Rect(lerp(q.left(), f.left(), v), lerp(q.top(), f.top(), v), lerp(q.right(), f.right(), v), lerp(q.bottom(), f.bottom(), v)); ra = 10 * (1 - v)
        c.drawRoundRect(z.makeOutset(3, 3), ra, ra, skia.Paint(Color=skia.Color(0, 0, 0, int(90 * sm(u, 0.1, 0.4) * (1 - v * v))), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 14))); c.save(); pa = skia.Path(); pa.addRoundRect(z, ra, ra); c.clipPath(pa, skia.ClipOp.kIntersect, True); put(c, B, m, alpha=sm(u, 0.06, 0.34)); c.restore()
    elif inside == "in": put(c, A, rmap(a, r), blur=bl); c.save(); p = _tilt(r, k.get("rot", 0) * (1 - e), 8 * (1 - e)); c.clipPath(p, skia.ClipOp.kIntersect, True); m = rmap(b, r, False); m = _rot(m, r, k.get("rot", 0) * (1 - e)); put(c, B, m, alpha=sm(u, 0.12, 0.42)); c.restore()
    elif inside == "out": put(c, B, rmap(b, r), blur=bl); c.save(); p = _tilt(r, k.get("rot", 0) * e, 8 * e); c.clipPath(p, skia.ClipOp.kIntersect, True); m = _rot(rmap(a, r, False), r, k.get("rot", 0) * e); put(c, A, m, alpha=1 - sm(u, 0.58, 0.88)); c.restore()
    else: put(c, A, rmap(a, r)); put(c, B, rmap(b, r), alpha=sm(u, 0.35, 0.65))


def _tilt(r, a, rad_=0): p = skia.Path(); p.addRoundRect(skia.Rect(r[0] - r[2] / 2, r[1] - r[3] / 2, r[0] + r[2] / 2, r[1] + r[3] / 2), rad_, rad_); m = skia.Matrix(); m.setRotate(a, r[0], r[1]); p.transform(m); return p
def _rot(m, r, a): q = skia.Matrix(); q.setRotate(a, r[0], r[1]); m.postConcat(q); return m


def t_whip(c, A, B, u, k):
    """Whip pan: both pictures move the same way, blurred along the way. d = direction the camera goes."""
    dx, dy = {"r": (1, 0), "l": (-1, 0), "d": (0, 1), "u": (0, -1)}[k.get("d", "r")]; e = io5(u); v = 30 * u * u * (1 - u) * (1 - u) * (0.17 / max(0.17, k["dur"])); b = 95 * v / 1.9
    s = skia.Surface(W, H); q = s.getCanvas(); q.drawImage(A, -dx * W * e, -dy * H * e); q.drawImage(B, dx * W * (1 - e), dy * H * (1 - e))
    put(c, s.makeImageSnapshot(), blur=(b * abs(dx) * 0.55, b * abs(dy) * 0.55))


def t_push(c, A, B, u, k):
    """Paper pages slide past each other, with a torn-edge shadow."""
    dx, dy = {"r": (1, 0), "l": (-1, 0), "d": (0, 1), "u": (0, -1)}[k.get("d", "r")]; e = io5(u); c.drawImage(A, -dx * W * e * 0.35, -dy * H * e * 0.35); x, y = dx * W * (1 - e), dy * H * (1 - e); c.save(); c.translate(x, y); c.drawRect(skia.Rect(-4, -4, W + 4, H + 4), skia.Paint(Color=skia.Color(0, 0, 0, 120), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 22))); c.drawImage(B, 0, 0); c.restore()


def _page(c, im, ang, k=None, back="#f7efdb"):
    """A page hinged on the left edge, turned by ang (0 flat, 180 turned over)."""
    a = math.radians(ang); D = 2300.0; x = W * math.cos(a); z = W * math.sin(a); s = D / (D - z * 0.62); X1 = x * s; dy = (s - 1) * H / 2; pts = [skia.Point(0, 0), skia.Point(W, 0), skia.Point(W, H), skia.Point(0, H)]; dst = [skia.Point(0, 0), skia.Point(X1, -dy), skia.Point(X1, H + dy), skia.Point(0, H)]
    if abs(X1) < 3: return
    m = skia.Matrix(); m.setPolyToPoly(pts, dst); c.save(); c.concat(m); sh = math.sin(a)
    if ang < 90: c.drawImage(im, 0, 0, skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)); c.drawRect(skia.Rect(0, 0, W, H), skia.Paint(Shader=skia.GradientShader.MakeLinear([(0, 0), (W, 0)], [skia.Color(0, 0, 0, int(120 * sh)), skia.Color(0, 0, 0, int(26 * sh))])))
    else: c.drawRect(skia.Rect(0, 0, W, H), pt(back)); c.drawRect(skia.Rect(0, 0, W, H), skia.Paint(Shader=skia.GradientShader.MakeLinear([(0, 0), (W, 0)], [skia.Color(60, 40, 10, int(110 * sh)), skia.Color(60, 40, 10, 10)])))
    c.restore()


def _pshadow(c, ang, dark=120):
    a = math.radians(ang); x = max(0, W * math.cos(a)); g = math.sin(a); c.drawRect(skia.Rect(0, 0, W, H), skia.Paint(Shader=skia.GradientShader.MakeLinear([(x - 60, 0), (x + 420 * g + 1, 0)], [skia.Color(0, 0, 0, int(dark * g)), skia.Color(0, 0, 0, 0)])))


def t_page(c, A, B, u, k): a = 180 * io5(u); c.drawImage(B, 0, 0); _pshadow(c, a); _page(c, A, a)          # A turns away
def t_flip(c, A, B, u, k): a = 180 * (1 - io5(u)); c.drawImage(A, 0, 0); _pshadow(c, a); _page(c, B, a)    # B swings in like a page


def t_slide(c, A, B, u, k):
    """A sheet of paper lands on the scene (or leaves it)."""
    out = k.get("out"); e = io5(u); v = e if out else 1 - e; c.drawImage(B if out else A, 0, 0); c.drawRect(skia.Rect(0, 0, W, H), pt("#000000", int(90 * (1 - v)))); c.save(); c.translate(W / 2, H / 2 + (-1 if out else 1) * H * 1.15 * v); c.rotate((-7 if out else 7) * v); c.translate(-W / 2, -H / 2); c.drawRect(skia.Rect(0, 6, W, H + 14), skia.Paint(Color=skia.Color(0, 0, 0, 130), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 24))); c.drawImage(A if out else B, 0, 0); c.restore()


def t_wipe(c, A, B, u, k):
    """Something big passes the lens, the next place is behind it. ob = cart | post | can | box."""
    d = 1 if k.get("d", "r") == "r" else -1; ob = k.get("ob", "post"); w = {"cart": 900, "post": 260, "can": 620, "box": 760}[ob]; e = u + 0.10 * math.sin(2 * math.pi * u) * -1; x = lerp(W + w / 2 + 40, -w / 2 - 40, e) if d > 0 else lerp(-w / 2 - 40, W + w / 2 + 40, e); pan = 70 * d
    L, R = (A, B) if d > 0 else (B, A); c.save(); c.clipRect(skia.Rect(-10, 0, x, H), skia.ClipOp.kIntersect, True); put(c, L, skia.Matrix.Translate(-pan * (io(u) if d > 0 else io(u) - 1), 0)); c.restore(); c.save(); c.clipRect(skia.Rect(x, 0, W + 10, H), skia.ClipOp.kIntersect, True); put(c, R, skia.Matrix.Translate(-pan * (io(u) - 1 if d > 0 else io(u)), 0)); c.restore()
    v = (W + w) / (k["dur"] * FPS); bl = skia.ImageFilters.Blur(v * 0.16, 0, skia.TileMode.kDecal, None); c.saveLayer(None, skia.Paint(ImageFilter=bl))
    if ob == "post":
        g = skia.GradientShader.MakeLinear([(x - w / 2, 0), (x + w / 2, 0)], [hx("#5c636c"), hx("#b9c0c8"), hx("#8b929b"), hx("#3e444c")], [0, 0.3, 0.7, 1.0]); c.drawRect(skia.Rect(x - w / 2, -60, x + w / 2, H + 60), skia.Paint(Shader=g)); [c.drawRoundRect(skia.Rect(x - 13, 20 + 88 * i, x + 13, 74 + 88 * i), 13, 13, pt("#2a2e34")) for i in range(9)]
    elif ob == "can": im, p, h = sprite("i:can"); c.save(); c.translate(x, H / 2); c.rotate(-d * 400 * u); z = 1000 / h; c.scale(z, z); c.drawImage(im, -im.width() / 2, -im.height() / 2, LIN); c.restore()
    elif ob == "box": c.drawRect(skia.Rect(x - w / 2, -40, x + w / 2, H + 40), pt("#1766b0")); G.A.duck(c, x, H * 0.55, 190)
    else: im, p, h = sprite("i:cart"); c.save(); c.translate(x, H / 2 + 30); c.scale(d * -1100 / h, 1100 / h); c.drawImage(im, -im.width() / 2, -im.height() / 2, LIN); c.restore()
    c.restore()


def t_doors(c, A, B, u, k):
    """Automatic glass doors slide shut over A and open on B."""
    s = sm(u, 0.0, 0.42) - sm(u, 0.55, 1.0); im = A if u < 0.485 else B; z = 1 + 0.10 * (u if u < 0.485 else u - 1); m = skia.Matrix(); m.setScale(z, z, W / 2, H / 2); put(c, im, m)
    for g in (-1, 1):
        x = W / 2 + g * (W / 2 + 30) * (1 - s); c.save(); c.translate(x if g > 0 else x - W / 2 - 20, 0); c.drawRect(skia.Rect(0, 0, W / 2 + 20, H), skia.Paint(Shader=skia.GradientShader.MakeLinear([(0, 0), (W / 2, H)], [hx("#bfe0ea", 235), hx("#e9f6fa", 245), hx("#a9d0dd", 235)]))); c.drawRect(skia.Rect(0, 0, W / 2 + 20, H), pt("#4b525b", stroke=54)); c.drawRect(skia.Rect(60, H * 0.60, W / 2 - 40, H * 0.66), pt(RED)); c.drawRect(skia.Rect(W / 2 - 22 if g < 0 else 0, 0, W / 2 + 20 if g < 0 else 42, H), pt("#2f343b")); c.restore()


def t_hinge(c, A, B, u, k):
    """One door closes on A and opens on B. style = fridge | home."""
    home = k.get("style") == "home"; s = surf_door(home); ang = 180 * io5(u); im = A if ang < 90 else B; z = 1 + 0.06 * (u if ang < 90 else u - 1); m = skia.Matrix(); m.setScale(z, z, W / 2, H / 2); put(c, im, m); a = math.radians(ang); x = math.sin(a); D = 1500.0; cz = abs(math.cos(a)); q = D / (D - 620 * cz); dy = (q - 1) * H / 2; hx_ = 0 if ang >= 90 else W; X1 = (W * x if ang >= 90 else W - W * x); mm = skia.Matrix()
    src = [skia.Point(0, 0), skia.Point(W, 0), skia.Point(W, H), skia.Point(0, H)]; dst = [skia.Point(hx_, 0), skia.Point(X1, -dy), skia.Point(X1, H + dy), skia.Point(hx_, H)] if ang >= 90 else [skia.Point(X1, -dy), skia.Point(hx_, 0), skia.Point(hx_, H), skia.Point(X1, H + dy)]
    if x > 0.004: mm.setPolyToPoly(src, dst); c.save(); c.concat(mm); c.drawImage(s, 0, 0, skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)); c.drawRect(skia.Rect(0, 0, W, H), pt("#000000", int(80 * cz))); c.restore()


def surf_door(home):
    k = ("door", home)
    if k in _I: return _I[k]
    s = skia.Surface(W, H); c = s.getCanvas()
    if home:
        c.clear(hx("#8f3b2c")); [(c.drawRoundRect(skia.Rect(x, y, x + 470, y + h), 14, 14, pt("#7a2f22")), c.drawRoundRect(skia.Rect(x + 16, y + 16, x + 454, y + h - 16), 10, 10, pt("#9c4636"))) for x in (120, 690) for y, h in ((60, 250), (370, 290))]; c.drawCircle(1210, 370, 30, pt("#d9b04a")); c.drawCircle(1203, 362, 11, pt("#fff1b8"))
    else:
        c.clear(hx("#dfeef4")); c.drawRect(skia.Rect(0, 0, W, H), skia.Paint(Shader=skia.GradientShader.MakeLinear([(0, 0), (W, H)], [hx("#cfe6ef"), hx("#f4fbfd"), hx("#c2dde8"), hx("#eaf6fa")]))); c.drawRect(skia.Rect(0, 0, W, H), pt("#3a4048", stroke=80)); c.drawRoundRect(skia.Rect(1090, 190, 1128, 540), 18, 18, pt("#8f99a4")); [c.drawLine(120 + 170 * i, 640, 420 + 170 * i, 90, pt("#ffffff", 120, 46)) for i in (0, 1, 4)]
    _I[k] = s.makeImageSnapshot(); return _I[k]


def t_strip(c, A, B, u, k):
    """A receipt shoots up over the whole picture; when it has passed, the next picture is there."""
    im = G._S.setdefault("receipt_full", None) or skia.Image.open(G.GEN + "receipt1_long.png"); G._S["receipt_full"] = im; w = W * 1.04; h = w * im.height() / im.width(); L = min(h, 2600); y = lerp(H + 30, -L - 30, u + 0.09 * -math.sin(2 * math.pi * u)); e = io(u); c.save(); c.clipRect(skia.Rect(0, 0, W, y + 5)); put(c, A, skia.Matrix.Translate(0, -90 * e)); c.restore(); c.save(); c.clipRect(skia.Rect(0, y + L - 5, W, H)); put(c, B, skia.Matrix.Translate(0, 90 * (1 - e))); c.restore()
    v = (L + H) / (k["dur"] * FPS); c.saveLayer(None, skia.Paint(ImageFilter=skia.ImageFilters.Blur(0, v * 0.10, skia.TileMode.kDecal, None))); c.drawImageRect(im, skia.Rect(0, 0, im.width(), im.height() * L / h), skia.Rect(W / 2 - w / 2, y, W / 2 + w / 2, y + L), LIN); c.restore()


def t_iris(c, A, B, u, k):
    """Circle grows from a round thing in A, B is inside it and settles from its own round thing."""
    a, b = k.get("a", (W / 2, H / 2, 40)), k.get("b", (W / 2, H / 2)); e = io5(u); R = math.exp(lerp(math.log(max(6, a[2])), math.log(1500), e)); x, y = lerp(a[0], b[0], sm(e, 0, 0.5)), lerp(a[1], b[1], sm(e, 0, 0.5)); z = min(1.0, R / b[2]) if len(b) > 2 else 1 + 0.22 * (1 - e); put(c, A, rmap((a[0], a[1], 100, 100), (lerp(a[0], x, 1), lerp(a[1], y, 1), 100 * (1 + 0.5 * e), 100 * (1 + 0.5 * e)))); p = skia.Path(); p.addCircle(x, y, R); c.drawCircle(x, y, R + 9, pt(k.get("rim", "#fffdf6"))); c.save(); c.clipPath(p, skia.ClipOp.kIntersect, True); put(c, B, rmap((b[0], b[1], 100, 100), (x, y, 100 * z, 100 * z))); c.restore()


def t_fade(c, A, B, u, k): c.drawImage(A, 0, 0); c.drawImage(B, 0, 0, skia.SamplingOptions(), skia.Paint(Alphaf=io(u)))


from transitions import TR  # noqa: E402
for _n, _v in TR.items(): _v[2]["dur"] = _v[1]


def at_time(t):
    """Shot at time t and the transition running, if any."""
    i = max([j for j, n in enumerate(X.ORDER) if X.start(n) <= t + 1e-6] or [0]); return i


def frame(t):
    i = at_time(t); O = X.ORDER
    for j in (i, i + 1):
        if 0 < j < len(O) and O[j] in TR:
            kd, d, k = TR[O[j]]; c0 = X.start(O[j]); a = c0 - d * k.get("pre", 0.5)
            if a <= t < a + d: s = skia.Surface(W, H); globals()["t_" + kd](s.getCanvas(), layer(O[j - 1], t), layer(O[j], t), (t - a + 0.5 / FPS) / d, k); return s.makeImageSnapshot()
    return layer(O[i], t)


def part(a):
    global FR
    FR, f0, f1, out = a; p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", "%dx%d" % (W, H), "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "15", "-pix_fmt", "yuv420p", "-threads", "1", out], stdin=subprocess.PIPE)
    for f in range(f0, f1): p.stdin.write(frame(f / FPS).toarray(colorType=skia.kRGBA_8888_ColorType).tobytes())
    p.stdin.close(); assert p.wait() == 0; return out


def movie(fr, out, t0, t1, n=4):
    f0, f1 = round(t0 * FPS), round(t1 * FPS); N = max(n, (f1 - f0) // 240); c = [f0 + (f1 - f0) * i // N for i in range(N + 1)]; L = [(fr, c[i], c[i + 1], "%s.p%03d.mp4" % (out, i)) for i in range(N)]
    with ProcessPoolExecutor(n) as e: P = list(e.map(part, L))
    open(out + ".txt", "w").write("".join("file '%s'\n" % os.path.abspath(p) for p in P)); subprocess.check_call(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", out + ".txt", "-c", "copy", out]); [os.remove(p) for p in P + [out + ".txt"]]


if __name__ == "__main__":
    if sys.argv[1] == "sheet":
        FR = sys.argv[2]; N = 8; w, h = 300, 169; names = sys.argv[4:]; S = skia.Surface(N * w, h * len(names)); C = S.getCanvas()
        for j, n in enumerate(names):
            kd, d, k = TR[n]; a = X.start(n) - d * k.get("pre", 0.5)
            for i in range(N): C.drawImageRect(frame(a - 0.02 + (d + 0.04) * i / (N - 1)), skia.Rect.MakeXYWH(i * w, j * h, w, h), skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear))
            C.drawString("%s %s" % (n, kd), 5, j * h + 14, G.font(13), pt("#ff00aa"))
        S.makeImageSnapshot().save(sys.argv[3], skia.kJPEG, 90)
    else: a = sys.argv; movie(a[1], a[2], float(a[3]) if len(a) > 3 else 0, float(a[4]) if len(a) > 4 else X.TOTAL)
