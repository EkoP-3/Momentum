"""10 SECOND TIMER: konuşmasız aile fotoğrafı. SHOT=<ad>. +x ekranın solu (kamera +y'de). Pencere açıkken uçar, kapanınca cama yapışır; kadrajda kalan hak 0 olduğunda kimse fark etmez."""
import importlib.util, math, os
HERE = os.path.dirname(os.path.realpath(__file__))
sp = importlib.util.spec_from_file_location("snk3", os.path.join(HERE, "..", "snack-3am", "story.py")); Z = importlib.util.module_from_spec(sp); sp.loader.exec_module(Z)
anim, pose, actor, breathe, tremble, quake = Z.anim, Z.pose, Z.actor, Z.breathe, Z.tremble, Z.quake
ORDER = [("press1", 1.5), ("slip", 2.25), ("press2", 0.92), ("jump", 1.75), ("splat", 1.25), ("press3", 1.0), ("ride", 1.25), ("crash", 0.92), ("press4", 1.5), ("sit", 4.25), ("full", 2.0), ("stare", 1.75), ("again", 0.75)]
LK = dict(base="hall", exposure=0.05, contrast=0.12, sat=1.10, dof=[[16.0, 0.3], [10.0, 1.2], [5.5, 2.6]])
POV = (0, 13.6, 5.2, 0, -1.6, 4.55, 56)
SIT = dict(ll_s=88, rl_s=88, ll_b=86, rl_b=86)
LAP = dict(SIT, la_s=22, ra_s=22, la_b=44, ra_b=44, la_t=18, ra_t=18)
ST = dict(la_s=4, ra_s=4, la_r=5, ra_r=5, la_b=12, ra_b=12)
RUN = [dict(ll_s=46, ll_b=40, rl_s=-34, rl_b=52, la_s=-46, la_b=70, ra_s=50, ra_b=80), dict(ll_s=-34, ll_b=52, rl_s=46, rl_b=40, la_s=50, la_b=80, ra_s=-46, ra_b=70)]
UP = dict(la_s=150, ra_s=150, la_r=24, ra_r=24, la_b=16, ra_b=16)
PRS = dict(ra_s=91, ra_b=6, ra_r=6, la_s=10, la_b=40)                                  # sağ el düğmede (makinenin üstü)
CH = 1.2; S_K, S_G = (-1.45, -1.25), (1.2, -1.25)                                                # koltuktaki iki yer


def cam(s, a, b=None, shake=(), amp=0.35, mid=()):
    s.cam = anim.PathCamera([[0, *a, 0], *[[t, *q, 0] for t, q in mid], [s.duration, *(b or a), 0]])
    if shake: quake(s.cam, shake, amp, 0.3)


def family(s, face="happy", look=None):
    """Anneanne koltukta, anne ve baba arkada ayakta; Kubo'nun yeri boş."""
    g = actor(s, "g", "grandma", x=S_G[0], y=S_G[1]); g.key(0, {"root.z": 1.66, "root.pivot": 1}); g.key(0, pose(**LAP)); m = actor(s, "m", "kubo_mom", x=3.75, y=-3.7, yaw=7); d = actor(s, "d", "kubo_dad", x=-3.55, y=-3.7, yaw=-6)
    for a in (m, d): a.key(0, {"root.z": 0.55}); a.key(0, pose(**ST))
    for i, a in enumerate((g, m, d)): breathe(a, 0.7, 0.8 + 0.07 * i); a.face(0, face)
    return g, m, d


def run(k, ts, ys, yaw=180, dt=0.13, tp=14, x=0.0):
    i = 0; t = ts[0]
    while t < ts[1] - 0.02: k.key(t, pose(tp=tp, hn=-4, sq=0.04 if i % 2 else -0.03, **RUN[i % 2])); t += dt; i += 1
    k.key(ts[0], {"root.y": ys[0], "root.x": x, "root.yaw": yaw}); k.key(ts[1], {"root.y": ys[1]}, "linear")


def presser(s, t, f0, f1, lean=10):
    """Kubo makinenin arkasında, aileye dönük; t anında düğmeye basar."""
    k = actor(s, "k", "kubo_k", x=0.85, y=12.55, yaw=180); p = dict(PRS, tp=lean); breathe(k, 0.6)
    k.key(0, pose(**dict(p, ra_s=112, ra_b=22, sq=0.02))); k.key(t - 0.10, pose(**dict(p, ra_s=118, ra_b=22, sq=0.05))); k.key(t, pose(**dict(p, sq=-0.05)), "in"); k.key(t + 0.14, pose(**p)); k.face(0, f0); k.face(t + 0.04, f1); s.stage_data.update(cam=1, press=t); return k


