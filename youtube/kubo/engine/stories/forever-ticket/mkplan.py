"""Forever Ticket: one unlimited first class ticket that cost the airline 21 million dollars."""
import json, re, sys  # noqa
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


def beat(text, set_, place, do, counters=None, accent=GREEN, icon="$", **kw):
    words = text.split()
    _cur["text"] = text
    b = dict(text=text, set=set_, place=place, do=do, life=[0, 0]); b.update(kw)
    if counters:
        b["counters"] = [dict(over=k, keys=v, ding=False, icon=icon, accent=accent) for k, v in counters.items()]
    B.append(_res(b, words))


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
W = lambda on, at=0, az=0, h="chest", **k: dict(at=at, on=on, size="wide", height=h, az=az, **k)  # noqa
HI = lambda on, at=0, az=0, **k: dict(at=at, on=on, size="medium", height="high", az=az, **k)  # noqa  cctv / crane
cast = {n: n for n in ["kubo", "milo", "nora", "zoe", "tess", "grandma", "gary", "theo", "mia", "ben", "teacher"]}
cast.update(boss="principal", agent="agent", pilot="pilot", brick="kai")
SCR = lambda on, at=0, **k: dict(dict(at=at, on=on, size=0.36, height="chest", el=15.0, az=0, move="push", amount=0.15), **k)  # noqa  boss under the wall screen
SEATED = lambda who, on, face="happy": D(who, "sit", 0, on=on, seated=True, face=face)  # noqa


def clouds(seed=1, n=9, speed=26.0, dur=5.0):
    """Clouds rushing past the plane (fly +x => clouds go -x), on both sides and below the wings."""
    import random
    r = random.Random(seed)
    out = []
    for i in range(n):
        x, side = -40 + i * 22 + r.uniform(-6, 6), (-1 if i % 3 else 1)
        y, z = side * (r.uniform(24, 60) if side < 0 else r.uniform(9, 13)), (r.uniform(-14, 6) if side < 0 else r.uniform(-16, -9))
        out.append({"prop": "cloud", "name": "cl%d_%d" % (seed, i), "pos": [x, y, z], "scale": r.uniform(1.0, 2.2) if side < 0 else 0.8,
                    "path": [[0, x, y, 0, z], [dur, x - speed * dur, y, 0, z]]})
    return out


# 0 hook: standing on a flying plane with the golden ticket
beat("I bought ONE plane ticket...", "plane_top", {"kubo": [0, 0, 0]},
     [D("kubo", "hold", -0.4, pre=True, item="gold_ticket"), F("kubo", "happy", 0)], props=clouds(1),
     shots=[LOW("kubo", 0, az=22, move="push"), dict(W("kubo", "@plane", az=48, h="high", move="orbit", amount=0.25), size=0.14)])
# 1 what it cost: the number is on the wall screen behind the boss
beat("and it cost the airline 21 million dollars.", "airline_office", {"boss": [0, 0.8, 0]},
     [P("boss", "hold_forward", 0, "worried"), P("boss", "hands_on_head", "@21", "shock")],
     props=[{"prop": "screen_21m", "pos": [0, -10.9, 5.6], "show": "@21"}],
     shots=[M("boss", 0, az=22), SCR("boss", "@21", size=0.33, move="hold", punch="@21")])
# 2 broke
beat("The airline needed cash.", "airline_office", {"boss": [0, -6.5, 0]},
     [SEATED("boss", "boss", "worried"), P("boss", "facepalm", "@needed", "sad")],
     shots=[W("boss", 0, az=-25, h="high", move="push")])
# 3 crazy ticket
beat("So they sold a crazy ticket.", "airline_office", {"boss": [0, 0.6, 0]},
     [D("boss", "hold", -0.4, pre=True, item="gold_ticket"), F("boss", "grin", 0)],
     shots=[LOW("boss", 0, az=25), CL("boss", "@crazy", az=15, punch="@crazy")])
# 4 terms (2D golden ticket in the edit)
beat("Pay once. Fly first class. Forever.", "plane_cabin", {"kubo": [-4.6, -2.8, 0]},
     [SEATED("kubo", "c1", "smug")], shots=[M("kubo", 0, az=30, move="push")])
# 5 pays
SIGN = {"prop": "sign_250k", "pos": [-10.8, -6.7, 3.5]}
beat("250 thousand dollars.", "airport_gate", {"kubo": [-6.6, -3.6, 130], "tess": [-14.7, -9.2, 0]},
     [F("tess", "happy", 0), P("tess", "point", 0, "happy"), F("kubo", "shock", 0)], props=[SIGN],
     shots=[LOW(SPOT(-10.8, -6.7), 0, az=-8, move="push"), G(["tess", "kubo"], "@dollars", az=12)])
