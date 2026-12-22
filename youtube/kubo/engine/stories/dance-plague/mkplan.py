"""Dance Plague: Strasbourg 1518, the town that could not stop dancing. python mkplan.py CLIP_DIR"""
import json, os, random, re, sys  # noqa
B = []
BPM = 124.0
_cur = {"text": ""}


def _res(v, words):
    """'@word[:n][+0.2]' -> 'wN[+0.2]' using the beat's own text."""
    if isinstance(v, str) and v.startswith("@"):
        m = re.match(r"@([^:+]+)(?::(\d+))?(\+[\d.]+)?$", v)
        key, nth, off = re.sub(r"[^a-z0-9']", "", m.group(1).lower()), int(m.group(2) or 1), m.group(3) or ""
        hits = [i for i, w in enumerate(words) if re.sub(r"[^a-z0-9']", "", w.lower()) == key]
        assert len(hits) >= nth, (v, _cur["text"])
        return "w%d%s" % (hits[nth - 1], off)
    if isinstance(v, list):
        return [_res(x, words) for x in v]
    if isinstance(v, dict):
        return {k: _res(x, words) for k, x in v.items()}
    return v


def beat(text, set_, place, do, **kw):
    words = text.split()
    _cur["text"] = text
    b = dict(text=text, set=set_, place=place, do=do, life=[0, 0]); b.update(kw)
    low = {n: v[3] for n, v in place.items() if len(v) > 3}         # standing on the ground beside the stage (no "sunk" debris)
    if low:
        b["place"] = {n: v[:3] for n, v in place.items()}
        b["flying"] = {n: -h for n, h in low.items()}; b["stuck"] = list(low)
    if set_ in ("stras_square", "stras_stage") and not any(sh.get("world_az") and abs(((sh.get("az", 0) + 180) % 360) - 180) > 60 for sh in b["shots"]) \
            and any(isinstance(sh.get("size"), float) and sh["size"] < 0.32 for sh in b["shots"]):
        b["look"] = dict(b["look"], open=True)
    B.append(_res(b, words))


D = lambda who, do, at=0, **k: dict(who=who, do=do, at=at, **k)  # noqa
P = lambda who, pose, at, face=None, **k: dict(who=who, do="pose", pose=pose, at=at, **({"face": face} if face else {}), **k)  # noqa
F = lambda who, face, at=0: dict(who=who, do="face", face=face, at=at)  # noqa
CL = lambda on, at=0, az=0, **k: dict(dict(at=at, on=on, size="close", height="chest", az=az), **k)  # noqa
M = lambda on, at=0, az=0, **k: dict(dict(at=at, on=on, size="medium", height="chest", az=az), **k)  # noqa
S_ = lambda on, size, at=0, az=0, el=8.0, move="push", amount=0.15, **k: dict(dict(at=at, on=on, size=size, height="chest", az=az, el=el, move=move, amount=amount, world_az=True), **k)  # noqa
SP = lambda x, y: {"x": x, "y": y}  # noqa
PR = lambda prop, x, y, z=0.0, yaw=0, name=None, **k: dict(prop=prop, name=name or prop, pos=[x, y, z], yaw=yaw, **k)  # noqa
DANCE = lambda who, style, at=0, face=None, **k: dict(who=who, do="dance", style=style, at=at, bpm=BPM, **({"face": face} if face else {}), **k)  # noqa

cast = dict(kubo="kubo_1518", kai="kai_1518", kred="kai_red", tro="troffea", ben="p_ben", theo="p_theo", dad="p_dad", gary="p_gary", zoe="p_zoe",
            lily="p_lily", nora="p_nora", gran="p_grandma", d1="doc_a", d2="doc_b", coun="council", priest="priest",
            ben2="p_ben", theo2="p_theo", dad2="p_dad", gary2="p_gary", zoe2="p_zoe", lily2="p_lily", nora2="p_nora", gran2="p_grandma")
STY = ["jig", "kick", "groove", "jig", "floss", "tired", "kick", "jig", "spin", "groove"]
FAC = ["sob", "worried", "scream", "cry", "terror", "sad", "pain", "shock"]


def crowd(names, spots, at=0, yaw=0, faces=FAC, z=0.0, styles=STY, seed=1, jitter=25):
    """place + dance verbs for a group of dancers."""
    r = random.Random(seed)
    pl, do = {}, []
    for k, (n, (x, y)) in enumerate(zip(names, spots)):
        pl[n] = [x, y, yaw + r.uniform(-jitter, jitter)] + ([z] if z else [])
        do.append(DANCE(n, styles[(k + seed) % len(styles)], at if not isinstance(at, list) else at[k % len(at)], faces[(k * 3 + seed) % len(faces)]))
    return pl, do


