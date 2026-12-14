"""Gossip Gray: when someone talks behind your back, a piece of your hair turns gray. Kubo is bald.
Dex has perfect black hair (a wig); Nora is all gray because she told the truth about him."""
import json
import re
import sys

B = []
_cur = {"text": ""}


def W(word, k=0, off=0.0):
    """'wN' of the k-th occurrence of word in the current beat text (+ offset seconds)."""
    ws = [re.sub(r"[^a-z']", "", x.lower()) for x in _cur["text"].split()]
    hits = [i for i, x in enumerate(ws) if x == word.lower()]
    i = hits[k]
    if off:
        return "w%d%+.2f" % (i, off)
    return "w%d" % i


def T(text):
    _cur["text"] = text
    return text


def beat(text, set_, place, do, **kw):
    assert text == _cur["text"]
    b = dict(text=text, set=set_, place=place, do=do)
    b.setdefault("life", [0, 0])
    b.update(kw)
    b.setdefault("life", [0, 0])
    B.append(b)


cast = {"kubo": "kubo", "milo": "milo", "dex": "kai", "dexhat": "kai_hat", "nora": "nora", "ben": "ben",
        "holly": "tess", "teacher": "rosa", "mom": "mom", "dad": "dad", "principal": "principal",
        "zoe": "zoe", "ivy": "ivy", "skye": "skye", "theo": "theo", "jax": "jax", "lily": "lily", "mia": "mia",
        "remy": "remy"}

# everybody in town carries some gray: the crowd's receipts (Kubo: bald, Dex: perfect until the wig flies)
CROWD_G = {"zoe": 0.35, "ivy": 0.2, "skye": 0.45, "theo": 0.12, "jax": 0.6, "lily": 0.3, "mia": 0.18, "remy": 0.4,
           "milo": 0.15, "ben": 0.25, "holly": 0.5, "nora": 1.0, "teacher": 0.1, "mom": 0.3, "dad": 0.2,
           "principal": 0.5}


def G(*names, **over):
    g = {n: CROWD_G[n] for n in names if n in CROWD_G}
    g.update(over)
    return g


def L(x, y, tx, ty):
    """[x, y, yaw] facing the point (tx, ty): yaw 0 faces +y, 90 faces -x."""
    import math
    return [x, y, round(math.degrees(math.atan2(-(tx - x), ty - y)), 1)]


def sh(at, on, size="medium", height="chest", az=0, world=False, **kw):
    s = dict(at=at, on=on, size=size, height=height, az=az)
    if world:
        s["world_az"] = True
    s.update(kw)
    return s


# ================================================================== 0-3 the rule, Kubo, receipts
T("In this town, every time someone talks behind your back, a piece of your hair turns gray.")
beat(_cur["text"], "school_hall",
     {"zoe": [-0.6, -1.6, 0], "ivy": L(-4.2, 1.6, -7.0, 5.0), "skye": L(-7.6, 1.0, -4.0, 5.0), "theo": L(4.4, 2.0, 0.6, 1.6)},
     [{"who": "zoe", "do": "walk", "to": [0.6, 1.8], "at": 0},
      {"who": "ivy", "do": "pose", "pose": "whisper", "face": "grin", "at": W("talks")},
      {"who": "skye", "do": "pose", "pose": "hands_on_face", "face": "smug", "at": W("back", off=0.1)},
      {"who": "zoe", "do": "face", "face": "shock", "at": W("gray", off=0.1)},
      {"who": "zoe", "do": "pose", "pose": "hands_on_head", "at": W("gray", off=0.15)},
      {"who": "theo", "do": "point", "xy": [0.6, 1.6], "at": W("gray", off=0.2)},
      {"who": "theo", "do": "face", "face": "grin", "at": W("gray", off=0.2)}],
     grays=G("ivy", "skye", "theo", zoe=[[0, 0.0], [W("hair"), 0.55, 0.5]]),
     sfx=[["whoosh", W("gray"), 0.4]], life=[2, 0],
     shots=[sh("w0", ["zoe", "ivy", "skye"], "group", az=0, world=True),
            sh(W("piece"), "zoe", "medium", az=-10, punch=W("gray"))])
T("And I'm the only kid who's bald.")
beat(_cur["text"], "school_hall",
     {"kubo": [-5.0, 0.6, -90], "ivy": L(3.2, -3.4, 0.0, 0.6), "skye": L(6.2, -3.0, 0.0, 0.6)},
     [{"who": "kubo", "do": "walk", "to": [0.0, 0.6], "at": 0},
      {"who": "kubo", "do": "turn", "yaw": 0, "at": W("kid")},
      {"who": "kubo", "do": "face", "face": "smug", "at": W("kid")},
      {"who": "kubo", "do": "pose", "pose": "headscrub", "at": W("bald", off=-0.1)},
      {"who": "ivy", "do": "face", "face": "sus", "at": W("only")}],
     grays=G("ivy", "skye"), sfx=[["ui_confirm", W("bald"), 0.6]],
     shots=[sh("w0", "kubo", "medium", az=-30, follow=True),
            sh(W("bald", off=-0.15), "kubo", "close", az=10, punch=W("bald"))])
