"""I Flew To Vegas With My Company's Last $5,000: 3B çekimler. SHOT=<ad>. Süre ve kelime anları shots.py'den.
+x ekranın solu, kamera +y'de; yaw 0 kameraya, 90 ekranın sağına, -90 soluna bakar. Zaman: sayı ya da (satır, kelime[, kaçıncı])."""
import importlib.util, math, os, sys
HERE = os.path.dirname(os.path.realpath(__file__)); sys.path.insert(0, HERE)
sp = importlib.util.spec_from_file_location("snk5", os.path.join(HERE, "..", "snack-3am", "story.py")); Z = importlib.util.module_from_spec(sp); sp.loader.exec_module(Z)
sys.modules.pop("shots", None)
import shots as X  # noqa: E402
import cine  # noqa: E402
CN = os.environ.get("CINE", "1") != "0"
anim, pose, actor, breathe, tremble, quake = Z.anim, Z.pose, Z.actor, Z.breathe, Z.tremble, Z.quake
DOF = [[16.0, 0.3], [10.0, 1.2], [5.5, 2.6]]; LK = dict(base="hall", exposure=0.05, contrast=0.12, sat=1.10, dof=DOF); EXP = {"ramp": 0.12, "office": -0.14, "invest": 0.28, "key": 0.0, "cabin": 0.05}
LEG = dict(ll_s=88, rl_s=88, ll_b=86, rl_b=86); FN = {}; SZ = 1.2
def S_(**k): return dict(LEG, **k)
# oturan
REST, EAR2 = S_(la_s=42, ra_s=42, la_b=16, ra_b=16, la_t=10, ra_t=10, tp=6), S_(la_s=58, ra_s=58, la_r=-7, ra_r=-7, la_b=28, ra_b=28, hn=8)
SAG_ = S_(la_s=30, ra_s=30, la_b=20, ra_b=20, tp=14, hn=6)
SPT, SFLAT = S_(la_s=42, la_b=16, la_t=10, ra_s=96, ra_b=6, ra_r=10, tp=10), S_(la_s=46, ra_s=46, la_b=12, ra_b=12, tp=20, hn=-8)
SHD, SCH, SSH = S_(la_s=112, ra_s=112, la_b=112, ra_b=112, la_r=22, ra_r=22, tp=6, hn=8), S_(la_s=42, la_b=30, la_t=24, ra_s=60, ra_b=112, ra_t=30, tp=2, hn=2), S_(la_s=34, ra_s=34, la_r=42, ra_r=42, la_b=78, ra_b=78, tp=-3)
# ayakta
ST = dict(la_s=4, ra_s=4, la_r=5, ra_r=5, la_b=12, ra_b=12); SH = dict(la_s=36, ra_s=36, la_r=46, ra_r=46, la_b=62, ra_b=62, tp=-3, sq=-.03); HD = dict(la_s=112, ra_s=112, la_b=112, ra_b=112, la_r=22, ra_r=22, tp=5, hn=8); SAG = dict(ST, tp=12, hn=20)
H2 = dict(la_s=58, ra_s=58, la_r=-6, ra_r=-6, la_b=30, ra_b=30); HU = dict(H2, la_s=84, ra_s=84, la_b=22, ra_b=22); CH = dict(la_s=150, ra_s=150, la_r=24, ra_r=24, la_b=18, ra_b=18, tp=-7); PT = dict(ST, ra_s=92, ra_b=6, ra_r=8, tp=6); PTL = dict(ST, la_s=92, la_b=6, la_r=8, tp=6); UPF = dict(ST, ra_s=84, ra_b=100, ra_r=16); ONE = dict(ST, ra_s=70, ra_b=70, ra_r=6)
CRS = dict(la_s=44, ra_s=24, la_b=96, ra_b=94, la_t=76, ra_t=76, tp=-4); TAB = dict(la_s=36, ra_s=36, la_b=40, ra_b=40, tp=8); DL = dict(la_s=36, ra_s=36, la_b=44, ra_b=44); CHK = dict(ST, ra_s=72, ra_b=58, ra_r=4); CHU = dict(ST, ra_s=150, ra_b=10, ra_r=14, la_s=20, tp=-5); LUP = dict(ST, la_s=78, la_b=62, la_r=6)
W_ = [dict(ll_s=34, ll_b=14, rl_s=-26, rl_b=26, la_s=-26, la_b=20, ra_s=28, ra_b=30), dict(ll_s=-26, ll_b=26, rl_s=34, rl_b=14, la_s=28, la_b=30, ra_s=-26, ra_b=20)]
RN = [dict(ll_s=58, ll_b=34, rl_s=-40, rl_b=62, la_s=-46, la_b=70, ra_s=60, ra_b=80), dict(ll_s=-40, ll_b=62, rl_s=58, rl_b=34, la_s=60, la_b=80, ra_s=-46, ra_b=70)]


def swing(name, c, D):
    """Yalnız yaklaşan kameralara çekim içi hareket: yandan ve alçaktan girer, hafif eğik başlar, düzelerek oturur."""
    x, y, z, tx, ty, tz, fv = c[:7]; L = math.dist((x, y), (tx, ty)); sd = -1 if x < tx else 1; a = math.radians(sd * min(17, 6 + 3.2 * D)); dx, dy = x - tx, y - ty; return (tx + dx * math.cos(a) - dy * math.sin(a) if 0 else tx + dx * math.cos(-a) - dy * math.sin(-a), ty + dx * math.sin(-a) + dy * math.cos(-a), max(1.3, z - min(1.3, .35 + .22 * D)), tx, ty, tz, fv + 1.5, sd * min(3.5, 1.4 + .6 * D))


def tm(s, t): return t if isinstance(t, (int, float)) else max(0.02, X.at(*t) - s.t0)


def talk(a, s, who, amp=1.0):
    """Konuşan, her kelimede başıyla ve gövdesiyle vurgular."""
    ws = [b - s.t0 for L in X.VO if L["who"] == who for _, b, e in L["words"] if b < s.t0 + s.duration and e > s.t0]
    def fn(_, t): v = min(1, sum(math.sin(math.pi * (t - b) / 0.26) for b in ws if 0 <= t - b < 0.26)); return {"head.nod": -7 * amp * v, "root.squash": 0.028 * amp * v, "torso.pitch": 1.6 * amp * v}
    a.layer(fn)


def seq(a, s, P):
    if CN: return cine.flow(a, s, P, tm, pose)
    prev = None
    for t, p, f in P:
        t = tm(s, t)
        if prev is None: a.key(0, pose(**p))
        else: a.key(max(.01, t - .12), pose(**prev)); a.key(max(.02, t - .02), pose(**dict(prev, sq=prev.get("sq", 0) - .05))); a.key(t + .16, pose(**dict(p, sq=p.get("sq", 0) + .045)), "out"); a.key(t + .34, pose(**p))
        if f: a.face(max(0, t - .02), f)
        prev = p


AV = dict(k="kubo_boss", p="partner", d="dealer", f="fueler", v="investor", wa="wk_a", wb="wk_b", wc="wk_c", pl="captain", ow="council", dr="wk_b", kp="stew", ag="tess", mn="mayor", e1="dex", e2="nora", e3="clerk", e7="nora", e8="ben", e9="wk_c"); VOI = dict(k="K", p="P", d="D", f="F", v="I", wa="E", pl="C", ag="E", e3="E", mn="F")


def A(n, x, y, yaw, P, seat=None, go=None, br=.7, av=None, z=0, calm=1.0):
    """go = (t0, t1, x1, y1[, koşu]): yürüyerek ya da koşarak oraya gider; poz yalnız kollarda ve gövdede kalır."""
    return dict(n=n, x=x, y=y, yaw=yaw, P=P, seat=seat, go=go, br=br, av=av, z=z, calm=calm)


CLS = dict(neutral="sus", cute="grin", angry="sus")                                     # klasik yüzlerde bu adlar "ω" ağızlıdır
def add(s, q):
    n = q["n"]; q = dict(q, P=[(t, p, CLS.get(f, f) if n != "wc" else f) for t, p, f in q["P"]]); a = actor(s, n, q["av"] or AV[n], x=q["x"], y=q["y"], yaw=q["yaw"]); breathe(a, q["br"])
    if CN and not q["go"]: cine.body(a, bool(q["seat"]), q["calm"] * (.6 if q["z"] else 1.0))
    if q["seat"]: a.key(0, {"root.z": q["seat"], "root.pivot": 1})
    if q["z"]: a.key(0, {"root.z": 0.3}); a.key(.22, {"root.z": q["z"] + .5}, "out"); a.key(.4, {"root.z": q["z"]})
    if n in VOI: cine.talk(a, s, X.VO, VOI[n]) if CN else talk(a, s, VOI[n])
    if q["go"]:
        t0, t1, x1, y1, *run = q["go"]; t0, t1 = tm(s, t0), tm(s, t1); G_, dt = (RN, .17) if run else (W_, .25); p = q["P"][0][1]; keep = {k: v for k, v in p.items() if k[:2] in ("la", "ra") and p is not ST}; i, t = 0, t0
        a.key(t0, {"root.x": q["x"], "root.y": q["y"]}); a.key(t1, {"root.x": x1, "root.y": y1}, "linear")
        while t < t1 - .03: a.key(t, pose(**dict(G_[i % 2], tp=10 if run else 4, sq=.03 if i % 2 else -.01, **keep) if not keep else dict(G_[i % 2], **dict(keep, tp=10 if run else 4)))); t += dt; i += 1
        if q["P"][0][2]: a.face(0, q["P"][0][2])
        rest = q["P"][1:] or ([(t1 + .05, p, None)] if t1 < s.duration else [])
        for j, (t, pp, f) in enumerate(rest):
            t = tm(s, t); a.key(t + .14, pose(**pp), "out"); [a.face(t, f)] if f else None
            if j + 1 < len(rest): a.key(max(t + .15, tm(s, rest[j + 1][0]) - .05), pose(**pp))
            else: a.key(max(s.duration, t + .2), pose(**pp))
    else: seq(a, s, q["P"])
    return a


