"""Ice Cold: Kubo earns money selling ice-cold water at the park. Kubo's $ counter tracks his cash."""
import json, re, sys
B = []
GREEN, GOLD, RED = "#22c55e", "#facc15", "#ef4444"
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


def beat(text, set_, place, do, counters=None, **kw):
    words = text.split()
    _cur["text"] = text
    b = dict(text=text, set=set_, place=place, do=do); b.update(kw)
    if counters:
        b["counters"] = [dict(over=k, keys=v, ding=False, icon="$", accent=GREEN) for k, v in counters.items()]
    b = _res(b, words)
    if set_ == "park":
        for sh in b.get("shots", []):
            if sh.get("size") == "group":
                sh["az"] = sh.get("az", 0) + 22
    B.append(b)


G = lambda on, at=0, az=0, **k: dict(at=at, on=on, size="group", height="chest", az=az, world_az=True, **k)  # noqa
M = lambda on, at=0, az=0, **k: dict(at=at, on=on, size="medium", height="chest", az=az, **k)  # noqa
CL = lambda on, at=0, az=0, **k: dict(at=at, on=on, size="close", height="chest", az=az, **k)  # noqa
D = lambda who, do, at, **k: dict(who=who, do=do, at=at, **k)  # noqa
P = lambda who, pose, at, face=None: dict(who=who, do="pose", pose=pose, at=at, **({"face": face} if face else {}))  # noqa
F = lambda who, face, at=0: dict(who=who, do="face", face=face, at=at)  # noqa
K = lambda *keys: [list(k) for k in keys]  # noqa

cast = {n: n for n in ["kubo", "milo", "mom", "nora", "ben", "zoe", "tess", "ivy", "skye", "theo", "mia"]}
cast["dex"] = "kai"

# stand geometry (park): Kubo's desk at x=-3.5, Dex's at x=+11
KD = {"prop": "school_desk", "pos": [-3.5, 1.3, 0], "name": "stand"}
POOL = {"prop": "kiddie_pool", "pos": [2.8, -0.2, 0], "scale": 0.7, "name": "pool"}
DD = {"prop": "school_desk", "pos": [9, 1.3, 0], "scale": 1.35, "name": "table"}
KS = {"kubo": [-6.0, -0.8, 0], "milo": [-1.0, -0.8, 0]}
DX = [9, -1.4, 0]

# 0 hook
beat("In this town, nobody gives you money. Not even your mom.", "driveway",
     {"kubo": [-2.6, 0.6, -25], "mom": [7.2, -3.8, 50]},
     [D("mom", "walk", 0, to=[2.8, -0.4]), D("mom", "turn", "@not", yaw=25), F("kubo", "sad", "@nobody"), P("mom", "arms_crossed", "@not", "smug")],
     counters={"kubo": K((0, "2"))}, life=[0, 0],
     shots=[G(["kubo", "mom"]), M("kubo", "@money", az=15), M("mom", "@not+0.3", az=-10, punch="@not+0.3")])
# 1 headphones broke
beat("My headphones broke. Only the left side works.", "bedroom", {"kubo": [0, 0.4, 0]},
     [F("kubo", "sad", "@broke"), P("kubo", "headscrub", "@only", "worried")],
     counters={"kubo": K((0, "2"))}, life=[0, 0],
     shots=[M("kubo", 0, az=10), CL("kubo", "@only", az=-10)])
# 2 price
beat("New ones cost a hundred and twenty dollars.", "bedroom", {"kubo": [0, 0.4, 0]},
     [F("kubo", "shock", "@hundred"), P("kubo", "hands_on_head", "@twenty", "shock")],
     counters={"kubo": K((0, "2"))}, life=[0, 0],
     shots=[M("kubo", 0, az=-15), CL("kubo", "@hundred", az=8, punch="@hundred")])
# 3 wallet
beat("My wallet? Two dollars.", "bedroom", {"kubo": [0, 0.4, 0]},
     [F("kubo", "blank", 0), F("kubo", "sad", "@two"), P("kubo", "shrug", "@two")],
     counters={"kubo": K((0, "2", RED))}, life=[0, 0],
     shots=[CL("kubo", 0, az=0, punch="@two")])
