"""Kurgu: 3B kareler (ad_0001.png) + kâğıt sayfalar + eşya üzerinden geçişler, 24 kare/sn. SC=1.5 -> 1920x1080.
python compose.py <kare klasörü> <çıktı.mp4> [t0 t1]     python compose.py sheet <klasör> <out.jpg> <çekim adı...>"""
import math, os, subprocess, sys
from concurrent.futures import ProcessPoolExecutor
import skia
import shots as X
import pages as PG
import signs as SG
K = float(os.environ.get("SC", "1")); W, H, FPS = 1280, 720, 24; FR = ""; EXT = os.environ.get("EXT", "png"); LIN = skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear); CUB = skia.SamplingOptions(skia.CubicResampler.Mitchell()); _I = {}; ALL = skia.Rect(0, 0, W, H)
def hx(c, a=255): c = c.lstrip("#"); return skia.Color(int(c[:2], 16), int(c[2:4], 16), int(c[4:6], 16), a)
def io(u): u = min(1, max(0, u)); return u * u * (3 - 2 * u)
def io5(u): u = min(1, max(0, u)); return u ** 3 * (u * (6 * u - 15) + 10)
def lerp(a, b, u): return a + (b - a) * u
def surf(): s = skia.Surface(round(W * K), round(H * K)); s.getCanvas().scale(K, K); return s


def layer(n, t):
    """Bir çekimin t anındaki karesi; geçişte süresi dışına taşarsa ilk/son karede durur."""
    n = n.rstrip("@"); s, d = X.T[n]; N = max(1, round(d * X.FPS)); i = max(1, min(N, int((t - s) * X.FPS + 1e-4) + 1)); k = (n, i)
    if k not in _I:
        for o in list(_I)[:-6]: _I.pop(o)
        if n[0] == "p": _I[k] = PG.draw(n, (i - 1) / X.FPS, K)
        else:
            j = i; f = "%s/%s_%04d.%s" % (FR, n, j, EXT)
            while not os.path.exists(f) and j > 1: j -= 1; f = "%s/%s_%04d.%s" % (FR, n, j, EXT)
            q = surf(); q.getCanvas().clear(hx("#20242c")); os.path.exists(f) and q.getCanvas().drawImageRect(skia.Image.open(f), ALL, CUB); SG.draw(q.getCanvas(), n, s + (i - 1) / X.FPS); _I[k] = q.makeImageSnapshot()
    return _I[k]


def im(c, A, r=ALL, p=None): c.drawImageRect(A, r, LIN, p or skia.Paint())
def shade(c, r, a, s=14): c.drawRect(r, skia.Paint(Color=hx("#000000", int(a)), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, s)))


# ------------------------------------------------------------------ geçişler: (tuval, önceki, sonraki, 0..1, ayar)
def t_whip(c, A, B, u, k):
    dx, dy = {"r": (1, 0), "l": (-1, 0), "d": (0, 1), "u": (0, -1)}[k["d"]]; e = io5(u); b = 46 * (u * (1 - u) * 4) ** 2; c.saveLayer(None, skia.Paint(ImageFilter=skia.ImageFilters.Blur(b * abs(dx) + .01, b * abs(dy) + .01, skia.TileMode.kClamp, None))) if b > .5 else c.save(); im(c, A, ALL.makeOffset(-dx * W * e, -dy * H * e)); im(c, B, ALL.makeOffset(dx * W * (1 - e), dy * H * (1 - e))); c.restore()
def t_iris(c, A, B, u, k):
    x, y = k.get("a", (W / 2, H / 2)); r = math.exp(lerp(math.log(8), math.log(1550), io(u))); z = 1 + .22 * (1 - io5(u)); im(c, A); c.drawCircle(x, y, r + 14, skia.Paint(AntiAlias=True, Color=hx(k.get("c", "#fff6df")))); c.save(); q = skia.Path(); q.addCircle(x, y, r); c.clipPath(q, skia.ClipOp.kIntersect, True); c.translate(x, y); c.scale(z, z); c.translate(-x, -y); im(c, B); c.restore()