FRONT = (-0.7, 6.0, 4.5, 0.50, 12.4, 4.0, 48)


def press1(s):
    """İlk kare: Kubo'nun yüzü, parmak düğmede."""
    k = presser(s, 0.30, "smug", "grin"); k.key(0.62, pose(**dict(PRS, tp=10))); k.key(0.84, pose(tp=-6, sq=0.07, **UP), "out"); k.key(1.08, pose(tp=-3, **UP)); k.key(1.22, pose(tp=16, sq=-0.10, la_s=-30, ra_s=-30, la_b=60, ra_b=60, ll_s=30, rl_s=-20, ll_b=30)); k.face(0.8, "joy")
    k.key(1.16, {"root.x": 0.85, "root.y": 12.55}); k.key(1.5, {"root.x": 2.9, "root.y": 9.6}, "in"); k.key(1.36, pose(tp=20, **RUN[0])); k.key(1.5, pose(tp=20, **RUN[1])); cam(s, FRONT, (-0.6, 6.3, 4.5, 0.60, 12.4, 4.05, 49), (0.30,), 0.10)


def slip(s):
    """Halı ayağının altından kayar: fotoğrafta yalnız ayakları kalır."""
    f = 0.62; g, m, d = family(s); k = actor(s, "k", "kubo_k", x=-0.4, y=10.6, yaw=180); run(k, (0, f), (10.6, 5.4), x=-0.4); k.face(0, "joy"); k.face(f, "shock"); s.stage_data.update(slip=f)
    k.key(f + 0.10, pose(tp=-20, la_s=120, ra_s=120, la_r=50, ra_r=50, ll_s=66, rl_s=50, sq=0.08), "out"); k.key(f + 0.24, pose(tp=-58, la_s=150, ra_s=150, la_r=50, ra_r=50, ll_s=50, rl_s=30)); k.key(f + 0.40, pose(tp=-88, la_s=90, ra_s=90, la_r=70, ra_r=70, ll_s=70, rl_s=60, sq=-0.10), "in")
    L = dict(tp=-88, la_s=6, ra_s=6, la_r=30, ra_r=30, ll_s=92, rl_s=78, ll_b=6, rl_b=20, ll_r=12, rl_r=14); k.key(f + 0.56, pose(sq=0.04, **L)); k.key(2.25, pose(**L)); k.key(f, {"root.z": 0, "root.y": 5.4, "root.pivot": 1}); k.key(f + 0.18, {"root.z": 2.3, "root.y": 6.3}, "out"); k.key(f + 0.40, {"root.z": 0.62, "root.y": 7.1}, "in"); k.key(f + 0.50, {"root.z": 0.85}); k.key(f + 0.60, {"root.z": 0.62})
    k.key(1.5, pose(**L)); k.key(1.72, pose(**dict(L, ll_s=104, rl_s=62))); k.key(1.95, pose(**dict(L, ll_s=78, rl_s=92)))
    for i, a in enumerate((g, m, d)): a.face(f + 0.15 + 0.05 * i, "shock"); a.face(1.45 + 0.08 * i, "happy")
    cam(s, POV, (0, 13.3, 5.15, 0, -1.6, 4.5, 56), (f + 0.40,), 0.35)


def press2(s):
    k = presser(s, 0.42, "sus", "sus", 14); cam(s, (2.6, 7.0, 4.3, 0.45, 12.4, 4.1, 44), (2.3, 7.5, 4.4, 0.55, 12.4, 4.3, 41), (0.42,), 0.22); s.stage_data.update(norug=1)