T("So nobody knows what people say about me. Not even me.")
beat(_cur["text"], "school_hall",
     {"kubo": [3.0, 1.2, 0], "jax": L(-3.4, -2.2, 3.0, 1.2), "lily": L(0.2, -3.6, 3.0, 1.2)},
     [{"who": "jax", "do": "pose", "pose": "whisper", "face": "grin", "at": "w1"},
      {"who": "lily", "do": "pose", "pose": "hands_on_face", "face": "smug", "at": "w3"},
      {"who": "kubo", "do": "face", "face": "happy", "at": 0},
      {"who": "kubo", "do": "look", "turn": 160, "at": W("not")},
      {"who": "kubo", "do": "pose", "pose": "shrug", "face": "sus", "at": W("even")}],
     grays=G("jax", "lily"),
     shots=[sh("w0", ["kubo", "jax", "lily"], "group", az=0, world=True),
            sh(W("not"), "kubo", "medium", az=20)])
T("Everyone else? Walking receipts.")
WALK = [("zoe", -7.5, 4.6, 16, 4.6), ("ivy", -12.5, 4.6, 11, 4.6), ("jax", 6.5, 1.2, -16, 1.2), ("remy", 11.5, 1.2, -11, 1.2),
        ("lily", -9.0, -2.4, 14, -2.4), ("theo", 8.0, -6.2, -15, -6.2)]
beat(_cur["text"], "school_hall",
     {n: [x0, y0, -90 if x1 > x0 else 90] for n, x0, y0, x1, y1 in WALK},
     [{"who": n, "do": "walk", "to": [x1, y1], "at": 0.05 * i} for i, (n, x0, y0, x1, y1) in enumerate(WALK)],
     grays=G("zoe", "theo", "ivy", "jax", "lily", "remy"), life=[0, 0],
     shots=[sh("w0", {"x": 0.0, "y": 0.0}, "wide", "chest", az=0, world=True)])

# ================================================================== 4-7 examples
T("Ben forgot his mom's birthday. One gray strip. By lunch.")
beat(_cur["text"], "dining_room",
     {"ben": [2.0, -1.0, 40], "mom": [-2.0, -0.6, -40]},
     [{"who": "mom", "do": "pose", "pose": "arms_crossed", "face": "angry", "at": 0},
      {"who": "ben", "do": "face", "face": "grin", "at": 0},
      {"who": "ben", "do": "face", "face": "worried", "at": W("birthday")},
      {"who": "ben", "do": "pose", "pose": "hands_on_head", "at": W("strip")},
      {"who": "ben", "do": "face", "face": "shock", "at": W("strip")}],
     grays=G("mom", ben=[[0, 0.0], [W("gray"), 0.3, 0.4]]), gray_strip=["ben"],
     sfx=[["whoosh", W("gray"), 0.4]],
     shots=[sh("w0", ["ben", "mom"], "group", az=0, world=True),
            sh(W("one"), "ben", "close", az=-15, punch=W("strip"))])
T("Holly cheated at dodgeball. Half gray. The whole team knew.")
beat(_cur["text"], "park",
     {"holly": [0.6, 1.4, 0], "jax": L(-4.2, -2.4, 0.6, 1.4), "mia": L(-0.8, -4.2, 0.6, 1.4), "remy": L(4.2, -2.6, 0.6, 1.4)},
     [      {"who": "holly", "do": "face", "face": "smug", "at": 0},
      {"who": "holly", "do": "face", "face": "shock", "at": W("half", off=0.2)},
      {"who": "jax", "do": "pose", "pose": "whisper", "face": "angry", "at": "w1"},
      {"who": "mia", "do": "pose", "pose": "arms_crossed", "face": "sus", "at": "w2"},
      {"who": "remy", "do": "pose", "pose": "whisper_l", "face": "angry", "at": W("whole")}],
     grays=G("jax", "mia", "remy", holly=[[0, 0.0], [W("half"), 0.5, 0.5]]),
     sfx=[["whoosh", W("half"), 0.4]], props=[{"prop": "soccer_ball", "pos": [1.9, 2.4, 0], "name": "dodgeball"}],
     shots=[sh("w0", "holly", "medium", az=-15),
            sh(W("whole"), ["holly", "jax", "mia", "remy"], "group", "high", az=-10, world=True)])
