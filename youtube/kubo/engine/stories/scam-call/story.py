"""I Put a Scammer on Hold for 3 Hours: 3D çekimler. SHOT=<ad>. Süre ve kelime anları shots.py'den gelir. +x ekranın solu. h_ = Kubo'nun odası, o_ = çağrı merkezi, q_ = bekleme salonu, p_ = ekran/kart yakını."""
import importlib.util, math, os, sys
HERE = os.path.dirname(os.path.realpath(__file__)); sys.path.insert(0, HERE)
sp = importlib.util.spec_from_file_location("snk3", os.path.join(HERE, "..", "snack-3am", "story.py")); Z = importlib.util.module_from_spec(sp); sp.loader.exec_module(Z)
import shots as X  # noqa: E402
anim, pose, actor, breathe = Z.anim, Z.pose, Z.actor, Z.breathe
DOF = [[16.0, 0.3], [10.0, 1.2], [5.5, 2.6]]
LOOK = dict(home=dict(base="hall", exposure=0.05, contrast=0.12, sat=1.12, dof=DOF), office=dict(base="hall", exposure=-0.15, contrast=0.14, sat=1.05, dof=DOF), queue=dict(base="hall", exposure=-0.35, contrast=0.14, sat=1.12, dof=DOF), jail=dict(base="hall", exposure=0.25, contrast=0.12, sat=1.0, dof=DOF), view=dict(base="hall", exposure=0.0, contrast=0.05, sat=0.95, dof=[[0.0, 0.0]]))
FN = {}
SEAT = dict(ll_s=88, rl_s=88, ll_b=86, rl_b=86)


def S_(**k): return dict(SEAT, **k)
REST = S_(la_s=50, ra_s=50, la_b=54, ra_b=54, la_t=18, ra_t=18, tp=4)                     # eller masada
CROSS = S_(la_s=44, ra_s=24, la_b=96, ra_b=94, la_t=76, ra_t=76, tp=-4)
EAR = S_(la_s=50, la_b=54, la_t=18, ra_s=62, ra_b=128, ra_r=34, ra_t=0, tp=2)              # sağ elde telefon kulakta
EARUP = dict(EAR, la_s=70, la_r=34, la_b=60, tp=-6)
SHRUG = S_(la_s=34, ra_s=34, la_r=42, ra_r=42, la_b=78, ra_b=78, tp=-3)
POINT = S_(la_s=50, la_b=54, la_t=18, ra_s=74, ra_b=70, ra_r=12, tp=6)
UPFIN = S_(la_s=50, la_b=54, la_t=18, ra_s=78, ra_b=104, ra_r=18, tp=0)
HEAD = S_(la_s=112, ra_s=112, la_b=112, ra_b=112, la_r=22, ra_r=22, tp=8, hn=10)           # eller kafada
CHEER = S_(la_s=150, ra_s=150, la_r=24, ra_r=24, la_b=18, ra_b=18, tp=-8)
LEAN = S_(la_s=52, ra_s=52, la_b=62, ra_b=62, la_t=26, ra_t=26, tp=20, hn=-10)
TYPE = S_(la_s=60, ra_s=60, la_b=44, ra_b=44, la_t=8, ra_t=8, tp=12, hn=6)
PRESS = S_(ra_s=50, ra_b=54, ra_t=18, la_s=108, la_b=0, la_t=34, tp=35, hn=-22)              # sol elini düğmeye uzatır (ölçüldü: el ucu düğmenin üstünde)
MUGP = S_(la_s=50, la_b=54, la_t=18, ra_s=58, ra_b=84, ra_t=16, tp=-4)
SIP = S_(la_s=50, la_b=54, la_t=18, ra_s=78, ra_b=108, ra_t=26, tp=-9, hn=-10)
BOTH = S_(la_s=50, ra_s=50, la_b=52, ra_b=52, la_t=14, ra_t=14, tp=0)                      # iki elle bir şey tutar
SLAM = S_(la_s=40, ra_s=40, la_b=10, ra_b=10, tp=22, hn=-6)
CHIN = S_(la_s=50, la_b=54, la_t=40, ra_s=66, ra_b=118, ra_t=28, tp=10, hn=4)
FLAT = S_(la_s=78, ra_s=78, la_b=30, ra_b=30, la_r=24, ra_r=24, tp=44, hn=30)               # masaya yığılmış
ST = dict(la_s=4, ra_s=4, la_r=5, ra_r=5, la_b=12, ra_b=12)
UP = dict(la_s=152, ra_s=152, la_r=26, ra_r=26, la_b=16, ra_b=16, tp=-7)
BEG = dict(la_s=66, ra_s=66, la_b=74, ra_b=74, la_t=30, ra_t=30, tp=10)
PHN = dict(ST, ra_s=62, ra_b=128, ra_r=34)
SAG = dict(ST, tp=16, hn=22)
TICK = dict(ST, ra_s=62, ra_b=76, ra_t=20, hn=12, tp=4)
SWAY = dict(ST, la_s=30, ra_s=30, la_b=90, ra_b=90)


def w(s, line, word=None, nth=1): return max(0.02, X.at(line, word, nth) - s.t0)


def talk(a, s, who, amp=1.0):
    """Konuşan karakter her kelimede başıyla ve gövdesiyle vurgular: kim konuşuyor belli olur."""
    ws = [(b - s.t0, min(0.24, e - b)) for L in X.VO if L["who"] in who for _, b, e in L["words"] if b < s.t0 + s.duration and e > s.t0]
    def fn(_, t):
        v = sum(math.sin(math.pi * (t - b) / 0.26) for b, d in ws if 0 <= t - b < 0.26); v = min(1, v); return {"head.nod": -7 * amp * v, "root.squash": 0.030 * amp * v, "torso.pitch": 1.8 * amp * v}
    a.layer(fn)


FM = dict(angry="sus", furious="scream", dizzy="shock")


