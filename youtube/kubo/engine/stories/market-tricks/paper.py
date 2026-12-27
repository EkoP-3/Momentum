"""Kesme kâğıt çizim araçları (skia, 1280x720)."""
import glob, math, os, random, sys
import numpy as np, skia
HERE = os.path.dirname(os.path.realpath(__file__)); sys.path.insert(0, HERE)
import art as A
from art import hx, pt, font, text
W, H = (720, 1280) if os.environ.get("VERT") else (1280, 720); GEN = os.path.expanduser("~/town-story-engine/assets/generated/mk_")
SPR_DIR = os.environ.get("MK_SPRITES", "/tmp/claude-0/s/413832936471/scratchpad/mk")
INK, RED, BLUE, YEL, GRN, CREAM, WHITE, PURP = "#26272d", "#d8302f", "#1f5fae", "#ffd23f", "#3f8a5b", "#f6eedc", "#fffdf6", "#5a2f8f"
LIN = skia.SamplingOptions(skia.CubicResampler.Mitchell()); SHD = skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 7)


def sm(t, a, b): x = min(1.0, max(0.0, (t - a) / max(1e-6, b - a))); return x * x * (3 - 2 * x)
def lin(t, a, b): return min(1.0, max(0.0, (t - a) / max(1e-6, b - a)))
def lerp(a, b, u): return a + (b - a) * u


def pop(t, t0, d=0.30):
    """0 -> 1 with a springy overshoot."""
    if t <= t0: return 0.0
    x = min(1.0, (t - t0) / d) - 1; return 1 + 2.3 * x ** 3 + 1.3 * x ** 2


def boil(seed, t, a=0.6): return a * (random.Random("%s%d" % (seed, int(t * 6))).random() * 2 - 1)      # stop-motion jitter, 6 per second


# ------------------------------------------------------------------ sprites
from story_poses import KP, MP, IT  # noqa: E402
_S = {}


def _bake(f, m=9):
    a = skia.Image.open(f).toarray(colorType=skia.kRGBA_8888_ColorType); al = a[..., 3]; ys, xs = np.where(al > 20); p = m + 14; a = a[max(0, ys.min() - 1):ys.max() + 2, max(0, xs.min() - 1):xs.max() + 2]; im = skia.Image.fromarray(np.ascontiguousarray(a), colorType=skia.kRGBA_8888_ColorType); w, h = im.width() + 2 * p, im.height() + 2 * p
    s = skia.Surface(w, h); c = s.getCanvas(); c.clear(0); q = skia.Paint(ColorFilter=skia.ColorFilters.Blend(hx("#000000"), skia.BlendMode.kSrcIn)); wh = skia.Paint(ColorFilter=skia.ColorFilters.Blend(hx("#fffdf6"), skia.BlendMode.kSrcIn), ImageFilter=skia.ImageFilters.Dilate(5, 5, None))
    q2 = skia.Paint(ColorFilter=skia.ColorFilters.Blend(hx("#000000"), skia.BlendMode.kSrcIn), ImageFilter=skia.ImageFilters.Blur(4, 4, skia.TileMode.kDecal, skia.ImageFilters.Dilate(4, 4, None)), Alphaf=0.34)
    c.drawImage(im, p + 5, p + 7, skia.SamplingOptions(), q2); c.drawImage(im, p, p, skia.SamplingOptions(), wh); c.drawImage(im, p, p); return s.makeImageSnapshot(), p, im.height()


def sprite(n):
    if n not in _S:
        k = n[0]; names = {"k": KP, "m": MP, "i": IT}[k]; i = names.index(n[2:]); f = "%s/%s/frames/%04d.png" % (SPR_DIR, {"k": "sp_kubo", "m": "sp_morris", "i": "sp_items"}[k], i + 1); fs = sorted(glob.glob(os.path.dirname(f) + "/*.png")); _S[n] = _bake(f if os.path.exists(f) else fs[i] if i < len(fs) else fs[0])
    return _S[n]