T("Teachers check your hair before they trust you.")
beat(_cur["text"], "school_hall",
     {"teacher": L(-2.2, 0.0, 0.0, 4.0), "theo": L(1.6, 0.6, 0.0, 4.0)},
     [{"who": "teacher", "do": "pose", "pose": "duck", "face": "sus", "at": "w1"},
      {"who": "theo", "do": "face", "face": "worried", "at": "w2"},
      {"who": "teacher", "do": "pose", "pose": "rest", "at": W("trust")},
      {"who": "teacher", "do": "nod", "at": W("trust")},
      {"who": "teacher", "do": "face", "face": "happy", "at": W("trust")},
      {"who": "theo", "do": "face", "face": "happy", "at": W("you")}],
     grays=G("teacher", "theo"), sizes={"teacher": 1.25},
     shots=[sh("w0", ["teacher", "theo"], "group", az=10, world=True),
            sh(W("hair"), "theo", "close", az=-30)])
T("Parents check it before you date their kid.")
beat(_cur["text"], "driveway",
     {"jax": [0.0, 0.0, 0], "dad": [3.6, 0.6, 90], "skye": [-3.6, 0.2, -15]},
     [{"who": "dad", "do": "pose", "pose": "duck", "face": "sus", "at": "w1"},
      {"who": "jax", "do": "face", "face": "grin", "at": 0},
      {"who": "jax", "do": "face", "face": "worried", "at": W("date")},
      {"who": "dad", "do": "pose", "pose": "arms_crossed", "face": "angry", "at": W("their")},
      {"who": "skye", "do": "pose", "pose": "facepalm", "at": W("kid")}],
     grays=G("dad", "skye", "jax"), sizes={"dad": 1.2},
     shots=[sh("w0", ["dad", "jax", "skye"], "group", az=0, world=True),
            sh(W("their"), "dad", "medium", "ground", az=-35)])

# ================================================================== 8-11 Dex
T("And then there's Dex.")
HALLWAY_FANS = {"ivy": [-5.0, -3.8, 20], "lily": [-1.2, -4.2, 0], "mia": [3.0, -3.8, -20], "zoe": [6.8, -3.6, -35]}
beat(_cur["text"], "school_hall",
     dict({"dex": [-12.0, 0.8, -90]}, **HALLWAY_FANS),
     [{"who": "dex", "do": "walk", "to": [-2.0, 0.8], "at": 0},
      {"who": "dex", "do": "face", "face": "smug", "at": 0},
      {"who": "ivy", "do": "pose", "pose": "hands_on_face", "face": "love", "at": W("dex")}],
     grays=G("ivy", "lily", "mia", "zoe", dex=0.0), life=[2, 0],
     shots=[sh("w0", "dex", "medium", "ground", az=-50, world=True, follow=True)])
T("Most popular kid in school. Perfect black hair. Not one gray strand. Ever.")
beat(_cur["text"], "school_hall",
     dict({"dex": [0.4, -1.8, 0]}, **HALLWAY_FANS),
     [{"who": "dex", "do": "walk", "to": [0.4, 1.4], "at": 0},
      {"who": "dex", "do": "pose", "pose": "headscrub", "face": "smug", "at": W("black")},
      {"who": "dex", "do": "pose", "pose": "flex_r", "at": W("ever")},
      {"who": "lily", "do": "wave", "at": "w1"},
      {"who": "mia", "do": "pose", "pose": "hands_on_face", "face": "love", "at": "w2"},
      {"who": "zoe", "do": "face", "face": "happy", "at": "w2"}],
     grays=G("ivy", "lily", "mia", "zoe", dex=0.0), sfx=[["ui_confirm", W("hair"), 0.6]],
     shots=[sh("w0", ["dex", "lily", "mia"], "group", "high", az=0, world=True),
            sh(W("perfect"), "dex", "close", az=12, world=True),
            sh(W("not"), "dex", "medium", az=-12, world=True, punch=W("ever"))])
T("Everybody said he was the nicest kid alive.")
beat(_cur["text"], "school_hall",
     {"dex": [0.0, 0.8, -20], "teacher": L(-4.8, 2.0, 0.0, 3.5), "theo": L(3.6, 0.2, 0.0, 3.5), "remy": L(6.2, 3.0, 0.0, 3.5)},
     [{"who": "dex", "do": "wave", "at": 0},
      {"who": "dex", "do": "face", "face": "happy", "at": 0},
      {"who": "teacher", "do": "face", "face": "happy", "at": "w1"},
      {"who": "teacher", "do": "pose", "pose": "hands_on_face", "at": W("nicest")},
      {"who": "theo", "do": "pose", "pose": "both_arms_up", "face": "joy", "at": W("nicest")}],
     grays=G("teacher", "theo", "remy", dex=0.0), sizes={"teacher": 1.25},
     shots=[sh("w0", ["dex", "teacher", "theo"], "group", az=-10, world=True)])