ALL = ["tro", "ben", "theo", "dad", "gary", "zoe", "lily", "nora", "gran"]
ALL2 = [n + "2" for n in ALL[1:]]
DAY = {"haze": {"start": 120.0, "scale": 420.0, "max": 0.45}}
DUSK = {"base": "dusk", "exposure": 0.3, "ambient": {"color": "#f0c4cc", "strength": 0.85}, "sun": {"elev": 24.0, "energy": 3.6, "az": -40.0}, "haze": {"color": "#f4b48c", "start": 90.0, "scale": 300.0, "max": 0.5}}
NIGHT = {"base": "night", "night": True, "exposure": 0.12, "ambient": {"color": "#7c86e6", "strength": 0.85}, "haze": {"color": "#1a2650", "start": 60.0, "scale": 260.0, "max": 0.6}, "sun": {"energy": 2.7},
         "sky": [(0.0, "#3a4a8c"), (0.15, "#26326e"), (0.5, "#151d4c"), (1.0, "#0b1030")]}
GOLD = {"base": "dusk", "exposure": 0.3, "haze": {"start": 160.0, "scale": 500.0, "max": 0.55}}
KIT = PR("drum_set", 0, 5.0)
FEET = lambda at=0, size=0.36, az=0, **k: dict(dict(at=at, on="prop:focus", size=size, height="chest", az=az, el=5, move="push", amount=0.2, world_az=True), **k)  # noqa  shot on the feet

# 0-1 hook ------------------------------------------------------------------
pl, do = crowd(ALL + ["kai"], [(-4.4, 0.6), (4.6, 1.0), (-8.4, 3.0), (8.6, 3.2), (-2.2, -4.0), (2.4, -4.2), (-7.4, -3.6), (7.2, -3.8), (11.0, -0.6), (-11, -0.4)], seed=2)
p2, d2 = crowd(ALL2, [(-6, 10.6), (6, 10.4), (-1.8, 11.6), (2.8, 12.2), (-10.6, 11.8), (10.4, 12), (-15.5, 7), (15.5, 6.4)], z=2.6, seed=5)
pl.update(p2); do += d2
HOOKP = dict(pl, kubo=[0, 2.9, 0]); HOOKD = do + [D("kubo", "drum", 0, bpm=BPM, wild=0.7), F("kubo", "worried")]
beat("Nobody in this town can stop dancing...", "stras_stage", HOOKP, HOOKD, look=DUSK, props=[KIT],
     shots=[S_(SP(0, 2), 0.145, 0, az=-24, el=15, move="orbit", amount=0.16), S_("tro", 0.55, "@town", az=-10, el=13, handheld=1.0), S_(SP(0, -1), 0.17, "@stop", az=12, el=7, via="whip", handheld=0.8)])
beat("and I'm the one playing the drum.", "stras_stage", {k: v for k, v in HOOKP.items() if k not in ("theo2", "dad2", "gary2")}, [d for d in HOOKD if d["who"] not in ("theo2", "dad2", "gary2")] + [F("kubo", "terror", "@drum")], look=DUSK, props=[KIT],
     shots=[S_("kubo", 0.44, 0, az=-16, el=9, move="push", amount=0.3, handheld=0.8), CL("kubo", "@drum", az=10, amount=0.35)])
# 2 title / one woman --------------------------------------------------------
beat("Strasbourg, 1518.", "stras_square", {"gary": [6, -8, 90], "lily": [-6.5, -3, -60], "dad": [9, 1, 160], "tro": [0, -14, 0]},
     [D("gary", "walk", 0, to=[-4, -8]), D("lily", "walk", 0, to=[2, -5]), D("dad", "walk", 0, to=[10, -9])], look=DAY,
     shots=[S_(SP(0, -14), 0.11, 0, az=8, el=5, move="push", amount=0.5)])
beat("It started with one woman.", "stras_square", {"tro": [0, 0, 0], "gary": [9.5, -6, 40], "nora": [-6.5, -9, -30], "theo": [8, -11, 10]},
     [F("tro", "blank"), D("tro", "walk", 0, to=[0, 3.0]), F("gary", "neutral")], look=DAY, props=[PR("board_1", 6.4, -1.5, 0, 14)],
     shots=[S_("tro", 0.5, 0, az=160, el=5, move="orbit", amount=0.34), S_("tro", 0.62, "@one", az=-14, el=2, amount=0.3)])
# 3 no music, no party -------------------------------------------------------
beat("No music. No party.", "stras_square", {"kubo": [2.6, -2, 20], "kai": [-3.2, -2, -20], "gran": [-6, -8, 0]},
     [F("kubo", "sleep"), P("kubo", "table", 0), D("kai", "hold", 0, item="bread", arm="up"), P("kai", "shrug", "@party", "neutral")], look=DAY,
     props=[PR("drum_set", 2.0, 0.3)], shots=[S_("kubo", 0.5, 0, az=-20, el=6, amount=0.2), S_("kai", 0.55, "@no:2", az=18, el=2, amount=0.2)])
beat("She just walked outside... and danced.", "stras_square", {"tro": [0, -9, 0], "zoe": [7, -5, 60], "ben": [-7, -3, -70], "dad": [-8.4, -7, -60]},
     [D("tro", "walk", 0, to=[0, 0.5], stop=True), F("tro", "neutral"), DANCE("tro", "jig", "@danced", "joy"), F("zoe", "shock", "@danced"), F("ben", "sus", "@danced")], look=DAY,
     shots=[S_("tro", 0.45, 0, az=28, el=3, move="hold", amount=0, follow=0.35, handheld=0.8), S_("tro", 0.42, "@danced", az=-20, el=-6, move="orbit", amount=0.34, handheld=0.6)])