def seq(a, P, k=1.0):
    """P: [(an, poz, yüz)...]; her değişimde hazırlık, taşma ve oturma."""
    prev = None; kb = "kubo" in str(getattr(a, "avatar", "")) or a.name == "k"
    for t, p, f in P:
        f = {"happy": "joy", "furious": "sus"}.get(f, FM.get(f, f)) if kb else FM.get(f, f)
        if prev is None: a.key(0, pose(**p))
        else:
            b = dict(prev, sq=prev.get("sq", 0) - 0.06 * k); r = dict(p, sq=p.get("sq", 0) + 0.05 * k); a.key(max(0.01, t - 0.12), pose(**prev)); a.key(max(0.02, t - 0.02), pose(**b)); a.key(t + 0.16, pose(**r), "out"); a.key(t + 0.34, pose(**p))
        if f: a.face(max(0, t - 0.02), f)
        prev = p


def person(s, n, who, x, y, yaw=0, seat=None, voice=None, br=1.0):
    a = actor(s, n, who, x=x, y=y, yaw=yaw); breathe(a, br)
    if seat: a.key(0, {"root.z": seat, "root.pivot": 1})
    if voice: talk(a, s, voice)
    return a


def cam(s, a, push=0.5, dx=0.0, shake=(), amp=0.10, to=None):
    """a = (x, y, z, hedef x, y, z, fov): çekim boyunca hedefe yavaş yaklaşır; to verilirse oraya gider."""
    x, y, z, tx, ty, tz, f = a; L = math.dist((x, y, z), (tx, ty, tz)); q = push / L; b = to or (x + (tx - x) * q + dx, y + (ty - y) * q, z + (tz - z) * q, tx, ty, tz, f); s.cam = anim.PathCamera([[0, *a, 0], [s.duration, *b, 0]])
    if shake: Z.quake(s.cam, shake, amp, 0.3)


# oda ve ofis için kadrajlar (oyuncu 0,0'da, masa önünde)
MED, CLS, WID = (1.0, 11.6, 5.1, 0.25, 0.8, 4.3, 38), (0.5, 9.0, 5.0, 0, 0.5, 4.6, 33), (-2.6, 15.6, 6.4, 0.2, 0, 4.1, 50)
LFT, RGT, LOW = (5.4, 9.6, 5.0, 0.3, 0.5, 4.35, 37), (-4.9, 10.0, 5.2, -0.1, 0.5, 4.4, 37), (1.6, 9.2, 4.25, 0, 0.4, 4.75, 40)
TOP, XCL = (0.8, 9.0, 10.2, 0, 1.0, 3.5, 42), (0.2, 7.4, 4.95, 0, 0.4, 4.85, 28)
HLF = (0.6, 11.0, 5.0, 0.1, 0.6, 4.35, 45)                                                     # bölünmüş ekran: ortadaki yarı kullanılır


def dn(C, z=1.40): return (*C[:2], C[2] - z, *C[3:5], C[5] - z + 0.28, C[6])                    # oturan karakterin göz hizası


def U(p, **k): return dict(p, **dict(dict(ll_s=0, rl_s=0, ll_b=0, rl_b=0, ll_r=3, rl_r=3), **k))             # aynı poz ayakta


def H(name, C, P, who="kubo_k", push=0.5, voice="KRF", yaw=0, at=None, raw=False, to=None, **D):
    """at = (x, y, yaw, oturma yüksekliği ya da None): masadan kalktığı yer; raw: kamera oda ölçüsünde verilir."""
    def f(s):
        k = person(s, "k", who, *(at[:3] if at else (0, 0, yaw)), at[3] if at else X.SEATZ, voice); seq(k, [(w(s, *t) if isinstance(t, tuple) else t, p, q) for t, p, q in P]); D2 = {a: (w(s, *v) if isinstance(v, tuple) else v) for a, v in D.items() if a not in ("shake",)}
        s.stage_data.update(zone="home", **D2); cam(s, C if raw else dn(C), push, to=to, shake=[w(s, *t) if isinstance(t, tuple) else t for t in D.get("shake", ())])
    FN[name] = f


def gary(n):
    """Gary saatler geçtikçe dağılır: 2 = gevşek kravat ve sakal gölgesi, 3 = kravat alnında."""
    o = [q for k in X.ORDER for q in k.split("+")]; i = o.index(n)
    return "plunk" if n in ("o_dial", "o_ate") else "plunk_3" if i < o.index("h_couch") or i >= o.index("o_hour3") else "plunk" if i < o.index("o_tired") else "plunk_2"


CREW = [("ben", 6.3, -4.6), ("tess", -6.3, -4.6), ("kai", 1.9, -8.6), ("clerk", -2.9, -8.6), ("dex", 7.4, -9.0), ("nora", -7.6, -9.0)]


def crew(s, look=None, stand=None, skip=()):
    """Arkadaki çalışanlar: telefonda konuşur; look anında Gary'ye döner, stand anında ayağa kalkar."""
    o = list(X.PART); peek = 0.9 if o.index(os.environ["SHOT"]) >= o.index("o_tired") else 0                     # saatler geçtikçe göz ucuyla Gary'ye bakarlar
    for i, (who, x, y) in enumerate(CREW):
        if i in skip: continue
        a = person(s, "c%d" % i, who, x, y, 0, X.SEATZ, None, 1.3); p = S_(la_s=46, la_b=40, ra_s=46, ra_b=40, tp=8, hn=6) if i % 3 != 1 else S_(la_s=46, la_b=40, ra_s=62, ra_b=124, ra_r=30, tp=4, hn=2); a.key(0, pose(**p)); a.face(0, ("happy", "neutral", "talk", "grin", "happy", "neutral")[i] if i < 9 else "neutral")
        a.layer(lambda _, t, i=i, x=x, y=y: {"head.nod": 4 * math.sin(t * (5 + i * 0.7) + i), "head.turn": 7 * math.sin(t * (1.1 + 0.2 * i) + 2 * i) + peek * max(-60, min(60, math.degrees(math.atan2(-(0 - x), 0 - y)))) * max(0, math.sin(t * 0.9 + 1.7 * i))} if (look is None or t < look) else {})
        yw = math.degrees(math.atan2(-(0 - x), 0 - y)); tw = max(-60, min(60, yw))
        if look is not None and stand is None: t = look + 0.07 * i; a.key(t, pose(**p)); a.key(t + 0.2, pose(**dict(p, ht=tw, hn=-4, tp=-2)), "out"); a.face(t + 0.05, "shock")
        if stand is not None:
            t = stand + 0.06 * i; q = dict(ST, ht=tw * 0.6, tp=-3); a.key(t, pose(**p)); a.key(t + 0.24, pose(**dict(q, sq=0.08)), "out"); a.key(t + 0.42, pose(**q)); a.key(t, {"root.z": X.SEATZ, "root.y": y}); a.key(t + 0.22, {"root.z": 0.9, "root.y": y + 0.10}, "out"); a.face(t, "shock")