def t_page(c, A, B, u, k):
    """Kâğıt sayfa çevrilir: eski sayfa sol kenarından kalkıp döner, altından yenisi çıkar."""
    e = io5(u); im(c, B); shade(c, skia.Rect(0, 0, W * max(0, math.cos(e * math.pi / 2)) + 90 * (1 - e), H), 120 * (1 - e), 30); q = max(.002, math.cos(e * math.pi / 2)); c.save(); m = skia.Matrix(); m.setPolyToPoly([skia.Point(0, 0), skia.Point(W, 0), skia.Point(W, H), skia.Point(0, H)], [skia.Point(0, 0), skia.Point(W * q, -70 * math.sin(e * math.pi)), skia.Point(W * q, H + 70 * math.sin(e * math.pi)), skia.Point(0, H)]); c.concat(m); im(c, A); c.drawRect(ALL, skia.Paint(Color=hx("#2a1c0c", int(110 * math.sin(e * math.pi / 2))))); c.restore()
def t_doors(c, A, B, u, k):
    """Hangar kapısı (ya da ahşap kapı) kapanır ve başka yere açılır."""
    v = io5(min(1, u / .46)) if u < .5 else 1 - io5((u - .54) / .46); im(c, A if u < .5 else B); wood = k.get("wood"); col, ln, hi = ("#7a4a2c", "#5c3520", "#9a6540") if wood else ("#8b96a3", "#6d7884", "#aab4bf")
    for s in (-1, 1):
        x0 = W / 2 * v if s < 0 else W - W / 2 * v; r = skia.Rect(x0 - W / 2 - 4, 0, x0, H) if s < 0 else skia.Rect(x0, 0, x0 + W / 2 + 4, H); shade(c, r, 150, 16); c.drawRect(r, skia.Paint(Color=hx(col)))
        if wood:
            for y in (50, 390): R_ = skia.Rect(r.left() + 90, y, r.right() - 90, y + 280); c.drawRect(R_, skia.Paint(Color=hx(ln))); c.drawRect(R_.makeInset(16, 16), skia.Paint(Color=hx(hi)))
            c.drawCircle(x0 + s * 42, 372, 17, skia.Paint(AntiAlias=True, Color=hx("#e0b04a")))
        else:
            for i in range(9): c.drawRect(skia.Rect(r.left() + 72 * i + 8, 0, r.left() + 72 * i + 20, H), skia.Paint(Color=hx(ln))); c.drawRect(skia.Rect(r.left() + 72 * i + 20, 0, r.left() + 72 * i + 25, H), skia.Paint(Color=hx(hi)))
            c.drawRect(skia.Rect(r.left(), 560, r.right(), 620), skia.Paint(Color=hx("#e8b53a"))); [c.drawPath(_par(r.left() + 90 * i, 560, 45, 60, r), skia.Paint(AntiAlias=True, Color=hx("#2b2e36"))) for i in range(-1, 9)]
        c.drawRect(skia.Rect(x0 - 5 if s < 0 else x0, 0, x0 if s < 0 else x0 + 5, H), skia.Paint(Color=hx("#22262d")))
