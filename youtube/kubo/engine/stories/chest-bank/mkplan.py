"""Chest Bank: everyone's bank balance is printed on their chest. Kubo starts a shoe-shine stand."""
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

BAL = {"kubo": "$0", "brick": "$5,000", "milo": "$12", "nora": "$40", "ben": "$25", "zoe": "$60", "tess": "$18",
       "theo": "$33", "ivy": "$9", "mia": "$75", "mom": "$310", "principal": "$900", "lunchlady": "$140"}


def bb(text, set_, place, do, counters=None, **kw):
    cn = {n: K((0, BAL[n])) for n in place if n in BAL}
    cn.update(counters or {})
    for k_, v_ in (counters or {}).items():                  # balances carry over to later beats
        BAL[k_] = v_[-1][1]
    beat(text, set_, place, do, counters=None, **kw)
    B[-1]["counters"] = [dict(over=k, keys=_res(v, text.split()), ding=False, icon="$chest", accent=GREEN) for k, v in cn.items()]


cast = {n: n for n in ["kubo", "milo", "mom", "nora", "ben", "zoe", "tess", "theo", "ivy", "mia", "principal", "lunchlady"]}
cast["brick"] = "kai"
KIDS = {"nora": [-8, 0.8, -15], "ben": [-4, 2.4, -8], "zoe": [0.5, 0.6, 0], "tess": [5, 2.4, 8], "theo": [9, 0.8, 15]}
STAND = [{"prop": "shine_stool", "pos": [2.0, -0.2, 0], "name": "stool"}, {"prop": "shine_sign", "pos": [-4.8, 1.8, 15], "name": "sign"},
         {"prop": "shine_bucket", "pos": [-4.6, 1.4, 0]}]
SHOE = {"prop": "sneaker_muddy", "pos": [0.6, 1.6, 0], "yaw": -20}
JAR = lambda n: {"prop": "money_jar_%d" % n, "pos": [4.8, -0.6, 0]}  # noqa
KST = [-2.6, 0.2, 25]

# 0 hook
HOOK = {"ben": [-4.6, 1.6, -12], "zoe": [0, 0.2, 0], "tess": [4.6, 1.6, 12]}
bb("In this town, your bank balance is printed on your chest.", "school_front", HOOK,
   [D("zoe", "run", 0, to=[0, 3.4]), D("ben", "hop", 0.1), D("tess", "hop", 0.2), P("zoe", "hips", "@balance", "smug"),
    F("ben", "grin", 0), P("tess", "arms_crossed", "@chest", "smug")],
   life=[0, 0], shots=[G(list(HOOK)), M("zoe", "@printed", az=0, punch="@chest")])
# 1 everyone sees
bb("Everyone can see it.", "school_front", {"mia": [-2, 0.5, -10], "ivy": [2.5, 0.5, 10]},
   [P("mia", "hips", 0, "smug"), D("ivy", "point", "@see", xy=[-2, 0.5]), F("ivy", "shock", "@see")],
   life=[0, 0], shots=[M(["mia", "ivy"], 0, az=0)])
# 2 mine zero
bb("And mine said zero.", "school_front", {"kubo": [0, 0.4, 0]},
   [F("kubo", "sad", 0), P("kubo", "shrug", "@zero", "sad")], counters={"kubo": K((0, "$0", RED))},
   life=[0, 0], shots=[CL("kubo", 0, az=0, punch="@zero")])
# 3 called zero
bb("They called me Zero. Even the lunch lady.", "cafeteria", {"kubo": [-2.5, 0.6, -10], "lunchlady": [3.5, -0.6, 20]},
   [F("kubo", "blank", 0), F("lunchlady", "smug", "@lunch"), D("lunchlady", "point", "@even", xy=[-2.5, 0.6]), F("kubo", "sad", "@lady")],
   life=[0, 0], shots=[M("kubo", 0, az=10), M("lunchlady", "@even", az=-10, punch="@lady")])
# 4 brick
bb("Brick had five thousand dollars on his chest. His dad put it there.", "school_front", {"brick": [0, 0.5, 0]},
   [P("brick", "hips", 0, "smug"), F("brick", "grin", "@dad")],
   life=[0, 0], shots=[M("brick", 0, az=0), CL("brick", "@thousand", az=8, punch="@thousand"), M("brick", "@dad", az=-12)])