# 4 mom
beat('Mom said, "Want them? Earn them."', "driveway",
     {"mom": [0, 0.0, 0]},
     [F("mom", "smug"), D("mom", "point", "@earn", xy=[0, 6])],
     life=[0, 0], shots=[CL("mom", 0, az=10, punch="@earn")])
# 5 mowing lawns
beat("So I tried mowing lawns.", "driveway", {"kubo": [-1.5, 0.4, 0]},
     [F("kubo", "happy", 0), P("kubo", "hold_forward", "@mowing", "grin"), D("kubo", "hop", "@tried")],
     counters={"kubo": K((0, "2"))}, life=[0, 0],
     shots=[M("kubo", 0, az=0), CL("kubo", "@lawns", az=0)])
# 6 Dex crew
beat("Dex already had every lawn on the street. He has a crew. Lil bro is twelve and has employees.", "driveway",
     {"kubo": [-8.5, 1.0, -30], "dex": [3.2, 0.4, 0]},
     [P("kubo", "rest", 0, "blank"), F("kubo", "sus", "@crew"), P("dex", "hips", 0, "smug"),
      D("dex", "wave", "@crew"), F("dex", "grin", "@employees"), F("kubo", "blank", "@bro")],
     followers=[{"leader": "dex", "n": 5, "cols": 3, "gap": 4.0, "row": 3.4, "back": 4.2,
                 "avatars": ["nora", "ben", "zoe", "tess", "theo"]}],
     counters={"kubo": K((0, "2"))}, life=[0, 0],
     shots=[G(["kubo", "dex"], 0, az=0), M("dex", "@he", az=10), CL("kubo", "@bro", az=-10), M("dex", "@employees", az=-15, punch="@employees")])
# 7 cookies
beat("I tried selling cookies. Mom said the oven is not a business.", "driveway",
     {"kubo": [-3.2, 0.4, -20], "mom": [3.2, -0.4, 20]},
     [D("kubo", "hold", 0, item="cookie"), F("kubo", "happy", 0), F("kubo", "sad", "@oven"),
      D("mom", "hold", "@mom", item="oven_mitt"), P("mom", "arms_crossed", "@oven", "smug")],
     counters={"kubo": K((0, "2"))}, props=[{"prop": "cookie_jar", "pos": [0.3, -1.5, 0]}], life=[0, 0],
     shots=[M("kubo", 0, az=15), M("mom", "@mom", az=-10), CL("kubo", "@business", az=10)])

# ---- park
KIDS = {"nora": [-7, 0.5, -15], "ben": [-3.5, 1.5, -8], "zoe": [0, 0.8, 0], "tess": [3.5, 1.5, 8], "theo": [7, 0.5, 15]}
# 8 saw it
beat("Then on Saturday, at the park, I saw it.", "park", {"kubo": [-1.5, 0.8, 0]},
     [F("kubo", "neutral", 0), F("kubo", "shock", "@saw"), D("kubo", "hop", "@saw")],
     counters={"kubo": K((0, "2"))}, life=[0, 0],
     shots=[M("kubo", 0, az=0), M("kubo", "@saw", az=5, punch="@saw")])
# 9 soccer
beat("Soccer practice. Thirty kids. Ninety degrees.", "park", KIDS,
     [P("nora", "headscrub", "@thirty", "sad"), F("ben", "worried", 0), P("zoe", "hands_on_face", "@ninety", "sad"),
      F("tess", "sad", 0), P("theo", "headscrub", "@ninety", "worried")],
     followers=[{"leader": "zoe", "n": 10, "cols": 5, "gap": 3.8, "row": 3.4, "back": 4.5,
                 "avatars": ["ivy", "skye", "mia", "nora", "ben", "tess", "theo"]}],
     props=[{"prop": "soccer_ball", "pos": [-2, 3.4, 0]}, {"prop": "soccer_ball", "pos": [6.5, 3.0, 0]}], life=[0, 0],
     shots=[G(["nora", "ben", "zoe", "tess", "theo"]), M("zoe", "@thirty", az=-20), M("theo", "@ninety", az=20, punch="@ninety")])