# 6 everything
beat("I gave them everything I had.", "airport_gate", {"kubo": [-7.2, -1.8, 5], "tess": [-14.7, -9.2, 0]},
     [D("kubo", "hold", -0.4, pre=True, item="gold_ticket"), F("kubo", "sad", 0), P("tess", "both_arms_up", 0, "happy"), F("kubo", "happy", "@everything")], props=[SIGN],
     shots=[M("kubo", 0, az=24), CL("kubo", "@everything", az=20, punch="@everything")])
# 7 laughing
KIDS = {"kubo": [0, 2.2, 0], "milo": [-3.6, 0.6, -35], "nora": [3.6, 0.6, 35], "zoe": [-1.9, -2.6, -10], "theo": [1.9, -2.6, 10], "mia": [5.4, -2.2, 35], "brick": [-5.4, -2.2, -35]}
beat("Everybody laughed.", "airport_gate", KIDS,
     [D("kubo", "hold", -0.4, item="gold_ticket"), F("kubo", "sad", 0)]
     + [P(w, "point", -0.3 + 0.04 * i, "happy") for i, w in enumerate(["milo", "nora", "zoe", "theo", "mia", "brick"])],
     shots=[G(["kubo", "milo", "nora"], 0, move="push"), dict(TOP("kubo", "@laughed", amount=0.15), size=0.1)])
# 8 lil bro
beat("Lil bro bought a ticket to nowhere.", "airport_gate", {"milo": [-1.6, 1.8, -40], "kubo": [2.0, 0.6, 20]},
     [P("milo", "point", 0, "happy"), D("milo", "hop", "@bought"), D("kubo", "hold", -0.4, item="gold_ticket"), F("kubo", "sad", 0), F("kubo", "smug", "@nowhere")],
     shots=[CL("milo", 0, az=-10), CL("kubo", "@ticket", az=12, move="push")])
# 9 go
beat("So I started flying.", "airport_gate", {"kubo": [11, 3.4, 90]},
     [D("kubo", "run", 0, to=[-9, 3.4]), F("kubo", "happy", 0)],
     props=[{"prop": "suitcase_orange", "pos": [14.4, 3.4, 0], "path": [[0, 14.4, 3.4, 90, 0], [2.0, -5.6, 3.4, 90, 0]]}],
     shots=[LOW("kubo", 0, az=35, follow=True), M("kubo", "@flying", az=-45, follow=True)])
# 10-12 the world tour
beat("Monday, London.", "world_london", {"kubo": [0, 0.6, 0]},
     [P("kubo", "both_arms_up", 0, "happy")], shots=[LOW("kubo", 0, az=-12, move="push")])
beat("Tuesday, Tokyo.", "world_tokyo", {"kubo": [0, 0.6, 0]},
     [D("kubo", "jump", 0.05, dx=0, dy=0, height=3.0), F("kubo", "grin", 0)], shots=[LOW("kubo", 0, az=9, move="pull")])
beat("Wednesday, I flew to Canada...", "world_canada", {"kubo": [-1, -1.0, 0]},
     [D("kubo", "drop", 0.5, height=16), F("kubo", "happy", "@flew"), P("kubo", "flex_l", "@canada", "smug")],
     shots=[W(SPOT(-1, -1), 0, az=-18), LOW("kubo", "@canada", az=20)])
beat("for a sandwich.", "world_canada", {"kubo": [-1, -1.0, 0]},
     [D("kubo", "eat", 0, item="sandwich", until=1.2)], shots=[CL("kubo", 0, az=-15, punch="@sandwich")])
# 14 flights (2D map from "a thousand")
beat("A hundred flights. A thousand flights. TEN thousand flights.", "plane_cabin", {"kubo": [-4.6, -2.8, 0], "nora": [4.6, -9.8, 0]},
     [SEATED("kubo", "c1", "smug"), SEATED("nora", "c4", "neutral")],
     shots=[M("kubo", 0, az=42), HI("kubo", "@thousand", az=-20)])