def O(name, C, P, push=0.5, voice="S", board=1, look=None, stand=None, seat=X.SEATZ, x=0, y=0, yaw=0, extra=None, raw=False, to=None, **D):
    def f(s):
        g = person(s, "g", gary(name), x, y, yaw, seat, voice); seq(g, [(w(s, *t) if isinstance(t, tuple) else t, p, q) for t, p, q in P]); crew(s, w(s, *look) if isinstance(look, tuple) else look, w(s, *stand) if isinstance(stand, tuple) else stand)
        D2 = {a: (w(s, *v) if isinstance(v, tuple) else v) for a, v in D.items() if a != "shake"}; s.stage_data.update(zone="office", board=board, **D2); cam(s, C if raw else dn(C), push, to=to, shake=[w(s, *t) if isinstance(t, tuple) else t for t in D.get("shake", ())])
        if extra: extra(s, g)
    FN[name] = f


# ------------------------------------------------------------------ giriş
H("h_stole", MED, [(0, CROSS, "furious"), ((1, "me"), POINT, "angry"), ((1, "Yesterday"), CROSS, "angry")], stand=1, incall=1)
H("h_menu", LFT, [(0, REST, "evil"), ((3, "menu"), PRESS, "evil")], stand=1, incall=1, press=(3, "menu"), keyb=1)
O("o_dial", RGT, [(0, EAR, "grin"), ((2, "steal"), dict(EAR, tp=14, hn=-6), "evil")], mic=0, cards=1)
# ------------------------------------------------------------------ ilk arama
H("h_couch", (15.0, -24, 8.6, 5.4, -5, 5.5, 33), [(0, U(MUGP), "happy"), (0.45, dict(U(MUGP), ht=40, tp=-4), "shock")], at=(4.8, -2.6, 172, None), mug=1, ring="bank", out=1, raw=True, to=(9.4, -14.2, 6.4, 4.9, -2.6, 5.0, 34))
H("h_pick", MED, [(0, dict(REST, ra_s=60, ra_b=20, tp=12), "happy"), (0.45, EAR, "grin"), ((6, "because"), dict(EAR, ht=0, tp=6), "neutral")], ear=0.45, ev="bird")
H("h_li1", HLF, [(0, EAR, "happy")], ear=-1)
O("o_hello", HLF, [(0, REST, "joy"), ((7, "Steve"), POINT, "grin")], board=0)
O("o_steal", CLS, [(0, LEAN, "worried"), ((7, "right"), dict(LEAN, tp=26), "shock")], board=0)
H("h_money", XCL, [(0, EAR, "neutral"), (0.08, EARUP, "shock")], ear=-1, shake=(0.12,))
O("o_allsir", MED, [(0, SHRUG, "worried")], board=0)
H("h_four", CLS, [(0, EARUP, "shock"), ((10, "hundred"), dict(EAR, la_s=112, la_b=112, la_r=22, tp=8), "terror")], ear=-1)
O("o_four", CLS, [(0, CHIN, "sus"), ((11, "Yes"), REST, "grin"), ((11, "hundred"), dict(REST, tp=12), "evil")], board=0, keyb=1)
H("h_hang", HLF, [(0, EAR, "worried"), ((12, "call"), dict(EAR, ht=-20), "sus")], ear=-1)
O("o_li1", HLF, [(0, REST, "grin"), ((12, "call"), dict(CHEER, tp=-12), "terror")], board=0)
O("o_never", LOW, [(0, CHEER, "terror"), ((13, "Never"), SLAM, "shock"), ((13, "how"), POINT, "sus")], board=0, shake=((13, "Never"),))
H("h_they", HLF, [(0, EAR, "sus"), ((15,), EAR, "neutral")], ear=-1)
O("o_they", HLF, [(0, LEAN, "grin"), ((15,), dict(LEAN, tp=10), "smug")], board=0)
H("h_sense", (5.6, 8.0, 4.9, 0, 0.3, 3.7, 36), [(0, dict(EAR, hn=10), "happy"), ((16, "want"), dict(EAR, ht=0), "neutral")], ear=-1, raw=True, to=(1.6, 8.6, 4.3, 0, 0.3, 3.6, 32))
# ------------------------------------------------------------------ hediye kartları
O("o_move", RGT, [(0, LEAN, "worried"), ((17, "move"), SHRUG, "happy")], board=0)
O("o_gift", (1.2, 11.4, 4.6, 2.2, -4, 5.2, 42), [(0, UPFIN, "evil")], board=0)
H("h_gift", HLF, [(0, EAR, "sus"), ((19,), EAR, "neutral")], ear=-1)
O("o_safety", HLF, [(0, REST, "neutral"), ((19,), dict(REST, tp=12), "happy")], board=0)
H("h_kind", CLS, [(0, EAR, "neutral"), (0.3, dict(EAR, hn=-8), "happy")], ear=-1)
O("o_bplanet", (-1.4, 10.6, 4.4, 2.2, -6, 5.6, 46), [(0, dict(REST, ht=-28, tw=-20), "neutral"), ((21, "near"), dict(POINT, ht=0), "grin")], board=0)
H("h_cards", MED, [(0, dict(BOTH, tp=10), "happy"), ((22, "Burger"), dict(BOTH, tp=-6), "grin")], pile=1, hold="gift", ev="bird")
H("h_welcome", CLS, [(0, EAR, "happy"), ((22, "welcome"), dict(EAR, hn=10), "joy")], ear=-1, pile=1)
O("o_burger", (-0.5, 9.0, 3.55, 0.15, 0.4, 3.75, 40), [(0, dict(REST, tp=-4), "joy"), ((23, "safe"), SIP, "laugh")], board=0, burger=1, look=None, raw=True, push=0.8)
H("h_real", RGT, [(0, EAR, "happy"), ((24, "burgers"), dict(EAR, ht=-14, tp=8), "shock")], ear=-1, pile=1, push=1.5)
# ------------------------------------------------------------------ plan
H("h_people", (1.2, 7.4, 5.3, -2.4, -4, 5.0, 40), [(0, U(CROSS), "angry"), ((25, "people"), U(ST, la_s=70, la_r=62, la_b=6), "angry"), ((25, "Once"), U(CROSS), "sus")], at=(0.2, -2.9, -6, None), raw=True, push=1.2, chair=[3.4, -0.6, -50, 4.55])
O("o_again", XCL, [(0, EAR, "evil"), ((25, "again"), dict(EAR, tp=12), "grin")], mic=0, cards=1)
H("h_coffee", MED, [(0, CROSS, "neutral"), ((26, "I"), CROSS, "sus"), ((26, "coffee"), SIP, "smug")], mug=1, ev="bird")
H("h_keyb", TOP, [(0, BOTH, "happy"), ((26, "robot"), dict(TYPE, tp=16), "evil")], keyb=1, robot=(26, "robot"))
H("h_wait", WID, [(0, CROSS, "neutral"), ((26, "waited"), dict(CROSS, tp=6), "sus")], stand=1, ring="unknown", ringat=(26, "waited"), keyb=1, push=2.5)
# ------------------------------------------------------------------ ikinci arama
O("o_kevin", MED, [(0, REST, "joy"), ((27, "uh"), dict(REST, ht=34, hn=-6), "sus"), ((27, "Kevin"), POINT, "grin")], board=1, push=0.8)
O("o_refund", (2.9, -2.7, 6.3, -1.9, 2.2, 3.0, 42), [(0, SHRUG, "happy"), ((27, "four"), dict(POINT, ht=46), "joy")], rev=1, raw=True, push=1.0, chair=[0, 0.05, 0, 3.2])
H("h_histeve", HLF, [(0, CROSS, "smug"), ((30,), POINT, "joy")], stand=1, incall=1, keyb=1)
O("o_li2", HLF, [(0, REST, "grin"), ((28, "Steve"), dict(REST, tp=-6), "shock"), ((29,), LEAN, "worried")])
H("h_wow", LFT, [(0, CHIN, "sus"), ((30, "robbed"), LEAN, "evil")], stand=1, incall=1, keyb=1, push=1.4, ev="water")
O("o_lot", CLS, [(0, REST, "worried"), (0.4, SHRUG, "happy")])
O("o_code", (-1.55, 5.3, 4.15, 0.25, 0, 3.8, 46), [(0, dict(LEAN, ht=26), "grin"), ((31, "code"), dict(LEAN, tp=28, ht=26), "evil")], keyb=1, pad=1, raw=True, push=0.7)
H("h_code", (1.9, -2.3, 6.7, -0.05, 2.2, 2.7, 40), [(0, dict(REST, tp=10), "shock"), ((32, "code"), dict(BOTH, hn=12), "happy")], stand=1, incall=1, keyb=1, hold="code", rev=1, raw=True, push=1.0, chair=[0, 0.05, 0, 3.2])
O("o_anyone", (9.8, 3.4, 4.6, 0.3, 0, 3.6, 36), [(0, S_(ra_s=50, ra_b=54, ra_t=18, la_s=70, la_b=70, la_t=20), "neutral"), ((33, "Kevin"), dict(REST, tp=-5), "smug")], raw=True, to=(6.6, 7.4, 4.2, 0.1, 0.2, 3.6, 34))
H("h_ready", RGT, [(0, dict(BOTH, hn=10), "happy"), ((34, "Seven"), dict(BOTH, hn=-4), "joy")], stand=1, incall=1, keyb=1, hold="code", ev="light")
O("o_seven", TOP, [(0, TYPE, "neutral"), ((35,), dict(TYPE, tp=18), "grin")], pad=1, write=1)
H("h_time", MED, [(0, dict(BOTH, hn=14), "sus"), ((36, "time"), SHRUG, "happy")], stand=1, incall=1, keyb=1)
# ------------------------------------------------------------------ kod
H("h_c1", HLF, [(0, dict(BOTH, hn=8), "neutral"), ((37, "Four"), dict(BOTH, hn=-4), "happy"), ((39,), dict(BOTH, tp=-10), "pain")], stand=1, incall=1, keyb=1, hold="code")
O("o_c1", HLF, [(0, dict(TYPE), "grin"), ((39,), TYPE, "sus")], pad=1)
O("o_teen", CLS, [(0, dict(TYPE, hn=-6), "sus")])
H("h_sneeze", CLS, [(0, BOTH, "neutral"), ((41, "Teen"), dict(BOTH, tp=16, hn=16), "pain"), ((41, "sneeze"), SHRUG, "happy")], stand=1, incall=1, keyb=1)
O("o_digits", LFT, [(0, HEAD, "pain"), ((42, "digits"), SLAM, "angry")], pad=1)
H("h_ten", LOW, [(0, dict(CHEER, la_s=104, ra_s=104, la_b=84, ra_b=84), "happy"), ((43, "Five"), dict(CHEER, la_s=96, ra_s=96, la_b=70, ra_b=70), "joy")], stand=1, incall=1, keyb=1)
O("o_phone", XCL, [(0, SLAM, "furious"), (0.25, dict(SLAM, tp=28), "scream")], shake=(0.3,))
H("h_thumb", (5.0, 6.9, 3.15, 0.9, 0.2, 3.75, 40), [(0, SHRUG, "shock"), ((45, "thumb"), UPFIN, "grin")], stand=1, incall=1, keyb=1, raw=True, push=0.8)
# ------------------------------------------------------------------ bekletme
H("h_mugs", (-8.9, 5.4, 5.3, 0.2, 0.5, 3.4, 35), [(0, MUGP, "smug"), ((46, "idea"), MUGP, "evil")], stand=1, incall=1, mug=1, keyb=1, raw=True, to=(-5.0, 9.2, 4.7, 0, 0.5, 3.45, 34))
H("h_coffee2", CLS, [(0, MUGP, "smug"), (0.35, SIP, "evil")], stand=1, incall=1, mug=1, keyb=1)
H("h_transfer", RGT, [(0, REST, "neutral"), ((47, "transfer"), dict(REST, ra_s=70, ra_b=40), "happy"), ((47, "department"), PRESS, "evil")], stand=1, incall=1, keyb=1, press=(47, "department"), robot=0)
O("o_what", XCL, [(0, dict(REST, tp=8), "sus"), (0.3, dict(REST, tp=14), "shock")])


