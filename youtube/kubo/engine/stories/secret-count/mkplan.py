"""Secret Count: a number over every head = how many secrets you keep. Kubo's says 0."""
import json, sys
B = []
RED, GREEN = "#ef4444", "#22c55e"


def beat(text, set_, place, do, counters=None, **kw):
    b = dict(text=text, set=set_, place=place, do=do); b.update(kw)
    if counters:
        b["counters"] = [dict(over=k, keys=v if isinstance(v[0], list) else [v], ding=True, icon="?", accent="#b06cff",
                              **({"dz": 1.2} if k == "brick" else {})) for k, v in counters.items()]
    B.append(b)


C0 = lambda n, *c: [0, str(n), *c]  # noqa: E731
G = lambda on, at="w0", az=0, **k: dict(at=at, on=on, size="group", height="chest", az=az, world_az=True, **k)  # noqa: E731
M = lambda on, at="w0", az=0, **k: dict(at=at, on=on, size="medium", height="chest", az=az, **k)  # noqa: E731
CL = lambda on, at="w0", az=0, **k: dict(at=at, on=on, size="close", height="chest", az=az, **k)  # noqa: E731

cast = {"kubo": "kubo", "dex": "kai", "principal": "principal", "milo": "milo", "nora": "nora", "ben": "ben",
        "zoe": "zoe", "holly": "tess", "ivy": "ivy", "skye": "skye", "theo": "theo"}
CAF = {"principal": [0.2, -1.6, 0], "kubo": [-4.4, 1.2, -110], "nora": [3.6, 1.4, 120], "ben": [5.6, 0.2, 110],
       "zoe": [-2.2, 2.4, -150], "dex": [2.0, 3.0, 160]}

# 0 hook: numbers pop over every head
beat("In this town, a number above your head shows how many secrets you're keeping.", "school_hall",
     {"nora": [-4.8, 1.0, 10], "ben": [-1.6, -0.4, -10], "zoe": [2.1, 1.0, 15], "holly": [5.2, -0.2, -15]},
     [{"who": "zoe", "do": "look", "nod": 30, "at": "w5"},
      {"who": "ben", "do": "pose", "pose": "think", "face": "sus", "at": "w9"},
      {"who": "holly", "do": "face", "face": "smug", "at": "w11"}],
     counters={"nora": ["w4", "2"], "ben": ["w4+0.15", "5"], "zoe": ["w5", "1"], "holly": ["w5+0.2", "3"]},
     life=[3, 1], shots=[G(["ben", "zoe"], az=10), G(["nora", "ben", "zoe", "holly"], at="w9")])
# 1 most kids 2 or 3
beat("Most kids have two or three.", "school_hall",
     {"ivy": [-3.8, 0.6, 15], "skye": [0.2, 0.2, 0], "theo": [3.8, 0.6, -15]},
     [{"who": "ivy", "do": "pose", "pose": "shrug", "face": "grin", "at": "w2"},
      {"who": "theo", "do": "wave", "at": "w3"}],
     counters={"ivy": C0(2), "skye": C0(3), "theo": C0(2)}, life=[2, 1], shots=[G(["ivy", "skye", "theo"])])
# 2 Dex 47, everyone steps aside
beat("Dex has forty-seven. Nobody asks.", "school_hall",
     {"dex": [-5, 0.6, -90]},
     [{"who": "dex", "do": "walk", "to": [1.5, 0.4], "at": 0},
      {"who": "dex", "do": "face", "face": "smug", "at": 0},
      {"who": "dex", "do": "turn", "yaw": 0, "at": "w2"},
      {"who": "dex", "do": "pose", "pose": "arms_crossed", "at": "w3"}],
     counters={"dex": C0(47, RED)}, life=[0, 1],
     shots=[M("dex", az=-45, world_az=True, follow=True), CL("dex", at="w3+0.15", az=0, punch="w3+0.15")])