# 10 fountain
beat("And the water fountain? Broken. Again.", "park",
     {"tess": [-3, 0.5, -10], "ben": [3, 0.8, 10]},
     [F("tess", "sad", 0), P("ben", "think", "@fountain", "worried"), P("tess", "shrug", "@broken", "sad"),
      F("ben", "angry", "@again")],
     life=[0, 0], shots=[M(["tess", "ben"]), M("ben", "@broken", az=-10, punch="@again")])
# 11 dying of thirst -> realise
beat("Everyone was dying of thirst. Nobody was selling anything.", "park",
     {"kubo": [-3.5, 0.3, -15], "nora": [3.5, 1.2, 20], "theo": [8.5, 0.0, 30], "mia": [-9, 1.0, -25]},
     [F("kubo", "worried", 0), P("nora", "hands_on_face", "@dying", "sad"), P("theo", "headscrub", "@dying", "sad"),
      P("mia", "hands_on_face", "@thirst", "sad"), F("kubo", "sus", "@nobody"), F("kubo", "grin", "@anything"),
      P("kubo", "think", "@selling")],
     counters={"kubo": K((0, "2"))}, life=[0, 0],
     shots=[M(["kubo", "nora"]), M("nora", "@dying", az=-10), CL("kubo", "@nobody", az=-8, punch="@anything")])
# 12 milo
beat("So I called Milo.", "park", {"kubo": [0, 0.4, 0]},
     [P("kubo", "think", 0, "neutral"), F("kubo", "talk", "@called")],
     counters={"kubo": K((0, "2"))}, life=[0, 0], shots=[M("kubo", 0, az=-15), CL("kubo", "@called", az=15)])
# 13 setup
beat("We took my mom's old kiddie pool, filled it with ice, and dumped in every water bottle in the house.", "park",
     dict(KS, **{}),
     [F("kubo", "happy", 0), F("milo", "grin", 0), P("milo", "hold_forward", "@took"), D("milo", "hold", "@dumped", item="soda"),
      P("kubo", "flex_r", "@filled", "happy"), D("kubo", "hold", "@every", item="soda"), F("milo", "happy", "@bottle")],
     props=[dict(KD, show="@took"), dict(POOL, show="@kiddie"),
            {"prop": "soda", "pos": [-4.4, 1.3, 2.4], "show": "@dumped"},
            {"prop": "soda", "pos": [-2.8, 1.3, 2.4], "show": "@every"}],
     counters={"kubo": K((0, "2"))}, life=[0, 0],
     shots=[M(["kubo", "milo"], 0, az=0), M("kubo", "@filled", az=-15), dict(at="@filled+0.8", on="prop:pool", size="medium", height="chest", az=10), CL("milo", "@dumped", az=10), M(["kubo", "milo"], "@every", az=20, punch="@every")],
     not_shown={"house": "off-screen"})
# 14 one dollar
beat("One dollar each.", "park", KS,
     [D("kubo", "hold", 0, item="soda"), F("kubo", "happy", 0), F("milo", "grin", 0)],
     props=[KD, POOL], signs=[{"text": "$1 EACH", "pos": [-3.5, 1.3, 6.8], "show": "@dollar", "size": 0.8}],
     counters={"kubo": K((0, "2"))}, life=[0, 0], shots=[M(["kubo", "milo"], 0, az=0), M(["kubo", "milo"], "@dollar", az=12)])
# 15 sold out: a visible queue of customers beside the stand, seen side-on
beat("We sold out in twenty minutes.", "park",
     dict(KS, nora=[-9.4, -0.4, -70], ben=[-12.6, -0.4, -70], zoe=[-15.8, -0.4, -70], tess=[-19.0, -0.4, -70]),
     [F("kubo", "grin", 0), F("milo", "happy", 0), D("kubo", "hold", 0, item="soda"), P("milo", "tada", "@sold", "grin"),
      D("nora", "hold", 0, item="soda"), D("ben", "hold", "@in", item="soda"), F("nora", "happy", 0), F("ben", "happy", 0),
      F("zoe", "grin", 0), F("tess", "happy", 0), P("zoe", "hands_on_face", "@twenty", "happy")],
     props=[KD, POOL], counters={"kubo": K((0, "2"))}, life=[0, 0],
     shots=[M("nora", 0, az=-12), M("zoe", "@sold", az=-12), M("kubo", "@in", az=15, punch="@in")])