def jump(s):
    """Koltuğun üstünden atlar, açık pencereden çıkar, kanat kapanır."""
    j, out = 0.52, 1.10; g, m, d = family(s); k = actor(s, "k", "kubo_k", x=-0.5, y=9.0, yaw=180); run(k, (0, j), (9.0, 4.0), x=-0.5); k.face(0, "epic"); k.face(out - 0.2, "shock"); s.stage_data.update(slam=out + 0.16, norug=1)
    F = dict(tp=62, hn=-34, la_s=160, ra_s=160, la_r=10, ra_r=10, ll_s=-8, rl_s=-14, ll_b=14, rl_b=20); k.key(j, pose(tp=16, sq=-0.16, la_s=-50, ra_s=-50, ll_s=40, rl_s=40, ll_b=70, rl_b=70)); k.key(j + 0.13, pose(sq=0.12, **F), "out"); k.key(out, pose(**F)); k.key(1.75, pose(**F))
    for t, y, z in ((j, 4.0, 0), (j + 0.20, 0.8, 3.4), (j + 0.36, -2.0, 4.3), (out, -5.2, 3.6), (out + 0.16, -8.0, 2.0), (1.75, -11.0, -7.0)): k.key(t, {"root.y": y, "root.z": z}, "linear" if t > j else "in")
    for i, a in enumerate((m, d, g)): t = out - 0.20 + 0.05 * i; a.key(t, pose(**(ST if a is not g else LAP))); a.key(t + 0.14, pose(**dict(ST if a is not g else LAP, tp=8 if a is not g else 4, hn=12, sq=-0.05)), "out"); a.key(out + 0.24, pose(**dict(ST if a is not g else LAP, hn=4))); a.key(out + 0.42, pose(**dict(ST if a is not g else LAP, ht=(-38, 38, -48)[i]))); a.face(t, "shock")
    cam(s, (-4.6, 14.6, 7.6, -0.4, 2.0, 3.4, 54), (-2.2, 9.4, 6.4, -0.3, -4.6, 4.7, 50), (out + 0.29,), 0.45, mid=[(j, (-4.2, 13.6, 7.4, -0.4, 0.8, 3.6, 54)), (out, (-2.9, 10.6, 6.8, -0.3, -3.6, 4.6, 51))])


def splat(s):
    """Camın dışına yapışır, yavaşça kayar; aile yeniden poz verir."""
    h = 0.30; g, m, d = family(s); k = actor(s, "k", "kubo_k", x=-1.0, y=-9.5, yaw=0); s.stage_data.update(shut=1, norug=1); A = dict(la_s=96, ra_s=96, la_r=58, ra_r=58, la_b=10, ra_b=10, ll_s=24, rl_s=24, ll_r=22, rl_r=22)
    k.key(0, pose(tp=10, **A)); k.key(h, pose(tp=0, sq=-0.16, **A)); k.key(h + 0.10, pose(tp=0, sq=0.05, **A)); k.key(1.25, pose(tp=0, hl=7, **A)); k.key(0, {"root.y": -11, "root.z": 2.6}); k.key(h, {"root.y": -6.45, "root.z": 1.75}, "in"); k.key(0.62, {"root.z": 1.75}); k.key(1.25, {"root.z": 1.1}, "linear"); k.face(0, "scream"); k.face(h, "pain")
    for i, a in enumerate((g, m, d)): a.key(0, pose(**dict(LAP if a is g else ST, ht=(-30, -20, 20)[i]))); a.key(0.50 + 0.04 * i, pose(**dict(LAP if a is g else ST, ht=(-30, -20, 20)[i]))); a.key(0.68 + 0.04 * i, pose(**(LAP if a is g else ST)), "out"); a.face(0, "shock"); a.face(0.66 + 0.04 * i, "happy")
    cam(s, POV, (-0.3, 12.3, 5.25, -0.35, -1.6, 4.8, 53), (h,), 0.4)


def press3(s):
    """Saçında dal, tekerlekli sandalyede."""
    k = actor(s, "k", "kubo_k", x=0.85, y=12.9, yaw=180); p = dict(SIT, ra_s=98, ra_b=8, ra_r=6, la_s=40, la_b=50, tp=12); k.key(0, {"root.z": CH, "root.pivot": 1}); k.key(0, pose(**dict(p, ra_s=118, ra_b=24))); k.key(0.36, pose(**dict(p, ra_s=124, ra_b=24))); k.key(0.45, pose(**dict(p, sq=-0.04)), "in"); k.key(0.60, pose(**p)); k.key(1.0, pose(**dict(p, tp=-4, hn=6, ra_s=50, ra_b=60)))
    k.face(0, "sus"); k.face(0.62, "evil"); s.stage_data.update(cam=1, press=0.45, office=1, leaf=1, late=2, norug=1); cam(s, (-1.7, 5.9, 4.9, 0.40, 12.6, 4.25, 54), (-1.4, 6.4, 4.9, 0.50, 12.6, 4.3, 52), (0.45,), 0.18)