# 3 Kubo zero, mocked
beat("And me? Zero. They call me Mr. Zero. The most boring kid alive.", "school_hall",
     {"kubo": [0, 0.6, 0], "ben": [-3.4, -1.0, 40], "zoe": [3.4, -1.0, -40]},
     [{"who": "kubo", "do": "face", "face": "sad", "at": 0},
      {"who": "ben", "do": "point", "xy": [0, 0.6], "face": "laugh", "at": "w3"},
      {"who": "zoe", "do": "face", "face": "laugh", "at": "w5"},
      {"who": "kubo", "do": "pose", "pose": "headscrub", "face": "sad", "at": "w8"}],
     counters={"kubo": C0(0), "ben": C0(5), "zoe": C0(1)}, life=[2, 1],
     shots=[M("kubo", az=10, punch="w2"), G(["ben", "kubo", "zoe"], at="w3")])
# 4 principal: a one for ten years (foreshadow)
beat("Principal Moore has had a one for ten years. It never changes.", "school_front",
     {"principal": [0, 0.6, 0]},
     [{"who": "principal", "do": "pose", "pose": "hips", "face": "smug", "at": 0},
      {"who": "principal", "do": "nod", "at": "w10"}],
     counters={"principal": C0(1)}, life=[3, 1],
     shots=[M("principal", az=15), CL("principal", at="w9", az=-10)])
# 5 trophy vanished
beat("Then on Monday, the championship trophy vanished.", "school_hall",
     {"principal": [0, 0.6, 0], "nora": [-4.2, -0.4, 30], "theo": [4.2, -0.4, -30]},
     [{"who": "principal", "do": "pose", "pose": "hands_on_head", "face": "shock", "at": "w6"},
      {"who": "nora", "do": "shock", "at": "w6+0.1"},
      {"who": "theo", "do": "shock", "at": "w6+0.2"}],
     counters={"principal": C0(1), "nora": C0(2), "theo": C0(2)}, life=[0, 0],
     shots=[G(["nora", "principal", "theo"]), M("principal", at="w6", az=0, punch="w6")])
# 6 everyone looks at Dex
beat("Everyone looked at Dex. Forty-seven secrets? Case closed.", "cafeteria",
     {"dex": [0.0, 0.8, 0], "nora": [-3.6, -1.4, -60], "ben": [3.6, -1.4, 60], "zoe": [-6.8, 1.0, -80],
      "theo": [6.8, 1.0, 80]},
     [{"who": "nora", "do": "face", "face": "sus", "at": "w1"},
      {"who": "ben", "do": "point", "xy": [0, 0.8], "face": "angry", "at": "w2"},
      {"who": "zoe", "do": "pose", "pose": "arms_crossed", "face": "sus", "at": "w3"},
      {"who": "theo", "do": "face", "face": "sus", "at": "w3"},
      {"who": "dex", "do": "pose", "pose": "shrug", "face": "worried", "at": "w6"}],
     counters={"dex": C0(47, RED), "nora": C0(2), "ben": C0(5), "zoe": C0(1), "theo": C0(2)}, life=[0, 0],
     shots=[G(["zoe", "nora", "dex", "ben", "theo"]), M("dex", at="w6", punch="w6")])
# 7 Kubo has been watching numbers
beat("But I've been staring at numbers my whole life.", "cafeteria",
     {"kubo": [0.0, 0.6, 0]},
     [{"who": "kubo", "do": "face", "face": "sus", "at": 0},
      {"who": "kubo", "do": "pose", "pose": "think", "at": "w3"}],
     counters={"kubo": C0(0)}, life=[0, 0], shots=[M("kubo", az=-10), CL("kubo", at="w5", az=10)])
# 8 the principal's one is a two
beat("And the principal's one... was a two.", "cafeteria",
     {"principal": [0.0, 0.6, 0]},
     [{"who": "principal", "do": "face", "face": "neutral", "at": 0},
      {"who": "principal", "do": "face", "face": "worried", "at": "w6"}],
     counters={"principal": [[0, "1"], ["w6", "2", RED]]}, life=[0, 0],
     shots=[M("principal", az=10), CL("principal", at="w5", az=0, punch="w6")])
# 9 Kubo calls it out
beat('I raised my hand. "Sir? What\'s your second secret?"', "cafeteria",
     {"kubo": [-2.4, 0.6, -60], "principal": [2.4, 0.6, 60]},
     [{"who": "kubo", "do": "pose", "pose": "wave", "face": "sus", "at": "w1"},
      {"who": "kubo", "do": "point", "xy": [2.4, 0.6], "face": "sus", "at": "w4"},
      {"who": "principal", "do": "face", "face": "worried", "at": "w5"}],
     counters={"kubo": C0(0), "principal": C0(2, RED)}, life=[0, 0],
     shots=[M("kubo", az=-30, world_az=True), G(["kubo", "principal"], at="w4")])