# 15 free seats
beat("I gave free seats to strangers.", "plane_cabin",
     {"kubo": [-1.5, 1.4, 55], "grandma": [1.5, 1.4, -55], "gary": [-4.6, -9.8, 0], "zoe": [4.6, -9.8, 0], "ben": [-4.6, -16.8, 0], "mia": [4.6, -16.8, 0], "theo": [4.6, -2.8, 0]},
     [D("kubo", "give", 0, to="grandma", item="gold_ticket"), F("grandma", "shock", 0), F("grandma", "happy", "@seats"), F("kubo", "happy", 0),
      SEATED("gary", "c3"), SEATED("zoe", "c4"), SEATED("ben", "c5"), SEATED("mia", "c6"), SEATED("theo", "c2"),
      P("theo", "both_arms_up", "@strangers", "happy"), P("zoe", "both_arms_up", "@strangers", "happy"), P("gary", "both_arms_up", "@strangers", "happy")],
     shots=[M(["kubo", "grandma"], 0, az=0, world_az=True), W(["theo", "gary", "zoe"], "@strangers", az=0, h="high", world_az=True)])
# 16 pilots
beat("The pilots knew my name.", "plane_cabin", {"kubo": [-0.6, 4.0, 0], "pilot": [0.8, 9.0, 180]},
     [D("pilot", "wave", 0), F("pilot", "happy", 0), D("kubo", "wave", "@knew"), F("kubo", "happy", 0)],
     shots=[M("pilot", 0, az=-22), CL("kubo", "@knew", az=28)])
# 17 my house
BAGS = [{"prop": "suitcase_%s" % c, "name": "bag%d" % i, "pos": [28 + i * 4.0, -0.9 if i % 2 else -0.7, 1.5], "yaw": 8 * i,
         "path": [[0, 38.5 - i * 5.0, -5.4, 8 * i, 1.5], [3, 35.5 - i * 5.0, -5.4, 8 * i, 1.5]]} for i, c in enumerate(["blue", "pink", "green"])]
beat("The airport was basically my house.", "airport_gate", {"kubo": [33, -0.9, 0]},
     [D("kubo", "sleep", 0, x=33, y=-0.8, z=1.6, yaw=90, dur=0.01)], props=BAGS,
     shots=[dict(TOP("kubo", 0, amount=0.15), size=0.32), HI("kubo", "@basically", az=-30, world_az=True, move="push")])
# 18 counting
beat("But somebody at the airline was counting.", "airline_office", {"boss": [0, -6.5, 0], "agent": [-4.6, -7.6, -10]}, look="hall_night",
     do=[SEATED("boss", "boss", "sus"), P("agent", "whisper", "@airline", "sus")],
     shots=[W("boss", 0, az=0, h="high", move="push"), DUT("boss", "@airline", az=12, r=10)])
# 19 the bill (2D bars from "every")
beat("One million dollars. Every year. For 21 years. All from one ticket.", "airline_office", {"boss": [0, 0.8, 0]}, look="hall_night",
     do=[P("boss", "think", 0, "angry"), P("boss", "hands_on_head", "@all", "shock")],
     props=[{"prop": "screen_1m", "pos": [0, -10.9, 5.6], "hide": "@every"}, {"prop": "screen_21m", "pos": [0, -10.9, 5.6], "show": "@every"}],
     shots=[SCR("boss", 0), CL("boss", "@every", az=10), SCR("boss", "@all", move="pull")])
# 20 price
beat("They couldn't raise the price.", "airline_office", {"boss": [0, 0.6, 0], "agent": [-4.4, 1.4, -40], "teacher": [4.4, 1.4, 40]},
     [P("boss", "both_arms_up", 0, "angry"), P("agent", "shrug", "@raise", "worried"), P("teacher", "shrug", "@raise", "worried")],
     shots=[G(["boss", "agent", "teacher"], 0, az=-15), HI("boss", "@raise", az=30)])
# 21 already paid
beat("I already paid.", "plane_cabin", {"kubo": [-4.6, -2.8, 0]},
     [SEATED("kubo", "c1", "smug"), D("kubo", "hold", -0.4, item="gold_ticket")],
     shots=[CL("kubo", 0, az=14, punch="@paid")])
# 22 another way
beat("So they needed another way out.", "airline_office", {"boss": [1.4, 0.6, 50], "agent": [-1.8, 0.6, -50]}, look="hall_night",
     do=[P("boss", "whisper", 0, "sus"), F("agent", "smug", "@another"), D("agent", "nod", "@another")],
     shots=[LOW(["boss", "agent"], 0, az=0, world_az=True), DUT("agent", "@another", az=10, r=-10)])
# 23 watching
beat("They started watching me.", "airport_gate", {"kubo": [8, 3.4, 90], "agent": [9.5, -1.0, 20]},
     [D("kubo", "walk", 0, to=[1, 3.4]), F("kubo", "happy", 0), D("agent", "hold", 0, item="camera"), F("agent", "sus", 0)],
     shots=[CL("agent", 0, az=-12), HI("kubo", "@watching", az=-50, follow=True)])