NOW = ("h_money", "h_jets", "h_shop", "h_part", "h_mail", "h_w1", "h_w2", "h_w3", "h_mail2", "h_fix", "h_paid", "h_people", "h_made", "h_cash", "h_stay", "f_bill", "f_drip", "f_mon", "h_happy")
def extras(name):
    """Arkada yaşayan kişiler: hangarda koli taşıyan biri, kumarhanede makine oynayanlar, merkezde bekleyen ekip."""
    z, D = name[0], X.T.get(name, (0, 1))[1]
    if z in "hf" and name not in NOW: x0 = 5.4 if D < 3 else 7.6; return [A("e9", x0, -6.4, 90, [(0, H2, "sus")], go=(0, D, x0 - min(13.6, 2.0 * D), -6.4))]
    if z in "ct" and name not in ("c_how", "c_what", "c_open", "c_deal", "t_24", "t_sweat", "t_card", "t_bet", "t_k"): return [A(n, x, -9.3, 180, [(t, dict(S_(ra_s=64 + 44 * (i % 2), ra_b=20, la_s=40), tp=6 * (i % 2)), None) for i, t in enumerate([0] + [.7 + q + 1.45 * j for j in range(int(D / 1.45) + 1) if .7 + q + 1.45 * j < D])], 2.04) for n, x, q in (("e7", 5.1, 0), ("e8", -2.55, .6))]
    if z == "b" and name not in ("b_ready", "b_thousand"): return [A(n, x, -3.5, 4 * i - 4, [(0, dict(ST), "sus"), (.8 + .3 * i, dict(ST, tp=3, ht=8 * (i - 1)), None)]) for i, (n, x) in enumerate((("wa", 5.4), ("wb", .2), ("wc", -5.2)))]
    return []


def C(name, c, who=(), push=.5, to=None, mid=(), shake=(), amp=.1, turn=(), shiver=(), **D):
    """c = (x, y, z, hedef x, y, z, fov). turn = (oyuncu, an, yaw): o anda döner."""
    def f(s):
        R = {q["n"]: add(s, q) for q in who}; [add(s, q) for q in extras(name) if CN and q["n"] not in R]; x, y, z, tx, ty, tz, fv = c[:7]; L = math.dist((x, y, z), (tx, ty, tz)); q = push / L; b = to or (x + (tx - x) * q, y + (ty - y) * q, z + (tz - z) * q, tx, ty, tz, fv); c_ = swing(name, c, s.duration) if CN and not to and not mid else c; kk = lambda t, v: [t, *v[:7], v[7] if len(v) > 7 else 0]; K_ = [kk(0, c_), *[kk(tm(s, t), m) for t, m in mid], kk(s.duration, b)]; ld = who[0]["n"] if who else None; s.cam = cine.camera(anim.PathCamera, K_, R[ld] if ld and not who[0]["go"] else None, name) if CN else anim.PathCamera(K_)
        for n, t, yw in turn: t = tm(s, t); a0 = next(q["yaw"] for q in who if q["n"] == n); pr = [v for v in turn if v[0] == n and tm(s, v[1]) < t]; a0 = pr[-1][2] if pr else a0; R[n].key(t, {"root.yaw": a0}); R[n].key(t + .22, {"root.yaw": yw}, "out")
        for n, a, b, am in shiver: tremble(R[n], tm(s, a), tm(s, b), am, ("larm.raise", "rarm.raise", "torso.roll"))
        if shake: quake(s.cam, [tm(s, t) for t in shake], amp, .3)
        s.stage_data.update(**D)
    FN[name] = f


