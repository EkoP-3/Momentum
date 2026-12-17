"""Think Zero: a number over every head = how many people are thinking about you right now. Kubo's is 0."""
import json, sys
B = []
GREEN, GOLD, RED = "#22c55e", "#facc15", "#ef4444"


def beat(text, set_, place, do, counters=None, **kw):
    b = dict(text=text, set=set_, place=place, do=do); b.update(kw)
    if counters:
        b["counters"] = [dict(over=k, keys=v if isinstance(v[0], list) else [v], ding=True, icon="\u2601",
                              accent="#38bdf8") for k, v in counters.items()]
    B.append(b)


C0 = lambda n, *c: [0, str(n), *c]  # noqa: E731
G = lambda on, at="w0", az=0, **k: dict(at=at, on=on, size="group", height="chest", az=az, world_az=True, **k)  # noqa: E731
M = lambda on, at="w0", az=0, **k: dict(at=at, on=on, size="medium", height="chest", az=az, **k)  # noqa: E731
CL = lambda on, at="w0", az=0, **k: dict(at=at, on=on, size="close", height="chest", az=az, **k)  # noqa: E731
D = lambda who, do, at, **k: dict(who=who, do=do, at=at, **k)  # noqa: E731
P = lambda who, pose, at, face=None: dict(who=who, do="pose", pose=pose, at=at, **({"face": face} if face else {}))  # noqa: E731
F = lambda who, face, at=0: dict(who=who, do="face", face=face, at=at)  # noqa: E731

cast = {"kubo": "kubo", "dex": "kai", "milo": "milo", "mom": "mom", "principal": "principal", "nora": "nora",
        "ben": "ben", "zoe": "zoe", "holly": "tess", "ivy": "ivy", "skye": "skye", "theo": "theo", "mia": "mia"}
STAGE = [{"prop": "microphone", "pos": [1.1, -0.2]}]
FANS = {"ivy": [-6.0, -0.2, -60], "skye": [-2.6, -3.0, -40], "theo": [2.6, -3.0, 40], "holly": [6.0, -0.2, 60]}

# 0 hook
beat("In this town, the number above your head shows how many people are thinking about you. Right now.",
     "school_hall", {"nora": [-5.4, 0.6, 10], "ben": [-1.8, 0.0, -10], "zoe": [1.8, 0.6, 15], "holly": [5.4, 0.0, -15]},
     [D("zoe", "look", "w5", nod=30), P("ben", "think", "w12", "sus"), F("holly", "smug", "w16")],
     counters={"nora": ["w4", "3"], "ben": ["w4+0.15", "4"], "zoe": ["w5", "2"], "holly": ["w5+0.2", "3"]},
     life=[2, 1], shots=[G(["nora", "ben", "zoe", "holly"]), M("zoe", at="w8", az=-10), M("ben", at="w12", az=10, punch="w16")])
# 1
beat("Most kids sit around three or four.", "school_hall",
     {"ivy": [-4.4, 0.6, 15], "skye": [0.0, 0.2, 0], "theo": [4.4, 0.6, -15]},
     [D("skye", "wave", "w2"), F("theo", "happy", "w4")],
     counters={"ivy": C0(3), "skye": C0(4), "theo": C0(3)}, life=[2, 1], shots=[G(["ivy", "skye", "theo"])])
# 2 moms
beat("Moms hit fifty on report card day.", "driveway", {"mom": [0, 0.6, 0]},
     [D("mom", "hold", "w0", item="homework"), F("mom", "worried", 0), F("mom", "shock", "w2")],
     counters={"mom": [[0, "12"], ["w2", "50", RED]]}, life=[0, 0], shots=[M("mom", az=10, punch="w2")])
# 3 Kubo zero
beat("And me? Zero. Every single day.", "school_hall", {"kubo": [0, 0.6, 0]},
     [F("kubo", "neutral"), F("kubo", "sad", "w2")],
     counters={"kubo": C0(0)}, life=[2, 1], shots=[M("kubo", az=-10), CL("kubo", at="w2", az=5, punch="w2")])
