"""Cobra Effect: the town pays for dead cobras and ends up with more cobras."""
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
TOP = lambda on, at=0, az=0, **k: dict(at=at, on=on, size="wide", height="top", az=az, move="orbit", **k)  # noqa  overhead
LOW = lambda on, at=0, az=0, **k: dict(at=at, on=on, size="medium", height="ground", az=az, **k)  # noqa  snake's-eye
DUT = lambda on, at=0, az=0, r=12, **k: dict(at=at, on=on, size="close", height="chest", az=az, roll=r * 0.03, move="hold", **k)  # noqa dutch
ORB = lambda on, at=0, az=0, **k: dict(at=at, on=on, size="medium", height="chest", az=az, move="orbit", amount=0.5, **k)  # noqa
SPOT = lambda x, y: {"x": x, "y": y}  # noqa
D = lambda who, do, at, **k: dict(who=who, do=do, at=at, **k)  # noqa
P = lambda who, pose, at, face=None: dict(who=who, do="pose", pose=pose, at=at, **({"face": face} if face else {}))  # noqa
F = lambda who, face, at=0: dict(who=who, do="face", face=face, at=at)  # noqa
K = lambda *keys: [list(k) for k in keys]  # noqa
_n = [0]


def snk(x, y, yaw=0, style="cobra", scale=0.62, walk=None, show=None, hide=None, speed=3.2):
    _n[0] += 1
    d = {"id": "c%d" % _n[0], "style": style, "scale": scale, "at": [x, y, yaw], "speed": speed}
    if walk:
        d["walk"] = walk
    if show is not None:
        d["show"] = show
    if hide is not None:
        d["hide"] = hide
    return d


def swarm(n, x0, x1, y0, y1, style="cobra:flat", seed=1, avoid=(), drift=0.0, **kw):
    """n snakes scattered in a box, never within 3 studs of `avoid` points; drift > 0 makes them slither +y."""
    import random
    r = random.Random(seed)
    out, tries = [], 0
    while len(out) < n and tries < 2000:
        tries += 1
        x, y = r.uniform(x0, x1), r.uniform(y0, y1)
        if any((x - ax) ** 2 + (y - ay) ** 2 < 9 for ax, ay in avoid) or any((x - o["at"][0]) ** 2 + (y - o["at"][1]) ** 2 < 4 for o in out):
            continue
        k = dict(kw)
        if drift:
            k["walk"] = [[0, x + r.uniform(-1, 1), y + drift]]
        out.append(snk(x, y, r.uniform(-40, 40), style=style, **k))
    return out


def beat(text, set_, place, do, cobras=(), counters=None, **kw):
    words = text.split()
    _cur["text"] = text
    b = dict(text=text, set=set_, place=place, do=do, life=[0, 0]); b.update(kw)
    if cobras:
        b["turkeys"] = list(cobras)
    if counters:
        b["counters"] = [dict(over=k, keys=v, ding=False, icon="$", accent=GREEN) for k, v in counters.items()]
    B.append(_res(b, words))


cast = {n: n for n in ["kubo", "mayor", "milo", "nora", "ben", "zoe", "tess", "theo", "mia", "ivy", "lunchlady", "teacher"]}
cast["brick"] = "kai"

# 0 hook: paid to kill snakes ... MORE snakes
beat("This town paid people to kill snakes... and ended up with MORE snakes.", "school_front",
     {"kubo": [0, 0.4, 0], "mayor": [-5, 1.6, 20], "ben": [5, 1.4, -20]},
     [P("mayor", "hold_forward", 0, "happy"), D("ben", "hop", 0), D("kubo", "hop", 0.1), F("kubo", "happy", 0),
      P("kubo", "hands_on_head", "@more", "shock"), P("ben", "cover", "@more", "shock"), P("mayor", "hands_on_face", "@more", "shock")],
     cobras=[snk(-1.5, 2.2, 160, "cobra:dead"), snk(2, 2.4, 200, "cobra:dead")]
     + [snk(-2.7 + 1.8 * k, 4.6 + (k % 2) * 0.8, 0, "cobra:flat", walk=[[0, -2.7 + 1.8 * k, 10]], speed=3.6) for k in range(4)]
     + swarm(8, -9, 9, 1.5, 6, show="@more", seed=3, avoid=[(0, 0.4), (-5, 1.6), (5, 1.4), (-1.5, 2.2), (2, 2.4)]),
     shots=[LOW(SPOT(0, 3.0), 0, az=0), TOP(["kubo", "mayor", "ben"], "@ended"), CL("kubo", "@more", punch="@more")])