# 5 backpack
bb("Kids carried his backpack just to stand next to it.", "school_front",
   {"brick": [-1, 0.5, 0], "ben": [3.2, 0.2, 10], "tess": [-5, 0.2, -10]},
   [P("brick", "arms_crossed", 0, "smug"), D("ben", "hold", 0, item="mailbag"), F("ben", "grin", 0), F("tess", "happy", "@stand"), P("tess", "tada", "@stand", "happy")],
   life=[0, 0], shots=[G(["brick", "ben", "tess"]), M("ben", "@stand", az=-10)])
# 6 mom
bb("My mom said money doesn't grow on trees. Then she looked at my chest and sighed.", "driveway",
   {"kubo": [-2.6, 0.6, -25], "mom": [2.6, -0.4, 25]},
   [P("mom", "arms_crossed", 0, "smug"), F("kubo", "blank", 0), F("mom", "sad", "@sighed"), P("mom", "headscrub", "@sighed", "sad"), F("kubo", "sad", "@sighed")],
   life=[0, 0], shots=[M("mom", 0, az=-10), G(["kubo", "mom"], "@then"), CL("mom", "@sighed", az=-5, punch="@sighed")])
# 7 milo
bb("Milo had twelve dollars. He was my best friend, and my only investor.", "school_front",
   {"kubo": [-2.4, 0.5, -15], "milo": [2.4, 0.5, 15]},
   [F("milo", "grin", 0), P("milo", "tada", "@twelve", "happy"), F("kubo", "happy", "@friend"), P("milo", "hips", "@investor", "smug")],
   life=[0, 0], shots=[M("milo", 0, az=-10), G(["kubo", "milo"], "@he"), CL("milo", "@investor", az=10, punch="@investor")])
# 8 brick's shoes
bb("Then I saw Brick's shoes. White sneakers, covered in mud. He walked past like nothing happened.", "school_front",
   {"kubo": [-7, -2.6, -30], "brick": [6, -0.6, 0]},
   [D("brick", "walk", "@walked", to=[-2.5, 1.6]), F("brick", "smug", 0), F("kubo", "shock", "@saw"), F("kubo", "sus", "@walked")],
   props=[{"prop": "mud", "pos": [3, 1.2, 0]}],
   life=[0, 0], shots=[CL("kubo", 0, az=10, punch="@saw"), M("brick", "@white", az=0), CL("prop:mud", "@covered", az=0), G(["kubo", "brick"], "@walked", az=20)])
# 9 idea
bb("That's when I had an idea.", "school_front", {"kubo": [0, 0.4, 0]},
   [F("kubo", "smug", "@idea"), D("kubo", "hop", "@idea")],
   life=[0, 0], shots=[CL("kubo", 0, az=-8, punch="@idea")])
# 10 setup
bb("I grabbed a bucket, an old toothbrush, and a sign. Shoe shine. Five dollars.", "school_front", {"kubo": KST},
   [F("kubo", "happy", 0), D("kubo", "hold", 0, item="toothbrush"), P("kubo", "tada", "@shine", "grin")],
   props=STAND + [JAR(0)], life=[0, 0],
   shots=[M("kubo", 0, az=10), CL("prop:sign", "@shoe", az=0), CL("kubo", "@five", az=0, punch="@five")])
# 11 nobody
bb("First day, nobody came. They laughed. Lil bro opened a business.", "school_front",
   dict(kubo=KST, zoe=[7, -2.0, 60], theo=[10.5, -0.2, 70]),
   [F("kubo", "sad", "@nobody"), P("kubo", "rest", 0, "blank"), F("zoe", "grin", "@laughed"), P("theo", "hands_on_face", "@laughed", "grin"),
    D("zoe", "point", "@bro", xy=KST[:2])],
   props=STAND + [JAR(0)], life=[0, 0],
   shots=[M("kubo", 0, az=10), M(["zoe", "theo"], "@they", az=-25), CL("kubo", "@business", az=5)])
# 12 milo pays
bb("Then Milo sat down. Five dollars.", "school_front", dict(kubo=KST, milo=[4.0, 1.6, -30]),
   [F("milo", "grin", 0), D("milo", "sit", "@sat", on="stool"), D("kubo", "hold", 0, item="toothbrush"), D("kubo", "loop", "@milo", until="@dollars", kind="scrub"),
    F("kubo", "happy", "@five"), F("milo", "happy", "@five")],
   counters={"milo": K((0, "$12"), ("@five", "$7"))},
   props=STAND + [SHOE, JAR(0)], life=[0, 0], shots=[G(["kubo", "milo"], 0, az=0), CL("milo", "@five", az=15)])