# 4 mocked
beat("They call me Zero. Lil bro is literally forgettable.", "school_hall",
     {"kubo": [0, 0.4, 0], "ben": [-4.0, 0.4, 30], "zoe": [4.0, 0.4, -30]},
     [F("kubo", "sad"), D("ben", "point", "w1", xy=[0, 0.4], face="grin"), P("zoe", "hands_on_face", "w5", "grin")],
     counters={"kubo": C0(0), "ben": C0(4), "zoe": C0(2)}, life=[2, 1], shots=[G(["ben", "kubo", "zoe"])])
# 5 Milo
beat("Except my best friend Milo. He always has a one.", "school_hall", {"milo": [0, 0.6, 0]},
     [D("milo", "wave", "w3", face="happy")],
     counters={"milo": C0(1)}, life=[2, 1], shots=[M("milo", az=10)])
# 6 that one's me
beat("That one's me. I think about Milo a lot. He keeps forgetting his lunch.", "cafeteria",
     {"kubo": [-2.0, 0.6, -50], "milo": [2.0, 0.6, 50]},
     [F("kubo", "smug"), F("milo", "worried", "w9"), D("kubo", "hold", "w11", item="tray"), F("milo", "happy", "w12")],
     counters={"kubo": C0(0), "milo": C0(1)}, life=[0, 0],
     shots=[G(["kubo", "milo"]), CL("milo", at="w9", az=-20)])
# 7 Dex 300
beat("Then there's Dex. Three hundred. Every day.", "school_hall", {"dex": [-4, 0.6, -90]},
     [D("dex", "walk", 0, to=[0.5, 0.4]), F("dex", "smug", 0), D("dex", "turn", "w2", yaw=0),
      P("dex", "arms_crossed", "w3")],
     followers=[{"leader": "dex", "n": 6, "cols": 3, "gap": 3.2, "row": 3.2, "back": 3.0}],
     counters={"dex": [[0, "300", GOLD]]}, life=[0, 0],
     shots=[M("dex", az=-40, world_az=True, follow=True), CL("dex", at="w3+0.1", az=0, punch="w3+0.1")])
# 8 fan club
beat("He has a fan club whose only job is thinking about him. They have shirts. And a group chat.", "school_hall",
     {"dex": [0, 0.8, 0], "ivy": [-5.8, -1.0, 20], "skye": [-3.0, -3.0, 10], "theo": [3.0, -3.0, -10],
      "holly": [6.4, -0.6, -20]},
     [P("dex", "hips", 0, "smug"), P("ivy", "both_arms_up", "w5", "happy"), P("theo", "both_arms_up", "w5+0.2", "happy"),
      D("theo", "hold", "w15", item="phone"), D("holly", "hold", "w15+0.2", item="phone"), F("ivy", "grin", "w14")],
     counters={"dex": C0(300, GOLD), "ivy": C0(2), "skye": C0(1), "theo": C0(3), "holly": C0(2)}, life=[0, 0],
     shots=[G(["ivy", "skye", "dex", "theo", "holly"]), M("dex", at="w7", az=10), M("theo", at="w15", az=15, punch="w16")])
# 9 election
beat("This year, Dex ran for class president. The rule was simple. Highest number wins.", "school_front",
     {"dex": [-2.2, 0.6, 15], "principal": [2.4, 0.6, -20]},
     [P("dex", "flex_r", "w5", "smug"), D("principal", "point", "w10", xy=[-2.2, 0.6]), F("principal", "neutral")],
     counters={"dex": C0(300, GOLD), "principal": C0(5)}, life=[2, 1],
     shots=[G(["dex", "principal"]), M("dex", at="w11", az=10)])
# 10 nobody ran
beat("Nobody ran against him. Nobody ever does.", "school_front", {"dex": [0, 0.6, 0]},
     [P("dex", "arms_crossed", 0, "smug"), D("dex", "look", "w4", turn=25)],
     counters={"dex": C0(300, GOLD)}, life=[3, 0], shots=[M("dex", az=0)])
# 11 mocking Milo
beat('Then he walked past Milo and laughed. "A one? That\'s pathetic, cuh."', "school_hall",
     {"dex": [-1.6, 0.8, 20], "milo": [2.4, 0.4, -20]},
     [D("dex", "turn", "w3", yaw=60), D("dex", "point", "w8", xy=[2.4, 0.4], face="grin"),
      F("milo", "worried", "w6"), F("milo", "sad", "w10")],
     counters={"dex": C0(300, GOLD), "milo": C0(1)}, life=[2, 0],
     shots=[G(["dex", "milo"]), M("dex", at="w7", az=30, punch="w8")])