# 1 here's how
beat("Here's how.", "school_front", {"kubo": [0, 0.4, 0]},
     [P("kubo", "point", 0, "smug")], shots=[DUT("kubo", 0, r=-10, punch="@how")])
# 2 cobra problem
beat("Our town had a cobra problem.", "school_front", {"nora": [-4, 1.5, 0], "theo": [4, 1.0, 0]},
     [P("nora", "hands_on_face", "@cobra", "shock"), P("theo", "cover", "@cobra", "shock")],
     cobras=[snk(-0.5, 3.0, 10), snk(2.5, 3.6, -30), snk(-7, 5, -90, "cobra:flat", walk=[[0, 7, 5]])],
     shots=[TOP(["nora", "theo"], 0), LOW(SPOT(-0.5, 3.0), "@cobra", az=-20)])
# 3 market
beat("Cobras in the market.", "cafeteria", {"lunchlady": [0, -0.6, 0]},
     [D("lunchlady", "hold", 0, item="tray"), P("lunchlady", "hands_on_head", "@market", "shock")],
     cobras=[snk(-2.2, 2.2, 20), snk(3, 2.8, -90, "cobra:flat", walk=[[0, -4, 3.2]])],
     shots=[LOW(SPOT(-2.2, 2.2), 0, az=15), CL("lunchlady", "@market", az=-10, punch="@market")])
# 4 classroom (school hall)
beat("Cobras in the classroom.", "school_hall", {"teacher": [-0.5, 0.4, 0], "mia": [4.5, 1.8, -20]},
     [P("teacher", "both_arms_up", "@classroom", "shock"), P("mia", "duck", "@classroom", "shock")],
     cobras=[snk(-3.4, 2.8, 30), snk(1.8, 3.6, -20, scale=0.5)],
     shots=[G(["teacher", "mia"], 0), DUT("teacher", "@classroom", r=14)])
# 5 shoe
beat("Cobras in your shoe.", "bedroom", {"kubo": [1.6, 0, -20]},
     [D("kubo", "pose", 0, pose="hold_forward", face="blank"), F("kubo", "shock", "@shoe"), P("kubo", "hands_on_head", "@shoe", "shock")],
     cobras=[snk(-0.8, 1.6, 20, scale=0.4, show="@shoe")],
     props=[{"prop": "sneaker_muddy", "pos": [-0.8, 1.6, 0], "yaw": 30}],
     shots=[LOW(SPOT(-0.8, 1.6), 0, az=10), CL("kubo", "@shoe", punch="@shoe")])
# 6 genius idea
beat("So the mayor had a genius idea.", "school_front", {"mayor": [0, 0.4, 0]},
     [P("mayor", "think", 0, "sus"), P("mayor", "point", "@genius", "grin")],
     shots=[ORB("mayor", 0, az=-30), CL("mayor", "@genius", az=10, punch="@idea")])
# 7 bring me a dead cobra ($5 poster is a 2D cutaway in the edit)
beat("Bring me a dead cobra, I pay you five dollars.", "school_front", {"mayor": [0, 0.4, 0], "kubo": [4.5, 2.6, -40]},
     [P("mayor", "hold_forward", "@bring", "smug"), F("kubo", "shock", "@five")],
     cobras=[snk(-1.2, 3.2, 160, "cobra:dead")],
     shots=[M("mayor", 0, az=15), LOW(SPOT(-1.2, 3.2), "@dead", az=-25), CL("kubo", "@five", az=-10)])
# 8 day one
beat("Day one? I caught three. Fifteen dollars. Easy money.", "park", {"kubo": [0, 0.4, 0]},
     [F("kubo", "happy", 0), P("kubo", "flex_r", "@easy", "grin")],
     cobras=[snk(-1.8, 2.2, 160, "cobra:dead", show="@caught"), snk(0.2, 2.6, 190, "cobra:dead", show="@caught+0.2"),
             snk(2.0, 2.1, 220, "cobra:dead", show="@three")],
     counters={"kubo": K((0, "$0"), ("@fifteen", "$15", GREEN))},
     shots=[M("kubo", 0, az=20), LOW(SPOT(0.2, 2.6), "@caught", az=-15), CL("kubo", "@fifteen", az=-10, punch="@fifteen"), LOW("kubo", "@easy", az=25)])