def ride(s):
    """Sandalye fişek gibi: kamera yanında kayar."""
    g, m, d = family(s); k = actor(s, "k", "kubo_k", x=0.6, y=12.0, yaw=105); k.key(0, {"root.z": CH, "root.pivot": 1}); k.face(0, "epic"); k.face(0.66, "shock"); s.stage_data.update(office=1, leaf=1, late=2, norug=1)
    A = dict(SIT, la_s=34, ra_s=34, la_r=84, ra_r=84, la_b=10, ra_b=10); k.key(0, pose(tp=-10, **dict(A, la_r=110, ra_r=110))); k.key(0.5, pose(tp=-12, **dict(A, la_r=116, ra_r=116))); k.key(0.72, pose(tp=8, sq=0.05, **A)); k.key(1.25, pose(tp=-14, sq=0.04, **dict(A, ll_s=100, rl_s=100, ll_b=20, rl_b=20)))
    k.key(0.30, {"root.y": 11.3, "root.x": 0.7, "root.yaw": 125}, "in"); k.key(1.25, {"root.y": 4.4, "root.x": 1.5, "root.yaw": 465}, "linear"); tremble(k, 0.6, 1.25, 2.2); cam(s, (-6.4, 15.6, 5.2, 0.4, 11.6, 3.3, 56), (-6.0, 9.4, 5.0, 1.2, 3.6, 3.3, 56), mid=[(0.30, (-6.4, 15.0, 5.2, 0.5, 10.9, 3.3, 56))])


def crash(s):
    h = 0.14; g, m, d = family(s, "scream"); k = actor(s, "k", "kubo_k", x=1.5, y=5.0, yaw=20); k.face(0, "scream"); k.key(0, {"root.z": CH, "root.pivot": 1}); s.stage_data.update(office=1, leaf=1, late=2, norug=1, crash=h); A = dict(SIT, la_s=34, ra_s=34, la_r=96, ra_r=96)
    k.key(0, pose(**A)); k.key(h, pose(sq=-0.12, **A)); k.key(0.5, pose(tp=-4, tr=38, la_s=60, ra_s=60, la_r=88, ra_r=88, ll_s=30, rl_s=-10, ll_r=30, rl_r=30)); k.key(0.92, pose(tp=-4, tr=58, la_s=60, ra_s=60, la_r=96, ra_r=96, ll_s=20, rl_s=-20, ll_r=34, rl_r=34)); k.key(h, {"root.x": 1.7, "root.y": 3.6, "root.z": CH, "root.roll": 0} if False else {"root.x": 1.7, "root.y": 3.6, "root.z": CH}); k.key(0.5, {"root.x": 0.1, "root.y": 2.4, "root.z": 3.0, "root.yaw": 8}, "out"); k.key(0.92, {"root.x": -1.0, "root.y": 1.7, "root.z": 2.9, "root.yaw": -4})
    for i, a in enumerate((m, d, g)): b = LAP if a is g else ST; a.key(0, pose(**b)); a.key(h + 0.05 + 0.03 * i, pose(**b)); a.key(h + 0.20 + 0.03 * i, pose(**dict(b, la_s=140, ra_s=140, la_r=34, ra_r=34, la_b=30, ra_b=30, tp=-8, sq=0.07)), "out"); tremble(a, h + 0.2, 0.92, 1.6)
    cam(s, POV, (0, 13.2, 5.2, 0, -1.6, 4.55, 56), (h,), 0.5)


def press4(s):
    """Son hak. Kremalı, yorgun, çok dikkatli."""
    k = actor(s, "k", "kubo_k", x=0.85, y=12.55, yaw=180); p = dict(PRS, tp=12); k.key(0, pose(**dict(p, ra_s=116, ra_b=34))); k.key(0.80, pose(**dict(p, ra_s=104, ra_b=14))); k.key(0.92, pose(**p), "in"); k.key(1.5, pose(hn=4, **p)); tremble(k, 0, 0.88, 1.1, ("rarm.swing", "rarm.raise")); k.face(0, "neutral"); k.face(0.98, "worried")
    s.stage_data.update(cam=1, press=0.92, late=3, who="k", norug=1); cam(s, (-0.5, 7.4, 4.5, 0.5, 12.4, 4.1, 44), (-0.2, 8.0, 4.6, 0.65, 12.4, 4.4, 39))