def _par(x, y, w, h, r): a = lambda q: max(r.left(), min(r.right(), q)); p = skia.Path(); p.moveTo(a(x + h * .6), y); p.lineTo(a(x + w + h * .6), y); p.lineTo(a(x + w), y + h); p.lineTo(a(x), y + h); p.close(); return p  # noqa: E731
def t_plane(c, A, B, u, k):
    """Jet ekranın önünden geçer, kuyruğundaki bulut izinin arkası yeni yerdir."""
    f = k.get("d", 1); e = io(u); x = lerp(-700, W + 900, e); X_ = lambda q: q if f > 0 else W - q; edge = x - 420; y = H * .5 - 60 * e; im(c, A); c.save(); p = skia.Path()  # noqa: E731
    if edge > 0: p.addRect(skia.Rect(0, 0, edge, H) if f > 0 else skia.Rect(W - edge, 0, W, H)); c.clipPath(p, skia.ClipOp.kIntersect, True); im(c, B)
    c.restore(); cl = skia.Paint(AntiAlias=True, Color=hx("#fbf7ee")); sh = skia.Paint(AntiAlias=True, Color=hx("#dfe3ea"))
    for z, pt_ in ((26, sh), (0, cl)):
        for i in range(9): r = 92 + 26 * ((i * 5) % 3); c.drawCircle(X_(edge + z * .6 + 26 * math.sin(i * 2.3)), -20 + 95 * i + z * .4, r, pt_)
    c.save(); c.translate(X_(x), y); c.rotate(-4 * f); c.scale(f, 1); PG.art5.jet(c, 560); c.restore()
def t_box(c, A, B, u, k):
    """Koli kapakları kapanır, açılınca yeni yer."""
    v = io5(min(1, u / .44)) if u < .5 else 1 - io5((u - .56) / .44); im(c, A if u < .5 else B)
    for r, col in ((skia.Rect(0, -H / 2, W, 0).makeOffset(0, H / 2 * v), "#b98d58"), (skia.Rect(0, H, W, H * 1.5).makeOffset(0, -H / 2 * v), "#b98d58"), (skia.Rect(-W / 2, 0, 0, H).makeOffset(W / 2 * io(v * 1.05 - .05), 0), "#c99f69"), (skia.Rect(W, 0, W * 1.5, H).makeOffset(-W / 2 * io(v * 1.05 - .05), 0), "#c99f69")): shade(c, r, 130, 18); c.drawRect(r, skia.Paint(Color=hx(col))); c.drawRect(r.makeInset(10, 10), skia.Paint(Color=hx("#a87c48", 120), Style=skia.Paint.kStroke_Style, StrokeWidth=3))
    if v > .93: q = (v - .93) / .07; c.drawRect(skia.Rect(W / 2 - 46, 0, W / 2 + 46, H * q), skia.Paint(Color=hx("#e6d0a2")))
def card(c, back=False):
    """Ekranı kaplayan iskambil kâğıdı, merkezde."""
    c.drawRoundRect(skia.Rect(-W / 2 - 60, -H / 2 - 90, W / 2 + 60, H / 2 + 90), 40, 40, skia.Paint(AntiAlias=True, Color=hx("#a8333c" if back else "#fdfaf0")))
    if back:
        c.drawRoundRect(skia.Rect(-W / 2 - 20, -H / 2 - 50, W / 2 + 20, H / 2 + 50), 26, 26, skia.Paint(AntiAlias=True, Color=hx("#f6e9d2"), Style=skia.Paint.kStroke_Style, StrokeWidth=10)); [c.drawPath(_dia(x * 110 + (55 if y % 2 else 0), y * 70, 30), skia.Paint(AntiAlias=True, Color=hx("#c5525a"))) for x in range(-6, 7) for y in range(-5, 6)]
    else: P = PG.Page(c, 0); P.txt(-420, -210, "K", 190, PG.INK); PG.spade(P, 0, 20, 210)
def _dia(x, y, r): p = skia.Path(); p.moveTo(x, y - r); p.lineTo(x + r, y); p.lineTo(x, y + r); p.lineTo(x - r, y); p.close(); return p
def t_card(c, A, B, u, k):
    """Kart döner: önce eski yer, sonra kartın sırtı, sonra yeni yer."""
    e = io5(u); a = e * math.pi; z = 1 - .22 * math.sin(a); c.clear(hx("#173f33")); q = math.cos(a); c.save(); c.translate(W / 2, H / 2); c.rotate(5 * math.sin(a)); c.scale(max(.004, abs(q)) * z, z); c.translate(-W / 2, -H / 2); im(c, A if q > 0 else B); c.drawRect(ALL, skia.Paint(Color=hx("#000000", int(90 * math.sin(a))))); c.restore()
