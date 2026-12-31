"""Her karede yeniden çizilen klasik Roblox tarzı yüz: kalın siyah çizgi, beyaz göz, ayrı kaş, göz kapağı, göz bebeği, ağız.
Kanallar sayı olduğu için ifadeler birbirine akar. draw(ch) -> skia.Image (512x512, saydam)."""
import math, skia
K = (14, 10, 12)
BASE = dict(ew=62, eh=78, ey=196, ex=82, top=0.0, bot=0.0, tilt=0.0, px=0.0, py=0.0, pr=23, by=112, bi=0.0, bw=13, bl=54, mw=70, mo=0.0, mc=0.5, my=346, teeth=0.0, tong=1.0, mx=0, wave=0.0, blush=0.0, sweat=0.0, star=0.0, asym=0.0, tear=0.0)
F = dict(
    idle=dict(mc=0.35), sleep=dict(top=1.0, by=138, mc=0.55, mw=34, blush=0.5), sleepsm=dict(top=1.0, by=138, mc=1.0, mw=62, blush=1.0),
    groggy=dict(top=0.62, bot=0.1, by=140, bi=-6, mc=-0.2, mw=30, wave=0.6), shock=dict(eh=100, ew=70, pr=15, by=74, mo=0.75, mw=40, mc=0.0, tong=0.6, my=362), wide=dict(eh=104, ew=74, pr=13, by=66, mc=-0.15, mw=30, sweat=1),
    squint=dict(top=0.42, bot=0.30, tilt=14, by=140, bi=22, mc=-0.35, mw=52), angry=dict(top=0.26, bot=0.10, tilt=20, by=132, bi=30, bw=17, mc=-0.55, mw=66), grit=dict(top=0.22, bot=0.20, tilt=22, by=130, bi=32, bw=18, mo=0.42, teeth=1.0, mw=92, mc=-0.25, my=352),
    scream=dict(top=0.10, bot=0.10, tilt=24, by=108, bi=34, bw=18, pr=17, mo=1.55, mw=92, mc=-0.1, my=366, teeth=0.35), smirk=dict(top=0.40, bot=0.16, tilt=8, by=126, bi=16, mc=0.75, mw=66, asym=0.9), hero=dict(top=0.36, bot=0.12, tilt=16, by=128, bi=24, bw=17, mc=0.5, mw=78, asym=0.7),
    grin=dict(top=0.18, bot=0.22, by=104, mo=0.75, teeth=1.0, mw=94, mc=0.9), pain=dict(top=0.55, bot=0.5, tilt=-16, by=124, bi=-26, mo=0.6, teeth=1.0, mw=70, mc=-0.5, sweat=1), hit=dict(ew=70, eh=92, pr=12, tilt=-10, by=92, bi=-18, mo=1.0, mw=52, mc=-0.3, tong=1.0),
    worry=dict(eh=88, pr=17, by=104, bi=-24, mc=-0.5, mw=48, wave=1.0, sweat=1), gulp=dict(eh=100, ew=70, pr=11, py=-0.75, by=82, bi=-20, mw=24, mc=-0.4, wave=0.7, sweat=1), awe=dict(eh=104, ew=76, pr=30, star=1.0, by=78, bi=-8, mo=0.45, mw=46, mc=0.6, blush=0.7), dead=dict(top=0.45, bot=0.0, pr=14, by=122, bi=0, mc=0.0, mw=44))


def ch(name, **k): d = dict(BASE); d.update(F[name]); d.update(k); return d


def mix(a, b, u): return {k: a[k] + (b[k] - a[k]) * u for k in a}


def track(t, keys, dur=0.11):
    """keys: [(t, name or dict[, dur])]: snaps with a tiny squash through the change, so it reads as a real expression."""
    cur = None
    for k in keys:
        n = ch(k[1]) if isinstance(k[1], str) else k[1]; d = k[2] if len(k) > 2 else dur
        if cur is None or t >= k[0] + d: cur = n; continue
        if t < k[0]: break
        u = (t - k[0]) / d; u = 1 - (1 - u) ** 3; return mix(cur, n, u)
    return cur


def _p(col, w=0): p = skia.Paint(AntiAlias=True, Color=skia.Color(*col)); (w and (p.setStyle(skia.Paint.kStroke_Style), p.setStrokeWidth(w), p.setStrokeCap(skia.Paint.kRound_Cap), p.setStrokeJoin(skia.Paint.kRound_Join))); return p