T("My best friend Milo didn't buy it. \"Nobody's that clean, cuh. Nobody.\"")
beat(_cur["text"], "school_hall",
     {"kubo": [-14.6, -5.4, 20], "milo": [-11.4, -5.6, -30]},
     [{"who": "kubo", "do": "face", "face": "happy", "at": 0},
      {"who": "milo", "do": "pose", "pose": "arms_crossed", "face": "sus", "at": "w4"},
      {"who": "milo", "do": "point", "xy": [-4.0, 3.0], "at": W("clean")},
      {"who": "kubo", "do": "look", "turn": -40, "at": W("cuh")},
      {"who": "milo", "do": "face", "face": "smug", "at": W("nobody")}],
     grays=G("milo"),
     shots=[sh("w0", ["kubo", "milo"], "group", az=0, world=True),
            sh(W("nobody's"), "milo", "close", az=-20, punch=W("cuh"))])

# ================================================================== 12-18 Nora arrives
T("Then a new girl showed up. Nora.")
beat(_cur["text"], "school_front",
     {"nora": [-14.0, -2.2, -90], "kubo": [5.0, 2.2, 100], "milo": [8.6, 2.8, 110], "zoe": [12.0, 0.2, 90]},
     [{"who": "nora", "do": "walk", "to": [2.0, -2.2], "at": 0},
      {"who": "nora", "do": "face", "face": "sad", "at": 0},
      {"who": "kubo", "do": "face", "face": "shock", "at": W("nora")},
      {"who": "zoe", "do": "pose", "pose": "hands_on_face", "face": "shock", "at": W("nora")}],
     grays=G("nora", "milo", "zoe"), life=[2, 0],
     shots=[sh("w0", "nora", "medium", az=215, world=True, follow=True),
            sh(W("nora", off=-0.1), "nora", "medium", az=-15)])
T("Her hair was completely gray. Every strand.")
beat(_cur["text"], "school_front",
     {"nora": [2.0, -2.2, 0], "kubo": L(5.0, 2.2, 2.0, -2.2), "milo": L(8.6, 2.8, 2.0, -2.2), "zoe": L(12.0, 0.2, 2.0, -2.2)},
     [{"who": "nora", "do": "face", "face": "sad", "at": 0},
      {"who": "nora", "do": "look", "nod": 14, "at": W("every")},
      {"who": "milo", "do": "pose", "pose": "hands_on_head", "face": "shock", "at": W("gray")}],
     grays=G("nora", "milo", "zoe"), sfx=[["ui_confirm", W("gray"), 0.5]],
     shots=[sh("w0", "nora", "close", az=0, punch=W("gray")),
            sh(W("every"), "nora", "close", "high", az=35)])
CROWD = {"skye": [-12.6, -4.4, 10], "zoe": [-9.0, -3.6, 10], "ivy": [-5.4, -4.4, 0], "jax": [-1.8, -3.6, 0],
         "lily": [1.8, -4.4, 0], "mia": [5.4, -3.6, -10], "remy": [9.0, -4.4, -10], "theo": [12.6, -3.6, -20]}
T("The whole school went quiet. Then the whispers started.")
beat(_cur["text"], "school_hall",
     dict({"nora": [-14.0, 0.4, -90]}, **CROWD),
     [{"who": "nora", "do": "walk", "to": [-4.0, 1.6], "at": 0}] +
     [{"who": k, "do": "turn", "yaw": 90 + (30 if v[1] > 0 else -30), "at": "w%d" % (1 + i % 4)}
      for i, (k, v) in enumerate(CROWD.items())] +
     [{"who": k, "do": "face", "face": "shock", "at": "w3"} for k in CROWD] +
     [{"who": "jax", "do": "pose", "pose": "whisper", "face": "grin", "at": W("whispers")},
      {"who": "lily", "do": "pose", "pose": "whisper_l", "face": "smug", "at": W("started")}],
     grays=G("nora", *CROWD),
     shots=[sh("w0", "nora", "medium", az=-70, world=True, follow=True),
            sh(W("then"), ["jax", "lily", "mia"], "group", az=0, world=True)])
T("Huss huss huss. \"What did she do?\" \"She must be the worst person ever.\"")
beat(_cur["text"], "school_hall",
     dict({"nora": [-4.0, 1.6, -30]}, **{k: [v[0], v[1], 40] for k, v in CROWD.items()}),
     [{"who": "lily", "do": "pose", "pose": "whisper", "face": "grin", "at": 0},
      {"who": "mia", "do": "pose", "pose": "whisper_l", "face": "sus", "at": 0},
      {"who": "jax", "do": "pose", "pose": "hands_on_face", "face": "shock", "at": "w1"},
      {"who": "remy", "do": "pose", "pose": "whisper", "face": "smug", "at": "w2"},
      {"who": "theo", "do": "pose", "pose": "whisper_l", "face": "grin", "at": "w2"},
      {"who": "ivy", "do": "point", "xy": [-4.0, 1.6], "face": "sus", "at": W("what")},
      {"who": "nora", "do": "face", "face": "sad", "at": 0},
      {"who": "nora", "do": "look", "nod": 20, "at": W("worst")}],
     grays=G("nora", *CROWD),      shots=[sh("w0", ["lily", "mia"], "group", az=10, world=True),
            sh(W("what"), ["remy", "theo"], "group", az=-10, world=True),
            sh(W("she", 1), "nora", "medium", az=10)])