# 9 week one: whole town hunting, snakes disappearing
HUNT = {"ben": [-5, -7, 0], "zoe": [-2, -8, 0], "theo": [2, -7.5, 0], "nora": [6, -8, 0]}
beat("Week one? The whole town was hunting. The snakes started disappearing.", "park", HUNT,
     [D("ben", "run", 0, to=[-6, 0]), D("zoe", "run", 0.1, to=[-1.5, -0.5]), D("theo", "run", 0.05, to=[2, 0]),
      D("nora", "run", 0.15, to=[6, -0.5]), F("ben", "angry", "@snakes"), F("zoe", "angry", 0), F("theo", "angry", 0), F("nora", "grin", 0)],
     cobras=[snk(-4, 3, 0, "cobra:flat", walk=[[0, -4.5, 12]], speed=4, hide="@disappearing"),
             snk(0, 3.5, 0, "cobra:flat", walk=[[0, 0.5, 12]], speed=4, hide="@started"),
             snk(4, 3, 0, "cobra:flat", walk=[[0, 4.5, 12]], speed=4, hide="@snakes"),
             snk(8, 4, 0, "cobra:flat", walk=[[0, 8, 12]], speed=4, hide="@disappearing+0.4")],
     shots=[G(list(HUNT), 0, az=0), TOP(list(HUNT), "@hunting", az=0), LOW(SPOT(0, 3.5), "@snakes", az=180)])
# 10 mayor proud
beat("The mayor was so proud of himself.", "school_front", {"mayor": [0, 0.4, 0]},
     [P("mayor", "hips", 0, "smug"), P("mayor", "flex_l", "@proud", "grin")],
     shots=[ORB("mayor", 0, az=25), LOW("mayor", "@proud", az=-15)])