def fall(s, g):
    g.key(0.10, {"root.z": X.SEATZ}); g.key(0.24, {"root.z": 1.3}, "out"); g.key(0.62, {"root.z": -7.0}, "in"); s.stage_data.update(hole=0.05, drop=0.24)
O("o_drop", (0.6, 13.4, 6.8, 0, 0, 3.4, 44), [(0, REST, "shock"), (0.1, CHEER, "terror")], extra=fall, shake=(0.06,))


# ------------------------------------------------------------------ bekleme salonu
def Q(name, C, gx=-20, gy=0, gyaw=-90, P=(), bot=None, push=0.6, to=None, extra=None, voice="S", seat=None, **D):
    """Gary sırada (gx), bot: robot Kubo'nun pozları (gişede). lane: koyun sırası; skip: Gary'nin yeri."""
    def f(s):
        T = lambda t: w(s, *t) if isinstance(t, tuple) and (len(t) == 1 or isinstance(t[1], str)) else t  # noqa: E731
        if P: g = person(s, "g", gary(name), gx, gy, gyaw, seat, voice); seq(g, [(T(t), p, q) for t, p, q in P])
        if bot: b = person(s, "b", "kubo_bot", 17, -0.9, 32, None, "R"); b.key(0, {"root.z": 0.9}); seq(b, [(T(t), p, q) for t, p, q in bot])
        s.stage_data.update(zone="queue", gx=gx if P else 999, booth=bool(bot), **{a: T(v) for a, v in D.items() if a != "shake"}); cam(s, C, push, shake=[T(t) for t in D.get("shake", ())], to=to)
        if extra: extra(s, locals().get("g"), locals().get("b"))
    FN[name] = f


