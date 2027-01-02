"""Ayrıntılı 2B planlar: şirket kulesinin kesiti, Memphis merkezinin kuşbakışı planı, uçağın yakıt şeması. (P, t, D, w) pages.py ile aynı."""
import math, random
import skia


def install(G):
    W, H, pt, sm, lin, lerp, pop, INK, RED, YEL, WHITE, MAR, GOLD, PP, X = (G[k] for k in "W H pt sm lin lerp pop INK RED YEL WHITE MAR GOLD PP X".split())
    def R(c, x, y, w, h, col, a=255, r=0): c.drawRoundRect(skia.Rect(x, y, x + w, y + h), r, r, pt(col, a))

    def p_tower(P, t, D, w):
        """Gökdelen kesiti: Kubo kapıdan girer, asansörle en üst kata çıkar; her katta kendi küçük hayatı var."""
        c = P.c; P.bg("#9fc9d8"); go = w(41, "left") - .15; z = sm(t, go, D - .12); y_ = lambda f: 640 - 108 * f  # noqa: E731
        PP.A.cloud(c, 190 + 14 * t, 150, 50, "#ffffff"); PP.A.cloud(c, 1110 - 12 * t, 110, 60, "#ffffff"); r = random.Random(3); cam = lerp(0, 430, z); c.save(); c.translate(0, cam * .35)
        for i in range(15): hh = r.uniform(150, 420); x = -40 + 92 * i; R(c, x, 660 - hh, 84, hh + 300, ("#86b2c4", "#7aa7ba", "#90bac9")[i % 3]); [R(c, x + 12 + 24 * q, 676 - hh + 30 * k, 12, 16, "#d8ebf0", 150) for q in range(3) for k in range(int(hh / 30))]
        c.restore(); c.save(); c.translate(0, cam); R(c, 0, 640, W, 500, "#7b8088"); R(c, 0, 640, W, 10, "#b9bdc2"); [R(c, 30 + 170 * i, 690, 90, 10, "#f1e6cc") for i in range(8)]
        for x in (170, 245, 1015, 1100): R(c, x - 7, 585, 14, 60, "#7a5232"); P.circ(x, 560, 42, "#5f9a67"); P.circ(x + 20, 540, 26, "#74ad79", sh=None)
        # taksi
        tx = lerp(-160, 205, 1 - (1 - lin(t, 0, .7)) ** 3); P.rect(tx, 632, 190, 46, YEL, 12); P.poly([(tx - 52, 612), (tx - 32, 578), (tx + 36, 578), (tx + 60, 612)], YEL, sh=None); R(c, tx - 30, 586, 30, 24, "#cfe8f2"); R(c, tx + 6, 586, 30, 24, "#cfe8f2"); [R(c, tx - 90 + 24 * i, 634, 12, 8, INK) for i in range(8)]; [(P.circ(tx + q, 658, 20, "#23262e", sh=None), c.drawCircle(tx + q, 658, 8, pt("#c9ced6"))) for q in (-58, 58)]; P.txt(tx, 570, "TAXI", 16, INK)
        # kule
        x0, x1 = 330, 950; top = y_(8); P.rect(640, (top + 640) / 2, x1 - x0 + 24, 640 - top + 20, "#c9b489", 6, sh=(14, 10)); P.poly([(x0 - 30, top - 6), (x1 + 30, top - 6), (x1 + 6, top - 42), (x0 - 6, top - 42)], "#8a6f4c"); R(c, 634, top - 150, 12, 110, "#6d7884"); P.poly([(646, top - 148), (736, top - 128), (646, top - 104)], MAR, sh=None); P.label(640, top - 20, "BIG COMPANY", 30, WHITE, INK, k=1)
        cols = ["#f3dfb4", "#dfe6e0", "#f0d3c0", "#dbe3ee", "#f3dfb4", "#e6dcec", "#dfe6e0", "#8a5f3c"]
        for f in range(8):
            y = y_(f + 1); R(c, x0, y + 6, 500, 98, cols[f]); R(c, x0, y + 86, 500, 18, "#a9825a" if f % 2 else "#8b929e"); [R(c, x0 + 26 + 118 * i, y + 20, 66, 40, "#bfe0ea" if f < 7 else "#2c3a68") for i in range(4)]; [c.drawLine(x0 + 59 + 118 * i, y + 20, x0 + 59 + 118 * i, y + 60, pt("#ffffff", 200, 3)) for i in range(4)]
            if f == 0: R(c, x0 + 30, y + 40, 90, 64, "#5a8fa8"); R(c, x0 + 74, y + 40, 4, 64, "#e9eef0"); P.rect(x0 + 330, y + 78, 150, 42, "#7a4a2c", 6, sh=(3, 4)); person(P, x0 + 330, y + 44, 15, 1)
            elif f in (1, 3, 5):
                for q in range(3): bx = x0 + 80 + 160 * q; R(c, bx - 42, y + 76, 84, 8, "#7a5232"); R(c, bx - 36, y + 84, 6, 20, "#5c3a22"); R(c, bx + 30, y + 84, 6, 20, "#5c3a22"); R(c, bx + 6, y + 58, 26, 18, "#3a3f4a", 255, 3); person(P, bx - 16, y + 60 + 2 * math.sin(7 * t + q + f), 13, q + f)
            elif f == 2: R(c, x0 + 60, y + 62, 60, 42, "#6d7884"); c.drawCircle(x0 + 90, y + 60, 12, pt("#cfe8f2")); [person(P, x0 + 200 + 70 * q, y + 62, 14, q + 3) for q in range(2)]; R(c, x0 + 380, y + 46, 60, 58, "#3f8a5b"); [R(c, x0 + 388, y + 54 + 16 * q, 44, 9, "#bfe8c8") for q in range(3)]
            elif f == 4: [R(c, x0 + 30 + 62 * q, y + 42, 50, 62, ("#8b6a4a", "#6b8a72")[q % 2]) for q in range(7)]; [R(c, x0 + 46 + 62 * q, y + 54 + 18 * j, 18, 4, "#f1e6cc") for q in range(7) for j in range(3)]
            elif f == 6: [R(c, x0 + 40 + 110 * q, y + 78, 80, 26, "#74283a", 255, 8) for q in range(4)]; [person(P, x0 + 80 + 220 * q, y + 62, 14, q + 1) for q in range(2)]
            else: R(c, x0, y + 6, 500, 98, "#6b4428"); [R(c, x0 + 8 + 62 * i, y + 12, 50, 70, "#7c5232") for i in range(8)]; R(c, x0 + 60, y + 70, 380, 12, "#3f2412"); [R(c, x0 + 90 + 105 * i, y + 82, 12, 22, "#3f2412") for i in range(4)]; person(P, x0 + 410, y + 54, 17, 5); c.drawCircle(x0 + 250, y + 20, 7, pt("#ffe6a0")); c.drawCircle(x0 + 250, y + 24, 34, pt("#ffe6a0", 50))
            if f < 7: P.txt(x1 - 18, y + 20, str(f + 1), 17, "#6b5a3a")
        # asansör boşluğu
        R(c, x0 + 506, top + 8, 74, 632 - top, "#4a505c"); R(c, x0 + 541, top + 8, 3, 632 - top, "#8b929e"); ey = lerp(y_(1) + 8, y_(8) + 8, z); c.drawLine(x0 + 543, top, x0 + 543, ey, pt("#c9ced6", 255, 4)); P.rect(x0 + 543, ey + 48, 70, 96, "#e9d9b0", 5, sh=None); c.drawRoundRect(skia.Rect(x0 + 509, ey + 1, x0 + 577, ey + 95), 5, 5, pt(GOLD, 255, 4))
        if t > go - .25: c.save(); c.clipRect(skia.Rect(x0 + 511, ey + 3, x0 + 575, ey + 93)); P.spr("stand", x0 + 543, ey + 94, 92); c.restore()
        else: P.spr("right", lerp(262, 860, sm(t, .45, go - .3)), 640, 96)
        c.restore(); k = pop(t, .15); fl = 1 + int(round(7 * z)); c.save(); c.translate(1120, 400); c.scale(k, k); P.rect(0, 0, 190, 170, "#3a3f4a", 14); P.txt(0, -52, "FLOOR", 26, GOLD); P.rect(0, 22, 120, 92, "#17191f", 8, sh=None); P.txt(0, 24, str(fl), 78, "#ff7a5c"); c.restore()

    def person(P, x, y, r, i, top=False): G["headp"](P, x, y, r, i, False)

    def p_hub(P, t, D, w):
        """Gece merkezinin kuşbakışı planı: jetler binanın etrafında, koliler bantlardan ortadaki halkaya girip başka uçağa gider."""
        c = P.c; P.bg("#1f3a5c"); [c.drawLine(40 * i, 0, 40 * i, H, pt("#8fc0e6", 26 if i % 4 else 60, 1.5)) for i in range(33)]; [c.drawLine(0, 40 * i, W, 40 * i, pt("#8fc0e6", 26 if i % 4 else 60, 1.5)) for i in range(19)]
        q = pop(t, .05); c.save(); c.translate(W / 2, 322); c.scale(.8 + .14 * q, .8 + .14 * q); P.rect(0, 0, 560, 250, "#e9dcc0", 10, sh=(8, 12)); c.drawRect(skia.Rect(-268, -113, 268, 113), pt(MAR, 255, 4)); [R(c, -250 + 84 * i, -125, 46, 10, "#6d7884") for i in range(6)]; [R(c, -250 + 84 * i, 115, 46, 10, "#6d7884") for i in range(6)]
        ring = skia.Path(); ring.addRoundRect(skia.Rect(-200, -66, 200, 66), 66, 66); c.drawPath(ring, pt("#4a505c", 255, 34)); c.drawPath(ring, pt("#f4c22b", 255, 2.5)); M = skia.PathMeasure(ring, False); LN = M.getLength()
        for i in range(26): p = M.getPosTan((i / 26 * LN + 150 * t) % LN)[0]; c.drawCircle(p.x(), p.y(), 2.4, pt("#9aa2ae"))
        J = [(-470, -215), (-235, -250), (0, -258), (235, -250), (470, -215), (-470, 205), (-235, 240), (0, 248), (235, 240), (470, 205)]
        for i, (x, y) in enumerate(J):
            s_ = 1 if y < 0 else -1; gx, gy = max(-225, min(225, x * .82)), -125 * s_; u = 1 - (1 - lin(t, .02 * i, .28 + .02 * i)) ** 3; jy = y - s_ * 260 * (1 - u); c.drawLine(x, y + 50 * s_, gx, gy, pt("#f4c22b", 150, 5)); topjet(P, x, jy, 92, 180 if s_ > 0 else 0)
        for i in range(20):                                                                     # koli: uçaktan halkaya, halkadan başka uçağa
            a = J[i % 10]; b = J[(i * 3 + 4) % 10]; u = (t * 1.05 + i * .137) % 1.25 / 1.25; g = lambda q: (max(-225, min(225, q[0] * .82)), 66 * (-1 if q[1] < 0 else 1))  # noqa: E731
            A, B_ = g(a), g(b); pts = [(a[0], a[1] * .8), A, B_, (b[0], b[1] * .8)]; v = u * 3; k = min(2, int(v)); f = v - k; x, y = (lerp(pts[k][0], pts[k + 1][0], f), lerp(pts[k][1], pts[k + 1][1], f))
            if k == 1: y = lerp(pts[1][1], pts[2][1], f) ; x += 0
            P.box(x, y, 30, 0, min(1, 8 * u, 8 * (1 - u)), None, i)
        P.label(0, 0, "SORT CENTER", 32, WHITE, INK, k=pop(t, .2)); c.restore()
        P.label(165, 306, "MEMPHIS", 36, "#1f3a5c", "#cfe4f5", k=pop(t, .1)); P.label(165, 350, "NIGHT PLAN", 24, "#1f3a5c", "#cfe4f5", k=pop(t, .16))
        c.save(); c.translate(1130, 330); [P.poly([(0, -36), (9, 0), (-9, 0)], "#ff7a5c", sh=None)]; P.poly([(0, 36), (9, 0), (-9, 0)], "#cfe4f5", sh=None); P.txt(0, -50, "N", 20, "#cfe4f5"); c.restore()

    def topjet(P, x, y, L, rot):
        c = P.c; c.save(); c.translate(x, y); c.rotate(rot); k = L / 100; c.scale(k, k)
        for col, d in (("#000000", 6), (None, 0)):
            f = (lambda a: pt("#000000", 70)) if col else (lambda a: pt(a)); c.save(); c.translate(d, d * 1.4); p = skia.Path(); p.moveTo(-5, -6); p.lineTo(-66, 26); p.lineTo(-66, 36); p.lineTo(-5, 20); p.lineTo(5, 20); p.lineTo(66, 36); p.lineTo(66, 26); p.lineTo(5, -6); p.close(); c.drawPath(p, f("#d9d4c6")); p = skia.Path(); p.moveTo(0, 40); p.lineTo(-26, 58); p.lineTo(-26, 64); p.lineTo(26, 64); p.lineTo(26, 58); p.close(); c.drawPath(p, f(MAR)); c.drawRoundRect(skia.Rect(-20, 22, -11, 44), 4, 4, f("#aeb4bd")); c.drawRoundRect(skia.Rect(11, 22, 20, 44), 4, 4, f("#aeb4bd")); c.drawRoundRect(skia.Rect(-10, -64, 10, 62), 10, 26, f("#f4efe2")); c.restore()
        c.drawArc(skia.Rect(-7, -56, 7, -40), 190, 160, False, pt("#2b2620", 255, 5)); c.drawLine(0, -34, 0, 56, pt(GOLD, 255, 2)); c.restore()

    def p_thirst(P, t, D, w):
        """Aynı jet iki kez: 600 koliyle ve 1 koliyle. Depodan akan yakıt birebir aynı."""
        c = P.c; P.bg("#e7d6ad", "dots", "#cdb884"); a, b = w(29, "six"), w(29, "one"); c.drawLine(640, 24, 640, 600, pt(INK, 120, 4)); u = sm(t, a - 1.2, D - .2)
        for s_, x0, n, t0 in ((0, 322, 600, .12), (1, 958, 1, .24)):
            e = 1 - (1 - lin(t, t0, t0 + .4)) ** 3; x = x0; y = 262 + 420 * (1 - e) * -1; c.save(); c.translate(x, y + 5 * math.sin(2.2 * t + s_)); c.scale(.5, .5); q = skia.Path(); q.moveTo(-330, -116); q.lineTo(-470, -290); q.lineTo(-590, -290); q.lineTo(-520, -60); q.close(); P.cut(q, MAR); p = skia.Path(); p.moveTo(520, 10); p.cubicTo(470, -95, 380, -128, 270, -128); p.lineTo(-400, -118); p.lineTo(-560, -30); p.cubicTo(-480, 60, -380, 128, -220, 132); p.lineTo(300, 132); p.cubicTo(420, 128, 500, 90, 520, 10); p.close(); P.cut(p, "#f4efe2", (10, 16))
            P.rect(-10, -14, 760, 180, "#5a4632", 24, sh=None); wb = skia.Path(); wb.moveTo(420, -96); wb.lineTo(478, -44); wb.lineTo(420, -44); wb.close(); c.drawPath(wb, pt(INK)); c.drawRect(skia.Rect(-480, 84, 500, 96), pt(GOLD))
            if n > 1: k = lin(t, a - .7, a + .5); [P.box(-350 + 49 * (i % 15), 52 - 45 * (i // 15), 42, 0, pop(k * 1.5, .012 * i), None, i) for i in range(60)]
            else: P.box(0, 10, 132, 0, pop(t, b - .1), ((.5 * math.sin(2 * t), 0), 0), 0)
            c.restore(); k = pop(t, a - .15 if n > 1 else b - .12); P.label(x, 92, "600 BOXES" if n > 1 else "1 BOX", 42, WHITE, MAR, k=k)
            # depo, hortum ve gösterge
            P.rect(x, 478, 250, 150, "#8b929e", 20); R(c, x - 108, 418, 216, 120, "#2c3038", 255, 12); hh = lerp(108, 16, u); wv = skia.Path(); wv.moveTo(x - 102, 532)
            for i in range(18): wv.lineTo(x - 102 + 12 * i, 532 - hh + 4 * math.sin(i * .8 + 7 * t))
            wv.lineTo(x + 102, 532); wv.close(); c.drawPath(wv, pt("#e0a93a")); [c.drawLine(x + 84, 430 + 24 * i, x + 102, 430 + 24 * i, pt(WHITE, 200, 3)) for i in range(5)]; P.txt(x - 20, 480, "FUEL", 34, WHITE); e < .97 or [c.drawLine(x, 404, x, 330, pt(INK, 255, 12)), c.drawLine(x, 404, x, 330, pt("#e0a93a", 255, 6))]; e < .97 or [c.drawCircle(x, 400 - ((90 * t + 24 * i) % 72), 5, pt("#fff0bd")) for i in range(3)]
        k = pop(t, b + .15)
        if k > .01: c.save(); c.translate(640, 478); c.scale(k, k); P.circ(0, 0, 56, WHITE); R(c, -28, -16, 56, 11, RED); R(c, -28, 7, 56, 11, RED); c.restore()

    def ridge(c, pts, a, seed, col="#b98f55", snow=True):
        r = random.Random(seed)
        for lo, la in pts: x, y = G["ll"](lo + r.uniform(-.5, .5), la + r.uniform(-.3, .3)); h = a * r.uniform(.8, 1.25); p = skia.Path(); p.moveTo(x - h, y + h * .7); p.lineTo(x, y - h * .8); p.lineTo(x + h, y + h * .7); p.close(); c.drawPath(p, pt(col)); q = skia.Path(); q.moveTo(x, y - h * .8); q.lineTo(x + h, y + h * .7); q.lineTo(x + h * .15, y + h * .7); q.close(); c.drawPath(q, pt("#8a6538", 120)); s_ = skia.Path(); s_.moveTo(x - h * .3, y - h * .36); s_.lineTo(x, y - h * .8); s_.lineTo(x + h * .3, y - h * .36); s_.lineTo(x, y - h * .2); s_.close(); snow and c.drawPath(s_, pt("#fffaf0", 230))

    def decor_map(P, dark=False):
        """Haritanın ayrıntıları: dağlar, nehirler, ormanlar, kenar cetveli, pusula ve ölçek."""
        c = P.c; ll = G["ll"]; riv = "#7fb3cc" if not dark else "#8fa6d8"
        for R_ in ([(-95.2, 47.2), (-93, 44.9), (-91.2, 43), (-90.6, 41), (-91.3, 39), (-89.3, 37), (-89.9, 35), (-91.1, 33), (-91.4, 31), (-89.6, 29.4)], [(-111.5, 46), (-106, 47.8), (-101, 46.5), (-98, 42.9), (-95.8, 41), (-94.6, 39.2), (-91.3, 38.8)], [(-80, 40.4), (-82.5, 38.5), (-85.7, 38.2), (-88, 37.5), (-89.2, 37)], [(-106, 38.5), (-106.5, 35), (-106.6, 31.9), (-102.5, 29.8), (-99.5, 27.6), (-97.3, 26)], [(-108, 40), (-110, 38), (-113, 36.2), (-114.6, 34.5), (-114.8, 32.6)]):
            p = skia.Path(); q = [ll(*z) for z in R_]; p.moveTo(*q[0]); [p.quadTo(q[i][0], q[i][1], (q[i][0] + q[i + 1][0]) / 2, (q[i][1] + q[i + 1][1]) / 2) for i in range(1, len(q) - 1)]; p.lineTo(*q[-1]); c.drawPath(p, pt(riv, 190, 4))
        if not dark:
            ridge(c, [(-120.5, 46.5), (-121, 44), (-119.5, 38.5), (-118.5, 36.5), (-114, 46.5), (-112, 45), (-110, 43.5), (-110.5, 41), (-107, 42.5), (-107.5, 38.5), (-106, 40.6), (-106, 36.2), (-109, 34)], 15, 3); ridge(c, [(-83.5, 35.6), (-81.5, 37), (-80, 38.6), (-78, 40.6), (-74.5, 43.6), (-71.5, 44.2)], 11, 5, "#a9a05c", False); r = random.Random(9)
            for lo, la in [(-123, 42), (-122.5, 45.5), (-94, 47.3), (-90, 46), (-85.5, 44), (-82.5, 32.5), (-87, 32.5), (-92.5, 31.5), (-81.5, 28.3), (-77.5, 36)]: [(lambda x, y: (c.drawCircle(x, y, 7, pt("#7f9a58", 220)), c.drawRect(skia.Rect(x - 1.2, y + 5, x + 1.2, y + 11), pt("#6b4a2c"))))(ll(lo, la)[0] + r.uniform(-16, 16), ll(lo, la)[1] + r.uniform(-12, 12)) for _ in range(4)]
        ink = "#fffaf0" if not dark else "#cfd9f2"; c.drawRect(skia.Rect(14, 14, W - 14, H - 14), pt(ink, 200, 2.5)); [c.drawRect(skia.Rect(14 + i * 62.6, 14, 14 + (i + 1) * 62.6, 22), pt(ink, 200)) for i in range(0, 20, 2)]; [c.drawRect(skia.Rect(14, 14 + i * 57.7, 22, 14 + (i + 1) * 57.7), pt(ink, 200)) for i in range(0, 12, 2)]; [c.drawRect(skia.Rect(W - 22, 14 + i * 57.7, W - 14, 14 + (i + 1) * 57.7), pt(ink, 200)) for i in range(1, 12, 2)]
        c.save(); c.translate(108, 560); c.drawCircle(0, 0, 50, pt(ink, 230, 3)); c.drawCircle(0, 0, 42, pt(ink, 130, 1.5))
        for i in range(8): c.save(); c.rotate(45 * i); z = 46 if i % 2 == 0 else 26; P.poly([(0, -z), (8, -8), (0, 0)], MAR if i == 0 else INK, sh=None); P.poly([(0, -z), (-8, -8), (0, 0)], "#fffaf0", sh=None); c.restore()
        P.txt(0, -64, "N", 22, ink); c.restore()

    def decor_night(P, t):
        """Gece havaalanı: ufukta şehir, kule ışığı, hangar, yakıt tankları, pist."""
        c = P.c; r = random.Random(12)
        for i in range(26): x = 50 * i - 10; h = r.uniform(30, 105); R(c, x, 606 - h, 46, h + 6, "#26335f"); [R(c, x + 7 + 12 * q, 614 - h + 14 * k, 5, 7, "#ffd98a", 190) for q in range(3) for k in range(int(h / 15) - 1) if r.random() < .45]
        a = math.sin(.9 * t) * .5; p = skia.Path(); p.moveTo(1150, 388); p.lineTo(1150 - 760 * math.cos(a) - 0, 388 - 760 * math.sin(a) - 70); p.lineTo(1150 - 760 * math.cos(a), 388 - 760 * math.sin(a) + 70); p.close(); c.drawPath(p, pt("#fff3c4", 20))
        R(c, 1134, 412, 32, 200, "#56628c"); P.poly([(1106, 412), (1194, 412), (1206, 372), (1094, 372)], "#8fd0c8", sh=(5, 7)); R(c, 1090, 360, 120, 13, "#74283a"); R(c, 1148, 322, 4, 40, "#c9ced6"); c.drawCircle(1150, 320, 5, pt("#ff7a5c", int(150 + 100 * math.sin(3 * t))))
        P.rect(470, 566, 210, 92, "#46537d", 4, sh=(5, 7)); ar = skia.Path(); ar.addArc(skia.Rect(365, 462, 575, 580), 180, 180); ar.close(); P.cut(ar, "#56628c", (5, 7)); R(c, 412, 538, 116, 74, "#ffe3a0"); [R(c, 412 + 29 * i, 538, 2, 74, "#c9a24c") for i in range(5)]
        R(c, 0, 610, W, 110, "#2c3550"); P.poly([(0, 720), (W, 720), (W, 652), (0, 652)], "#3a4260", sh=None); [R(c, 20 + 120 * i, 684, 66, 7, "#f1e6cc", 210) for i in range(11)]; [(c.drawCircle(30 + 76 * i, 648, 9, pt("#ffd27a", 70)), c.drawCircle(30 + 76 * i, 648, 4.5, pt("#fff0bd"))) for i in range(17)]

    def decor_chart(P, t):
        """Arkada düşen grafik: defter karelerinin üstünde kırmızı çizgi."""
        c = P.c; [c.drawLine(0, 60 * i, W, 60 * i, pt("#8fa6d8", 46, 1.6)) for i in range(12)]; [c.drawLine(80 * i, 0, 80 * i, H, pt("#8fa6d8", 46, 1.6)) for i in range(17)]; Y = [120, 96, 150, 138, 210, 190, 280, 262, 350, 420, 400, 500]; u = lin(t, .1, 2.6) * 11; p = skia.Path(); p.moveTo(330, Y[0]); X_ = lambda i: 330 + 78 * i  # noqa: E731
        for i in range(1, 12):
            if u >= i: p.lineTo(X_(i), Y[i])
            elif u > i - 1: f = u - i + 1; p.lineTo(lerp(X_(i - 1), X_(i), f), lerp(Y[i - 1], Y[i], f))
        c.drawPath(p, pt("#e0574c", 150, 9)); [c.drawCircle(X_(i), Y[i], 9, pt("#e0574c", 190)) for i in range(12) if u >= i]

    def decor_desk(P):
        c = P.c; c.save(); c.translate(112, 96); c.rotate(-18); R(c, -90, -14, 300, 30, "#d9a441"); [c.drawLine(-84 + 14 * i, -14, -84 + 14 * i, -2 if i % 2 else 3, pt(INK, 220, 1.8)) for i in range(21)]; c.restore(); P.rect(1160, 330, 130, 130, "#f4e27a", 3, 7); P.txt(1160, 318, "DUE", 26, INK); P.txt(1160, 348, "TODAY", 26, RED)
        for x, y, a in ((560, 660, 20), (610, 640, -35), (470, 84, 60)): c.save(); c.translate(x, y); c.rotate(a); c.drawRoundRect(skia.Rect(-22, -7, 22, 7), 7, 7, pt("#c9ced6", 255, 3)); c.drawRoundRect(skia.Rect(-14, -4, 18, 4), 4, 4, pt("#c9ced6", 255, 3)); c.restore()
    G.update(decor_map=decor_map, decor_night=decor_night, decor_chart=decor_chart, decor_desk=decor_desk)

    G.update(p_tower=p_tower, p_hub=p_hub, p_thirst=p_thirst)