def t_deal(c, A, B, u, k):
    """Maça papazı masadan kameraya uçar ve ekranı kaplar (ardından sayfanın içinde açılır)."""
    e = io(u) ** 1.5; im(c, A); c.save(); c.translate(lerp(W * .5, W / 2, e), lerp(H * .78, H / 2, io(u))); c.rotate(360 * (1 - io5(u))); z = lerp(.05, 1, e); c.scale(z * lerp(.52, 1, io(u)), z); shade(c, skia.Rect(-W / 2, -H / 2, W / 2, H / 2).makeOffset(20, 40), 120, 30); card(c); c.restore()
def t_hold(c, A, B, u, k): im(c, A)


# çekim: (geçiş, süre, ayar); "at": 0.5 kesmenin ortasında, 1 kesmeden önce biter, 0 kesmede başlar
Q = {"a_air": ("plane", .5, {}), "j_seats": ("iris", .36, {"a": (640, 400)}), "a_fly": ("whip", .3, {"d": "u"}), "f_bill": ("plane", .46, {}), "a_dark": ("whip", .3, {"d": "r"}), "h_paid": ("doors", .5, {}), "i_nope": ("doors", .5, {"wood": 1}), "v_fly": ("plane", .6, {}), "c_how": ("iris", .46, {"a": (640, 330), "c": "#e8b53a"}), "h_shop": ("deal", .5, {"at": 1}), "p_break": ("box", .55, {}), "p_sleep": ("page", .42, {}), "p_mine": ("page", .42, {}), "p_mem": ("page", .42, {}), "h_mail": ("iris", .36, {"a": (640, 300), "c": "#e0a93a"}), "h_w1": ("page", .36, {}), "b_switch": ("doors", .6, {}), "b_sales": ("whip", .3, {"d": "r"}), "s_gas": ("plane", .6, {}) if 0 else ("doors", .7, {}), "s_pawn": ("iris", .4, {"a": (560, 330), "c": "#ffcf5a"}), "s_go": ("whip", .3, {"d": "r"}), "f_no": ("doors", .6, {}), "f_mon": ("iris", .4, {"a": (900, 330), "c": "#b8433f"}), "g_call": ("whip", .3, {"d": "r"}), "j_strat": ("iris", .45, {"a": (640, 330)}), "p_rule": ("deal", .5, {"at": 1}), "t_19": ("card", .45, {}), "d_no2": ("whip", .28, {"d": "r"}), "d_no3": ("whip", .28, {"d": "r"}), "o_next": ("iris", .45, {"at": 0, "a": (755, 436), "c": "#fff1b8"}), "p_wires": ("iris", .5, {"a": (640, 360), "c": "#c8403a"}), "o_huh": ("iris", .45, {"a": (640, 350), "c": "#c49a66"}), "p_swap": ("iris", .5, {"a": (560, 190)}), "p_essay": ("page", .42, {}), "o_usual": ("page", .42, {}),
     "h_money": ("doors", .8, {}), "a_night": ("doors", .7, {}), "b_how": ("whip", .36, {"d": "r"}), "j_jet": ("iris", .5, {"a": (640, 400), "c": "#c49a66"}), "a_open": ("plane", .6, {}), "h_flew": ("doors", .8, {}), "p_bus": ("page", .42, {}), "i_fly@": ("iris", .5, {"a": (640, 150), "c": "#7a4a2c"}), "p_hub": ("iris", .42, {"a": (640, 400), "c": "#fff6df"}), "p_thirst": ("page", .4, {}), "a_drink@": ("page", .4, {}), "p_tower": ("plane", .7, {}), "g_home": ("doors", .8, {"wood": 1}), "v_wing": ("plane", .6, {}), "t_bet": ("iris", .5, {"a": (640, 470), "c": "#e8b53a"}), "m_sell": ("card", .6, {}), "p_news": ("page", .42, {}), "p_book": ("page", .42, {}), "m_us": ("page", .42, {}),
     "h_happy": ("doors", .8, {}), "p_week": ("page", .42, {}), "p_fuel": ("page", .36, {}), "p_lose": ("whip", .36, {"d": "d"}), "p_mag": ("page", .42, {}), "m_rude": ("iris", .42, {"a": (640, 420)}), "d_boring": ("doors", .7, {"wood": 1}), "a_keep": ("plane", .6, {}), "b_how2": ("whip", .36, {"d": "r"}), "h_made": ("box", .6, {}), "c_vegas": ("card", .5, {}), "h_people": ("card", .5, {}), "e_door": ("box", .6, {}), "a_end": ("plane", .65, {})}