# 24-26 cctv
beat("Every flight.", "plane_cabin", {"kubo": [-4.6, -2.8, 0], "gary": [4.6, -9.8, 0], "agent": [-4.6, -9.8, 0]},
     [SEATED("kubo", "c1", "happy"), SEATED("gary", "c4", "neutral"), SEATED("agent", "c3", "sus")],
     shots=[W("kubo", 0, az=25, h="high", move="hold")])
beat("Every seat.", "plane_cabin", {"kubo": [-4.6, -2.8, 0], "agent": [-4.6, -9.8, 0]},
     [SEATED("kubo", "c1", "worried"), SEATED("agent", "c3", "sus")],
     shots=[M("kubo", 0, az=-35, move="hold")])
beat("Every name.", "airport_gate", {"kubo": [-12, -3.6, 180], "tess": [-12, -9.7, 0]},
     [P("kubo", "hold_forward", 0, "worried"), F("tess", "sus", 0)],
     shots=[HI("tess", 0, az=-30, move="hold")])
# 27 the letter
beat("Then one day, at the airport, somebody handed me a letter.", "airport_gate", {"kubo": [10, 3.4, 90], "agent": [-3.4, 3.4, -90]},
     [D("kubo", "walk", 0, to=[0, 3.4]), F("kubo", "happy", 0), F("agent", "blank", 0),
      D("agent", "give", "@handed", to="kubo", item="letter"), F("kubo", "shock", "@letter")],
     shots=[LOW("kubo", 0, az=-45, follow=True), M("agent", "@airport", az=48), G(["kubo", "agent"], "@handed", az=-25), CL("kubo", "@letter", az=-42, punch="@letter")])
# 28 over
beat("My forever ticket... was over.", "airport_gate", {"kubo": [0, 1.0, 0]}, look="hall_night",
     do=[D("kubo", "hold", -0.4, pre=True, item="gold_ticket", until="@was"), F("kubo", "sad", 0), P("kubo", "hands_on_face", "@over", "cry")],
     shots=[M("kubo", 0, az=22, move="push"), dict(TOP("kubo", "@was", az=20, amount=0.15), size=0.13)])
# 29 rules
beat("They said I broke the rules.", "airport_gate", {"kubo": [2.6, 0.8, 50], "agent": [-2.6, 0.8, -50]},
     [P("agent", "point", 0, "angry"), P("kubo", "shrug", "@broke", "shock")],
     shots=[CL("agent", 0, az=45), M("kubo", "@broke", az=-42)])
# 30 three million
S3 = {"prop": "sign_3m", "pos": [-10.8, -6.7, 3.5]}
beat("And the last time they sold that ticket? It was THREE million dollars.", "airport_gate", {"boss": [-14.7, -9.2, 0]},
     [D("boss", "hold", -0.4, item="gold_ticket"), F("boss", "grin", 0), P("boss", "point", "@three", "smug")],
     props=[dict(SIGN, hide="@three"), dict(S3, show="@three")],
     shots=[M("boss", 0, az=16, move="push"), W(SPOT(-12.4, -7.4), "@sold", az=25, h="high"), LOW(SPOT(-10.8, -6.7), "@three", az=-6, punch="@three")])
# 31 how many
beat("Guess how many people bought it?", "airport_gate", {"boss": [-14.7, -9.2, 0]},
     [P("boss", "wave", 0, "happy"), F("boss", "worried", "@people")], props=[S3],
     shots=[dict(HI("boss", 0, az=35, move="pull"), size=0.25)])
# 32 zero
beat("Zero.", "airport_gate", {"boss": [-14.7, -9.2, 0]}, [P("boss", "facepalm", 0, "sad")],
     props=[{"prop": "sign_sold0", "pos": [-10.8, -6.7, 3.5]}],
     shots=[CL(SPOT(-11.4, -6.7), 0, az=4, punch=0)])
# 33 real
beat("A real man actually did this.", "airport_gate", {"kubo": [2, -8.6, 180]},
     [F("kubo", "smug", 0)], shots=[M("kubo", 0, az=165, move="push"), CL("kubo", "@actually", az=48)])
# 34 loop
beat("And it all started when...", "plane_top", {"kubo": [0, 0, 0]},
     [D("kubo", "hold", -0.4, pre=True, item="gold_ticket"), F("kubo", "happy", 0)], props=clouds(2),
     shots=[dict(W("kubo", 0, az=48, h="high", move="push", amount=0.4), size=0.14), LOW("kubo", "@started", az=22, move="push")])

json.dump({"cast": cast, "beats": B}, open(sys.argv[1], "w"), indent=1)
print(len(B), "beats")