CTR = (11.4, 1.6)                                                                              # gişenin önü
BT, BTC, BTG = (12.0, 15.4, 5.6, 14.6, 0.6, 4.2, 42), (12.6, 9.4, 5.2, 16.9, -0.9, 5.3, 34), (15.4, 10.2, 4.9, 11.6, 1.6, 4.3, 34)
LINE = lambda x, d=12.5, z=4.8, f=42, dx=1.5: (x + dx, d, z, x, 0, 3.4, f)  # noqa: E731
Q("q_open", BT, *CTR, -62, [(0, BEG, "cry"), ((0, "please"), dict(BEG, tp=18), "sob")], [(0, ST, "neutral")], lane=(-30, 6), push=1.4)
Q("q_sheep", LINE(-10, 15, 5.4, 52, 2), -10, P=[(0, SAG, "dizzy")], lane=(-34, 6), push=1.0)
Q("q_human", BTG, *CTR, -48, [(0, BEG, "teary"), ((0, "human"), UP, "cry")], [(0, dict(ST, ht=-20), "neutral")], lane=(-30, 6), push=1.0)
Q("q_robot", BTC, *CTR, -70, [(0, BEG, "teary")], [(0, ST, "neutral"), ((4, "important"), dict(ST, ra_s=70, ra_b=80, ra_r=10), "neutral")], lane=(-30, 6))
Q("q_ticket", (14.6, 9.2, 4.9, 12.6, 1.6, 4.1, 38), *CTR, -40, [(0, TICK, "neutral"), ((4, "hundred"), dict(TICK, hn=18), "shock")], [(0, dict(ST, ra_s=64, ra_b=10), "neutral")], lane=(-30, 6), ticket=1)
Q("q_no", (-31, 8.4, 3.5, -33, 0, 3.9, 38), -33, 0, -20, [(0, TICK, "shock"), (0.12, UP, "scream")], lane=(-42, 6), push=-1, to=(-20, 23, 12.5, -12, -3, 2.0, 62), ticket=1)


def land(s, g, b):
    g.key(0, {"root.z": 13}); g.key(0.42, {"root.z": 0}, "in"); g.key(0.48, {"root.squash": -0.25}); g.key(0.66, {"root.squash": 0.05}); s.stage_data["bump"] = 0.42