# 3B çekimin arasına giren 2B planlar: (sayfa, altındaki çekim, başı, sonu); altta kalan çekim kaldığı yerden sürer ("ad@")
SEG = [(n, X.T[n][0]) for n in X.ORDER]
for pg, sh in X.COVER.items():
    a0, a1 = X.T[pg][0], sum(X.T[pg]); j0 = [q for q, _ in SEG].index(sh); SEG[j0:j0 + 1] = ([] if a0 <= X.T[sh][0] + .01 else [(sh, X.T[sh][0])]) + [(pg, a0)] + ([] if a1 >= sum(X.T[sh]) - .01 else [(sh + "@", a1)])
ST = dict(SEG); TR = {n: (k, d, o, ST[n] - d * o.get("at", .5)) for n, (k, d, o) in Q.items()}


def frame(t):
    O = [n for n, _ in SEG]; i = max([j for j, n in enumerate(O) if ST[n] <= t + 1e-6] or [0])
    for j in (i, i + 1):
        if 0 < j < len(O) and O[j] in TR:
            kd, d, o, a = TR[O[j]]
            if a <= t < a + d: s = surf(); globals()["t_" + kd](s.getCanvas(), layer(O[j - 1], t), layer(O[j], t), (t - a + .5 / FPS) / d, o); return s.makeImageSnapshot()
    return layer(O[i], t)


def part(a):
    global FR
    FR, f0, f1, out = a; p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", "%dx%d" % (round(W * K), round(H * K)), "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", os.environ.get("CRF", "16"), "-pix_fmt", "yuv420p", "-threads", "1", out], stdin=subprocess.PIPE)
    for f in range(f0, f1): p.stdin.write(frame(f / FPS).toarray(colorType=skia.kRGBA_8888_ColorType).tobytes())
    p.stdin.close(); assert p.wait() == 0; return out


if __name__ == "__main__":
    if sys.argv[1] == "sheet":
        FR = sys.argv[2]; N = 6; w, h = 320, 180; L = sys.argv[4:]; S = skia.Surface(N * w, h * len(L)); C = S.getCanvas()
        for j, n in enumerate(L): _, d, _, a = TR[n]; [C.drawImageRect(frame(a + d * (i + .5) / N), skia.Rect.MakeXYWH(i * w, j * h, w, h), LIN) for i in range(N)]
        S.makeImageSnapshot().save(sys.argv[3], skia.kJPEG, 88)
    else:
        a = sys.argv; out = a[2]; f0, f1 = round((float(a[3]) if len(a) > 3 else 0) * FPS), round((float(a[4]) if len(a) > 4 else X.TOTAL) * FPS); N = max(4, (f1 - f0) // 240); c = [f0 + (f1 - f0) * i // N for i in range(N + 1)]; J = [(a[1], c[i], c[i + 1], "%s.p%03d.mp4" % (out, i)) for i in range(N)]
        with ProcessPoolExecutor(4) as e: P = list(e.map(part, J))
        open(out + ".txt", "w").write("".join("file '%s'\n" % os.path.abspath(p) for p in P)); subprocess.check_call(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", out + ".txt", "-c", "copy", out]); [os.remove(p) for p in P + [out + ".txt"]]; print("kurgu hazır", f1 - f0, "kare")