# 10 silence
beat("The whole cafeteria went silent.", "cafeteria",
     {"principal": [0.0, 0.8, 0], "nora": [-3.6, -1.4, -60], "ben": [3.6, -1.4, 60], "zoe": [-5.6, 0.4, -80],
      "dex": [5.6, 0.4, 80]},
     [{"who": "nora", "do": "face", "face": "shock", "at": "w2"},
      {"who": "ben", "do": "face", "face": "shock", "at": "w2"},
      {"who": "zoe", "do": "face", "face": "shock", "at": "w3"},
      {"who": "dex", "do": "face", "face": "sus", "at": "w3"},
      {"who": "principal", "do": "face", "face": "worried", "at": 0}],
     counters={"principal": C0(2, RED), "dex": C0(47, RED)}, life=[0, 0],
     shots=[G(["zoe", "nora", "principal", "ben", "dex"])])
# 11 trophy out of the bag, in pieces
beat("He sighed, and pulled the trophy out of his bag. In three pieces.", "cafeteria",
     {"principal": [0.0, 0.6, 0], "nora": [-4.2, -1.2, -50], "ben": [4.2, -1.2, 50]},
     [{"who": "principal", "do": "face", "face": "sad", "at": 0},
      {"who": "principal", "do": "hold", "item": "trophy", "at": "w4"},
      {"who": "nora", "do": "shock", "at": "w10"},
      {"who": "ben", "do": "shock", "at": "w10+0.15"}],
     counters={"principal": C0(2, RED)}, life=[0, 0],
     shots=[M("principal", az=0), G(["nora", "principal", "ben"], at="w9", punch="w10")])
# 12 dropped it polishing
beat("He dropped it while polishing it for picture day.", "cafeteria",
     {"principal": [0.0, 0.6, 0]},
     [{"who": "principal", "do": "pose", "pose": "facepalm", "face": "sad", "at": "w1"}],
     counters={"principal": C0(2, RED)}, life=[0, 0], shots=[M("principal", az=-15)])
# 13 Dex: apology + pizza
beat("Dex got an apology. And free pizza for a week.", "cafeteria",
     {"dex": [0.0, 0.6, 0]},
     [{"who": "dex", "do": "face", "face": "smug", "at": 0},
      {"who": "dex", "do": "hold", "item": "pizza_slice", "at": "w5"},
      {"who": "dex", "do": "eat", "at": "w7", "face": "joy"}],
     counters={"dex": C0(47, RED)}, life=[0, 0], shots=[M("dex", az=10, punch="w5")])
# 14 principal whispers his first secret
beat("And me? The principal told me his first secret.", "school_hall",
     {"kubo": [-1.7, 0.6, -45], "principal": [1.7, 0.6, 50]},
     [{"who": "principal", "do": "pose", "pose": "whisper_l", "face": "sus", "at": "w3"},
      {"who": "kubo", "do": "face", "face": "shock", "at": "w7"}],
     counters={"kubo": C0(0), "principal": C0(2, RED)}, life=[0, 0],
     shots=[G(["kubo", "principal"], az=0)])
# 15 Mr. One
beat("So now I'm Mr. One.", "school_hall",
     {"kubo": [0, 0.6, 0]},
     [{"who": "kubo", "do": "face", "face": "smug", "at": "w3"},
      {"who": "kubo", "do": "pose", "pose": "flex_r", "at": "w4"}],
     counters={"kubo": [[0, "0"], ["w4", "1", GREEN]]}, life=[2, 1],
     shots=[M("kubo", az=10, punch="w4")])
# 16 not telling
beat("And no. I'm not telling.", "school_hall",
     {"kubo": [0, 0.6, 0]},
     [{"who": "kubo", "do": "pose", "pose": "arms_crossed", "face": "smug", "at": "w1"}],
     counters={"kubo": C0(1, GREEN)}, life=[2, 1],
     shots=[CL("kubo", az=-10)])

json.dump({"cast": cast, "beats": B}, open(sys.argv[1], "w"), indent=1)
print(len(B), "beats")