beat("We thought it was hilarious.", "stras_square", {"kubo": [2.1, 1.5, 24], "kai": [-2.1, 1.7, -24], "gary": [6.2, -2.4, 20], "nora": [-6.2, -2.6, -20], "tro": [0, -7.5, 0]},
     [DANCE("tro", "jig", 0), D("kubo", "point", 0) if False else F("kubo", "grin"), D("kubo", "laugh", 0.1), D("kai", "laugh", 0.25), D("gary", "laugh", 0.3), D("nora", "laugh", 0.15)], look=DAY,
     shots=[S_(["kubo", "kai"], 0.36, 0, az=0, el=3, amount=0.25, handheld=1.0), CL("kai", "@hilarious", az=-10)])
# 4 day / night / shoes ------------------------------------------------------
SAME = lambda **k: [S_("tro", 0.40, 0, az=0, el=4, move="orbit", amount=0.34, **k)]  # noqa
beat("But she danced all day.", "stras_square", {"tro": [0, 0, 0], "gary": [7, -7, 30], "zoe": [-7, -6, -30]}, [DANCE("tro", "kick", 0, "worried")], look=DUSK, shots=SAME())
beat("She danced all night.", "stras_square", {"tro": [0, 0, 0]}, [DANCE("tro", "tired", 0, "cry")], look=NIGHT, shots=SAME())
beat("Her shoes fell apart.", "stras_square", {"tro": [0, 0, 0]}, [DANCE("tro", "tired", 0, "cry")], look=NIGHT,
     props=[PR("focus", 0, 0.8), PR("shoe_broken", 1.7, 1.6, 0, 150), PR("shoe_broken", -1.5, 1.9, 0, 200, name="shoe2")],
     shots=[FEET(az=8)])
beat("And she STILL couldn't stop.", "stras_square", {"tro": [0, 0, 0], "kubo": [4.6, -4.2, 40], "kai": [-4.6, -4.4, -40]},
     [DANCE("tro", "tired", 0, "sob"), F("kubo", "worried"), F("kai", "shock"), P("kubo", "hands_on_head", "@still")], look=NIGHT,
     shots=[CL("tro", 0, az=18, roll=0.4, handheld=1.0), S_("tro", 0.24, "@stop", az=-30, el=26, move="orbit", amount=0.34)])
# 5 thirty-four more ---------------------------------------------------------
grid = [(-9, 1), (-5.6, -2.4), (-2.6, 1.4), (1.0, -2.8), (3.8, 1.2), (7.2, -2.0), (10.2, 1.4), (-10.8, -5.6), (-3.8, -6.4), (4.6, -6.6), (11, -6), (-7.4, 5), (0.4, 5.2), (7.6, 5), (-14, -2), (14, -3), (-7, -9.5)]
pl, do = crowd(ALL + ALL2, grid, seed=4)
beat("One week later, there were thirty-four more.", "stras_square", pl, do, look=DAY, props=[PR("board_35", 0.2, -13.0, 0, 0)],
     shots=[S_("zoe", 0.5, 0, az=-30, el=-3, handheld=1.0), S_(SP(0, -4), 0.085, "@there", az=20, el=30, move="orbit", amount=0.34), dict(at="@thirtyfour", on="prop:board_35", size=0.42, height="chest", az=0, el=5, move="push", amount=0.5, world_az=True, handheld=1.0)])
pl, do = crowd(["tro", "ben", "theo", "gary", "zoe", "lily", "nora"], [(-7, -2), (7, -2), (-4, -6), (4.2, -6.4), (9, -7), (-10, -7), (0, -10)], seed=7)
beat("And one of them... was my best friend.", "stras_square", dict(pl, kubo=[4.6, 7.0, 160], kai=[-0.6, 0, 0]), do + [DANCE("kai", "jig", 0, "sob"), F("kubo", "sus"), D("kubo", "shock", "@best")], look=DAY,
     shots=[S_("kubo", 0.42, 0, az=14, el=4, move="push", amount=0.2), S_("kai", 0.46, "@was", az=-10, el=0, move="push", amount=0.5, via="whip"), S_("kubo", 0.7, "@best", az=178, el=2, amount=0.3)])
beat("He grabbed my arm and said: please. Make it stop.", "stras_square", {"kubo": [1.7, 0, 48], "kai": [-1.5, 0, -48], "ben": [-8, -6, 0], "zoe": [7, -7, 0]},
     [DANCE("ben", "jig", 0, "cry"), DANCE("zoe", "kick", 0, "worried"), F("kubo", "worried"), D("kai", "shove", 0.25, to="kubo", dist=0.5), P("kai", "hold_forward", 0.9, "sob"), D("kai", "tap", 0, bpm=BPM), D("kai", "tap", 0.24, bpm=BPM, side="lleg"), F("kubo", "sad", "@make"), D("kubo", "nod", "@stop")], look=DAY,
     shots=[S_(["kubo", "kai"], 0.40, 0, az=0, el=3, amount=0.2, handheld=1.0), CL("kai", "@please", az=8, amount=0.3), CL("kubo", "@make", az=-8, amount=0.3), S_("kai", 0.75, "@stop", az=-20, el=-8, amount=0.2)])