# 16 forty dollars
beat("Forty dollars. Fifty-fifty. Because Milo carried the ice.", "park", KS,
     [F("kubo", "happy", 0), P("kubo", "tada", "@fifty-fifty", "grin"), F("milo", "grin", 0),
      P("milo", "flex_r", "@carried", "smug"), D("milo", "hold", "@carried", item="soda")],
     props=[KD, POOL], counters={"kubo": K((0, "2"), ("@forty", "22", GREEN))}, life=[0, 0],
     shots=[M("kubo", 0, az=0), CL("kubo", "@fifty-fifty", az=-10, punch="@fifty-fifty"), M("milo", "@because", az=10)])
# 17 next saturday
beat("Next Saturday, we brought three times more.", "park", KS,
     [F("kubo", "happy", 0), F("milo", "happy", 0), P("kubo", "hold_forward", "@brought", "grin")],
     props=[KD, POOL, dict(POOL, pos=[-10.5, -0.4, 0], scale=0.5, name="pool2"), dict(POOL, pos=[-13.5, -0.4, 0], scale=0.5, name="pool3")],
     counters={"kubo": K((0, "22"))}, life=[0, 0],
     shots=[M(["kubo", "milo"], 0, az=-15), M("milo", "@three", az=10)])
# 18 Dex shows up
beat("Then Dex showed up.", "park", dict(KS, dex=[17, -10.5, 33]),
     [F("kubo", "sus", "@dex"), D("dex", "walk", 0, to=[11, -1.4]), D("dex", "turn", "@up", yaw=0), F("dex", "smug", 0)],
     followers=[{"leader": "dex", "n": 2, "cols": 2, "gap": 4.6, "row": 3.4, "back": 4.4, "avatars": ["ben", "theo", "zoe", "ivy"]}],
     props=[KD, POOL], counters={"kubo": K((0, "22"))}, life=[0, 0],
     shots=[M("dex", 0, az=0), CL("kubo", "@showed", az=-10)])
# 19 bigger table
beat("He set up right next to us. Bigger table. Fancy sign.", "park",
     dict(KS, dex=DX),
     [P("dex", "hips", 0, "smug"), F("kubo", "worried", "@bigger"), F("milo", "worried", "@bigger"),
      P("dex", "tada", "@fancy", "grin")],
     props=[KD, POOL, dict(DD, show="@set"), {"prop": "soda", "pos": [7.8, 1.3, 3.2], "show": "@bigger"},
            {"prop": "soda", "pos": [10.2, 1.3, 3.2], "show": "@bigger"}],
     signs=[{"text": "SUPER WATER", "pos": [9, 1.3, 8.6], "show": "@fancy", "size": 0.9, "color": "#38bdf8"}],
     counters={"kubo": K((0, "22"))}, life=[0, 0],
     shots=[M(["kubo", "milo"], 0, az=0), M("dex", "@bigger", az=10), M("dex", "@fancy", az=-10, punch="@fancy")])
# 20 fifty cents
beat("Fifty cents a bottle.", "park", dict(KS, dex=DX),
     [F("dex", "smug", 0), P("dex", "arms_crossed", 0), F("kubo", "shock", "@cents")],
     props=[KD, POOL, DD, {"prop": "soda", "pos": [7.8, 1.3, 3.2]}, {"prop": "soda", "pos": [10.2, 1.3, 3.2]}],
     signs=[{"text": "SUPER WATER", "pos": [9, 1.3, 8.6], "size": 0.9, "color": "#38bdf8"},
            {"text": "50c", "pos": [9, 1.3, 6.4], "show": "@fifty", "size": 0.9, "color": GOLD}],
     life=[0, 0], shots=[M("dex", 0, az=10, punch="@fifty"), CL("kubo", "@bottle", az=10)])
# 21 undercut
beat("Bro undercut us. Huss huss huss.", "park", dict(KS, dex=DX),
     [F("kubo", "blank", 0), P("kubo", "hands_on_face", "@huss", "worried"), F("milo", "worried", 0), F("dex", "grin", "@huss"),
      P("dex", "hips", 0)],
     props=[KD, POOL, DD], life=[0, 0],
     shots=[CL("kubo", 0, az=-10), M("dex", "@huss", az=0, punch="@huss")])