# 12 shaking one
beat("Milo's one started shaking.", "school_hall", {"milo": [0, 0.6, 0]},
     [F("milo", "cry", "w2")], counters={"milo": C0(1)}, life=[0, 0], shots=[CL("milo", az=-10)])
# 13 signed up
beat("So I signed up.", "school_hall", {"kubo": [0, 0.6, 0]},
     [F("kubo", "angry", "w1"), P("kubo", "flex_r", "w2")],
     counters={"kubo": C0(0)}, life=[0, 0], shots=[CL("kubo", az=10, punch="w2")])
# 14 school laughs
beat('The whole school lost it. "Zero for president?" Huss huss huss.', "cafeteria",
     {"kubo": [0, 0.6, 0], "nora": [-6.2, 0.6, 30], "ben": [-2.6, -1.8, 15], "zoe": [2.6, -1.8, -15],
      "holly": [5.6, 0.6, -30]},
     [F("kubo", "worried"), P("ben", "hands_on_face", "w3", "grin"), D("nora", "point", "w5", xy=[0, 0.6], face="grin"),
      P("zoe", "whisper", "w8", "sus"), P("holly", "whisper_l", "w8+0.2", "sus")],
     counters={"kubo": C0(0), "nora": C0(3), "ben": C0(4), "zoe": C0(2), "holly": C0(3)}, life=[0, 0],
     shots=[G(["nora", "ben", "kubo", "zoe", "holly"]), M("zoe", at="w8", az=20)])
# 15 election day, Dex first
beat("Election day. Dex went first. He waved. His fan club screamed.", "school_front",
     dict(dex=[0, 0, 0], **FANS),
     [F("dex", "smug"), D("dex", "wave", "w6"), P("ivy", "both_arms_up", "w9", "happy"),
      P("skye", "both_arms_up", "w9+0.1", "happy"), P("theo", "both_arms_up", "w9+0.2", "happy"),
      P("holly", "both_arms_up", "w9+0.15", "happy")],
     props=STAGE, counters={"dex": C0(300, GOLD)}, life=[0, 0],
     shots=[G(["ivy", "skye", "dex", "theo", "holly"]), M("dex", at="w5", az=0), G(["skye", "theo"], at="w8", punch="w9")])
# 16 counting up
beat('Three hundred. Three fifty. Four hundred. "Beat that, Zero."', "school_front", {"dex": [0, 0, 0]},
     [F("dex", "grin"), P("dex", "tada", "w4"), D("dex", "point", "w6", xy=[0, 6], face="smug")],
     props=STAGE, counters={"dex": [[0, "300", GOLD], ["w2", "350", GOLD], ["w4", "400", GOLD]]}, life=[0, 0],
     shots=[M("dex", az=0, punch="w4"), CL("dex", at="w6", az=0)])
# 17 Kubo's turn
beat("Then it was my turn. I walked up to the mic. Zero. Dead silence.", "school_front",
     {"kubo": [-4.5, 0.2, -90]},
     [D("kubo", "walk", "w3", to=[-0.3, 0.1]), D("kubo", "turn", "w8", yaw=0), F("kubo", "worried", "w8") ],
     props=STAGE, counters={"kubo": C0(0)}, life=[0, 0],
     shots=[M("kubo", az=-10, world_az=True, follow=True), M("kubo", at="w9", az=0)])
# 18 leaned in
beat("I leaned in and said one sentence.", "school_front", {"kubo": [0, 0, 0]},
     [F("kubo", "sus", "w1"), D("kubo", "nod", "w1")],
     props=STAGE, counters={"kubo": C0(0)}, life=[0, 0], shots=[CL("kubo", az=15)])
# 19 the line
beat('"Whatever you do... do not think about me."', "school_front", {"kubo": [0, 0, 0]},
     [F("kubo", "talk"), F("kubo", "smug", "w6")],
     props=STAGE, counters={"kubo": C0(0)}, life=[0, 0], shots=[CL("kubo", az=0, punch="w6")])