Q("q_land", LINE(-20, 15.5, 6.0, 50, 1), -20, 0, -20, [(0, UP, "terror"), (0.5, dict(ST, tp=14), "dizzy"), (1.0, ST, "shock")], lane=(-42, 6), extra=land, shake=(0.42,))
Q("q_welcome", BTC, bot=[(0, dict(ST, ra_s=140, ra_r=20, ra_b=20), "neutral"), ((49, "English"), dict(ST, ra_s=70, ra_b=80), "neutral"), ((49, "louder"), dict(ST, la_s=70, la_b=80), "neutral")], sign="press", push=1.2)
Q("q_called", LINE(-20, 10.0, 4.7, 36, 1.5), -20, 0, -30, [(0, dict(UP, la_s=80, ra_s=80, la_b=60, ra_b=60), "furious")], lane=(-42, 6), shake=(0.35,))
Q("q_loud", (13.6, 9.0, 3.6, 16.9, -0.9, 5.6, 40), bot=[(0, ST, "neutral"), ((51, "YOUR"), dict(ST, ra_s=84, ra_b=100, ra_t=20, tp=12), "neutral")], sign="loud", horn=(51, "YOUR"), push=1.6, shake=((51, "YOUR"), (51, "IMPORTANT")))
Q("q_ahh", LINE(-20, 11.0, 4.4, 40, 1.0), -20, 0, -40, [(0, dict(HEAD, ll_s=0, rl_s=0, ll_b=0, rl_b=0, tp=-20, tr=10), "pain")], lane=(-42, 6), blow=1, shake=(0.05, 0.35), amp=0.4)
Q("q_peach", (-24, 2, 6.0, -25, -24, 6.0, 40), lane=(-42, 6), push=3.0)
Q("q_hold", LINE(-20, 12.5, 4.8, 42, -1.5), -20, 0, -60, [(0, ST, "neutral"), ((53, "hold", 2), dict(PHN), "sus"), ((53, "not"), dict(ST, la_s=60, ra_s=60, la_b=70, ra_b=70), "happy"), ((53, "please", 2), SAG, "sad")], lane=(-42, 6), to=(-15.5, 17.5, 14.5, -19.5, -5.5, 0.0, 50))
Q("q_dance", LINE(-20, 16, 5.6, 50, 0), -20, 0, -10, [(0, SWAY, "dizzy")], lane=(-42, 6), sway=1)
Q("q_moo", (12.4, 12.6, 5.2, 14.4, 0.4, 4.5, 40), *CTR, -62, [(0, dict(ST, tp=-2), "happy"), ((67, "moo"), ST, "shock")], [(0, ST, "neutral"), ((67, "please"), dict(ST, ra_s=78, ra_b=86), "neutral")], lane=(-30, 6), sign="moo", signat=(67, "please"), push=1.2)
Q("q_nope", (14.0, 8.4, 4.9, 11.5, 1.6, 4.6, 32), *CTR, -36, [(0, dict(ST, la_s=44, ra_s=24, la_b=96, ra_b=94, la_t=76, ra_t=76), "angry")], [(0, ST, "neutral")], lane=(-30, 6))


def slide(s, g, b):
    d = s.duration; g.key(0, {"root.x": 6}); g.key(0.35, {"root.x": 5.2}, "in"); g.key(d - 0.75, {"root.x": -30}, "linear"); g.key(d - 0.45, {"root.x": -33}, "out"); s.cam = anim.PathCamera([[0, 7.5, 12.5, 5.0, 5.5, 2, 3.4, 46, 0], [0.35, 7.2, 12.5, 5.0, 5.0, 2, 3.4, 46, 0], [d - 0.7, -29.5, 12.5, 5.0, -31, 2, 3.4, 46, 0], [d, -31.5, 12.2, 5.0, -33, 2, 3.4, 44, 0]])