T("Dex said it loudest. \"Stay away from her. Gray girl's trouble.\"")
beat(_cur["text"], "school_hall",
     dict({"nora": [-4.0, 1.6, -30], "dex": [4.0, 1.2, 90]}, **{k: v for k, v in CROWD.items() if k not in ("lily", "mia")}),
     [{"who": "dex", "do": "pose", "pose": "hips", "face": "smug", "at": 0},
      {"who": "dex", "do": "point", "xy": [-4.0, 1.6], "at": W("stay")},
      {"who": "dex", "do": "face", "face": "angry", "at": W("stay")},
      {"who": "nora", "do": "turn", "yaw": -90, "at": W("loudest")},
      {"who": "nora", "do": "face", "face": "teary", "at": W("trouble")}],
     grays=G("nora", *CROWD, dex=0.0),
     shots=[sh("w0", "dex", "medium", az=-25),
            sh(W("girl's"), "nora", "close", az=35)])
T("So everyone did. Except me.")
beat(_cur["text"], "school_hall",
     dict({"nora": [-4.0, 1.6, 0], "kubo": [8.0, 2.6, 105]}, **CROWD),
     [{"who": k, "do": "walk", "to": [v[0] + (-9 if v[0] < -2 else 9), v[1]], "at": 0.04 * i}
      for i, (k, v) in enumerate(CROWD.items())] +
     [{"who": "kubo", "do": "walk", "to": [-0.4, 1.4], "at": W("except")},
      {"who": "kubo", "do": "face", "face": "happy", "at": W("except")},
      {"who": "nora", "do": "face", "face": "sad", "at": 0}],
     grays=G("nora", *CROWD),
     shots=[sh("w0", "nora", "wide", "high", az=0, world=True),
            sh(W("except"), "kubo", "medium", az=-30, follow=True)])
T("Because I know what it's like when nobody can read you.")
beat(_cur["text"], "school_hall",
     {"nora": [-4.0, 1.6, -70], "kubo": [-0.4, 1.4, 70]},
     [{"who": "kubo", "do": "face", "face": "happy", "at": 0},
      {"who": "nora", "do": "face", "face": "sad", "at": 0},
      {"who": "nora", "do": "face", "face": "happy", "at": W("read")},
      {"who": "kubo", "do": "wave", "at": W("nobody")}],
     grays=G("nora"),
     shots=[sh("w0", "kubo", "close", az=-25),
            sh(W("nobody"), ["kubo", "nora"], "group", az=0, world=True)])

# ================================================================== 19-24 lunch, the truth
NORA_SEAT = [21.5, 6.95]   # far side of the right lunch table, facing -y (camera has the room's depth)
T("She sat alone at lunch every day. So I sat with her.")
beat(_cur["text"], "cafeteria",
     {"nora": [NORA_SEAT[0], NORA_SEAT[1], 180], "kubo": [9.8, 8.25, -90], "jax": [-6.0, -1.0, 20],
      "lily": [-3.0, -1.6, -20]},
     [{"who": "nora", "do": "sit", "on": "caf_r1", "face": "sad", "seated": True, "table": True, "at": 0},
      {"who": "kubo", "do": "walk", "to": [16.2, 8.25], "at": W("so", off=-0.6)},
      {"who": "kubo", "do": "sit", "on": "caf_r2", "face": "happy", "table": True, "at": W("with", off=-0.15)},
      {"who": "nora", "do": "look", "turn": -30, "at": W("her")},
      {"who": "nora", "do": "face", "face": "shock", "at": W("her")}],
     grays=G("nora", "jax", "lily"),
     shots=[sh("w0", "nora", "medium", "chest", az=160, world=True),
            sh(W("so"), ["nora", "kubo"], "group", az=180, world=True)])
TABLE = {"nora": [NORA_SEAT[0], NORA_SEAT[1], 180], "kubo": [17.0, 6.95, 180]}
SIT2 = [{"who": "nora", "do": "sit", "on": "caf_r1", "seated": True, "table": True, "at": 0},
        {"who": "kubo", "do": "sit", "on": "caf_r2", "seated": True, "table": True, "at": 0}]
T("\"Why is your hair gray?\" She shrugged. \"My old school talked about me a lot.\"")
beat(_cur["text"], "cafeteria", dict(TABLE),
     SIT2 + [{"who": "kubo", "do": "look", "turn": 35, "at": 0},
             {"who": "kubo", "do": "face", "face": "sus", "at": 0},
             {"who": "nora", "do": "look", "turn": -30, "at": W("she")},
             {"who": "nora", "do": "pose", "pose": "shrug", "face": "sad", "at": W("shrugged")}],
     grays=G("nora"),
     shots=[sh("w0", "kubo", "close", az=205, world=True),
            sh(W("she"), "nora", "close", az=155, world=True)])