# 11 payments up
PILE = [snk(-2.4 + (k % 4) * 1.6, 3.2 + (k // 4) * 0.9, 180 + (k * 37) % 90 - 45, "cobra:dead", scale=0.55,
            show="@%s" % ["going", "hundred", "five", "thousand"][min(3, k // 3)]) for k in range(12)]
beat("But then... the payments kept going up. A hundred dead cobras a day. Then five hundred. Then a thousand.", "school_front",
     {"mayor": [0, 0.4, 0], "milo": [4.8, 0.6, -30]},
     [P("mayor", "hold_forward", 0, "happy"), F("mayor", "blank", "@hundred"), F("mayor", "worried", "@five"),
      P("mayor", "hands_on_face", "@thousand", "shock"), D("milo", "hold", 0, item="tray")],
     cobras=PILE,
     shots=[M("mayor", 0, az=10), TOP("mayor", "@hundred"), LOW(SPOT(0, 4), "@five", az=20), CL("mayor", "@thousand", punch="@thousand")])
# 12 wait ... where
beat("Wait. If the snakes are gone... where are all these dead cobras coming from?", "school_front", {"kubo": [0, 0.4, 0]},
     [P("kubo", "think", 0, "sus"), F("kubo", "sus", "@where"), P("kubo", "shrug", "@coming", "sus")],
     cobras=[snk(-1.8, 3.2, 160, "cobra:dead"), snk(1.6, 3.4, 220, "cobra:dead")],
     shots=[DUT("kubo", 0, r=14, punch="@wait"), M("kubo", "@where", az=-25, move="push", amount=0.5)])
# 13 brick's farm
FARM = [snk(-6 + (k % 5) * 3.0, 3.2 + (k // 5) * 2.6, (k * 53) % 120 - 60, "cobra") for k in range(10)]
beat("Brick. Lil bro opened a cobra farm. In his backyard.", "park", {"brick": [0, 1, 0]},
     [P("brick", "hips", 0, "smug"), P("brick", "both_arms_up", "@farm", "grin")],
     cobras=FARM, shots=[DUT("brick", 0, r=-14, punch="@brick"), TOP("brick", "@lil"), G("brick", "@backyard", az=-30)])
# 14 breed / cash / repeat / glitch
beat("Breed them, cash them in, repeat. Infinite money glitch.", "park", {"brick": [0, 1, 0]},
     [P("brick", "hold_forward", "@cash", "grin"), P("brick", "flex_r", "@infinite", "smug")],
     cobras=FARM[:5] + [snk(-1.8, 3.4, 160, "cobra:dead")],
     counters={"brick": K((0, "$5,000"), ("@cash", "$12,000", GREEN), ("@repeat", "$31,000", GREEN), ("@glitch", "$99,999", GREEN))},
     shots=[LOW(SPOT(-3, 3.2), 0, az=10), M("brick", "@cash", az=20), CL("brick", "@infinite", az=-10, punch="@glitch")])
# 15 not the only one
SIDE = {"ben": [-5, 1, 15], "zoe": [0, 2.0, 0], "theo": [5, 1, -15]}
beat("And he wasn't the only one. Half the town was farming snakes.", "park", SIDE,
     [P("ben", "hips", 0, "smug"), P("zoe", "flex_l", "@half", "grin"), P("theo", "point", "@farming", "smug")],
     cobras=[snk(x + dx, y + 2.2 + dy, 0, "cobra", scale=0.5) for (x, y, _) in SIDE.values() for dx, dy in ((-1.3, 0), (1.3, 0.4))],
     shots=[ORB(list(SIDE), 0, az=0), TOP(list(SIDE), "@half")])
# 16 mayor found out, cancelled, instantly
beat("The mayor found out. And he cancelled the reward. Instantly.", "school_front", {"mayor": [0, 0.4, 0]},
     [F("mayor", "shock", 0), P("mayor", "point", "@cancelled", "angry"), P("mayor", "arms_crossed", "@instantly", "angry")],
     shots=[CL("mayor", 0, az=20, punch="@out"), M("mayor", "@cancelled", az=-20), DUT("mayor", "@instantly", r=-16, punch="@instantly")])
# 17 worth zero
beat("Now every farmer had a backyard full of cobras... worth zero dollars.", "park", {"brick": [0, 1, 0]},
     [F("brick", "blank", 0), P("brick", "facepalm", "@worth", "sad")],
     cobras=FARM, counters={"brick": K((0, "$99,999"), ("@zero", "$0", RED))},
     shots=[G("brick", 0, az=20), LOW(SPOT(-3, 3.2), "@full", az=-10), CL("brick", "@zero", punch="@zero")])
# 18 what did they do
beat("So what did they do?", "park", {"brick": [-1.5, 1, 20], "ben": [2, 1.2, -20]},
     [F("brick", "sus", 0), F("ben", "sus", 0), D("brick", "look", "@do", turn=40)],
     shots=[DUT(["brick", "ben"], 0, r=10)])
# 19 let them go
GO = [snk(-9 + (k % 6) * 3.2, -4 - (k // 6) * 2.5, 0, "cobra:flat", speed=4.5,
          walk=[["@go", -9 + (k % 6) * 3.2 + (k * 7 % 5 - 2), 12]]) for k in range(12)]
beat("They let them go. All of them.", "school_front", {"nora": [-5, -10, 0], "theo": [5, -10.5, 0]},
     [P("nora", "both_arms_up", "@all", "shock"), P("theo", "hands_on_head", "@all", "shock")],
     cobras=GO, shots=[LOW(SPOT(0, 2), 0, az=0), TOP(["nora", "theo"], "@all")])
# 20 more than ever
EVER = swarm(14, -9, 9, 1.4, 7, seed=7, avoid=[(0, 0.4), (-4.5, 1.6), (-1.6, 3.0), (2.2, 3.2)])
beat("The plan to get rid of cobras gave our town more cobras than ever.", "school_front",
     {"mayor": [0, 0.4, 0], "kubo": [-4.5, 1.6, 25]},
     [P("mayor", "facepalm", "@gave", "sad"), P("kubo", "hands_on_head", "@more", "shock")],
     cobras=EVER + [snk(-1.6, 3.0, 160, "cobra"), snk(2.2, 3.2, -160, "cobra")],
     shots=[TOP(["mayor", "kubo"], 0), G(["mayor", "kubo"], "@more", az=-20), CL("mayor", "@ever", punch="@ever")])
# 21 economists name (2D card in edit)
beat("Economists have a name for this. The Cobra Effect.", "school_front", {"kubo": [0, 0.4, 0]},
     [P("kubo", "point", 0, "smug"), F("kubo", "grin", "@effect")],
     cobras=[snk(3.2, 2.6, -30, "cobra", scale=0.7)],
     shots=[ORB(["kubo"], 0, az=-20), LOW("kubo", "@cobra", az=20)])
# 22 still in my shoe (loops to the start)
beat("And me? I'm still finding them in my shoe.", "bedroom", {"kubo": [1.6, 0, -20]},
     [P("kubo", "shrug", 0, "smug"), P("kubo", "hold_forward", "@finding", "blank"), P("kubo", "hands_on_head", "@shoe", "shock")],
     cobras=[snk(-0.8, 1.6, 20, scale=0.4, show="@shoe")],
     props=[{"prop": "sneaker_muddy", "pos": [-0.8, 1.6, 0], "yaw": 30}],
     shots=[CL("kubo", 0, az=-15), LOW(SPOT(-0.8, 1.6), "@shoe", az=10, punch="@shoe")])

json.dump({"cast": cast, "beats": B}, open(sys.argv[1], "w"), indent=1)
print(len(B), "beats")