# 6 doctors ------------------------------------------------------------------
HALL = {"d1": [-4.6, -6.4, 8], "d2": [0, -6.6, 0], "coun": [4.6, -6.4, -8]}
beat("So the city asked the smartest doctors in town.", "stras_hall", dict(HALL, kubo=[-2.6, 3.0, 180]),
     [P("d1", "think", 0, "sus"), P("d2", "arms_crossed", 0, "neutral"), P("coun", "hips", 0, "worried"), D("d2", "nod", "@doctors"), D("kubo", "walk", 0, to=[-2.4, 1.0]), P("kubo", "hands_on_head", "@smartest", "worried")],
     shots=[S_(SP(0, -3), 0.27, 0, az=0, el=8, amount=0.35), S_("d2", 0.55, "@doctors", az=0, el=-5, amount=0.3), S_(["d1", "coun"], 0.24, "@town", az=26, el=5, move="orbit", amount=0.34)])
beat("And they said: the cure for dancing...", "stras_hall", dict(HALL, kubo=[-3.4, 2.4, 170]),
     [P("d1", "whisper", 0, "sus"), P("d2", "think", 0, "sus"), F("coun", "shock"), P("coun", "hands_on_face", "@cure")],
     shots=[CL("d1", 0, az=-14, amount=0.25), CL("d2", "@cure", az=12, amount=0.5)])
beat("is MORE dancing.", "stras_hall", dict(HALL, kubo=[-3.4, 2.4, 170]),
     [P("d2", "both_arms_up", 0, "grin"), P("d1", "both_arms_up", "@more", "joy"), P("coun", "both_arms_up", "@more", "grin"), DANCE("d1", "groove", "@dancing"), DANCE("d2", "floss", "@dancing"), DANCE("coun", "groove", "@dancing"), D("kubo", "shock", "@more")],
     props=[dict(prop="scroll", name="scroll", pos=[0, 2.7, 16.0], yaw=0, scale=2.5, path=[[0, 0, 2.7, 0, 13.0], [0.18, 0, 2.7, 0, 5.7], [0.3, 0, 2.7, 0, 6.5], [0.4, 0, 2.7, 0, 6.1], [0.5, 0, 2.7, 0, 6.2]])],
     shots=[S_(SP(0, 2.7), 0.33, 0, az=0, el=1, move="push", amount=0.35, handheld=1.4), S_(["d1", "d2", "coun"], 0.30, "@dancing", az=0, el=-2, amount=0.2)])
beat("I wish I was joking.", "stras_hall", {"kubo": [0, 1.5, 0], "d1": [-4.6, -6.4, 0], "d2": [0, -6.6, 0], "coun": [4.6, -6.4, 0]},
     [F("kubo", "blank"), P("kubo", "facepalm", "@joking"), DANCE("d1", "floss", 0, "joy"), DANCE("d2", "groove", 0, "joy"), DANCE("coun", "floss", 0, "grin")],
     shots=[S_("kubo", 0.52, 0, az=0, el=2, amount=0.35)])
# 7 stage and band -----------------------------------------------------------
planks = []
for k in range(9):
    x, t0 = -9.6 + k * 2.4, 0.02 + 0.09 * ((k * 4) % 9)
    planks.append(dict(prop="plank_big", name="pl%d" % k, pos=[x, -2, 14.0], yaw=0, path=[[0, x, -2, 25 * (-1) ** k, 14.0], [t0, x, -2, 25 * (-1) ** k, 14.0], [t0 + 0.32, x, -2, 0, 0.0], [t0 + 0.4, x, -2, 0, 0.22], [t0 + 0.48, x, -2, 0, 0.0]]))
beat("They built a giant stage.", "stras_square", {"kubo": [-11.8, 3.6, -40], "ben": [12.4, 2.6, 40], "gary": [12.0, -5, 60]},
     [P("kubo", "point", 0, "shock"), D("ben", "hop", 0.2), P("gary", "both_arms_up", 0.2, "happy"), F("ben", "happy")], look=DAY, props=planks,
     shots=[S_(SP(0, -1), 0.13, 0, az=-20, el=20, move="orbit", amount=0.2, handheld=1.2)])
beat("They hired a whole band.", "stras_stage", {"theo": [-6.2, 2.2, 0], "lily": [6.2, 2.2, 0], "kubo": [0, 2.0, 0], "coun": [-10, -2, 0], "gary": [3.2, -3.4, 0], "nora": [-3.2, -3.4, 0]},
     [D("theo", "hold", 0, item="pipe", face="happy"), D("lily", "hold", 0, item="pipe", face="joy"), D("gary", "hold", 0, item="pipe", face="grin"), P("nora", "both_arms_up", 0, "joy"), DANCE("theo", "groove", 0), DANCE("lily", "groove", 0), DANCE("gary", "groove", 0),
      P("coun", "hips", 0, "smug"), F("kubo", "happy"), D("kubo", "drum", 0, bpm=BPM, wild=0.3)], look=DAY, props=[PR("drum_set", 0, 4.1)],
     shots=[S_("theo", 0.55, 0, az=-28, el=-4, amount=0.2), S_(SP(0, 0), 0.16, "@whole", az=14, el=4, move="pull", amount=0.34, via="whip")])