T("\"Why?\" \"Because I told the truth about someone.\"")
beat(_cur["text"], "cafeteria", dict(TABLE),
     SIT2 + [{"who": "kubo", "do": "look", "turn": 35, "at": 0},
             {"who": "kubo", "do": "face", "face": "worried", "at": 0},
             {"who": "nora", "do": "look", "turn": -30, "at": 0},
             {"who": "nora", "do": "face", "face": "angry", "at": W("truth")}],
     grays=G("nora"),
     shots=[sh("w0", ["kubo", "nora"], "group", az=180, world=True),
            sh(W("told"), "nora", "close", az=155, world=True, punch=W("truth"))])
DEX_TABLE = {"dex": [-4.0, 0.4, 0], "theo": L(-7.6, 1.2, -4.0, 2.5), "remy": L(-0.4, 1.4, -4.0, 2.5), "ivy": L(-4.0, -3.4, -4.0, 2.5)}
T("\"Who?\" She looked across the cafeteria. At Dex.")
beat(_cur["text"], "cafeteria", dict(TABLE, **DEX_TABLE),
     SIT2 + [{"who": "kubo", "do": "face", "face": "worried", "at": 0},
             {"who": "nora", "do": "look", "turn": -76, "at": W("looked")},
             {"who": "dex", "do": "pose", "pose": "flex_r", "face": "laugh", "at": 0},
             {"who": "theo", "do": "face", "face": "laugh", "at": 0},
             {"who": "remy", "do": "pose", "pose": "both_arms_up", "face": "joy", "at": "w2"}],
     grays=G("nora", "theo", "remy", "ivy", dex=0.0),
     shots=[sh("w0", "kubo", "close", az=205, world=True),
            sh(W("looked"), "nora", "medium", az=225, world=True),
            sh(W("at"), "dex", "medium", az=-10, punch=W("dex"))])
T("Turns out Dex went to her old school. Until he got kicked out.")
beat(_cur["text"], "school_front",
     {"principal": [-2.0, 1.4, -90], "dex": [-5.0, -1.4, -90]},
     [{"who": "principal", "do": "walk", "to": [10.0, 1.4], "at": W("until")},
      {"who": "principal", "do": "face", "face": "angry", "at": 0},
      {"who": "dex", "do": "walk", "to": [7.0, -1.4], "at": W("until", off=0.15)},
      {"who": "dex", "do": "face", "face": "sad", "at": 0},
      {"who": "dex", "do": "pose", "pose": "cover", "at": W("kicked")}],
     grays=G("principal", dex=0.0),
     shots=[sh("w0", ["principal", "dex"], "group", az=240, world=True),
            sh(W("until"), "dex", "medium", az=20, follow=True)])
T("That's when I noticed something.")
beat(_cur["text"], "school_hall",
     {"kubo": [0.0, 0.6, 0]},
     [{"who": "kubo", "do": "pose", "pose": "think", "face": "sus", "at": 0}],
     shots=[sh("w0", "kubo", "close", az=15, punch=W("noticed"))])

# ================================================================== 25-27 the clues
T("Dex never went swimming.")
beat(_cur["text"], "park",
     {"milo": [-2.2, 4.8, 0], "ben": [2.0, 3.8, -20], "dex": [-6.0, -4.6, 0]},
     [{"who": "milo", "do": "pose", "pose": "both_arms_up", "face": "joy", "at": 0},
      {"who": "ben", "do": "wave", "at": 0},
      {"who": "ben", "do": "face", "face": "happy", "at": 0},
      {"who": "dex", "do": "sit", "on": "bench2", "at": 0},
      {"who": "dex", "do": "pose", "pose": "arms_crossed", "face": "worried", "at": "w1"},
      {"who": "dex", "do": "look", "turn": -25, "at": W("swimming")}],
     grays=G("milo", "ben", dex=0.0), flying={"milo": 0.2, "ben": 0.2}, stuck=["milo", "ben"],
     props=[{"prop": "kiddie_pool", "pos": [-0.1, 4.4, 0], "scale": 1.25}],
     shots=[sh("w0", ["milo", "ben", "dex"], "group", "high", az=-20, world=True)])
T("Never took off his hat in the rain.")
beat(_cur["text"], "school_front",
     {"dexhat": [0.0, -1.0, 0], "zoe": [-3.4, -0.4, 25], "theo": [3.4, -0.6, -25]},
     [{"who": "dexhat", "do": "pose", "pose": "hands_on_head", "face": "worried", "at": "w2"},
      {"who": "zoe", "do": "pose", "pose": "cover", "face": "worried", "at": 0},
      {"who": "theo", "do": "pose", "pose": "hands_on_head", "face": "sad", "at": 0}],
     grays=G("zoe", "theo"),
     shots=[sh("w0", ["dexhat", "zoe", "theo"], "group", "chest", az=0, world=True),
            sh(W("hat"), "dexhat", "close", az=15)])