# 13 zero to five
bb("My chest went from zero to five.", "school_front", {"kubo": KST},
   [F("kubo", "shock", 0), F("kubo", "happy", "@five"), D("kubo", "hop", "@five")],
   counters={"kubo": K((0, "$0"), ("@five", "$5", GREEN))}, props=STAND + [JAR(1)], life=[0, 0],
   shots=[CL("kubo", 0, az=0, punch="@five")])
# 14 school stopped
bb("The whole school stopped. Zero had a number.", "school_front", KIDS,
   [F("nora", "shock", 0), F("ben", "shock", 0), P("zoe", "hands_on_head", "@stopped", "shock"), F("tess", "shock", 0),
    P("theo", "hands_on_face", "@number", "shock")],
   life=[0, 0], shots=[G(list(KIDS)), M("zoe", "@zero", az=-15, punch="@number")])
# 15 line
bb("The next day, there was a line. Muddy cleats. Dirty skate shoes. Even the principal.", "school_front",
   dict(kubo=KST, nora=[2.0, -0.2, 0], ben=[5.8, 2.4, -20], tess=[9.0, 4.2, -25], principal=[12.2, 6.0, -30]),
   [D("nora", "sit", 0, on="stool", seated=True), D("kubo", "hold", 0, item="toothbrush"), D("kubo", "loop", 0, until="@principal", kind="scrub"), F("kubo", "happy", 0),
    F("ben", "grin", "@cleats"), F("tess", "sus", "@skate"), F("principal", "blank", "@principal"), D("principal", "wave", "@principal")],
   props=STAND + [SHOE, JAR(1), {"prop": "mud", "pos": [8, 1.5, 0]}, {"prop": "skateboard", "pos": [10.4, 2.6, 0], "yaw": 30}], life=[0, 0],
   shots=[G(["kubo", "nora", "ben", "tess", "principal"]), M("ben", "@cleats", az=-35), M("tess", "@dirty", az=-35), M("principal", "@even", az=-35, punch="@principal")])
# 16 numbers climb
bb("Forty. Ninety. One hundred eighty five.", "school_front", {"kubo": KST},
   [D("kubo", "hold", 0, item="toothbrush"), F("kubo", "happy", 0), F("kubo", "grin", "@ninety"), F("kubo", "smug", "@hundred")],
   counters={"kubo": K((0, "$5"), ("@forty", "$40", GREEN), ("@ninety", "$90", GREEN), ("@eighty", "$185", GREEN))},
   props=STAND + [JAR(2)], life=[0, 0],
   shots=[M("kubo", 0, az=0), CL("kubo", "@ninety", az=10, punch="@ninety"), CL("kubo", "@hundred", az=-10, punch="@eighty")])
# 17 gossip
bb("The gossip spread fast. Zero is getting rich.", "cafeteria", {"nora": [-4.2, 0.4, 25], "mia": [0, -0.6, 0], "ivy": [4.2, 0.4, -25]},
   [D("nora", "whisper", 0, to="mia") if False else F("nora", "sus", 0), P("mia", "hands_on_face", "@gossip", "shock"), F("ivy", "sus", "@zero"), D("ivy", "point", "@rich", xy=[0, 6])],
   life=[0, 0], shots=[G(["nora", "mia", "ivy"]), CL("mia", "@zero", az=0, punch="@rich")])
# 18 brick never came
bb("But Brick never came. His shoes got dirtier every day.", "school_front",
   {"brick": [6, 1.2, -20]},
   [P("brick", "arms_crossed", 0, "smug"), F("brick", "sus", "@shoes")],
   props=[{"prop": "mud", "pos": [6, 0.6, 0]}, {"prop": "puddle", "pos": [4, -1.5, 0]}], life=[0, 0],
   shots=[M("brick", 0, az=10), CL("brick", "@dirtier", az=-10)])