beat("And I grabbed my drum. I was gonna save him.", "stras_stage", {"kubo": [2.6, 1.6, 0], "kai": [-3.6, -2.6, 10]},
     [D("kubo", "jump", 0.05), D("kubo", "drum", 0.5, bpm=BPM, wild=0.4), F("kubo", "angry"), DANCE("kai", "tired", 0, "cry"), F("kubo", "happy", "@save")], look=DAY, props=[PR("drum_set", 2.6, 3.7)],
     shots=[S_("kubo", 0.5, 0, az=-24, el=-4, move="push", amount=0.35, handheld=0.8), S_(["kubo", "kai"], 0.34, "@gonna", az=18, el=5, move="orbit", amount=0.34)])
# 8 faster montage -----------------------------------------------------------
pl, do = crowd(["kai"] + ALL, [(-4.2, -1.0), (4.4, -0.8), (-8.2, 1.8), (8.4, 2.0), (-2.2, -5.2), (2.6, -5.4), (-7.2, -4.4), (7.0, -4.6), (11.2, -1.2), (-11.2, -1.4)], seed=9, styles=["jig", "kick", "spin", "jig", "floss"])
f = "@faster+%.2f"
beat("So I played louder. And FASTER!", "stras_stage", dict(pl, kubo=[0, 2.9, 0]), do + [D("kubo", "drum", 0, bpm=BPM, wild=0.6, until="@faster"), D("kubo", "drum", "@faster+0.05", bpm=BPM * 1.5, wild=1.0), F("kubo", "angry"), F("kubo", "scream", "@faster")], look=DUSK, props=[KIT], blur=0.55,
     shots=[S_("kubo", 0.44, 0, az=20, el=0, amount=0.3, handheld=1.0), S_("kubo", 0.8, "@louder", az=-14, el=16, amount=0.3, handheld=1.4), S_("kubo", 0.55, "@faster", az=0, el=-12, move="push", amount=0.7, handheld=1.6),
            S_("kai", 0.5, f % 0.55, az=-24, el=2, move="orbit", amount=0.34, via="whip", handheld=1.4), S_("zoe", 0.62, f % 1.0, az=22, el=-6, amount=0.4, handheld=1.4), S_(SP(0, 0), 0.12, f % 1.4, az=-40, el=52, move="orbit", amount=0.34), S_("theo", 0.6, f % 1.95, az=14, el=0, move="orbit", amount=0.34, handheld=1.6), S_("kubo", 0.9, f % 2.4, az=6, el=4, move="push", amount=0.5, handheld=1.8)])
beat("Then I looked up.", "stras_stage", dict(pl, kubo=[0, 2.9, 0]), do + [D("kubo", "drum", 0, bpm=BPM, wild=0.3, until="@looked"), F("kubo", "grin"), F("kubo", "neutral", "@looked"), F("kubo", "shock", "@up")], look=DUSK, props=[KIT],
     shots=[S_("kubo", 0.62, 0, az=0, el=12, move="push", amount=0.5)])
# 9 the audience -------------------------------------------------------------
front = [(-9, 11), (-5.4, 12.4), (-2.0, 11), (1.8, 12.6), (5.2, 11), (8.8, 12.2), (-7.2, 16.4), (-3.2, 16.8), (0.6, 16.2), (4.2, 17), (8.0, 16.4), (-11, 15), (11.6, 15.6)]
names = ["ben", "zoe", "gary", "nora", "dad", "lily", "theo2", "zoe2", "ben2", "nora2", "gran2", "gary2", "dad2"]
pl, do = crowd(names, front, at=["@dancing", "@were", "@dancing+0.15", "@were+0.2"], yaw=180, z=2.6, seed=3, jitter=14)
beat("The people who came to watch... were dancing too.", "stras_stage", dict(pl, kubo=[6.4, 3.4, 180]), [F(n, "happy") for n in names] + do + [F("kubo", "shock"), P("kubo", "hands_on_head", "@too")], look=DUSK,
     shots=[S_("kubo", 0.30, 0, az=172, el=9, move="push", amount=0.2) if False else S_("gary", 0.34, 0, az=180, el=5, amount=0.2), S_("nora", 0.5, "@watch", az=172, el=0, amount=0.2), S_(["kubo", "gary"], 0.20, "@were", az=-14, el=10, move="pull", amount=0.34) if False else S_(SP(0, 14), 0.30, "@dancing", az=184, el=13, move="pull", amount=0.3)])