# 20 skyrocket
beat("Zero. Ten. Two hundred. Six hundred. Nine hundred ninety-nine.", "school_front", {"kubo": [0, 0, 0]},
     [F("kubo", "neutral"), F("kubo", "shock", "w2"), P("kubo", "hands_on_head", "w6")],
     props=STAGE, counters={"kubo": [[0, "0"], ["w1", "10"], ["w2", "200"], ["w4", "600"], ["w6", "999", GREEN]]},
     life=[0, 0], shots=[M("kubo", az=0, punch="w2"), CL("kubo", at="w4", az=0, punch="w6")])
# 21 can't not think
beat("Turns out you can't not think about someone.", "school_front", FANS,
     [P("ivy", "hands_on_head", "w4", "shock"), P("theo", "hands_on_head", "w4+0.2", "shock"),
      P("skye", "facepalm", "w5", "worried"), P("holly", "hands_on_face", "w5", "shock")],
     props=STAGE, counters={}, life=[0, 0], shots=[G(["skye", "theo"]), G(["ivy", "holly"], at="w4")])
# 22 even fan club / Dex drops
beat("Even his fan club was thinking about me. Dex dropped to twelve.", "school_front",
     {"dex": [-4.0, 0.6, 20], "ivy": [1.0, 0.6, -40], "theo": [4.4, 0.6, -30]},
     [F("ivy", "happy"), F("theo", "happy"), D("ivy", "point", "w5", xy=[0, -4]), F("dex", "smug"),
      F("dex", "shock", "w11")],
     props=STAGE, counters={"dex": [[0, "400", GOLD], ["w11", "12", RED]]}, life=[0, 0],
     shots=[G(["dex", "ivy", "theo"]), CL("dex", at="w8", az=20, punch="w11")])
# 23 won
beat("I won.", "school_front", {"kubo": [0, 0, 0]},
     [F("kubo", "happy"), P("kubo", "both_arms_up", "w1")],
     props=STAGE, counters={"kubo": C0(999, GREEN)}, life=[0, 0], shots=[M("kubo", az=10, punch="w1")])
# 24 most thought-about
beat("Now I'm the most thought-about kid in town. It's exhausting.", "school_hall", {"kubo": [-4, 0.6, -90]},
     [D("kubo", "walk", 0, to=[0.5, 0.4]), F("kubo", "smug"), D("kubo", "turn", "w7", yaw=0), F("kubo", "worried", "w8"),
      P("kubo", "headscrub", "w8")],
     followers=[{"leader": "kubo", "n": 9, "cols": 3, "gap": 3.2, "row": 3.2, "back": 3.0}],
     counters={"kubo": C0(999, GREEN)}, life=[0, 0],
     shots=[M("kubo", az=-40, world_az=True, follow=True), M("kubo", at="w7+0.2", az=0)])
# 25 shower
beat("People think about me in the shower.", "bedroom", {"kubo": [0, 0.4, 0]},
     [P("kubo", "hands_on_face", "w2", "shock")],
     counters={"kubo": [[0, "999", GREEN], ["w4", "998", GREEN], ["w6", "999", GREEN]]}, life=[0, 0],
     shots=[M("kubo", az=15)])
# 26 Dex is a one
beat("And Dex? He's a one now.", "school_hall", {"dex": [0, 0.6, 0]},
     [F("dex", "sad"), P("dex", "rest", 0)],
     counters={"dex": C0(1)}, life=[0, 0], shots=[M("dex", az=-10, punch="w3")])
# 27 that one's me
beat("That one's me.", "school_hall", {"kubo": [0, 0.6, 0]},
     [F("kubo", "smug")], counters={"kubo": C0(999, GREEN)}, life=[0, 0], shots=[CL("kubo", az=10)])
# 28 lunch callback
beat("Lil bro keeps forgetting his lunch too.", "cafeteria",
     {"kubo": [-2.0, 0.6, -50], "dex": [2.0, 0.6, 50]},
     [D("kubo", "hold", "w0", item="tray"), F("kubo", "smug"), F("dex", "sad"), F("dex", "happy", "w4")],
     counters={"kubo": C0(999, GREEN), "dex": C0(1)}, life=[0, 0], shots=[G(["kubo", "dex"], az=0)])

json.dump({"cast": cast, "beats": B}, open(sys.argv[1], "w"), indent=1)
print(len(B), "beats")