# ------------------------------------------------------------------ 1 açılış: masa
KX = (0, -.95, 0)
C("c_cash", (-.1, 6.5, 5.1, .22, .2, 3.35, 50), [A("k", *KX, [(0, dict(TAB, tp=14, hn=10), "worried"), (.42, dict(TAB, tp=18, hn=14, ra_s=62, ra_b=10, ra_r=2), "sad"), (1.25, dict(TAB, tp=6, hn=0, ra_s=92, ra_b=34, ra_r=2), "worried"), ((104, "five"), dict(TAB, tp=16, hn=6, ra_s=66, ra_b=6, ra_r=-12), None)])], push=.7)
C("c_five", (.5, 5.9, 4.4, -.1, .9, 3.3, 46), [A("k", *KX, [(0, dict(TAB, tp=14, ra_s=58, ra_b=8, ra_r=-12), "worried"), ((1, "thousand"), dict(TAB, tp=22, hn=-8, ra_s=68, ra_b=4, ra_r=-12), None)])], push=.35)
C("c_deal", (-3.3, -5.4, 7.1, -.1, 2.6, 3.2, 46), [A("k", *KX, [(0, dict(TAB, tp=10), "worried")]), A("d", 0, 4.75, 180, [(0, DL, "neutral"), ((2, "bet"), dict(DL, ra_s=70, ra_b=10, tp=8), "smug")])], push=.5)
C("c_jets", (1.7, 6.6, 4.7, .1, -.3, 3.95, 44), [A("k", *KX, [(0, dict(TAB, la_s=74, la_b=52, la_r=8, tp=2), "epic"), ((3, "jets"), dict(TAB, la_s=92, la_b=48, la_r=14, tp=-3), "happy")])], push=.5)
Q4 = [("wa", -1.0), ("wb", -3.3), ("wc", -5.6), ("pl", -7.9)]
def line_(P, **k): return [A(n, x, 1.3, -72 - 3 * i, P, **k) for i, (n, x) in enumerate(Q4)]
C("h_paid", (3.8, 10.6, 5.3, -2.6, .8, 3.3, 52), line_([(0, CHK, "sus"), ((3, "paid"), dict(CHK, ra_s=92, tp=6), "worried")]) + [A("e%d" % i, 0.2 - 2.3 * i, -1.3, -70, [(0, dict(ST, tp=2 * (i % 2)), ("sus", "worried", "sus", "sad", "sus")[i])], av=v) for i, v in enumerate(("nora", "ben", "tess", "clerk", "dex"))], to=(.8, 10.9, 5.1, -4.2, .8, 3.4, 52))
C("f_bill", (-.5, 13.2, 5.0, -.3, 0, 3.0, 40), [A("f", -2.2, .4, 6, [(0, dict(HU, la_s=70, ra_s=70, la_b=50, ra_b=50), "sus"), (.45, dict(la_s=96, ra_s=96, la_r=-4, ra_r=-4, la_b=10, ra_b=10), "smug")]), A("k", 1.4, .5, 34, [(0, ST, "neutral"), (.72, dict(la_s=40, ra_s=40, la_r=50, ra_r=50, la_b=60, ra_b=60, tp=-10), "shock"), ((4, "twentyfour"), SAG, "sad")])], push=1.3, shake=(.65,))
C("c_so", (.4, 6.3, 4.6, .05, -.5, 3.95, 42), [A("k", *KX, [(0, TAB, "sus"), ((5, "yes"), dict(TAB, la_s=30, ra_s=30, la_r=34, ra_r=34, la_b=72, ra_b=72, tp=-2), "neutral"), ((5, "blackjack"), dict(TAB, tp=14, hn=-4), "grin")])], push=.5)
C("c_card", (.35, 7.0, 4.75, .2, -.3, 3.9, 43), [A("k", *KX, [(0, TAB, "worried"), ((6, "explain"), dict(TAB, ra_s=84, ra_b=84, ra_r=12), "happy"), ((6, "worse"), dict(TAB, tp=12, hn=8), "sad")])], push=.35)
# ------------------------------------------------------------------ 2 fikir (ofis)
PS = lambda P, **k: A("p", 0, 0, 0, P, seat=SZ, **k)  # noqa: E731
KO = (3.55, 1.5, 58)
C("o_next", (-.9, 9.4, 4.6, .55, .5, 3.35, 42), [PS([(0, REST, "sus"), ((11, "next"), SPT, "sus")]), A("k", *KO, [(0, LUP, "happy")])], push=.5)
C("o_even", (-1.4, 7.6, 4.9, 2.6, 1.0, 3.95, 42), [PS([(0, REST, "sus")]), A("k", *KO, [(0, ONE, "happy"), ((12, "next"), dict(SH), "grin")])], push=.5)
C("o_insane", (.5, 7.0, 4.1, 0, .3, 3.75, 38), [PS([(0, dict(REST, tp=-4), "sus"), ((13, "insane"), SFLAT, "shock")])], push=.4)
C("o_huh", (-.9, 7.2, 4.3, .1, .3, 3.7, 40), [PS([(0, dict(SCH, hl=8), "sus"), (.5, dict(SCH, hl=-7, tp=2), "neutral")])], push=.35)
C("o_usual", (3.3, 7.7, 4.9, 3.3, 1.2, 4.1, 42), [A("k", 3.3, 1.2, 6, [(0, dict(CHK, ra_s=78, ra_b=70), "sus"), ((19, "usually"), dict(CHK, ra_s=80, ra_b=70, la_s=34, la_r=44, la_b=66, tp=-3), "grin")])], push=.6)
# ------------------------------------------------------------------ 3 altı paket
C("h_money", (-.4, 14.5, 5.6, -.2, 1.2, 2.6, 50), [A("k", .55, .2, 14, [(0, PT, "happy"), ((20, "Investors"), ST, "neutral"), ((20, "Investors", 1), dict(SH), "epic"), ((20, "more"), CH, "joy")])], push=1.3)
C("h_jets", (-3.0, 12.8, 5.2, .5, -3, 3.8, 50), [A("k", -1.25, 2.3, 14, [(0, LUP, "happy"), ((120, "jets"), dict(LUP, ra_s=40, ra_r=66, ra_b=6, ht=-24), "grin")])], push=1.3)
C("a_night", (.5, 13.5, 3.2, 1.4, -6, 5.2, 50), [A("k", 2.2, 1.6, 168, [(0, dict(ST, hn=-14), None)]), A("p", -.6, 1.4, 190, [(0, dict(ST, hn=-14), None), (.9, dict(ST, ra_s=130, ra_b=10, hn=-16), None)])], push=.9)
C("a_land", (-3, 2, 3.6, 3, -34, 3.6, 40), [], to=(-4, 0, 3.4, -5, -34, 3.2, 40))
C("a_run", (-1, 13.5, 3.4, 4, 1, 2.9, 50), [A("wa", 9.5, 1.2, 90, [(0, ST, "epic")], go=(0, 1.3, -6, 1.4, 1)), A("wb", 12.5, 2.4, 90, [(0, ST, "shock")], go=(0, 1.3, -3, 2.4, 1)), A("wc", 6.5, 3.5, 90, [(0, ST, "scream")], go=(0, 1.3, -9, 3.5, 1))], to=(-2.6, 13.5, 3.4, -5, 1, 2.9, 50))
C("a_doors", (10.4, 11.0, 4.6, 6.9, -1.5, 4.2, 44), [A("wb", 4.9, -.1, 200, [(0, dict(ST, ra_s=120, ra_b=20), None), (.35, CH, None)]), A("wa", 9.6, .2, 150, [(0, dict(ST, la_s=120), None), (.45, dict(H2), None)])], push=1.0)
BK, BP = (2.1, .95, 14), (-2.1, .95, -14)
C("b_how", (-.4, 11.4, 5.4, 0, 1.4, 3.35, 46), [A("k", *BK, [(0, dict(ST), "neutral")]), A("p", *BP, [(0, dict(CHK, la_s=60, la_b=60), "happy"), ((23, "packages"), dict(CHK, la_s=60, la_b=60, hn=10), "sus")])], push=.7)
C("b_six", (2.9, 7.6, 4.8, 1.6, .9, 4.15, 40), [A("k", *BK, [(0, ST, "neutral"), ((24, "Six"), dict(ST, hn=8), "sad")]), A("p", *BP, [(0, CHK, "sus")])], push=.35)
C("b_thou", (-2.9, 7.6, 4.8, -1.6, .9, 4.15, 40), [A("k", *BK, [(0, ST, "sad")]), A("p", *BP, [(0, CHK, "happy"), ((25, "hundred"), dict(CHK, tp=8, hn=-6), "epic")])], push=.35)
C("b_six2", (-1.5, 17.5, 7.4, .6, 1.8, 2.6, 52), [A("k", *BK, [(0, ST, "sad"), ((26, "Six"), dict(ST, ht=-22, hn=16), "sad")]), A("p", *BP, [(0, CHK, "shock"), ((26, "Six"), dict(CHK, ht=24, hn=14), "shock")])], push=.5)
C("j_jet", (-2.7, 7.3, 4.1, -.5, -.5, 2.95, 46), [], to=(.9, 6.6, 4.2, -.3, -.5, 2.95, 44))
C("a_open", (0, 15.5, 6.6, 0, -10, 3.6, 54), [A("k", -1.2, 3.0, 10, [(0, ST, "neutral"), ((28, "Fourteen"), dict(ST, la_s=40, ra_s=40, la_r=68, ra_r=68, tp=-5), "happy"), ((28, "hundred"), dict(ST, hn=8, ht=34), "sus")]), A("wb", 16.1, 4.2, 90, [(0, dict(H2), "worried")], go=((28, "Fourteen"), (28, "hundred"), 6.4, 4.2))], push=2.0)
C("a_drink", (.2, 14.2, 4.6, 2.2, -4, 2.9, 50), [A("k", 4.9, 1.8, 140, [(0, dict(ST), None), ((29, "doesnt"), dict(SH), None), ((29, "always"), SAG, "sad")])], to=(-.6, 9.2, 3.4, .8, -4, 2.9, 48), turn=[("k", (29, "one"), 24)])
# ------------------------------------------------------------------ 4 para bitiyor
C("h_flew", (-.6, 12.0, 4.8, .4, .8, 3.5, 50), [A("k", 2.9, .9, 40, [(0, dict(ST, la_s=40), "shock"), ((30, "money"), CH, "scream"), (1.9, dict(CH, hl=12), "scream"), ((30, "much"), SAG, "sad")])], push=.9, shiver=[("k", .8, 2.2, 3)])
KQ = (3.0, 1.3, 78)
C("h_ask", (-3.4, 9.0, 5.2, 1.0, .9, 3.9, 48), [A("k", *KQ, [(0, dict(la_s=66, ra_s=66, la_r=-22, ra_r=-22, la_b=66, ra_b=66, tp=6), "cute"), ((31, "paychecks"), dict(la_s=66, ra_s=66, la_r=-22, ra_r=-22, la_b=66, ra_b=66, tp=14, hn=8), "teary")])] + line_([(0, CHK, "sus")])[:3], push=.7)
OW = (3.9, 5.6, 4.7, -1.0, 1.2, 4.15, 38); OK_ = (-2.0, 5.8, 4.7, 3.0, 1.2, 4.15, 38)
C("h_long", OW, line_([(0, CHK, "neutral"), ((32, "long"), dict(CHK, hl=8), "sus")]), push=.3)
C("h_few", OK_, [A("k", *KQ, [(0, dict(SH, la_r=30, ra_r=30), "grin")])], push=.3)
C("h_many", (2.9, 5.0, 4.6, -1.2, 1.2, 4.15, 42), line_([(0, dict(CHK, tp=6), "sus"), ((34, "few"), dict(CHK, tp=10, hl=-8), "sus")]), push=.3)
C("h_afew", (-1.1, 5.2, 4.6, 2.9, 1.2, 4.15, 41), [A("k", *KQ, [(0, dict(ST, ht=-20), "sus"), (.42, dict(SH, la_r=30, ra_r=30), "cute")])], push=.25)
C("h_stay", (-1.5, 12.0, 5.0, .6, .6, 3.3, 48), [A("k", 3.3, .9, 60, [(0, ST, "worried"), ((36, "stayed"), dict(ST, hn=6), "teary")]), A("wa", -.9, 1.6, -40, [(0, ST, "neutral"), ((36, "stayed"), H2, "happy")]), A("wb", -3.9, .6, -60, [(0, ST, "sus"), (.9, dict(ST, ra_s=150, ra_b=40), "happy")]), A("wc", -5.6, 1.9, -30, [(0, ST, "neutral"), ((36, "still"), H2, "happy")])], push=1.2)
C("f_no", (.6, 7.4, 4.6, -.4, .6, 3.75, 42), [A("f", -.4, .6, 10, [(0, dict(la_s=36, ra_s=34, la_b=84, ra_b=62, la_t=50, ra_t=36), "sus"), ((37, "no"), dict(la_s=40, ra_s=40, la_b=92, ra_b=66, la_t=60, ra_t=40, tp=6, hl=-8), "angry")])], push=.5)
C("f_card", (-3.6, 7.2, 4.9, .9, .8, 4.0, 42), [A("f", -1.9, .6, -30, [(0, dict(ST, ra_s=70, ra_b=60), "sus"), (.4, dict(ST, ra_s=70, ra_b=60, ht=-10), "shock")]), A("pl", 1.7, 1.5, 64, [(0, dict(ST, ra_s=30), "neutral"), (.12, dict(ST, ra_s=92, ra_b=12, tp=6), "smug")]), A("k", 4.6, .2, 58, [(0, ST, "sad"), (.55, ST, "shock")])], push=.5)
C("f_pilot", (.8, 8.6, 4.8, .5, .8, 3.95, 44), [A("pl", 0, 1.4, 4, [(0, dict(ST, ra_s=84, ra_b=86, ra_r=10), "smug"), ((39, "fuel"), dict(ST, ra_s=92, ra_b=92, ra_r=16, hl=6), "happy")]), A("k", 2.9, 0, 26, [(0, ST, "shock"), ((39, "own"), HD, "shock")]), A("f", -2.9, 0, -16, [(0, dict(ST, ra_s=70, ra_b=60), "sus")])], push=.9)
# ------------------------------------------------------------------ 5 uzun masa
IK, IV = (9.1, .9, 90), (-9.1, .9, -90)
C("i_fly", (-.2, 21.5, 5.6, 0, .6, 4.1, 52), [A("k", *IK, [(0, REST, "worried"), (.55, dict(REST, ra_s=80, ra_b=6, tp=16), "cute"), (1.5, REST, "worried")], SZ), A("v", *IV, [(0, REST, "neutral"), (4.1, dict(REST, ra_s=72, ra_b=10, tp=8), "sus")], SZ)], push=3.2)
VI = (-1.9, 5.0, 4.7, -8.9, .9, 3.75, 42); KI = (1.9, 5.0, 4.7, 8.9, .9, 3.75, 42)
C("i_how", VI, [A("v", *IV, [(0, dict(REST, hn=12), "sus"), ((42, "money"), SCH, "sus")], SZ)], push=.4)
C("i_five", KI, [A("k", *IK, [(0, REST, "worried"), ((43, "thousand"), dict(REST, la_s=40, ra_s=40, la_r=28, ra_r=28, la_b=74, ra_b=74), "cute")], SZ)], push=.35)
C("i_day", (-3.0, 3.5, 4.5, -8.9, .9, 3.85, 41), [A("v", *IV, [(0, SCH, "sus"), ((44, "day"), dict(SCH, tp=12, hl=8), "neutral")], SZ)], push=.35)
C("i_total", (3.0, 3.5, 4.5, 8.9, .9, 3.85, 41), [A("k", *IK, [(0, REST, "sus"), ((45, "Total"), dict(REST, tp=12, hn=14), "sad")], SZ)], push=.3)
C("i_no", (-1.5, 18.6, 5.6, -.2, .8, 3.9, 54), [A("v", *IV, [(0, REST, "neutral"), ((46, "No"), dict(REST, ra_s=50, ra_b=8, tp=16), "sus")], SZ), A("k", *IK, [(0, REST, "worried"), ((46, "No"), dict(REST, tp=-10, la_r=30, ra_r=30), "shock")], SZ)], push=.5, shake=((46, "No"),), amp=.25)
# ------------------------------------------------------------------ 6 kapılar
C("g_home", (.2, 15.0, 4.6, 0, 0, 4.5, 50), [A("k", -5.0, 2.4, -90, [(0, ST, "sad"), ((47, "home"), dict(ST, hn=-14, ht=-20), "sad")], go=(0, (47, "home"), .6, 2.4))], push=1.6, turn=[("k", (47, "home"), -20)])
C("g_monday", (-1.0, 8.6, 4.7, .6, 2.2, 3.85, 42), [A("k", .6, 2.2, -14, [(0, SAG, "sad"), ((48, "everyone"), dict(SAG, hn=26), "teary")])], push=.8)
C("g_five", (1.9, 8.8, 4.5, .0, 1.0, 4.5, 46), [A("k", .6, 2.2, -14, [(0, SAG, "sad"), ((49, "see"), dict(ST, hn=-8, ht=20), "sus"), ((49, "gate"), dict(ST, hn=-16, ht=10), "shock")])], push=.9, turn=[("k", (49, "see"), 150)])
C("g_strat", (.3, 7.5, 4.6, .4, 2.2, 4.0, 40), [A("k", .6, 2.2, 8, [(0, ST, "grin"), ((50, "want"), UPF, "sus"), ((50, "strategy"), dict(ST, ra_s=36, ra_r=46, ra_b=62, hl=8), "worried")])], push=.45)
C("v_wing", (-3, 19, 6.5, 1.0, -14, 1.2, 50), [], to=(-7, 17, 9.5, -3.2, -16, -1.0, 50))
# ------------------------------------------------------------------ 7 masa
C("t_bet", (4.3, -5.4, 5.0, .5, 3.0, 3.75, 44, 3) if CN else (-3.0, -4.9, 6.3, 0, 3.6, 3.6, 42), [A("k", *KX, [(0, dict(TAB, tp=10), "worried")]), A("d", 0, 4.75, 180, [(0, DL, "neutral"), ((51, "bet"), dict(DL, ra_s=70, ra_b=10, tp=8), "smug")])], to=(3.7, -4.5, 5.05, .5, 3.9, 3.8, 41, 0) if CN else None)
C("t_lose", (1.3, 6.1, 4.5, .1, -.4, 3.8, 42), [A("k", *KX, [(0, TAB, "worried"), ((52, "fourteen"), dict(TAB, tp=12, ht=14), "sus"), ((52, "ground"), dict(TAB, tp=16, hn=10), "sad")])], push=.7)
C("t_home", (-1.5, 6.5, 4.7, .5, -.3, 3.55, 44), [A("k", *KX, [(0, dict(TAB, ht=-16), "sus"), ((53, "fourteen"), dict(TAB, tp=12, ht=14), "sus"), ((53, "ground"), dict(TAB, la_r=30, ra_r=30, la_b=74, ra_b=74, tp=0), "neutral")])], push=.7)
C("t_push", (.9, 6.5, 5.7, 0, .3, 3.15, 46), [A("k", *KX, [(0, dict(TAB, la_r=-4, ra_r=-4, la_s=42, ra_s=42, la_b=20, ra_b=20), "epic"), ((54, "push"), dict(tp=26, hn=-14, la_s=64, ra_s=64, la_r=-4, ra_r=-4, la_b=8, ra_b=8), "epic")])], push=.5, shake=(1.25,), amp=.06)
C("t_card", (.9, .6, 4.5, 0, 4.9, 4.1, 48), [A("d", 0, 4.75, 180, [(0, DL, "neutral"), ((55, "Card"), dict(DL, ra_s=66, ra_b=20, tp=10, hl=6), "smug")])], push=.45)
C("t_k", (.45, 5.9, 4.85, 0, -.6, 3.75, 42), [A("k", *KX, [(0, dict(TAB, tp=10, hn=4), "worried"), ((56, "Card"), dict(TAB, tp=16, hn=2, ra_s=54, ra_b=6), "terror")])], to=(.32, 5.0, 4.72, 0, -.6, 3.95, 36), shiver=[("k", .6, 1.9, 1.5)])
# ------------------------------------------------------------------ 8 pazartesi
C("m_sell", (-.5, 11.8, 5.0, 1.2, .3, 3.4, 46), [PS([(0, EAR2, "shock"), (.5, dict(EAR2, ht=-18), "shock"), ((57, "sell"), SPT, "sus")]), A("k", 7.6, 1.6, 90, [(0, dict(ST, la_s=10), "happy")], go=(0, 1.15, 3.6, 1.6))], push=.8, turn=[("p", .6, -24), ("k", 1.15, 56)])
MK_ = (-1.3, 7.3, 4.8, 3.3, 1.2, 4.05, 40); MP_ = (2.7, 7.0, 4.3, .1, .3, 3.7, 40)
C("m_no", MK_, [A("k", 3.55, 1.5, 54, [(0, ST, "sus"), (.12, dict(ST, hl=-8), "neutral")]), PS([(0, REST, "sus")])], push=.2)
C("m_sheet", (.05, .66, 4.66, 0, 2.15, 3.30, 78), [PS([(0, EAR2, "shock")])], to=(0, .70, 4.58, 0, 2.15, 3.24, 72))
C("m_y1", (-.9, 6.5, 4.7, 3.3, 1.2, 4.15, 37), [A("k", 3.55, 1.5, 54, [(0, ST, "grin"), ((60, "Yes"), dict(ST, hn=8), "grin")])], push=.2)
C("m_fri", MP_, [PS([(0, dict(REST, ht=-20), "sus"), ((61, "there"), SPT, "shock")])], push=.4, turn=[("p", .05, -20)])
C("m_y2", (-.5, 5.9, 4.6, 3.3, 1.2, 4.2, 35), [A("k", 3.55, 1.5, 54, [(0, ST, "cute"), ((62, "Yes"), dict(ST, hn=10, hl=6), "cute")])], push=.2)
C("m_inv", (2.2, 6.3, 4.2, .1, .3, 3.75, 38), [A("p", 0, 0, -22, [(0, REST, "sus"), ((63, "yes"), SSH, "happy")], SZ)], push=.3)
C("m_he", MK_, [A("k", 3.55, 1.5, 54, [(0, ST, "happy"), ((64, "no"), dict(SH), "grin")])], push=.25)
C("m_where", (1.6, 6.6, 4.3, .1, .3, 4.0, 42), [A("p", 0, 0, -18, [(0, SHD, "shock"), ((65, "come"), SFLAT, "scream")], SZ)], push=.4)
C("m_vegas", (.9, 7.4, 4.6, 3.1, 1.6, 3.7, 42), [A("k", 3.3, 1.4, 24, [(0, dict(ST, ht=-16), "sus"), ((66, "Vegas"), dict(SH), "grin")])], push=.4)
C("m_took", (-.4, 11.6, 5.2, 1.4, .4, 3.5, 46), [A("p", 0, .0, -28, [(0, dict(ST, tp=20), "scream"), ((67, "five"), dict(ST, la_s=150, ra_s=150, la_r=30, ra_r=30, tp=-8), "scream"), ((67, "Vegas"), dict(ST, ra_s=96, ra_b=4, tp=14), "scream")]), A("k", 3.9, 1.6, 58, [(0, dict(SH), "grin"), ((67, "took"), dict(ST, tp=-14, hn=-6, la_s=70, ra_s=70, la_b=70, ra_b=70), "shock")])], push=1.0, shake=((67, "took"), (67, "Vegas")), amp=.14, shiver=[("p", 1.4, 4.2, 3)])
C("m_what", (-.9, 8.2, 4.8, 2.6, 1.2, 3.85, 44), [A("k", 3.5, 1.5, 40, [(0, dict(SH), "neutral"), ((68, "Without"), dict(ST, ra_s=70, ra_b=70, ra_r=30), "sus"), ((68, "flying"), dict(SH), "grin")]), A("p", 0, 0, -28, [(0, SCH, "sus"), ((68, "anyway"), dict(SCH, hl=9), "neutral")], SZ)], push=.8)
C("m_us", (-.3, 11.4, 4.9, 1.5, .4, 3.5, 44), [A("k", 3.1, 1.2, 10, [(0, dict(ST, ht=18), "sus"), ((71, "bad"), dict(ST, ht=30), "sus"), ((71, "together"), dict(SH), "grin")]), A("p", 0, 0, -6, [(0, dict(REST, ht=-18), "sus"), ((71, "counting"), dict(CRS, **LEG), "sus"), ((71, "together"), dict(CRS, **dict(LEG, hn=12)), "neutral")], SZ)], push=1.1)
# ------------------------------------------------------------------ 9 bir hafta
C("h_happy", (-.5, 13.0, 5.0, .4, 0, 3.25, 46), [A("f", -1.5, .4, 6, [(0, dict(la_s=96, ra_s=96, la_r=-4, ra_r=-4, la_b=10, ra_b=10), "happy")]), A("k", 2.2, .5, 24, [(0, dict(CH, tp=-4), "joy"), ((72, "It"), dict(ST, hn=6), "sad")])], push=1.0)
C("m_rude", (.3, 7.6, 4.8, 2.3, .8, 3.95, 42), [A("k", 2.3, .8, 4, [(0, dict(H2, hn=16, la_s=46, ra_s=46), "shock"), ((75, "rude"), dict(H2, hn=2, la_s=46, ra_s=46), "sus"), ((75, "airline"), dict(H2, hn=-4, tp=-4, la_s=46, ra_s=46), "sus")])], push=.5)
C("d_boring", (9.5, 12.2, 5.0, 7.0, 0, 3.6, 48), [A("k", 10.5, 1.5, 90, [(0, ST, "neutral"), ((76, "One"), dict(ST, ra_s=110, ra_b=40, hn=-4), None), ((76, "door"), dict(ST, ra_s=100, ra_b=60, hn=-4), None)], go=(0, (76, "One"), 1.2, .9))], to=(1.5, 11.6, 4.8, .6, 0, 3.7, 46), turn=[("k", (76, "One"), 196)])
C("d_some", (-1.9, 8.2, 4.7, .3, 0, 3.8, 46), [A("k", .7, .9, 190, [(0, dict(ST, la_s=40, ra_s=40), None), (.58, dict(ST, tp=-12, la_r=46, ra_r=46), "shock")]), A("v", -.4, -3.4, 10, [(0, dict(ST), "sus")])], push=.3, shake=(.56,), amp=.2, turn=[("k", .62, 30)])
C("d_eleven", (-6.6, 11.0, 4.9, -6.7, .3, 3.5, 44), [A("k", -5.0, 1.0, 72, [(0, H2, "worried"), ((77, "eleven"), H2, "epic"), ((77, "took"), H2, "shock"), ((77, "piece"), dict(H2, hn=8), "sad")]), A("v", -8.6, .6, -66, [(0, dict(ST), "neutral"), ((77, "took"), dict(ST, ra_s=84, ra_b=10, tp=8), "smug"), ((77, "big"), dict(ST, ra_s=66, ra_b=86), "happy")])], push=1.0)
C("a_keep", (-3, 11.5, 4.2, 1, -34, 4.4, 48), [A("k", 2.6, 2.6, 172, [(0, dict(ST, hn=-8), None)]), A("p", .3, 2.4, 188, [(0, dict(ST, hn=-8), None)])], push=1.0)
C("b_how2", (-.4, 11.2, 5.3, 0, 1.4, 3.4, 46), [A("k", *BK, [(0, ST, "neutral")]), A("p", *BP, [(0, dict(CHK, la_s=60, la_b=60), "sad"), ((79, "packages"), dict(CHK, la_s=60, la_b=60, hn=10), "sus")])], push=.6)
C("b_twelve", (2.9, 7.6, 4.8, 1.6, .9, 4.15, 40), [A("k", *BK, [(0, ST, "neutral"), ((80, "Twelve"), dict(ST, hn=6), "sus")])], push=.3)
C("b_what", (-2.6, 7.0, 4.7, -1.6, .9, 4.2, 38), [A("p", *BP, [(0, CHK, "sad"), ((81, "Twelve"), HD, "scream")])], push=.3)
C("b_thousand", (-1.0, 16.5, 7.0, 0, .8, 3.5, 52), [A("k", *BK, [(0, ST, "grin"), ((82, "Thousand"), dict(ST, la_s=40, ra_s=40, la_r=76, ra_r=76, tp=-5), "epic")], z=1.55), A("p", *BP, [(0, HD, "shock"), (.7, CH, "joy")], z=1.55)], push=.9)
C("h_made", (.4, 9.8, 4.9, .2, .6, 3.5, 46), [A("k", 0, 1.4, 4, [(0, H2, "shock"), ((83, "Real"), dict(H2, tp=-6), "joy")]), A("wa", 2.9, -.3, 18, [(0, CHU, "happy")]), A("wb", -2.9, -.4, -16, [(0, CH, "laugh")]), A("p", 5.2, -1.0, 20, [(0, dict(CHK), "happy"), ((83, "money"), CH, "joy")]), A("wc", -5.2, -1.2, -18, [(0, CHU, "happy")])], push=1.2)
C("h_cash", (-3.2, 10.4, 5.0, .4, .7, 3.7, 46), [A("k", 3.4, 1.3, 70, [(0, dict(ST, la_s=40, ra_s=40, la_r=40, ra_r=40), "happy"), ((84, "checks"), dict(ST, ra_s=130, ra_b=10), "joy")]), A("wa", -.4, 1.3, -66, [(0, CHK, "sus"), ((84, "cash"), CHU, "joy")]), A("wb", -2.7, .7, -60, [(0, CHK, "sus"), ((84, "checks"), CHU, "laugh")]), A("wc", -5.0, 1.4, -62, [(0, CHK, "neutral"), (1.5, CHU, "happy")])], push=.9)
# ------------------------------------------------------------------ 10 son
C("c_vegas", (-.9, 6.4, 4.8, .1, -.4, 3.9, 43), [A("k", *KX, [(0, dict(TAB, ra_s=66, ra_b=56), "grin"), (.55, dict(TAB, ra_s=92, ra_b=50), "happy"), (1.5, dict(TAB, ra_s=70, ra_b=50), "happy"), ((85, "get"), dict(TAB, ra_s=60, ra_b=50, la_r=34, la_b=70), "sus")])], push=.6)
C("h_people", (1.0, 13.6, 4.4, 0, 0, 3.3, 48), [A("wa", 2.6, -9.0, 0, [(0, H2, "happy")], go=(0, 5.3, 2.2, 5.2)), A("wc", -2.4, -10.5, 0, [(0, H2, "happy")], go=(0, 5.3, -2.0, 4.2)), A("wb", .2, -14.0, 0, [(0, H2, "happy")], go=(0, 5.3, .1, .6)), A("pl", 5.6, -12.5, 0, [(0, ST, "smug")], go=(0, 5.3, 5.0, 2.0))], push=1.2)
C("e_door", (.2, 7.4, 4.5, .1, -2, 3.75, 38), [A("k", 0, -2.5, 0, [(0, H2, "happy"), ((87, "probably"), dict(H2, la_s=78, ra_s=78, la_b=6, ra_b=6, tp=12, hn=-8), "grin")])], push=2.0)
C("e_fred", (-1.3, 5.0, 4.6, 0, -1.7, 3.85, 44), [A("k", 0, -1.9, -6, [(0, ST, "happy"), ((88, "Fred"), dict(ST, ra_s=92, ra_r=10, ra_b=92, tp=-2, hl=-5), "smug"), ((88, "FedEx"), dict(ST, la_s=36, ra_s=36, la_r=70, ra_r=70, tp=-5), "epic")])], push=.4)
C("a_end", (1.0, 11.6, 4.5, 1.2, 2.0, 3.6, 46), [A("k", 1.4, 2.4, 0, [(0, dict(ST, ht=10), "neutral"), ((89, "six"), dict(PT, ra_r=46, ra_s=40), "happy"), ((89, "keep"), dict(ST, hn=-10), "happy"), (5.2, dict(ST, hn=-22, ht=6), "happy")])], mid=[((89, "keep"), (.9, 11.3, 4.5, 1.0, 2.0, 3.7, 46)), (6.4, (.0, 14.6, 5.0, -.9, -6, 5.6, 54))], to=(-.2, 15.2, 5.1, -1.1, -6, 5.9, 54))