def draw(c, size=512):
    sf = skia.Surface(size, size); g = sf.getCanvas(); g.clear(0); g.scale(size / 512, size / 512); black = _p(K)
    if c["blush"] > 0.02:
        for s in (-1, 1): p = _p((240, 90, 100)); p.setAlphaf(0.42 * min(1, c["blush"])); g.drawOval(skia.Rect.MakeXYWH(256 + s * 150 - 38, 268, 76, 40), p)
    for s in (-1, 1):                                                        # eyes
        x, y, w, h = 256 + s * c["ex"], c["ey"], c["ew"], c["eh"]; top = min(1.0, c["top"] + (c["asym"] * 0.10 if s > 0 else 0)); lo = min(1 - top, c["bot"])
        if top > 0.93:
            pa = skia.Path(); pa.moveTo(x - w * 0.62, y + 4); pa.quadTo(x, y + 34, x + w * 0.62, y + 4); g.drawPath(pa, _p(K, 13))
        else:
            ov = skia.Path(); ov.addOval(skia.Rect.MakeXYWH(x - w / 2, y - h / 2, w, h)); yt, yb = y - h / 2 + h * top, y + h / 2 - h * lo; k = s * math.tan(math.radians(c["tilt"])) * w / 2; m = 60 if top < 0.02 else 0; mb = 60 if lo < 0.02 else 0
            lid = skia.Path(); lid.addPoly([skia.Point(x - w, yt - 2 * -k * -1 - m if False else yt + 2 * k - m), skia.Point(x + w, yt - 2 * k - m), skia.Point(x + w, yb + mb), skia.Point(x - w, yb + mb)], True); sh = skia.Op(ov, lid, skia.PathOp.kIntersect_PathOp)
            if sh:
                g.drawPath(sh, _p((255, 255, 255))); g.save(); g.clipPath(sh, skia.ClipOp.kIntersect, True); r = c["pr"]; X, Y = x + c["px"] * (w / 2 - r * 0.55), y + c["py"] * (h / 2 - r * 0.55); g.drawCircle(X, Y, r, black); g.drawCircle(X - r * 0.32, Y - r * 0.36, r * 0.30, _p((255, 255, 255)))
                if c["star"] > 0.05:
                    q = r * 0.62 * c["star"]; st = skia.Path(); st.addPoly([skia.Point(X + math.sin(a * math.pi / 4) * (q if a % 2 == 0 else q * 0.3), Y - math.cos(a * math.pi / 4) * (q if a % 2 == 0 else q * 0.3)) for a in range(8)], True); g.drawPath(st, _p((255, 236, 130)))
                g.restore(); g.drawPath(sh, _p(K, 10))
        bx, by, L, bi = x, c["by"] - (c["asym"] * 22 if s > 0 else 0), c["bl"], c["bi"]; b = skia.Path()                 # brow: bi > 0 inner end down
        xi, xo = x - s * L * 0.72, x + s * L * 0.78; b.moveTo(xi, by + bi); b.quadTo(x + s * 4, by - 14 + bi * 0.2, xo, by + 8 - bi * 0.55); g.drawPath(b, _p(K, c["bw"]))
    x, y, w, o, cv = 256 + c["mx"], c["my"], c["mw"], max(0, c["mo"]), c["mc"]                       # mouth
    if o < 0.06:
        m = skia.Path(); m.moveTo(x - w, y - 14 * cv + c["asym"] * 6)
        if c["wave"] > 0.3: q = w / 2; m.quadTo(x - w + q * 0.5, y - 22, x - w + q, y); m.quadTo(x - w + q * 1.5, y + 22, x, y); m.quadTo(x + q * 0.5, y - 22, x + q, y); m.quadTo(x + q * 1.5, y + 18, x + w, y)
        else: m.cubicTo(x - w * 0.4, y + 26 * cv, x + w * 0.4, y + 26 * cv, x + w, y - 16 * cv - c["asym"] * 26)
        g.drawPath(m, _p(K, 12))
    else:
        h = 78 * o; t0 = y - h * 0.40; m = skia.Path(); k = 24 * cv; m.moveTo(x - w, t0 - k); m.quadTo(x, t0 + k * 0.6 - (0 if cv > 0 else 16 * -cv * 2), x + w, t0 - k - c["asym"] * 14); m.cubicTo(x + w * 1.02, t0 + h * 0.72, x + w * 0.62, t0 + h * 1.02 + k * 0.4, x, t0 + h * 1.04 + k * 0.4); m.cubicTo(x - w * 0.62, t0 + h * 1.02 + k * 0.4, x - w * 1.02, t0 + h * 0.72, x - w, t0 - k); m.close()
        g.drawPath(m, _p((118, 16, 44))); g.save(); g.clipPath(m, skia.ClipOp.kIntersect, True)
        if c["teeth"] > 0.6:
            g.drawPaint(_p((255, 255, 255))); l = _p(K, 5); g.drawLine(x - w * 1.2, t0 + h * 0.46, x + w * 1.2, t0 + h * 0.46, l)
            for i in range(-3, 4): g.drawLine(x + i * w * 0.30, t0 - 60, x + i * w * 0.27, t0 + h * 1.3, l)
        else:
            if c["tong"] > 0.1: g.drawOval(skia.Rect.MakeXYWH(x - w * 0.52, t0 + h * (1.12 - 0.5 * c["tong"]), w * 1.04, h * 0.8), _p((244, 120, 140)))
            if c["teeth"] > 0.1: g.drawRect(skia.Rect.MakeXYWH(x - w, t0 - 60, 2 * w, 60 + h * 0.20), _p((255, 255, 255)))
        g.restore(); g.drawPath(m, _p(K, 11))
    if c["sweat"] > 0.05:
        s = c["sweat"]; X, Y = 426, 128; d = skia.Path(); d.moveTo(X, Y - 34 * s); d.cubicTo(X + 8 * s, Y - 8 * s, X + 22 * s, Y + 2 * s, X + 20 * s, Y + 16 * s); d.arcTo(skia.Rect.MakeXYWH(X - 20 * s, Y - 4 * s, 40 * s, 40 * s), 0, 180, False); d.cubicTo(X - 22 * s, Y + 2 * s, X - 8 * s, Y - 8 * s, X, Y - 34 * s); d.close(); g.drawPath(d, _p((88, 172, 250)))
    return sf.makeImageSnapshot()


if __name__ == "__main__":
    import sys
    sf = skia.Surface(7 * 220, 3 * 240); g = sf.getCanvas(); g.clear(skia.Color(238, 184, 140)); f = skia.Font(None, 18)
    for i, n in enumerate(F): g.drawImageRect(draw(ch(n)), skia.Rect.MakeXYWH(i % 7 * 220, i // 7 * 240, 220, 220)); g.drawString(n, i % 7 * 220 + 8, i // 7 * 240 + 232, f, _p(K))
    sf.makeImageSnapshot().save(sys.argv[1])