T("And his hair didn't move. At all.")
beat(_cur["text"], "school_hall",
     {"dex": [-1.0, 0.6, 0], "kubo": L(5.6, 2.0, -1.0, 0.6)},
     [{"who": "dex", "do": "jump", "dx": 0.0, "dy": 0.0, "height": 1.6, "at": "w1"},
      {"who": "dex", "do": "face", "face": "happy", "at": 0},
      {"who": "kubo", "do": "pose", "pose": "arms_crossed", "face": "sus", "at": W("at")}],
     grays=G(dex=0.0),
     shots=[sh("w0", "dex", "medium", az=10),
            sh(W("at"), "kubo", "close", az=-25, punch=W("all"))])

# ================================================================== 28-34 the fan, the wig
WIG_DOWN = {"dex": {"at": -4.0, "dir": [1.0, -0.15], "rise": 1.2, "dist": 9.0}}   # already lying on the floor
FAN = {"prop": "box_fan", "pos": [-9.0, 0.2, 0], "yaw": -90, "name": "fan"}
LUNCH = {"dex": [0.0, 0.4, -15], "kubo": L(-5.2, 2.2, 0, 0.4), "nora": L(-4.6, -2.6, 0, 0.4),
         "theo": L(3.8, -2.8, 0, 0.4), "remy": L(8.0, -2.6, 0, 0.4), "lily": L(5.0, 3.4, 0, 0.4),
         "ivy": L(-1.0, -5.2, 0, 0.4)}
T("So at lunch, Milo plugged in the biggest fan in the school.")
beat(_cur["text"], "cafeteria",
     dict({"milo": [-11.4, 4.6, -60]}, **{k: v for k, v in LUNCH.items() if k in ("dex", "theo", "kubo")}),
     [{"who": "milo", "do": "pose", "pose": "duck", "face": "smug", "at": "w2"},
      {"who": "milo", "do": "pose", "pose": "rest", "at": W("plugged", off=0.5)},
      {"who": "milo", "do": "pose", "pose": "flex_r", "face": "evil", "at": W("biggest")},
      {"who": "dex", "do": "face", "face": "laugh", "at": 0},
      {"who": "kubo", "do": "face", "face": "smug", "at": W("fan")}],
     grays=G("milo", "theo", dex=0.0),
     props=[dict(FAN, spin=1.3, spin_at=W("plugged", off=0.3))],
     sfx=[["whoosh", W("fan"), 0.5]],
     shots=[sh("w0", "milo", "medium", az=0),
            sh(W("biggest"), "prop:fan", "medium", "ground", az=30, punch=W("fan"))])
T("Dex's hair flew right off his head. A wig.")
beat(_cur["text"], "cafeteria", dict(LUNCH),
     [{"who": "dex", "do": "face", "face": "laugh", "at": 0},
      {"who": "dex", "do": "face", "face": "shock", "at": W("flew", off=0.1)},
      {"who": "dex", "do": "pose", "pose": "hands_on_head", "at": W("off")},
      {"who": "kubo", "do": "face", "face": "shock", "at": W("right")},
      {"who": "theo", "do": "pose", "pose": "hands_on_face", "face": "shock", "at": W("right")}],
     grays=G("theo", "remy", "ivy", "nora", "lily", dex=[[0, 0.0], [W("flew"), 1.0, 0.0]]),
     wig_off={"dex": {"at": W("flew"), "dir": [1.0, -0.15], "rise": 1.2, "dist": 9.0}},
     props=[dict(FAN, spin=1.3, spin_at=0.0)],
     shots=[sh("w0", "dex", "medium", az=20),
            sh(W("a"), {"x": 7.9, "y": -0.8}, "medium", "chest", az=-20, punch=W("wig"))])
T("Underneath? Gray. Every single strand. Grayer than Nora.")
beat(_cur["text"], "cafeteria", dict(LUNCH),
     [{"who": "dex", "do": "pose", "pose": "cover", "face": "cry", "at": 0},
      {"who": "nora", "do": "face", "face": "shock", "at": W("nora", off=-0.3)},
      {"who": "kubo", "do": "face", "face": "shock", "at": 0}],
     grays=G("theo", "remy", "ivy", "nora", "lily", dex=1.0), wig_off=WIG_DOWN,
     props=[dict(FAN, spin=1.3, spin_at=0.0)],
     shots=[sh("w0", "dex", "close", az=0, punch=W("gray")),
            sh(W("every"), "dex", "close", "high", az=40),
            sh(W("grayer"), ["dex", "nora"], "group", "high", az=15, world=True)])
T("The cafeteria went dead silent.")
beat(_cur["text"], "cafeteria", dict(LUNCH),
     [{"who": k, "do": "face", "face": "shock", "at": 0} for k in LUNCH] +
     [{"who": "dex", "do": "pose", "pose": "hands_on_head", "at": 0}],
     grays=G("theo", "remy", "ivy", "nora", "lily", dex=1.0), wig_off=WIG_DOWN,
     props=[dict(FAN, spin=1.3, spin_at=0.0)],
     shots=[sh("w0", "dex", "wide", "high", az=0, world=True)])