# ------------------------------------------------------------------ sinematik sürümler: kamera çekimin içinde yer değiştirir (CINE=0 iken eskisi kalır)
if CN:
    # açılış: kim, ne kadar para, pazartesi ne olacak, neden Vegas
    C("c_open", (4.9, 7.0, 5.0, .9, -.3, 3.7, 40, 4), [A("k", *KX, [(0, dict(TAB, tp=12, hn=6), "worried"), (.55, dict(TAB, tp=4, ht=14), "worried")]), A("d", 0, 4.75, 180, [(0, dict(DL, la_r=10, ra_r=10), "neutral"), ((100, "bets"), dict(DL, ra_s=56, ra_b=20, la_r=10, tp=8), "smug")])], to=(3.5, 5.2, 4.3, .55, -.5, 3.8, 42, 1))
    C("c_quick", (1.9, 5.9, 4.3, .25, -.5, 3.95, 42, 2), [A("k", *KX, [(0, dict(TAB, ht=10), "worried"), ((101, "Okay"), dict(TAB, ra_s=66, ra_b=66, ra_r=52, tp=10), "worried"), ((101, "explanation"), dict(TAB, ra_s=70, ra_b=40, ra_r=24, la_s=56, la_b=40, la_r=20, tp=16, hn=-6), "happy")], calm=.6)], to=(.5, 4.4, 4.2, .1, -.6, 3.95, 42, -2))
    C("c_cash", (3.0, 5.1, 3.5, .95, .1, 3.3, 47, 3), [A("k", *KX, [(0, dict(TAB, tp=14, hn=10), "worried"), (.36, dict(TAB, tp=18, hn=14, ra_s=62, ra_b=10, ra_r=2), "sad"), (.95, dict(TAB, tp=6, hn=0, ra_s=92, ra_b=34, ra_r=2), "worried"), ((104, "five"), dict(TAB, tp=18, hn=4, ra_s=66, ra_b=6, ra_r=-12), "sad")], calm=.25)], mid=[(1.1, (1.3, 5.3, 3.9, .6, -.2, 3.6, 46, 0))], to=(-.5, 4.9, 3.9, .1, -.1, 3.45, 42, -2))
    C("a_air", (4.0, 9.4, 1.5, .4, -1.5, 4.3, 50, 4), [A("k", 1.0, 1.6, 14, [(0, dict(ST, hn=-6), "happy"), ((102, "airline"), dict(ST, la_s=46, ra_s=46, la_r=72, ra_r=72, tp=-8, hn=-10), "grin")])], to=(-1.4, 8.9, 2.3, -.4, -1.5, 4.0, 48, -2))
    C("j_seats", (-6.4, 6.2, 3.5, -4.6, -.5, 3.0, 46, -2), [], mid=[((102, "packages"), (.4, 5.4, 3.4, .3, -.5, 2.9, 42, 0))], to=(1.3, 5.1, 3.4, .5, -.5, 2.9, 40, 1))
    C("a_fly", (-6, 13, 1.3, 1, -20, 5.5, 58, -4), [], to=(-5, 13.5, 1.4, 0, -6, 9.5, 62, 3))
    C("f_bill", (-4.6, 7.6, 3.2, -1.2, .4, 3.6, 46, -3), [A("f", -2.2, .4, 6, [(0, dict(HU, la_s=70, ra_s=70, la_b=50, ra_b=50), "sus"), (.45, dict(la_s=96, ra_s=96, la_r=-4, ra_r=-4, la_b=10, ra_b=10, tp=5), "smug")]), A("k", 1.9, .3, 40, [(0, ST, "neutral"), (.66, dict(la_s=44, ra_s=44, la_r=50, ra_r=50, la_b=60, ra_b=60, tp=-14), "shock"), ((105, "twentyfour"), dict(SAG, tp=8), "worried"), ((105, "fuel"), SAG, "sad")])], mid=[((105, "twentyfour"), (-.3, 10.9, 4.2, -.2, .2, 2.45, 47, 0))], to=(1.0, 10.1, 4.0, -.2, .25, 2.42, 44, 2), shake=(.6,), amp=.08)
    C("f_drip", (-1.9, 6.0, 2.9, -.5, 1.0, 3.65, 46, -3), [A("f", -.6, .2, 20, [(0, dict(ST, ra_s=66, ra_b=10), "sus"), (.5, dict(ST, ra_s=78, ra_b=2, hn=14, tp=8), "sus")])], push=.35)
    C("a_dark", (-5, 9, 1.5, 2, -10, 3.2, 54, -3), [], to=(-3.2, 8.4, 1.9, 1.2, -10, 3.1, 48, 1))
    C("h_paid", (-3.4, 9.6, 4.9, -3.6, .7, 3.5, 50, -2), line_([(0, CHK, "sus"), ((106, "hundred"), dict(CHK, ht=-12), "worried"), ((106, "lose"), dict(ST, ra_s=40, ra_b=30, tp=-3, hn=-4, ht=-20), "shock")]) + [A("e%d" % i, 0.2 - 2.3 * i, -1.3, -70, [(0, dict(ST, tp=2 * (i % 2)), ("sus", "worried", "sus", "sad", "sus")[i]), ((106, "lose"), dict(SH), "shock")], av=v) for i, v in enumerate(("nora", "ben", "tess", "clerk", "dex"))], to=(6.0, 5.6, 4.1, -1.9, .9, 3.75, 44, 3))
    C("i_nope", (3.1, 4.3, 4.5, 8.9, .9, 3.8, 42, 2), [A("k", *IK, [(0, dict(REST, la_s=60, ra_s=60, la_b=60, ra_b=60, la_r=-4, ra_r=-4, tp=12), "worried")], SZ), A("v", *IV, [(0, dict(SCH, hn=6), "sus"), ((107, "no"), dict(REST, ra_s=54, ra_b=8, tp=16), "sus")], SZ)], mid=[((107, "help"), (2.6, 4.5, 4.5, 8.7, .9, 3.8, 41, 1)), ((107, "said"), (-3.0, 4.6, 4.5, -8.6, .9, 3.8, 42, -2))], to=(-3.9, 4.0, 4.3, -8.9, .9, 3.85, 40, -3), shake=((107, "no"),), amp=.14)
    C("v_fly", (2.5, 7, 3.4, 4.0, -14, .2, 52, 6), [], mid=[(.9, (-1.5, 9, 5.0, 1.6, -14, 0.4, 50, 2))], to=(-7, 14, 8.5, -3.2, -16, -1.2, 50, -4))
    C("c_how", (-3.7, -3.0, 5.3, -.3, 4.5, 4.05, 40, -3), [A("k", *KX, [(0, dict(TAB, tp=8), "worried")]), A("d", 0, 4.75, 180, [(0, dict(DL, la_r=10, ra_r=10, hl=8), "sus"), ((109, "How"), dict(DL, la_s=44, ra_s=44, la_r=34, ra_r=34, la_b=60, ra_b=60, tp=8), "sus")])], push=.9)
    C("c_all", (1.6, 5.6, 3.3, 0, .1, 3.2, 44, 3), [A("k", *KX, [(0, dict(TAB, la_r=-4, ra_r=-4, tp=4), "worried"), ((110, "All"), dict(tp=26, hn=-14, la_s=64, ra_s=64, la_r=-4, ra_r=-4, la_b=8, ra_b=8), "epic")], calm=.5)], to=(.2, 4.9, 3.9, 0, .0, 3.5, 42, -1), shake=(.75,), amp=.06)
    C("c_what", (-1.5, -.6, 4.4, 0, 4.75, 4.0, 44, -4), [A("d", 0, 4.75, 180, [(0, dict(DL, la_r=10, ra_r=10), "sus"), ((111, "All"), dict(DL, la_s=34, ra_s=34, la_r=66, ra_r=66, la_b=86, ra_b=86, tp=-8), "shock")])], to=(-.3, .9, 4.3, 0, 4.75, 4.1, 42, 2))
    C("c_card", (1.5, 6.9, 4.5, .2, -.3, 3.9, 43, 2), [A("k", *KX, [(0, dict(TAB, tp=8), "worried"), ((112, "explain"), dict(TAB, ra_s=84, ra_b=84, ra_r=12), "happy"), ((112, "here"), dict(TAB, tp=12, hn=8), "sad")])], to=(.35, 6.6, 4.7, .2, -.3, 3.9, 43, 0))
    C("h_shop", (3.6, 9.4, 3.0, .2, .2, 3.7, 46, 3), [A("k", -.6, 1.6, 10, [(0, dict(UPF, la_s=20), "happy"), ((113, "planes"), dict(ST, ra_s=60, ra_b=90, ra_r=20, la_s=40, la_r=66, tp=-6), "grin")])], to=(1.2, 8.0, 4.0, -.3, .4, 3.9, 43, 0))
    # ---------------- 2. sürümün yeni çekimleri
    SHP = lambda P, **k: A("p", -1.9, 1.2, -8, P, **k)  # noqa: E731
    TEL = dict(ST, ra_s=70, ra_b=122, ra_t=24, ht=10)
    C("h_part", (-2.6, 8.8, 3.1, .9, .8, 4.0, 46, -3), [A("k", .9, 1.6, -4, [(0, dict(ST, ra_s=40, ra_b=60), "happy"), ((114, "tiny"), dict(ST, ra_s=84, ra_b=40, ra_r=10), "sus"), ((114, "big"), dict(ST, ra_s=92, ra_b=6, ra_r=2, tp=10, hl=5), "shock")], calm=.6)], to=(1.2, 6.9, 4.2, .95, 1.4, 4.1, 40, 2))
    C("h_mail", (-4.4, 7.0, 4.6, -1.7, 1.0, 4.0, 42, -3), [SHP([(0, dict(TEL), "sus"), ((115, "mail"), dict(TEL, la_s=36, la_r=52, la_b=66), "sus")])], to=(-3.2, 6.2, 4.3, -1.7, 1.1, 4.05, 40, 0))
    C("h_w1", (11.0, -4.4, 1.5, 7.4, -13, 3.6, 54, 4), [], to=(10.3, -6.4, 1.9, 8.4, -13, 3.2, 48, 1))
    C("h_w2", (3.4, 8.6, 3.1, .2, 0, 3.55, 46, 3), [A("ow", 0, 0, 8, [(0, dict(REST, tp=14, hn=6), "sus"), (.45, dict(REST, la_s=74, la_b=70, la_r=-8, tp=16, hn=16), "sus")], SZ)], to=(2.2, 7.7, 3.6, .1, 0, 3.75, 44, 1))
    C("h_w3", (-2.6, 8.6, 3.5, 0, 0, 3.8, 45, -2), [A("k", 0, 0, -6, [(0, dict(SAG_, hn=4), "sus"), (.5, dict(SAG_, tp=20, hn=16), "sad")], SZ, calm=.5)], to=(-1.5, 7.9, 4.0, 0, 0, 4.0, 43, 0))
    C("h_mail2", (.9, 7.2, 4.5, -1.9, 1.0, 4.15, 42, 3), [SHP([(0, dict(TEL, hn=12, ht=14), "sus"), ((117, "mail"), dict(TEL, hn=4, la_s=36, la_r=52, la_b=66), "sus")])], to=(-.3, 6.1, 4.3, -2.1, 1.1, 4.2, 40, 1))
    C("h_fix", (-4.6, 8.8, 3.1, .5, .8, 3.5, 47, -3), [A("k", 1.3, 1.5, 4, [(0, dict(UPF), "grin"), ((118, "jet"), dict(ST, la_s=40, la_r=66, ra_s=60, ra_b=70, tp=-6), "grin"), ((118, "couldnt"), dict(ST, ra_s=150, ra_b=30, tp=-12), "angry"), ((118, "fix", 2), dict(ST, ra_s=74, ra_b=8, tp=24, hn=6), "scream"), ((118, "mail"), dict(SAG, ra_s=30), "sad")])], mid=[((118, "couldnt"), (-4.9, 9.2, 3.9, -.5, .8, 3.3, 47, 0))], to=(-3.0, 8.8, 4.0, -.5, .9, 3.3, 44, 2), turn=[("k", (118, "But"), 78)], shake=((118, "fix", 2),), amp=.12)
    CREW = [("wa", 6.2), ("wb", 3.1), ("wc", 0.0), ("e1", -3.1), ("e2", -6.2)]; RDY = dict(la_s=52, ra_s=52, la_r=8, ra_r=8, la_b=50, ra_b=50, tp=16, hn=-10)
    C("b_switch", (-4.4, 9.2, 3.0, .6, .9, 3.9, 46, -4), [A("k", 2.1, 1.1, 62, [(0, dict(ST, ra_s=60, ra_b=40), "happy"), ((121, "we"), dict(ST, ra_s=118, ra_b=14, tp=-8), "epic"), ((121, "tested"), dict(ST, ra_s=62, ra_b=10, tp=18, sq=-.06), "scream"), ((121, "it"), dict(ST, ra_s=60, ra_b=30, tp=-4, hn=-12), "grin")])], to=(-3.0, 9.6, 4.6, .7, .9, 3.8, 42, 2), shake=((121, "tested"),), amp=.1)
    C("b_ask", (-4.9, 6.6, 4.9, -1.6, .8, 4.2, 42, -3), [A("p", *BP, [(0, dict(CHK, la_s=60, la_b=60, hn=10), "sus"), ((122, "packages"), dict(CHK, la_s=60, la_b=60, hn=-6, tp=6), "sus")])], to=(-3.5, 6.9, 4.6, -1.8, .9, 4.2, 40, 0))
    C("b_sales", (-4.6, 8.6, 4.2, .3, .6, 3.9, 47, -4), [A("k", 2.4, 1.0, 18, [(0, dict(PTL, la_s=70, la_r=40), "happy"), ((123, "three"), dict(PTL, la_s=84, la_r=46, tp=6), "grin"), ((123, "Maybe"), dict(ST, la_s=46, ra_s=46, la_r=70, ra_r=70, tp=-10, hn=-8), "epic")])], to=(-1.2, 9.0, 4.6, .2, .6, 3.9, 44, 1))
    C("b_ready", (8.8, 8.6, 3.5, 5.4, .6, 3.6, 44, 3), [A(n, x, .7, 0, [(0, dict(ST, tp=-3), "sus"), (.18 + .16 * i, RDY, ("epic", "happy", "grin", "epic", "happy")[i]), (1.35 + .05 * i, dict(RDY, tp=22, hn=-14), None)]) for i, (n, x) in enumerate(CREW)], to=(-5.6, 9.0, 3.9, -3.6, .6, 3.5, 47, -2))
    DR = lambda x, y, yw, P, **k: A("dr", x, y, yw, P, **k)  # noqa: E731
    C("s_gas", (-7.5, 15.5, 2.3, 4.0, -1, 3.6, 50, -3), [], mid=[(1.1, (-4.6, 15.8, 3.0, .6, -1, 3.7, 50, 0))], to=(-3.4, 14.6, 3.2, .4, -1, 3.8, 48, 1))
    C("s_pock", (5.4, 8.3, 3.2, 2.0, .6, 3.5, 46, 3), [DR(2.0, .6, 6, [(0, dict(ST, la_s=20, ra_s=20, la_b=60, ra_b=60), "sus"), ((128, "money"), dict(ST, la_s=10, ra_s=10, la_r=54, ra_r=54, la_b=10, ra_b=10, tp=8, hn=12), "sad")])], to=(2.6, 7.5, 3.8, 1.95, .6, 3.5, 44, 0))
    C("s_pawn", (-8.4, 2.6, 4.4, -1.5, -3.3, 3.9, 47, -3), [DR(.1, -2.1, 128, [(0, dict(ST, ra_s=40, ra_b=50, hn=10), "sad"), ((128, "his"), dict(ST, ra_s=92, ra_b=4, tp=12), "teary"), ((128, "watch"), dict(ST, ra_s=70, ra_b=10, tp=4, hn=14), "sad")]), A("kp", -3.1, -5.9, -32, [(0, dict(ST, ra_s=56, ra_b=50), "sus"), ((128, "his"), dict(ST, ra_s=90, ra_b=8, tp=10), "sus"), ((128, "watch"), dict(ST, ra_s=72, ra_b=84, tp=2), "smug")], z=0)], to=(-7.0, 1.2, 4.6, -1.7, -3.6, 4.0, 45, 1))
    C("s_go", (9.5, 15.0, 3.0, 11, -1, 3.0, 50, -3), [], mid=[(.9, (-1.0, 16.5, 3.8, -4.6, -1, 2.8, 52, 0))], to=(-2.5, 16.2, 4.0, -3.4, -1, 2.8, 50, 2))
    C("s_time", (4.1, 6.4, 3.9, 7.2, .5, 4.0, 42, -3), [DR(7.1, .9, 6, [(0, dict(ST), "happy"), (.42, dict(ST, la_s=78, la_b=82, la_r=-16, hn=14, ht=-8), "sus"), ((129, "know"), dict(ST, la_s=86, la_b=86, la_r=-16, hn=18, tp=6), "shock"), ((129, "time"), dict(SH), "sus")])], mid=[((129, "know"), (5.0, 7.2, 3.8, 7.3, .5, 4.1, 42, -1))], to=(6.2, 11.8, 4.0, 7.9, 0, 4.9, 44, 1))
    C("f_mon", (-3.9, 8.6, 3.2, .4, .8, 3.7, 46, -4), [A("f", -.55, .7, 12, [(0, dict(ST, ra_s=40, ra_r=44, ra_b=70, la_s=60, la_b=30), "sus"), ((130, "Twentyfour"), dict(ST, la_s=72, la_b=24, tp=6, ht=-10), "angry"), ((130, "close"), dict(ST, la_s=80, la_b=10, tp=14, hn=-4), "angry")])], mid=[((130, "Or"), (-.6, 8.6, 3.5, .5, .9, 3.6, 43, 0))], to=(3.6, 7.6, 3.7, .5, 1.0, 3.6, 43, 2), turn=[("f", (130, "Or"), -62)])
    C("i_carry", (-3.4, 5.6, 4.2, -8.9, .9, 3.7, 42, -3), [A("v", *IV, [(0, dict(REST, hn=14), "sus"), ((131, "packages"), dict(SCH, hn=-2), "sus")], SZ)], to=(-4.1, 4.5, 4.3, -8.9, .9, 3.8, 40, 0))
    C("i_grow", (3.2, 5.6, 4.1, 8.9, .9, 3.75, 42, 3), [A("k", *IK, [(0, REST, "happy"), ((132, "growing"), dict(REST, la_s=46, ra_s=46, la_r=50, ra_r=50, la_b=40, ra_b=40, tp=-6), "grin")], SZ)], to=(3.9, 4.6, 4.3, 8.9, .9, 3.85, 40, 0))
    C("i_from", (-4.2, 4.3, 4.2, -8.9, .9, 4.15, 38, 3), [A("v", *IV, [(0, SCH, "sus"), (.2, dict(SCH, tp=10, hn=-4, ht=8), "sus")], SZ)], push=.18)
    C("i_six", (4.5, 3.6, 4.0, 8.9, .9, 3.95, 38, -2), [A("k", *IK, [(0, dict(REST, ht=-16), "sus"), ((134, "Six"), dict(REST, tp=18, hn=20), "sad")], SZ)], to=(2.6, 9.8, 6.4, 7.6, .9, 3.2, 44, 3))
    C("g_call", (-1.7, 8.2, 3.9, -4.6, 0, 4.1, 44, -3), [A("ag", -5.0, -.5, 12, [(0, dict(ST, la_s=30, la_b=60), "happy"), ((135, "Las"), dict(ST, ra_s=66, ra_b=30, ra_r=62, la_s=30, tp=4), "grin")])], to=(-3.0, 7.4, 4.1, -4.9, 0, 4.1, 42, 1))
    C("g_hold", (8.6, 9.2, 2.1, 5.0, 2.0, 3.6, 50, 4), [A("k", 9.0, 2.5, 90, [(0, dict(ST, la_s=128, la_b=14, la_r=14), "scream")], go=(0, 1.6, -1.9, 2.2, 1)), A("ag", -5.6, -.5, 30, [(0, dict(ST), "happy"), (.5, HD, "shock")])], mid=[(.75, (1.5, 11.0, 2.9, .2, 1.6, 3.6, 50, 0))], to=(-3.0, 10.9, 3.6, -3.3, 1.3, 3.7, 47, -2))
    C("j_strat", (-4.5, 8.2, 3.6, -1.0, -.4, 3.9, 46, -3), [A("k", 0, -.62, -8, [(0, dict(REST, tp=-4), "shock"), ((50, "want"), dict(REST, ra_s=78, ra_b=96, ra_r=12), "sus"), ((50, "strategy"), dict(REST, la_s=50, ra_s=50, la_r=50, ra_r=50, la_b=56, ra_b=56, tp=6), "worried")], 1.96)], to=(-.9, 6.4, 4.4, -.1, -.6, 4.5, 40, 1))
    C("t_know", (-2.6, 6.6, 3.6, -.1, -.5, 3.8, 44, -3), [A("k", *KX, [(0, dict(TAB, ht=12), "worried"), ((137, "gambling"), dict(TAB, la_s=46, ra_s=46, la_r=42, ra_r=42, la_b=60, ra_b=60, tp=-2), "sus"), ((137, "one"), dict(TAB, ra_s=76, ra_b=92, ra_r=14, tp=8), "grin")])], to=(1.0, 5.4, 4.3, 0, -.6, 3.95, 41, 2))
    C("t_19", (2.0, 6.0, 6.0, .1, .2, 3.1, 44, 4), [A("k", *KX, [(0, dict(TAB, tp=14, hn=8), "worried"), ((139, "win"), dict(TAB, tp=-2, la_s=50, ra_s=50, la_r=34, ra_r=34, la_b=70, ra_b=70), "shock")])], to=(.9, 5.5, 5.5, .05, -.1, 3.3, 42, 1))
    C("t_up", (-2.9, 6.2, 3.1, .2, -.1, 3.9, 46, -4), [A("k", *KX, [(0, dict(TAB, ht=-14), "happy"), ((140, "flies"), dict(TAB, hn=-16, ht=-8, tp=-4), "joy")])], to=(-1.0, 6.6, 3.3, .2, -.2, 4.1, 46, 0))
    C("t_24", (1.5, -1.6, 4.6, 0, 4.7, 4.0, 46, 3), [A("d", 0, 4.75, 180, [(0, dict(DL, ra_s=72, ra_b=10, tp=8), "sus"), ((141, "lose"), dict(DL, tp=-3, ht=12), "smug")])], to=(.6, -.6, 4.5, 0, 4.7, 4.1, 42, 0))
    C("t_down", (2.5, 5.6, 3.5, .4, .1, 3.5, 46, 3), [A("k", *KX, [(0, dict(TAB, hn=-8), "shock"), (.44, dict(TAB, tp=18, hn=16), "sad")])], to=(1.5, 5.3, 3.8, .2, -.1, 3.55, 43, 0), shake=(.42,), amp=.08)
    C("t_20", (-1.9, 5.4, 6.5, 0, .3, 2.9, 44, -5), [A("k", *KX, [(0, dict(TAB, tp=16, hn=4), "terror"), ((143, "win"), dict(TAB, tp=-4, hn=-6), "epic")])], to=(-.8, 5.3, 5.7, 0, -.1, 3.2, 42, -1))
    C("t_yay", (.3, 7.4, 2.9, 0, -.2, 4.0, 48, 2), [A("k", *KX, [(0, dict(TAB, la_s=60, ra_s=60), "epic"), (.14, dict(SH, tp=-6, hn=-6, la_s=46, ra_s=46, la_r=58, ra_r=58), "joy")])], to=(0, 6.5, 3.1, 0, -.3, 4.3, 47, 0))
    C("t_sweat", (-2.0, -.9, 4.5, 0, 4.7, 4.0, 43, -3), [A("d", 0, 4.75, 180, [(0, dict(DL, ra_s=84, ra_b=52, ra_r=8, hl=-8), "sus"), ((145, "sweating"), dict(DL, ra_s=92, ra_b=46, ra_r=12, tp=-4, ht=-12), "sad")])], to=(-.8, -.1, 4.4, 0, 4.7, 4.1, 40, 1))
    DK = lambda x, f="shock", yw=190, t=.55: A("k", x, 1.1, yw, [(0, dict(ST, la_s=40, ra_s=40), None), (t, dict(ST, tp=-14, la_r=46, ra_r=46), f)])  # noqa: E731
    C("d_no1", (5.2, 7.6, 3.7, 9.1, -.9, 3.9, 47, -3), [DK(10.9, "shock", 118), A("e8", 7.6, -3.3, -14, [(0, dict(ST), "sus"), ((146, "No"), dict(ST, tp=6, hn=10), "sus")])], push=.35, shake=(.8,), amp=.1)
    C("d_no2", (3.2, 7.6, 4.2, -1.1, -.9, 3.9, 47, 3), [DK(-2.9, "sad", -118), A("e3", .5, -3.3, 10, [(0, dict(ST), "happy"), ((147, "thank"), dict(ST, ra_s=70, ra_b=70, ra_r=20, hl=8), "grin")])], push=.35)
    C("d_no3", (-9.4, 8.2, 4.7, -7.2, -1.6, 3.8, 46, -3), [DK(-5.0, "shock", 122, .7), A("mn", -8.2, -4.3, 4, [(0, dict(ST, la_s=40, ra_s=40, la_b=40, ra_b=40), "shock"), ((148, "let"), dict(ST, la_s=130, ra_s=130, la_r=20, ra_r=20), "scream")])], push=.6)
    C("d_some", (2.0, 15.5, 4.8, 0, 0, 3.9, 52, 3), [A("k", .0, 2.4, 0, [(0, dict(ST, hn=-4), "sus"), (.3, dict(HD, tp=8), "worried"), (.75, SAG, "sad")])], push=2.5, shake=(.16, .5), amp=.06)
    C("m_took", (-2.5, 7.2, 3.9, 1.25, .6, 3.9, 42, -4), [A("p", 0, .0, -28, [(0, dict(ST, tp=20), "scream"), ((67, "five"), dict(ST, la_s=150, ra_s=150, la_r=30, ra_r=30, tp=-10), "scream"), ((67, "Vegas"), dict(ST, ra_s=96, ra_b=4, tp=20, tr=-6), "scream")], calm=1.3),
      A("k", 3.9, 1.6, 58, [(0, dict(SH), "grin"), ((67, "took"), dict(ST, tp=-16, hn=-4, tr=5, la_s=70, ra_s=70, la_b=70, ra_b=70), "shock"), ((67, "Vegas"), dict(ST, tp=-24, hn=6, la_s=80, ra_s=80, la_b=90, ra_b=90, la_r=14, ra_r=14), "worried")])],
      mid=[((67, "our"), (-2.0, 7.4, 3.9, 1.3, .6, 3.95, 42, -3)), ((67, "five"), (-.2, 9.6, 4.2, 1.3, .5, 3.9, 47, 0)), ((67, "to"), (.6, 9.0, 4.3, 1.8, .7, 3.8, 46, 1))], to=(.3, 7.8, 4.4, 2.2, 1.0, 3.95, 42, 3), shake=((67, "took"), (67, "Vegas")), amp=.10)
    C("h_flew", (.2, 6.6, 4.3, 2.5, .9, 3.9, 42, 2), [A("k", 2.9, .9, 40, [(0, dict(ST, la_s=40, tp=10), "shock"), ((30, "money"), dict(CH, tp=-12), "scream"), (1.7, dict(CH, hl=12, tr=8), "scream"), (2.15, dict(CH, hl=-12, tr=-8), "scream"), ((30, "much"), dict(SAG, tp=18, hn=26), "sad")], calm=1.2)],
      mid=[((30, "money"), (.0, 6.9, 3.6, 2.2, .8, 3.7, 46, 0)), (1.7, (-.3, 7.6, 1.3, 1.9, .6, 4.7, 56, -4)), (2.5, (-.6, 7.4, 1.7, 2.1, .7, 4.6, 54, -3))], to=(.5, 5.9, 3.1, 2.8, .9, 3.75, 42, 2), shiver=[("k", 1.0, 2.1, 2)])