Q("q_back", LINE(0), 6, 3.3, -60, [(0, UP, "scream"), ((69, "hundred"), SAG, "sob")], lane=(-42, 6), extra=slide, nogap=1)
Q("q_sorry", BTC, *CTR, -62, [(0, SAG, "sad")], [(0, dict(ST, hl=14), "neutral"), ((71, "not"), dict(ST, hl=-14), "neutral")], lane=(-30, 6), push=1.3)
Q("q_thatsheep", (8.0, 15.4, 5.6, 13.2, 0.4, 3.6, 46), 7.2, 3.0, -60, [(0, UP, "joy"), ((74, "sheep"), dict(ST, tp=-4), "shock"), ((74, "try"), SAG, "sob")], [(0, dict(ST, ra_s=130, ra_r=20), "neutral"), ((74, "Please"), dict(ST, ra_s=78, ra_b=86), "neutral")], lane=(-30, 3), served=(74, "sheep"), push=0.8)
Q("q_speak", BT, *CTR, -62, [(0, BEG, "teary"), ((78, "human"), UP, "joy")], [(0, dict(ST, tp=8), "neutral"), ((78, "human"), dict(ST, ra_s=64, ra_b=30), "neutral")], lane=(-30, 6))
Q("q_mic", (14.4, 8.6, 4.8, 15.9, -0.6, 4.9, 33), bot=[(0, dict(ST, ra_s=70, ra_b=30, tp=8), "neutral"), ((78, "address"), dict(ST, ra_s=70, ra_b=30, tp=18), "neutral")], pen=1, push=1.5)
# ------------------------------------------------------------------ balık, müdür
H("h_play", LFT, [(0, dict(REST, tp=8), "evil"), ((54, "hold"), dict(BOTH, tp=2), "grin")], stand=1, incall=1, keyb=1, fishhold=1)
H("h_fish", (0.5, 7.8, 4.6, 0, 1.6, 4.1, 32), [(0, BOTH, "joy")], stand=1, incall=1, fishhold=1, sing=0.02)
H("h_love", MED, [(0, BOTH, "love"), ((56, "Nine"), dict(BOTH, tp=-6), "grin")], stand=1, incall=1, fishhold=1, sing=99)
H("h_price", CLS, [(0, dict(BOTH, ra_t=26, la_t=26), "love")], stand=1, incall=1, fishhold=1, sing=99)
O("o_tired", RGT, [(0, FLAT, "dizzy"), ((57, "Hello", 2), dict(LEAN), "pain")], sweat=1)
H("h_stache", MED, [(0, dict(REST, tp=-6), "neutral"), ((58, "manager"), CROSS, "smug")], who="kubo_stache", stand=1, incall=1)
H("h_nice", CLS, [(0, UPFIN, "smug"), ((58, "mustache"), dict(UPFIN, ra_b=122, ra_t=22), "grin")], who="kubo_stache", stand=1, incall=1)
H("h_li3", HLF, [(0, CROSS, "smug")], who="kubo_stache", stand=1, incall=1)
O("o_cant", HLF, [(0, dict(REST, ra_s=70, ra_b=118, ra_t=26), "sus")])
H("h_mine", XCL, [(0, dict(CHIN), "smug"), ((60, "mine"), UPFIN, "epic")], who="kubo_stache", stand=1)
H("h_verify", LFT, [(0, CROSS, "neutral"), ((60, "verify"), POINT, "sus")], who="kubo_stache", stand=1, incall=1, keyb=1, ev="water")
H("h_petq", CLS, [(0, LEAN, "neutral")], who="kubo_stache", stand=1, incall=1)
O("o_pet", (5.5, 5.4, 3.0, 0.7, -0.2, 3.75, 42), [(0, SHRUG, "sus")], raw=True, push=0.4)
H("h_scam", RGT, [(0, LEAN, "worried"), ((62, "stealing"), dict(LEAN, tp=26), "shock"), ((62, "Right"), POINT, "terror")], who="kubo_stache", stand=1, incall=1, push=1.5, ev="light")
O("o_allscam", XCL, [(0, dict(REST, tp=6), "worried"), ((63, "All"), dict(REST, tp=10), "terror")])
H("h_never", LOW, [(0, SHRUG, "worried"), ((64, "Never"), SLAM, "shock"), ((64, "how"), POINT, "sus")], who="kubo_stache", stand=1, shake=((64, "Never"),))
H("h_they2", HLF, [(0, LEAN, "sus"), ((66,), dict(LEAN, tp=8), "evil")], who="kubo_stache", stand=1, incall=1)
O("o_they2", HLF, [(0, LEAN, "sus"), ((66,), LEAN, "terror")])
# ------------------------------------------------------------------ möö
O("o_moo1", CLS, [(0, dict(REST, ht=40), "sus"), (0.5, dict(REST, ht=-40), "sus"), ((70,), dict(CHIN, tp=18), "blushing")])
O("o_moo2", (1.8, 11.4, 3.6, 0, -1, 4.9, 50), [(0, LEAN, "furious"), ((72,), dict(UP, tp=-14, hn=-16), "scream")], look=(72,), shake=(1.0, 1.5), push=1.6)
O("o_stand", (-2.4, 13.4, 6.6, 0.4, -4, 4.2, 54), [(0, dict(UP, la_s=120, ra_s=120), "shock"), ((73, "stood"), dict(REST, hn=14, tp=8), "blushing")], stand=0.35, push=1.0)
H("h_chairs", (4.9, 6.6, 3.05, 1.0, 0.2, 3.8, 42), [(0, dict(CHIN, ra_s=50, ra_b=54, ra_t=18, la_s=80, la_b=122, la_r=30, la_t=0, ht=-10), "joy")], stand=1, incall=1, keyb=1, raw=True)
# ------------------------------------------------------------------ üçüncü saat
O("o_hour3", TOP, [(0, FLAT, "dizzy"), ((75, "hung"), dict(FLAT, tp=36, hn=14, ht=20), "pain")], sweat=1, push=1.2)
H("h_trap", (0.1, 4.6, 11.0, 0.0, 1.7, 2.5, 46), [(0, MUGP, "neutral"), ((75, "trap"), dict(REST, tp=6, hn=-30), "neutral")], stand=1, incall=1, keyb=1, raw=True, push=2.0)
H("h_deeper", RGT, [(0, REST, "sus"), ((75, "harder"), dict(REST, tp=12), "neutral")], stand=1, incall=1, keyb=1, push=2.6, ev="light")
H("h_taught", CLS, [(0, dict(REST, ht=-22), "sad"), ((76, "cost"), dict(REST, ht=0), "angry")], stand=1, push=1.2)
O("o_boss", (2.4, 12.6, 5.2, -0.8, -1, 4.4, 42), [(0, dict(REST, ht=-30), "worried"), (0.7, REST, "terror")], extra=lambda s, g: chief(s, g))
O("o_wife", CLS, [(0, BEG | SEAT, "cry"), ((77, "goldfish"), dict(BEG, **SEAT) | dict(tp=18), "sob"), ((77, "give"), SLAM, "scream")], extra=lambda s, g: chief(s, g), goldfish=1, shake=((77, "give"),))
O("o_fine", LOW, [(0, SLAM, "furious"), ((79, "Plunk"), CHEER, "scream")], shake=(0.1,), push=1.0)
O("o_addr", (0.4, 11.6, 4.6, 1.6, -4, 5.4, 50), [(0, CHEER, "scream"), ((79, "Burger"), dict(POINT, ht=-20), "furious")], push=1.0)
H("h_quiet", HLF, [(0, dict(REST, tp=2), "shock"), (0.9, dict(REST, tp=4, ht=-34, tw=-12), "sus"), (1.7, dict(REST, tp=4, ht=-42, tw=-16), "evil")], stand=1, incall=1, keyb=1)
O("o_quiet", HLF, [(0, dict(REST, tp=4), "furious"), (0.7, REST, "neutral"), ((80,), dict(LEAN, tp=12), "worried")])
H("h_higary", (1.2, 6.4, 5.5, 5.6, -6, 5.5, 38), [(0, U(EAR, ht=0), "evil"), ((81, "Gary"), U(EAR, ht=34, la_s=0, la_b=10), "grin")], at=(3.5, -2.3, 180, None), ear=-1, raw=True, to=(4.4, 0.6, 5.9, 10.9, -25, 6.6, 25))
O("o_ohno", XCL, [(0, dict(REST, ht=-74, tw=-40), "shock"), ((82,), dict(HEAD), "terror")])
H("h_rule", (1.6, 6.8, 5.2, 5.0, -4, 4.9, 38), [(0, U(EARUP), "neutral"), ((83, "stranger"), U(EAR, la_s=78, la_b=70), "smug")], at=(3.9, -2.2, 8, None), ear=-1, raw=True, push=0.9)
H("h_rule2", (8.6, 3.6, 4.9, 4.2, -2.6, 4.7, 36), [(0, U(MUGP), "smug"), ((83, "knows"), U(SIP), "epic")], at=(3.9, -2.2, -28, None), stand=1, incall=1, mug=1, raw=True)
O("o_knock", (-3.0, 12.2, 5.2, -1.6, -3, 4.4, 50), [(0, dict(REST, tp=-4), "shock"), (0.5, dict(REST, ht=46, tw=24, tp=-4), "terror"), ((84, "Someone"), dict(LEAN, hn=-4), "worried")], look=0.45, knock=1)
H("h_police", (8.3, -13.6, 6.2, 5.0, -2.5, 4.7, 32), [(0, U(EAR, hn=6), "happy"), ((85, "police"), U(EAR, tp=10), "grin")], at=(5.0, -2.5, 172, None), ear=-1, out=1, raw=True, push=1.6)