T("Then the whole school did what it does best. Huss huss huss.")
beat(_cur["text"], "cafeteria", dict(LUNCH),
     [{"who": "dex", "do": "pose", "pose": "cover", "face": "cry", "at": 0},
      {"who": "theo", "do": "turn", "yaw": -10, "at": W("does")},
      {"who": "remy", "do": "turn", "yaw": 10, "at": W("does")},
      {"who": "theo", "do": "pose", "pose": "whisper", "face": "grin", "at": W("best", off=-0.2)},
      {"who": "remy", "do": "pose", "pose": "whisper_l", "face": "grin", "at": W("best")},
      {"who": "lily", "do": "pose", "pose": "hands_on_face", "face": "laugh", "at": W("huss")},
      {"who": "ivy", "do": "point", "xy": [0.0, 0.4], "face": "laugh", "at": W("huss", 1)},
      {"who": "kubo", "do": "face", "face": "sus", "at": 0}],
     grays=G("theo", "remy", "ivy", "nora", "lily", dex=1.0), wig_off=WIG_DOWN,
     props=[dict(FAN, spin=1.3, spin_at=0.0)],
     shots=[sh("w0", "dex", "medium", az=20),
            sh(W("huss"), ["theo", "remy"], "group", az=-45, world=True)])
T("Dex ran out. Nora got a hundred apologies.")
beat(_cur["text"], "cafeteria", dict(LUNCH, kubo=L(-8.4, 3.0, 0.0, 0.4)),
     [{"who": "dex", "do": "run", "to": [4.0, 14.0], "at": 0},
      {"who": "dex", "do": "pose", "pose": "hands_on_head", "face": "cry", "at": 0},
      {"who": "theo", "do": "walk", "to": [-1.4, -1.8], "at": W("nora")},
      {"who": "lily", "do": "walk", "to": [-1.6, 1.4], "at": W("nora", off=0.1)},
      {"who": "nora", "do": "face", "face": "happy", "at": W("hundred")},
      {"who": "ivy", "do": "pose", "pose": "both_arms_up", "face": "sad", "at": W("apologies")}],
     grays=G("theo", "remy", "ivy", "nora", "lily", dex=1.0), wig_off=WIG_DOWN,
     props=[dict(FAN, spin=1.3, spin_at=0.0)],
     shots=[sh("w0", "dex", "medium", az=-60, world=True, follow=True),
            sh(W("nora"), "nora", "medium", az=0)])

# ================================================================== 35-37 still bald... the mirror
T("And me? Still bald. Still unreadable. Which was fine.")
beat(_cur["text"], "school_front",
     {"kubo": [0.0, -1.0, 0], "nora": [-3.9, -0.7, 25], "milo": [3.9, -0.7, -25]},
     [{"who": "kubo", "do": "face", "face": "smug", "at": 0},
      {"who": "kubo", "do": "pose", "pose": "headscrub", "at": W("bald", off=-0.2)},
      {"who": "nora", "do": "face", "face": "happy", "at": 0},
      {"who": "milo", "do": "face", "face": "grin", "at": 0},
      {"who": "kubo", "do": "pose", "pose": "hips", "face": "happy", "at": W("which")}],
     grays=G("nora", "milo"), sfx=[["ui_confirm", W("bald"), 0.5]],
     shots=[sh("w0", ["kubo", "nora", "milo"], "group", "shoulder", az=0, world=True),
            sh(W("bald", off=-0.2), "kubo", "close", az=10)])
T("Until this morning... when I looked in the mirror...")
beat(_cur["text"], "bedroom",
     {"kubo": [2.4, -1.4, 155]},
     [{"who": "kubo", "do": "walk", "to": [0.0, -6.6], "at": 0},
      {"who": "kubo", "do": "turn", "yaw": 180, "at": W("when")},
      {"who": "kubo", "do": "face", "face": "happy", "at": 0}],
     # the mirror's point of view (the planar mirror can't reflect a face it doesn't see): the edit flips these
     # frames and draws the mirror frame around them
     shots=[sh("w0", "kubo", "medium", az=180, world=True, follow=True),
            sh(W("looked"), "kubo", "close", az=180, world=True)])
T("and my eyebrow was gray.")
beat(_cur["text"], "bedroom",
     {"kubo": [0.0, -6.6, 180]},
     [{"who": "kubo", "do": "face", "face": "worried_graybrow", "at": 0},
      {"who": "kubo", "do": "face", "face": "shock_graybrow", "at": W("gray")},
      {"who": "kubo", "do": "pose", "pose": "hands_on_face", "at": W("gray", off=0.1)}],
     life=[0, 0],
     shots=[sh("w0", "kubo", "close", az=0, punch=W("gray"))])

json.dump({"cast": cast, "beats": B}, open(sys.argv[1], "w"), indent=1)
print(len(B), "beats")