# ------------------------------------------------------------------ kâğıt sayfaların kesme figürleri (yeşil fon, kare başına bir poz)
CUTP = [("k", ST, "happy"), ("k", dict(ST, ra_s=66, ra_b=118, ra_t=28, hl=8), "sus"), ("k", CH, "joy"), ("k", HD, "shock"), ("k", SAG, "sad"), ("k", SH, "grin"), ("k", dict(ST, ra_s=40, ra_r=70, ra_b=6), "happy"), ("k", dict(ST, la_s=40, la_r=70, la_b=6), "grin"), ("k", dict(LEG, la_s=74, ra_s=74, la_b=10, ra_b=10), "worried"), ("k", UPF, "grin"), ("k", dict(H2, hn=16), "sus"), ("p", CRS, "sus"), ("p", dict(H2, hn=14), "grin"), ("p", PT, "sus"), ("wa", CH, "laugh"), ("pl", UPF, "smug")]


def cuts(s):
    for i, (w, p, f) in enumerate(CUTP):
        a = actor(s, "z%d" % i, AV[w], x=0, y=0, yaw=8); a.key(0, pose(**p)); a.face(0, CLS.get(f, f)); [a.key(j / 12, {"root.x": 0 if j == i else 60 + 6 * i, "root.y": 0}, "linear") for j in range(len(CUTP))]
    s.cam = anim.PathCamera([[0, .6, 15, 3.4, 0, 0, 2.9, 30, 0], [2, .6, 15, 3.4, 0, 0, 2.9, 30, 0]])


def build():
    n = os.environ["SHOT"]
    if n == "zz_cut": s = anim.Scene("l5_cut", len(CUTP) / 12, "l5_key"); s.t0 = 0; s.look = dict(LK, dof=[[0.0, 0.0]]); s.stage = os.path.join(HERE, "stage.py"); s.stage_data = {}; s.blur = 0; cuts(s); return s
    z = X.ZONE[n[0]]; t0, d = X.T[n]; s = anim.Scene("l5_" + n, d, "l5_" + z); s.t0 = t0; s.look = dict(LK, exposure=EXP.get(z, .05)); s.stage = os.path.join(HERE, "stage.py"); s.stage_data = {"shot": n}; s.blur = 0.25; FN[n](s); return s