def chief(s, g):
    b = person(s, "ch", "morris", 3.1, -2.0, 48, None, None); b.key(0, {"root.z": 0.45}); b.key(0, pose(**dict(ST, la_s=-8, ra_s=-8, la_r=36, ra_r=36, la_b=78, ra_b=78, la_t=40, ra_t=40, hn=8))); b.face(0, "sus")


def cops(s, g):
    for i, (who, x) in enumerate((("cop_a", 2.5), ("cop_b", -2.1))):
        c = person(s, "p%d" % i, who, x, -1.7, 14 * (1 if x < 0 else -1), None, None); c.key(0, pose(**dict(ST, la_s=-8, ra_s=-8, la_r=36, ra_r=36, la_b=78, ra_b=78, la_t=40, ra_t=40, ht=10 * (1 if x < 0 else -1), hn=10))); c.key(0, {"root.z": 0.5}); c.face(0, "neutral")
O("o_cops", (0.4, 13.0, 5.0, 0, -0.6, 4.4, 42), [(0, dict(REST, ht=-34), "terror"), ((86,), dict(REST, tp=2), "teary"), ((86, "hold"), dict(REST, hn=12, tp=10), "sob")], extra=cops, look=0.0, push=1.6)
# ------------------------------------------------------------------ son
H("h_sent", MED, [(0, REST, "happy"), ((87, "name"), UPFIN, "smug"), ((87, "address"), POINT, "smug")], keyb=1, ev="bird")
H("h_moo", CLS, [(0, CROSS, "smug"), ((87, "moo"), dict(CROSS, hn=8), "laugh")])
O("o_ate", (1.0, 9.6, 4.9, 0, 0.6, 4.3, 35), [(0, dict(SIP, hn=4), "joy"), (0.7, dict(MUGP, tp=4), "epic")], board=0, burger=2)
H("h_bank", MED, [(0, POINT, "neutral"), ((88, "hang"), dict(POINT, tp=12), "angry")], ring="bank", stand=1, push=1.0)
H("h_burgers", (3.4, 6.2, 5.9, 5.7, -4.5, 5.0, 38), [(0, CROSS, "neutral"), ((88, "burgers"), dict(CROSS, tp=8), "sus")], at=(4.9, -3.5, 0, 1.38), raw=True, push=1.0)
H("h_please", RGT, [(0, dict(BOTH, tp=4), "neutral"), ((89, "hang"), BOTH, "neutral"), ((89, "fish"), dict(BOTH, ra_t=26, la_t=26), "love")], fishhold=1, sing=(89, "fish"), push=1.0)
H("h_press", MED, [(0, dict(REST, tp=6), "shock"), (0.7, dict(REST, ht=0), "evil"), (1.5, PRESS, "evil")], stand=1, ring="jail", keyb=1, press=1.5, push=2.0)


def P_(name, pic, kind="phone", blur=True, back=None, turn=None, **D):
    """Masada duran ekran ya da kart yakından; arkada bulanık Kubo."""
    def f(s):
        k = person(s, "k", "kubo_k", -1.5, -0.4, -8, X.SEATZ, "KRF"); seq(k, [(0, D.get("pose", dict(REST, hn=6)), D.get("face", "neutral"))]); s.stage_data.update(zone="home", pic=pic, kind=kind, back=back, turn=w(s, *turn) if turn else None, keyb=0, noon=int(name in ("p_bank", "p_gift", "p_real")), **{a: (w(s, *v) if isinstance(v, tuple) else v) for a, v in D.items() if a not in ("pose", "face", "C")})
        cam(s, D.get("C", (1.15, 8.8, 4.6, 0.55, 2.6, 4.0, 40) if kind == "phone" else (1.0, 8.2, 4.5, 0.45, 2.6, 3.75, 40)), 0.9)
    FN[name] = f


P_("p_bank", "bank", face="happy", buzz=1); P_("p_gift", "gift", "card", back="gift_b", turn=(22, "number"), face="joy"); P_("p_real", "realbank", face="happy", buzz=1); P_("p_code", "code", face="sus")
P_("p_list", "list", "paper", face="sad"); P_("p_refund", "refund", face="joy", pose=CHEER); P_("p_card", "gift", "card", face="neutral", back="bcard", turn=(88, "over"), front="blank"); P_("p_unknown", "unknown", face="sus", buzz=1); P_("p_menu", "menu", face="evil", menu=1)


def j_steve(s):
    a = person(s, "g", "plunk_jail", -0.6, -0.8, 8, None, "S"); seq(a, [(0, dict(PHN), "joy"), (w(s, 91, "prison"), dict(PHN, tp=10, la_s=50, la_b=60), "grin")]); s.stage_data.update(zone="jail"); cam(s, (0.6, 12.4, 4.9, -0.3, -0.6, 3.9, 38), 1.0)
FN["j_steve"] = j_steve


def V_(name):
    def f(s):
        x, y, z, tx, ty, tz, D = X.plate_cam(name.split("_")[1]); a = math.degrees(2 * math.atan(X.CARD[1] / 2 / D)); s.stage_data.update(zone="view"); s.cam = anim.PathCamera([[0, x, y, z, tx, ty, tz, a, 0], [1.0, x, y, z, tx, ty, tz, a, 0]])
    FN[name] = f
[V_(v) for v in X.VIEWS]
ZONE = {"h": "home", "p": "home", "o": "office", "q": "queue", "j": "jail", "v": "view"}


def build():
    n = os.environ["SHOT"]; z = ZONE[n[0]]; t0, d = X.SPAN[n]; s = anim.Scene("sc_" + n, d, "sc_" + z); s.fps_ = X.FPS; s.t0 = t0; s.look = LOOK[z]; s.stage = os.path.join(HERE, "stage.py"); s.stage_data = {"shot": n}; s.blur = 0.2
    FN[n](s)
    if s.stage_data.get("stand") or s.stage_data.get("incall") or n[0] == "p": s.look = dict(s.look, dof=[[a, b * 0.25] for a, b in DOF])      # önde okunacak ekran var: bulanıklık az
    return s


if __name__ == "__main__": print("eksik:", [p for p in X.PART if p not in FN], "fazla:", [f for f in FN if f not in X.PART])