# 22 customers walk over
beat("Half our customers walked over.", "park",
     dict(KS, dex=DX, nora=[-9.0, -4.4, -90], ben=[-11.5, -9.0, -90], zoe=[-12.5, -0.4, -70], tess=[-9.5, -0.4, -70]),
     [F("kubo", "worried", 0), D("nora", "walk", "@half", to=[10, -4.4]), D("ben", "walk", "@our", to=[7.5, -9.0]), F("dex", "smug", 0), F("milo", "worried", "@walked")],
     props=[KD, POOL, DD], life=[0, 0],
     shots=[M(["kubo", "milo"], 0, az=0), M("kubo", "@walked", az=-5, punch="@over")])
# 23 milo panic
beat('Milo was panicking. "Should we drop the price?"', "park", dict(KS, dex=DX),
     [F("milo", "worried", 0), P("milo", "hands_on_head", "@was", "shock"), F("milo", "cry", "@should"), F("kubo", "blank", 0)],
     props=[KD, POOL, DD], life=[0, 0], shots=[M("milo", 0, az=10), CL("milo", "@should", az=0, punch="@should")])
# 24 I said no
beat("I said no. I looked at Dex's table.", "park", dict(KS, dex=DX),
     [F("kubo", "smug", "@said"), F("kubo", "sus", "@looked"), D("kubo", "look", "@looked", turn=-45), F("dex", "smug", 0)],
     props=[KD, POOL, DD], life=[0, 0],
     shots=[CL("kubo", 0, az=-15), CL("kubo", "@looked", az=15), M("dex", "@dex's", az=-15)])
# 25 no ice
beat("No ice.", "park", dict(KS, dex=DX),
     [F("dex", "smug", 0)],
     props=[KD, POOL, DD, {"prop": "soda", "pos": [7.8, 1.3, 3.2]}, {"prop": "soda", "pos": [10.2, 1.3, 3.2]}],
     life=[0, 0], shots=[M("dex", 0, az=0, punch="@ice")])
# 26 sitting in the sun
beat("His water had been sitting in the sun for two hours.", "park",
     dict(dex=DX, mia=[13.0, 0.6, 45]),
     [P("dex", "hips", 0, "smug"), D("mia", "hold", "@sitting", item="soda"), F("mia", "neutral", 0), F("mia", "sus", "@sun"),
      F("mia", "worried", "@two")],
     not_shown={"sitting": "no sit staged"},
     props=[DD, {"prop": "soda", "pos": [7.8, 1.3, 3.2]}, {"prop": "soda", "pos": [10.2, 1.3, 3.2]}], life=[0, 0],
     shots=[M(["dex", "mia"], 0, az=0), CL("mia", "@sun", az=0, punch="@sun")])
# 27 hot water
beat("Bro was selling hot water, cuh.", "park",
     dict(dex=DX, mia=[12.6, 0.6, 45], ben=[16.6, 0.6, 45]),
     [D("mia", "hold", 0, item="soda"), F("mia", "angry", "@hot"), P("ben", "hands_on_face", "@hot", "shock"), F("dex", "grin", 0)],
     props=[DD], life=[0, 0],
     shots=[M("mia", 0, az=15, punch="@hot"), M(["dex", "mia"], "@hot", az=0)])
# 28 ours cold
beat("Ours was ice cold. Kids were holding our bottles against their faces.", "park",
     dict(KS, nora=[-10.2, -0.4, -70], tess=[-13.2, -0.4, -70], zoe=[-16.2, -0.4, -70], theo=[5.6, -0.4, 40]),
     [F("kubo", "smug", 0), F("milo", "grin", 0), D("nora", "hold", 0, item="soda"), D("zoe", "hold", 0, item="soda"),
      D("theo", "hold", 0, item="soda"), D("tess", "hold", 0, item="soda"), F("nora", "happy", "@kids"), F("zoe", "happy", "@kids"),
      F("theo", "grin", "@holding"), F("tess", "happy", "@holding")],
     props=[KD, POOL], life=[0, 0],
     shots=[M("theo", 0, az=-8), CL("kubo", "@ours", az=10), M("zoe", "@kids", az=-20), CL("nora", "@against", az=-5, punch="@faces")])