# 19 friday
bb("On Friday, I figured it out. Brick never bought anything. Not lunch. Not snacks. Nothing.", "cafeteria",
   {"kubo": [-4, 0.6, -10], "brick": [3.5, -0.4, 20], "lunchlady": [8.4, -3.6, 40]},
   [F("kubo", "sus", "@figured"), F("brick", "blank", "@lunch"), P("brick", "arms_crossed", "@not", "blank"), D("lunchlady", "hold", 0, item="tray"),
    P("lunchlady", "hold_forward", "@lunch", "happy"), P("brick", "shrug", "@snacks", "smug")],
   life=[0, 0],
   shots=[CL("kubo", 0, az=10), M(["brick", "lunchlady"], "@brick", az=-10), CL("brick", "@nothing", az=0, punch="@nothing")])
# 20 why
bb("Because if he spent one dollar, his number would go down. And everyone would see it.", "school_front",
   {"brick": [0, 0.4, 0]},
   [F("brick", "worried", 0), P("brick", "hands_on_face", "@down", "worried")],
   life=[0, 0], shots=[M("brick", 0, az=0), CL("brick", "@down", az=10, punch="@down"), M("brick", "@everyone", az=-10)])
# 21 afternoon
bb("That afternoon, when everyone was gone, Brick sat in my chair.", "school_front",
   dict(kubo=KST, brick=[10, 4.0, -40]),
   [F("kubo", "blank", 0), D("brick", "walk", "@gone", to=[3.6, 1.4]), D("brick", "sit", "@sat", on="stool"), F("brick", "sad", "@chair"), F("kubo", "shock", "@chair")],
   props=STAND + [JAR(3)], life=[0, 0],
   shots=[G(["kubo", "brick"]), CL("kubo", "@chair", az=10, punch="@chair")])
# 22 held out shoe
bb("He didn't say a word. He just held out his shoe.", "school_front", dict(kubo=KST, brick=[2.0, -0.2, 0]),
   [D("brick", "sit", 0, on="stool", seated=True), F("brick", "sad", 0), P("brick", "hold_forward", "@held", "sad"), F("kubo", "blank", "@shoe")],
   props=STAND + [SHOE, JAR(3)], life=[0, 0], shots=[CL("brick", 0, az=15), G(["kubo", "brick"], "@held", az=0)])
# 23 paid
bb("I cleaned it. He paid. And for the first time ever, his chest said four thousand nine hundred ninety five.", "school_front",
   dict(kubo=KST, brick=[2.0, -0.2, 0]),
   [D("brick", "sit", 0, on="stool", seated=True), D("kubo", "hold", 0, item="toothbrush"), D("kubo", "loop", 0, until="@paid", kind="scrub"), F("brick", "happy", "@paid"),
    F("brick", "shock", "@ninety")],
   counters={"brick": K((0, "$5,000"), ("@ninety", "$4,995", RED)), "kubo": K((0, "$185"), ("@paid", "$190", GREEN))},
   props=STAND + [SHOE, JAR(3)], life=[0, 0],
   shots=[G(["kubo", "brick"], 0, az=0), CL("brick", "@first", az=15), CL("brick", "@ninety", az=15, punch="@ninety")])
# 24 smiled
bb("He looked down at it. Then he smiled.", "school_front", {"brick": [0, 0.4, 0]},
   [F("brick", "blank", 0), F("brick", "happy", "@smiled")],
   counters={"brick": K((0, "$4,995"))}, life=[0, 0], shots=[CL("brick", 0, az=0), CL("brick", "@smiled", az=10)])
# 25 pin
bb("Turns out the richest kid in town had never bought anything.", "school_front", dict(kubo=KST, brick=[3.6, 0.4, -20]),
   [F("kubo", "smug", 0), F("brick", "happy", 0), P("kubo", "hips", "@richest", "smug")],
   counters={"kubo": K((0, "$190"))}, props=STAND + [JAR(3)], life=[0, 0],
   shots=[G(["kubo", "brick"]), CL("kubo", "@never", az=-10)])
# 26 question
bb("What would your chest say?", "school_front", {"kubo": [0, 0.4, 0]},
   [F("kubo", "smug", 0), D("kubo", "point", "@your", xy=[0, 8])], counters={"kubo": K((0, "$190"))}, life=[0, 0],
   shots=[CL("kubo", 0, az=0, punch="@chest")])

json.dump({"cast": cast, "beats": B}, open(sys.argv[1], "w"), indent=1)
print(len(B), "beats")