class Page:
    def __init__(s, c, t): s.c, s.t = c, t

    def bg(s, col, pat=None, col2="#ffffff"):
        c = s.c; c.clear(hx(col))
        if pat == "rays":
            for i in range(12): a = math.radians(30 * i + s.t * 3); p = skia.Path(); p.moveTo(W / 2, H / 2); p.lineTo(W / 2 + 1100 * math.cos(a), H / 2 + 1100 * math.sin(a)); p.lineTo(W / 2 + 1100 * math.cos(a + 0.26), H / 2 + 1100 * math.sin(a + 0.26)); p.close(); c.drawPath(p, pt(col2, 46))
        if pat == "dots":
            for i in range(17):
                for j in range(10): c.drawCircle(40 + i * 78 + (39 if j % 2 else 0), 30 + j * 76, 9, pt(col2, 50))
        if pat == "check":
            for i in range(16):
                for j in range(9):
                    if (i + j) % 2: c.drawRect(skia.Rect.MakeXYWH(i * 80, j * 80, 80, 80), pt(col2, 34))
        if pat == "table":
            c.drawRect(skia.Rect(0, 540, W, H), pt(col2)); c.drawRect(skia.Rect(0, 540, W, 550), pt("#000000", 30))

    def cut(s, path, col, sh=(6, 9), stroke=None, a=1.0):
        c = s.c
        if sh: q = skia.Paint(AntiAlias=True, Color=skia.Color(30, 20, 10, int(80 * a)), MaskFilter=SHD); c.save(); c.translate(*sh); c.drawPath(path, q); c.restore()
        c.drawPath(path, pt(col, int(255 * a)));
        if stroke: c.drawPath(path, pt(stroke[0], int(255 * a), stroke[1]))

    def rect(s, x, y, w, h, col, r=10, rot=0, **k):
        s.c.save(); s.c.translate(x, y); s.c.rotate(rot); p = skia.Path(); p.addRoundRect(skia.Rect(-w / 2, -h / 2, w / 2, h / 2), r, r); s.cut(p, col, **k); s.c.restore()

    def circ(s, x, y, r, col, **k): p = skia.Path(); p.addCircle(x, y, r); s.cut(p, col, **k)
    def poly(s, pts, col, **k): p = skia.Path(); p.moveTo(*pts[0]); [p.lineTo(*q) for q in pts[1:]]; p.close(); s.cut(p, col, **k)

    def blob(s, pts, col, **k):
        """Closed smooth outline through points."""
        n = len(pts); p = skia.Path(); m = lambda a, b: ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)  # noqa: E731
        p.moveTo(*m(pts[-1], pts[0])); [p.quadTo(*pts[i], *m(pts[i], pts[(i + 1) % n])) for i in range(n)]; p.close(); s.cut(p, col, **k)

    def txt(s, x, y, st, sz, col=INK, rot=0, **k): text(s.c, st, x, y, sz, col, rot=rot, **k)

    def label(s, x, y, st, sz, fg=WHITE, bg=RED, rot=0, k=1.0, pad=0.42):
        if k <= 0.01: return
        w = font(sz).measureText(st) + sz * pad * 2; s.c.save(); s.c.translate(x, y); s.c.rotate(rot); s.c.scale(k, k); s.rect(0, 0, w, sz * 1.45, bg, sz * 0.14); text(s.c, st, 0, 0, sz, fg); s.c.restore()

    def spr(s, n, x, y, h, rot=0, flip=False, a=1.0, k=1.0, sx=1.0, mid=False, seed=None):
        """Cut-out figure; x, y is the foot point (or the middle), h its height."""
        if k <= 0.01: return
        im, p, ih = sprite(n); z = h / ih * k; c = s.c; c.save(); c.translate(x, y); c.rotate(rot + boil(seed or n, s.t, 0.7)); c.scale((-z if flip else z) * sx, z); q = skia.Paint(AntiAlias=True, Alphaf=a); c.drawImage(im, -im.width() / 2, -(im.height() / 2) if mid else -(ih + p), LIN, q); c.restore()

    def pic(s, n, x, y, w, rot=0, k=1.0, sx=1.0, sh=True):
        """Printed picture (tag, receipt, sign) with a paper shadow."""
        if k <= 0.01 or abs(sx) < 0.01: return
        im = _S.setdefault("p" + n, None) or skia.Image.open(GEN + n + ".png"); _S["p" + n] = im; h = w * im.height() / im.width(); s.c.save(); s.c.translate(x, y); s.c.rotate(rot); s.c.scale(k * sx, k); r = skia.Rect(-w / 2, -h / 2, w / 2, h / 2)
        if sh: s.c.drawRect(r.makeOffset(6, 9), skia.Paint(AntiAlias=True, Color=skia.Color(30, 20, 10, 80), MaskFilter=SHD))
        s.c.drawImageRect(im, r, LIN); s.c.restore(); return h

    def arrow(s, pts, col=INK, w=9, u=1.0):
        """Hand-drawn arrow along points, drawn up to u."""
        p = skia.Path(); p.moveTo(*pts[0])
        if len(pts) == 3: p.quadTo(*pts[1], *pts[2])
        else: [p.lineTo(*q) for q in pts[1:]]
        m = skia.PathMeasure(p, False); L = m.getLength(); d = skia.Path(); m.getSegment(0, L * u, d, True); s.c.drawPath(d, pt(col, stroke=w))
        if u > 0.12:
            q, v = m.getPosTan(L * u); a = math.atan2(v.fY, v.fX)
            for z in (2.6, -2.6): s.c.drawLine(q.fX, q.fY, q.fX + 3.4 * w * math.cos(a + z), q.fY + 3.4 * w * math.sin(a + z), pt(col, stroke=w))

    def eyes(s, x, y, r, look=(0, 0), shut=0.0, gap=1.25):
        for g in (-gap, gap):
            if shut > 0.6: s.c.drawArc(skia.Rect(x + g * r - r * 0.7, y - r * 0.5, x + g * r + r * 0.7, y + r * 0.5), 10, 160, False, pt(INK, stroke=r * 0.24)); continue
            s.c.drawOval(skia.Rect(x + g * r - r, y - r * 1.1, x + g * r + r, y + r * 1.1), pt("#ffffff")); s.c.drawOval(skia.Rect(x + g * r - r, y - r * 1.1, x + g * r + r, y + r * 1.1), pt(INK, stroke=r * 0.13)); s.c.drawCircle(x + g * r + look[0] * r * 0.42, y + look[1] * r * 0.45, r * 0.46, pt(INK))
            if shut > 0: p = skia.Path(); p.addArc(skia.Rect(x + g * r - r, y - r * 1.1, x + g * r + r, y + r * 1.1), 180, 180); p.close(); s.c.drawPath(p, pt("#c9b8a4"))

    def legs(s, x, y, w, L, t, col=INK):
        for g in (-1, 1): d = 14 * math.sin(t * 9 + (0 if g > 0 else math.pi)); s.c.drawLine(x + g * w, y, x + g * w + d * 0.3, y + L + min(0, d), pt(col, stroke=11)); s.c.drawLine(x + g * w + d * 0.3, y + L + min(0, d), x + g * w + 20, y + L + min(0, d), pt(col, stroke=13))

    def star(s, x, y, r, col=YEL, rot=0): p = skia.Path(); [(p.lineTo if i else p.moveTo)(x + (r if i % 2 == 0 else r * 0.42) * math.cos(math.radians(rot + i * 36 - 90)), y + (r if i % 2 == 0 else r * 0.42) * math.sin(math.radians(rot + i * 36 - 90))) for i in range(10)]; p.close(); s.cut(p, col, (3, 4))

    def head(s, x, y, r, i, look=(0, 0), brow=0.0):
        """Paper shopper: round head, hair, little body."""
        sk, hr, sh = [("#f2c9a0", "#5a3a22", "#3c7bd0"), ("#c98d5e", "#22181a", "#e8a72f"), ("#f7d9ba", "#d9a441", "#7a4fb0"), ("#8a5a3a", "#1b1416", "#3f8a5b"), ("#f0c3a0", "#a83a2a", "#5f6b7a"), ("#e6b088", "#8f8a86", "#c8566f")][i % 6]
        p = skia.Path(); p.addRoundRect(skia.Rect(x - r * 1.05, y + r * 0.85, x + r * 1.05, y + r * 2.6), r * 0.5, r * 0.5); s.cut(p, sh); s.circ(x, y, r, sk); h = skia.Path(); h.addArc(skia.Rect(x - r * 1.06, y - r * 1.1, x + r * 1.06, y + r * 0.9), 180, 180); h.close(); s.c.drawPath(h, pt(hr))
        for g in (-1, 1): s.c.drawCircle(x + g * r * 0.36 + look[0] * r * 0.2, y + r * 0.12 + look[1] * r * 0.2, r * 0.11, pt(INK)); (s.c.drawLine(x + g * r * 0.2, y - r * 0.20, x + g * r * 0.55, y - r * 0.20 - (brow * r * 0.25 if g > 0 else 0), pt(INK, stroke=r * 0.09)) if brow else None)
        s.c.drawArc(skia.Rect(x - r * 0.28, y + r * 0.22, x + r * 0.28, y + r * 0.62), 20, 140, False, pt(INK, stroke=r * 0.08))

    def coin(s, x, y, r, txt_, col="#d08a4e", rim="#9a5a2a", sx=1.0):
        s.c.save(); s.c.translate(x, y); s.c.scale(max(0.05, sx), 1); s.circ(0, 0, r, rim); s.c.drawCircle(0, 0, r * 0.90, pt(col)); s.c.drawCircle(0, 0, r * 0.76, pt(rim, 110, r * 0.035)); text(s.c, txt_, 0, 0, r * 0.72, rim, fit=r * 1.3); s.c.restore()

    def lens(s, x, y, r, inside, zoom=2.0, src=None):
        """Magnifier: redraws `inside(page)` bigger around src."""
        src = src or (x, y); c = s.c; c.save(); c.translate(x, y); c.rotate(42); c.drawRoundRect(skia.Rect(r, -r * 0.11, r * 2.05, r * 0.11), 9, 9, pt("#7a4a26")); c.restore(); s.circ(x, y, r * 1.12, "#c9a13c"); c.save(); p = skia.Path(); p.addCircle(x, y, r); c.clipPath(p, skia.ClipOp.kIntersect, True); c.translate(x, y); c.scale(zoom, zoom); c.translate(-src[0], -src[1]); inside(s); c.restore(); c.drawArc(skia.Rect(x - r * 0.8, y - r * 0.8, x + r * 0.8, y + r * 0.8), 200, 50, False, pt("#ffffff", 170, r * 0.07))

    def shop(s, x, y, w, col=RED, name=""):
        """Little storefront."""
        h = w * 0.72; s.rect(x, y, w, h, "#f3e3c6", 4); s.c.drawRect(skia.Rect(x - w * 0.16, y - h * 0.02, x + w * 0.16, y + h / 2), pt("#4a6d8c"));
        for i in range(6): s.c.drawRect(skia.Rect(x - w * 0.54 + i * w * 0.18, y - h * 0.36, x - w * 0.54 + (i + 1) * w * 0.18, y - h * 0.12), pt(col if i % 2 == 0 else "#fffdf6"))
        if name: s.label(x, y - h * 0.56, name, w * 0.13, WHITE, col)


_N = None
def grain(c):
    """Paper fibres over the whole page."""
    global _N
    if _N is None:
        r = np.random.default_rng(3); n = r.normal(0, 1, (H // 2, W // 2)); n = (n + np.roll(n, 1, 1) + np.roll(n, 2, 1)) / 2.2; g = np.clip(128 + n * 9, 0, 255).astype("uint8"); a = np.dstack([g, g, g, np.full_like(g, 255)]); _N = skia.Image.fromarray(np.ascontiguousarray(a), colorType=skia.kRGBA_8888_ColorType)
    c.drawImageRect(_N, skia.Rect(0, 0, W, H), skia.SamplingOptions(skia.FilterMode.kLinear), skia.Paint(BlendMode=skia.BlendMode.kSoftLight, Alphaf=0.85))
    c.drawRect(skia.Rect(0, 0, W, H), skia.Paint(Shader=skia.GradientShader.MakeRadial((W / 2, H / 2), 820, [skia.Color(0, 0, 0, 0), skia.Color(20, 10, 0, 60)], [0.62, 1.0])))