# 29 came back
beat("By halftime, everybody came back. Even his crew.", "park",
     dict(KS, dex=DX, ben=[8.0, -6.0, 90], theo=[11.0, -6.6, 90], ivy=[14.0, -5.4, 90]),
     [F("dex", "smug", 0), D("ben", "walk", "@everybody", to=[-9, -3.6]), D("theo", "walk", "@came", to=[-12, -4.2]),
      D("ivy", "walk", "@back", to=[-15, -3.6]), F("dex", "sad", "@even"), P("dex", "rest", "@even"), F("kubo", "smug", "@came")],
     props=[KD, POOL, DD], life=[0, 0],
     shots=[M(["kubo", "milo"], 0, az=0), M("dex", "@even", az=10, punch="@crew")])
# 30 190
beat("We made a hundred and ninety dollars that day.", "park", KS,
     [F("kubo", "happy", 0), P("kubo", "both_arms_up", "@ninety", "grin"), P("milo", "both_arms_up", "@ninety", "grin")],
     props=[KD, POOL],
     counters={"kubo": K((0, "22"), ("@hundred", "117", GREEN))}, life=[0, 0],
     shots=[M("kubo", 0, az=0), CL("kubo", "@ninety", az=-8, punch="@ninety")])
# 31 learned
beat("That's when I learned something. People don't pay for water. They pay for cold.", "park", {"kubo": [0, 0.4, 0]},
     [F("kubo", "talk", 0), P("kubo", "think", "@learned", "talk"), F("kubo", "smug", "@they")],
     props=[POOL | {"pos": [4.6, 0.0, 0]}],
     counters={"kubo": K((0, "117"))}, signs=[{"text": "PEOPLE PAY FOR COLD", "pos": [0.0, 0.4, 11.0], "show": "@they", "size": 0.6, "color": "#38bdf8"}],
     life=[0, 0], shots=[CL("kubo", 0, az=10), M("kubo", "@people", az=-15), CL("kubo", "@they", az=0, punch="@cold")])
# 32 headphones
beat("One week later, I had my new headphones. Both sides work. Milo bought his mom flowers.", "bedroom",
     {"kubo": [-3.0, 0.4, -15], "milo": [3.0, 0.4, 15]},
     [F("kubo", "happy", 0), P("kubo", "hands_on_head", "@both", "grin"), F("milo", "grin", "@milo"), P("milo", "tada", "@flowers", "happy")],
     life=[0, 0],
     shots=[G(["kubo", "milo"], 0, az=0), CL("kubo", "@both", az=10, punch="@both"), M("milo", "@milo", az=-10)])
# 33 Dex comes
beat("And Dex? He came to our stand at the end.", "park", dict(KS, dex=[16, -8.0, 33]),
     [F("kubo", "smug", 0), F("dex", "sad", 0), D("dex", "walk", "@he", to=[6.4, -1.4]), D("dex", "turn", "@end", yaw=30), F("milo", "grin", "@came")],
     props=[KD, POOL], life=[0, 0],
     shots=[M("dex", 0, az=0), M(["kubo", "milo"], "@came", az=-10), M("dex", "@end", az=0)])
# 34 bag of ice
beat("He bought a bag of ice.", "park", dict(KS, dex=[6.4, -1.4, 30]),
     [F("dex", "sad", 0), P("dex", "shrug", "@bought", "sad"), D("kubo", "hold", 0, item="soda"), F("kubo", "smug", 0),
      F("milo", "grin", 0)],
     props=[KD, POOL], life=[0, 0],
     shots=[M("dex", 0, az=0), M(["kubo", "milo"], "@bought", az=-10)])
# 35 two dollars
beat("Two dollars.", "park", {"kubo": [0, 0.4, 0]},
     [F("kubo", "smug", 0)], counters={"kubo": K((0, "117"), ("@two", "119", GREEN))}, life=[0, 0],
     shots=[CL("kubo", 0, az=5, punch="@two")])

json.dump({"cast": cast, "beats": B}, open(sys.argv[1], "w"), indent=1)
print(len(B), "beats")