def sit(s):
    """Hiçbir şey ters gitmez: yürür, oturur, herkes sarılır."""
    a, b = 1.15, 1.75; g, m, d = family(s, "neutral"); k = actor(s, "k", "kubo_k", x=-1.0, y=9.4, yaw=180); i = 0; t = 0.0
    while t < a: L, R = ("ll", "rl") if i % 2 else ("rl", "ll"); k.key(t, pose(tp=8, la_s=20, ra_s=20, la_b=80, ra_b=80, la_r=10, ra_r=10, **{L + "_s": 34, L + "_b": 34, R + "_s": -24, R + "_b": 8})); t += 0.23; i += 1
    k.key(0, {"root.y": 9.4, "root.x": -1.0, "root.z": 0, "root.yaw": 180}); k.key(a, {"root.y": 0.55, "root.x": S_K[0], "root.yaw": 180}, "linear"); k.key(a + 0.32, {"root.yaw": 0, "root.y": 0.35, "root.z": 0}); k.key(a + 0.34, {"root.z": 0, "root.y": 0.35}); k.key(b + 0.12, {"root.z": 1.66, "root.y": S_K[1], "root.pivot": 1}); k.key(a + 0.10, pose(**ST)); k.key(a + 0.34, pose(tp=10, **ST)); k.key(b + 0.12, pose(sq=-0.05, **LAP)); k.key(b + 0.30, pose(**LAP))
    k.face(0, "worried"); HUG = dict(LAP, la_s=34, la_r=58, la_b=12, hl=-9, tr=5); k.key(2.2, pose(**LAP)); k.key(2.5, pose(**HUG), "out"); k.face(2.25, "joy"); gh = dict(LAP, hl=9, tr=-5, ra_s=34, ra_r=50, ra_b=12); g.key(2.3, pose(**LAP)); g.key(2.62, pose(**gh), "out"); g.face(2.35, "happy")
    for x, sd in ((m, 1), (d, -1)): x.key(0, pose(**dict(ST, ht=0))); x.key(2.35, pose(**ST)); x.key(2.68, pose(**dict(ST, tr=-5 * sd, hl=8 * sd, **({"ra_s": 52, "ra_r": 30, "ra_b": 14} if sd > 0 else {"la_s": 52, "la_r": 30, "la_b": 14}))), "out"); x.face(2.42, "happy")
    s.stage_data.update(late=3, norug=1); cam(s, POV, (0, 11.2, 4.9, 0, -1.6, 4.25, 52), mid=[(2.0, (0, 13.3, 5.2, 0, -1.6, 4.5, 56))])


def full(s):
    """Ekranda fotoğraf, sonra MEMORY FULL. Kubo yandan bakar."""
    f = 0.75; k = actor(s, "k", "kubo_k", x=1.95, y=12.0, yaw=84); breathe(k, 0.5); B = dict(ST, tp=14, hn=8); k.key(0, pose(**B)); k.key(f + 0.15, pose(**B)); k.key(f + 0.30, pose(**dict(B, tp=-4, hn=0, sq=0.06)), "out"); k.key(1.25, pose(**dict(B, tp=0, hn=0))); k.key(1.50, pose(**dict(B, tp=0, hn=0, ht=-52))); k.face(0, "joy"); k.face(f + 0.17, "shock"); k.face(1.35, "neutral")
    s.stage_data.update(cam=1, full=f, late=3, who="k", norug=1); cam(s, (-1.2, 17.6, 4.7, 0.85, 11.5, 3.95, 52), (-1.1, 17.1, 4.6, 0.90, 11.5, 4.0, 51))


def stare(s):
    """Aile hâlâ poz veriyor; babanın kafasından krema kayar."""
    g, m, d = family(s, "happy"); k = None
    for i, x in enumerate((g, m, d)): b = LAP if x is g else ST; x.key(0, pose(**b)); x.key(0.55 + 0.1 * i, pose(**b)); x.key(0.95 + 0.1 * i, pose(**dict(b, hl=(8, -9, 9)[i], hn=4))); x.face(0.55 + 0.1 * i, "neutral")
    s.stage_data.update(late=3, who="gmd", norug=1, drip=0.55); cam(s, (0, 12.2, 5.1, 0, -2.0, 4.5, 54), (0, 10.9, 5.0, 0, -2.0, 4.6, 52))


def again(s):
    """Parmak yine düğmede: video başa döner."""
    k = actor(s, "k", "kubo_k", x=0.85, y=12.55, yaw=180); k.key(0, pose(**dict(PRS, tp=10, ra_s=124, ra_b=34))); k.key(0.75, pose(**dict(PRS, tp=10, ra_s=112, ra_b=22, sq=0.02))); k.face(0, "neutral"); k.face(0.38, "smug"); s.stage_data.update(cam=1, late=3, who="k", norug=1); cam(s, (-0.4, 7.4, 4.5, 0.55, 12.4, 4.2, 42), FRONT)


def build():
    n = os.environ["SHOT"]; s = anim.Scene("gp_" + n, round(dict(ORDER)[n] * 24) / 24, "gp_room"); s.look = dict(LK); s.stage = os.path.join(HERE, "stage.py"); s.stage_data = {"shot": n}; s.blur = 0.25; globals()[n](s); return s


if __name__ == "__main__": print(" ".join(n for n, _ in ORDER)); print(sum(round(d * 24) for _, d in ORDER), "kare", round(sum(d for _, d in ORDER), 2), "sn")