mobs = []
r = random.Random(5)
for k in range(26):
    x, y = -20 + (k % 5) * 10 + r.uniform(-1, 1), 13 + (k // 5) * 9.4
    if k >= 20:
        x, y = (-20 if k % 2 else 20), -12 + (k - 20) // 2 * 9.6
    ph, keys = r.uniform(0, 0.4), []
    for j in range(16):
        keys.append([round(j * 0.121 + ph * (j > 0), 3), x, y, round(8 * (-1) ** (j // 2), 1), -2.6 + (0.75 if j % 2 else 0.0)])
    mobs.append(dict(prop="mob_" + "abc"[k % 3], name="mob%d" % k, pos=[x, y, -2.6], yaw=0, path=keys))
pl, do = crowd(["tro", "theo", "ben", "zoe", "gary", "nora"], [(-4.6, -1), (4.8, -1.2), (-9, 1), (9.2, 1), (-2.4, -5.4), (2.8, -5.6)], seed=6)
beat("Hundreds of them.", "stras_stage", dict(pl, kubo=[0, 2.9, 0]), do + [P("kubo", "hands_on_head", 0, "terror")], look=DUSK, props=[KIT] + mobs,
     shots=[S_(SP(0, 6), 0.075, 0, az=-10, el=34, move="pull", amount=0.34)])
# 10 spreading ---------------------------------------------------------------
beat("I wasn't curing it.", "stras_stage", {"kubo": [0, 2.9, 0], "tro": [-6, -3, 0], "theo": [6, -3.4, 0]}, [DANCE("tro", "jig", 0, "sob"), DANCE("theo", "kick", 0, "cry"), P("kubo", "hands_on_face", 0, "shock"), P("kubo", "hold_forward", "@curing", "terror")], look=DUSK, props=[KIT],
     shots=[S_("kubo", 0.75, 0, az=0, el=3, amount=0.5, handheld=0.8)])
import math  # noqa
ring = [(4.8 * math.sin(math.radians(a)), 1.0 + 4.8 * math.cos(math.radians(a))) for a in (62, 108, 155, 205, 252, 298)] + [(9.6 * math.sin(math.radians(a)), 0.4 + 6.8 * math.cos(math.radians(a)) * (0.7 if math.cos(math.radians(a)) > 0 else 1.0)) for a in range(80, 300, 26)]
rn = (ALL + ALL2)[:len(ring)]
pl, do = {}, []
for k, (n, (x, y)) in enumerate(zip(rn, ring)):
    pl[n] = [x, min(5.6, y), k * 57 % 360]
    do += [F(n, "neutral"), DANCE(n, STY[k % 10], ("@spreading+0.05" if k < 6 else "@spreading+0.4"), FAC[k % 8])]
beat("I was SPREADING it.", "stras_stage", dict(pl, kubo=[0, 0, 0]), do + [D("kubo", "drum", 0, bpm=BPM, wild=0.6, until="@spreading+0.2"), D("kubo", "look", "@it"), F("kubo", "terror")], look=DUSK, props=[PR("drum_set", 0, 2.1)],
     shots=[S_(SP(0, -1), 0.10, 0, az=0, el=66, move="orbit", amount=0.3), S_("kubo", 0.7, "@it", az=0, el=18, amount=0.4, handheld=1.4)])
# 11 throw the drum ----------------------------------------------------------
pl, do = crowd(["kai", "tro", "theo", "zoe", "gary", "nora"], [(-4.4, -2), (4.6, -1.8), (-8.4, 0.5), (8.6, 0.6), (-2.2, -5.8), (2.8, -6)], seed=8, styles=["jig", "kick", "tired", "jig"])
beat("So I threw away the drum.", "stras_stage", dict(pl, kubo=[1.0, 2.6, 60]), do + [F("kubo", "angry"), D("kubo", "throw", "@threw+0.75", item="drum", to=[-15, 9, -2.0], arc=4.5, spin=2.0), D("kubo", "turn", "@drum+0.35", yaw=8), P("kubo", "both_arms_up", "@drum+0.55", "happy"), F("kubo", "worried", "@drum+1.3"), D("kubo", "alive", 0)], look=DUSK,
     shots=[S_("kubo", 0.5, 0, az=22, el=-8, amount=0.2, handheld=1.0), S_(SP(-3, 4), 0.19, "@away", az=-26, el=8, move="hold", amount=0), S_("kubo", 0.6, "@drum+0.45", az=6, el=2, amount=0.5)])
beat("And they kept dancing.", "stras_stage", dict(pl, kubo=[0.4, 2.9, 180]), do + [P("kubo", "hands_on_head", "@kept", "terror")], look=NIGHT,
     shots=[S_("kai", 0.46, 0, az=-12, el=-10, amount=0.2), S_(SP(0, -1), 0.15, "@kept", az=0, el=8, move="pull", amount=0.34)])
# 12 the shrine --------------------------------------------------------------
beat("There was one place left to try.", "stras_square", {"kubo": [1.9, 0, 50], "priest": [-2.0, 0, -50]},
     [P("priest", "whisper", 0, "sus"), D("priest", "point", "@left"), F("kubo", "worried"), D("kubo", "nod", "@try"), F("kubo", "angry", "@try")], look=NIGHT, shots=[S_(["kubo", "priest"], 0.44, 0, az=8, el=2, amount=0.3, handheld=0.6)])
beat("A shrine, high up in the mountains.", "stras_shrine", {"priest": [0, -4, 0]}, [P("priest", "both_arms_up", 0, "neutral")], look=GOLD,
     shots=[S_(SP(0, -4), 0.055, 0, az=-34, el=11, move="orbit", amount=0.34), S_(SP(0, -6), 0.12, "@mountains", az=0, el=6, amount=0.4)])
pl, do = crowd(["tro", "theo", "zoe", "gary", "nora", "ben"], [(-9, -4), (9, -4.4), (0, -6), (5, -7.4), (-5, -7), (12, 0)], seed=2)
beat("So I dragged him out of there.", "stras_square", dict(pl, kubo=[3.6, 0.6, 90], kai=[6.8, 0.6, 90]), do + [F("kubo", "angry"), D("kubo", "drag", 0.0, target="kai", to=[-7, 0.6]), F("kai", "sob")], look=NIGHT,
     shots=[S_(["kubo", "kai"], 0.38, 0, az=16, el=2, move="hold", amount=0, follow=0.35, handheld=1.2), S_("kai", 0.55, "@out", az=-30, el=-4, move="hold", amount=0, follow=0.35, handheld=1.0)])


def wagon(text, look, x0, x1, shots, face, extra=()):
    beat(text, "stras_road", {"kubo": [x0, 0, 90], "kai": [x0 - 7.2, 0, 60]},
         [F("kubo", face), D("kubo", "push_along", 0, to=[x1, 0], prop="wagon", rider="kai"), DANCE("kai", "jig", 0, "sob")] + list(extra), look=look, flying={"kai": 2.35}, stuck=["kai"], props=[PR("wagon", x0 - 7.0, 0, 0.1, 0)], shots=shots)


wagon("And I pushed that wagon", DAY, 9, 3, [S_(["kubo", "kai"], 0.26, 0, az=0, el=4, move="hold", amount=0, follow=0.35, handheld=1.0)], "pain")
wagon("for three days.", NIGHT, 4, 0, [S_(["kubo", "kai"], 0.22, 0, az=-8, el=7, move="hold", amount=0, follow=0.35), S_("kubo", 0.55, "@days", az=26, el=0, move="hold", amount=0, follow=0.35, handheld=1.0)], "cry")
# 13 red shoes ---------------------------------------------------------------
beat("They gave him red shoes.", "stras_shrine", {"priest": [2.2, 0, 62], "kai": [-2.2, 0, -62], "kubo": [-6.2, -1.6, -40]},
     [D("priest", "hold", 0, item="red_shoes", pre=True, face="happy"), DANCE("kai", "tired", 0, "cry"), F("kubo", "worried")], look=GOLD,
     shots=[S_(["priest", "kai"], 0.40, 0, az=0, el=4, amount=0.2), S_("priest", 0.75, "@red", az=30, el=6, amount=0.4)])
beat("They said a prayer.", "stras_shrine", {"kred": [0, 1.0, 0], "priest": [0, -4.6, 0], "kubo": [5.8, 1.2, 60]},
     [P("priest", "both_arms_up", 0, "sleep"), DANCE("kred", "tired", 0, "cry"), P("kubo", "cover", 0, "sleep")], look=GOLD,
     shots=[S_(SP(0, -1), 0.20, 0, az=14, el=6, move="orbit", amount=0.34)])
beat("And his feet... stopped.", "stras_shrine", {"kred": [0, 1.0, 0], "kubo": [2.5, 0.9, 80], "priest": [-6, -3.4, -20]},
     [DANCE("kred", "tired", 0, "cry", until="@stopped"), F("kred", "shock", "@stopped+0.4"), F("kubo", "shock", "@stopped+0.3"), F("kred", "teary", "@stopped+0.9"), D("kubo", "hug", "@stopped+0.95", to="kred"), F("kubo", "sob", "@stopped+1.0"), P("priest", "both_arms_up", "@stopped+0.9", "happy")], look=GOLD, props=[PR("focus", 0, 1.2)],
     shots=[FEET(az=12, amount=0.35), S_("kred", 0.6, "@stopped+0.35", az=-10, el=2, amount=0.3), S_(["kred", "kubo"], 0.34, "@stopped+0.95", az=10, el=5, move="orbit", amount=0.34)])
# 14 why ---------------------------------------------------------------------
beat("To this day, nobody knows for sure what happened.", "stras_hall", HALL,
     [P("d1", "think", 0, "sus"), P("d2", "think", 0.1, "sus"), P("coun", "think", 0.2, "sus"), P("d1", "shrug", "@knows", "worried"), P("d2", "shrug", "@for", "neutral"), P("coun", "shrug", "@sure", "worried")],
     shots=[S_(["d1", "d2", "coun"], 0.24, 0, az=0, el=5, amount=0.25), CL("d1", "@knows", az=-6), CL("d2", "@for", az=6), S_("coun", 0.6, "@what", az=0, el=0, amount=0.4)])
beat("The best guess? Fear.", "stras_square", {"dad": [0, 0, 0]}, [P("dad", "cover", 0, "worried"), P("dad", "hands_on_face", "@fear", "terror")], look=NIGHT,
     shots=[S_("dad", 0.12, 0, az=20, el=38, move="push", amount=0.6), CL("dad", "@fear", az=0, amount=0.6, handheld=1.6)])
beat("The town was starving, and sick,", "stras_square", {"gran": [3.4, 1.0, 20], "lily": [6.4, -0.4, 40], "ben": [-4.4, 0.4, 0], "nora": [-7.4, -1.6, -50]},
     [P("gran", "hold_forward", 0, "sad"), P("lily", "cover", 0, "cry"), D("ben", "lie", 0, x=-4.4, y=0.4, z=0.0, yaw=90), F("ben", "dizzy"), P("nora", "hands_on_face", 0, "sob")], look=NIGHT, props=[PR("basket_empty", 3.4, 2.7, 0, 0)],
     shots=[S_(["gran", "lily"], 0.44, 0, az=10, el=6, amount=0.25), S_(["ben", "nora"], 0.44, "@sick", az=-16, el=16, amount=0.3, via="whip")])
beat("until people just... snapped.", "stras_square", {"dad": [0, 0, 0], "gary": [-5, -5, 0], "zoe": [5, -5, 0]}, [P("dad", "hands_on_head", 0, "pain"), D("dad", "tap", 0.1, bpm=BPM * 1.6, until="@snapped"), DANCE("dad", "jig", "@snapped", "laugh"), F("gary", "shock", "@snapped"), F("zoe", "shock", "@snapped")], look=NIGHT,
     shots=[CL("dad", 0, az=8, amount=0.5, handheld=1.8), S_("dad", 0.42, "@snapped", az=-16, el=-6, move="orbit", amount=0.34, handheld=1.4)])
line = ["ben", "zoe", "theo", "nora", "gary", "lily", "dad"]
beat("And it jumped from person to person.", "stras_square", {n: [9.6 - k * 3.2, 0, 0] for k, n in enumerate(line)},
     sum([[F(n, "neutral"), F(n, "shock", 0.02 + 0.2 * k), DANCE(n, ["jig", "kick"][k % 2], 0.12 + 0.2 * k, FAC[k])] for k, n in enumerate(line)], []), look=DAY,
     shots=[S_("ben", 0.46, 0, az=-34, el=2, amount=0.1, handheld=0.8), S_("theo", 0.40, "@from", az=-30, el=2, via="fly", amount=0.1), S_(SP(0, 0), 0.17, "@to", az=24, el=9, move="orbit", amount=0.34)])
beat("Like a yawn.", "stras_square", {"gran": [2.2, 0, 10], "gary": [-2.2, 0, -10]}, [P("gran", "whisper", 0.02, "scream"), P("gary", "whisper_l", 0.4, "scream"), F("gary", "neutral", 0)], look=DAY, shots=[S_(["gran", "gary"], 0.5, 0, az=0, el=3, amount=0.25)])
beat("You just yawned, didn't you?", "stras_square", {"kubo": [0, 0, 0], "kai": [-4.6, -5, 10]}, [F("kubo", "sus"), P("kubo", "point", "@yawned", "smug"), P("kai", "arms_crossed", 0, "smug")], look=DAY,
     shots=[S_("kubo", 0.75, 0, az=0, el=2, move="push", amount=0.9), CL("kubo", "@didn't", az=-10, roll=0.3, amount=0.3)])
# 15 home / loop -------------------------------------------------------------
beat("Anyway, we made it home.", "stras_square", {"kubo": [5.6, -7, 40], "kred": [1.6, -7.4, 30], "gran": [-7, -2, -40], "nora": [9, 0, 60]},
     [D("kubo", "walk", 0, to=[2.4, 1.0]), D("kred", "walk", 0, to=[-1.6, 1.0]), F("kubo", "happy"), F("kred", "joy"), D("gran", "wave", 0.2), D("nora", "wave", 0.3)], look=DAY, shots=[S_(["kubo", "kred"], 0.34, 0, az=-8, el=4, move="pull", amount=0.2, follow=0.2)])
beat("Everything was fine.", "stras_square", {"kubo": [2.1, 1.0, 88], "kred": [-2.1, 1.0, -88]}, [D("kubo", "high_five", "@was", to="kred"), F("kubo", "joy"), F("kred", "joy")], look=DAY, shots=[S_(["kubo", "kred"], 0.42, 0, az=0, el=-4, move="orbit", amount=0.12)])
beat("Wait. Why is MY foot moving?", "stras_square", {"kubo": [0, 0, 0], "kred": [-5, -3, 0]}, [F("kubo", "happy"), F("kubo", "neutral", 0.12), F("kubo", "terror", "@why"), D("kubo", "tap", 0, bpm=BPM, until="@moving"), F("kred", "shock", "@foot"), P("kubo", "hands_on_head", "@foot", "scream"), DANCE("kubo", "jig", "@moving", "scream")], look=DAY, props=[PR("focus", 0, 0.2)],
     shots=[S_("kubo", 0.7, 0, az=0, el=2, amount=0.2), FEET("@why", az=-14, amount=0.35), S_("kubo", 0.62, "@foot", az=8, el=20, amount=0.3, handheld=1.4), S_("kubo", 0.40, "@moving", az=-10, el=-4, move="pull", amount=0.34, handheld=1.2)])

CD = sys.argv[1]
used = {n for b in B for n in b["place"]}
json.dump(dict(cast={k: v for k, v in cast.items() if k in used}, blur=0.4, belly=False, beats=B), open(os.path.join(CD, "plan.json"), "w"), indent=1)
a, b_ = " ".join(b["text"] for b in B).split(), open(os.path.join(CD, "script.txt")).read().split()
print(len(B), "beat,", sum(len(b["shots"]) for b in B), "çekim; metin", "AYNI" if a == b_ else [(i, x, y) for i, (x, y) in enumerate(zip(a, b_)) if x != y][:3] + [len(a), len(b_)])
