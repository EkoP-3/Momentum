"""Lie Shrink: every lie makes you shrink. Milo is pencil-sized; Dex lies all day and never shrinks (platform sneakers)."""
import json, sys
B = []


def beat(text, set_, place, do, **kw):
    b = dict(text=text, set=set_, place=place, do=do)
    b.update(kw)
    B.append(b)


cast = {"kubo": "kubo", "milo": "milo", "dex": "kai", "teacher": "rosa", "mom": "mom", "dad": "dad",
        "grandma": "grandma", "principal": "principal", "nora": "nora", "ben": "ben", "zoe": "zoe", "holly": "holly",
        "ivy": "ivy", "skye": "skye", "tess": "tess", "theo": "theo"}

TEACH = 1.85            # 9.2 studs: taller than the 9-stud door frames
DESK = {"prop": "school_desk", "pos": [0.6, 3.4, 0], "name": "desk"}
SNEAK = [-3.0, 0.5]     # where Dex stands when he drops out of his shoes
LOCK_X = -20.0          # Dex's locker (south bank, fronts at y = -7.7)

# 0 hook: kids of every size; Ben lies and shrinks
beat("In this town, every lie you tell makes you shrink.", "school_hall",
     {"nora": [-4.6, 1.2, 15], "ben": [-1.3, -0.3, -10], "zoe": [2.0, 1.0, 10], "holly": [5.0, -0.2, -20]},
     [{"who": "ben", "do": "pose", "pose": "hips", "face": "smug", "at": "w3"},
      {"who": "ben", "do": "face", "face": "worried", "at": "w9"},
      {"who": "zoe", "do": "look", "turn": -40, "at": "w5"},
      {"who": "holly", "do": "pose", "pose": "hands_on_face", "face": "shock", "at": "w9+0.1"}],
     sizes={"nora": 0.55, "zoe": 0.72, "holly": 1.0, "ben": [[0, 1.0], ["w9", 0.72, 0.3]]},
     sfx=[["ui_drop", "w9", 0.6]], life=[2, 0],
     shots=[{"at": "w0", "on": ["nora", "ben", "zoe", "holly"], "size": "group", "height": "chest", "az": 0,
             "world_az": True},
            {"at": "w8", "on": "ben", "size": "medium", "height": "chest", "az": 15}])
# 1 Milo: the size of a pencil (a marker beside him for scale)
beat("My best friend Milo is the size of a pencil.", "school_hall",
     {"kubo": [-1.4, 0.4, 15], "milo": [1.4, 1.2, -25]},
     [{"who": "kubo", "do": "face", "face": "happy", "at": 0},
      {"who": "milo", "do": "wave", "at": "w3"},
      {"who": "milo", "do": "face", "face": "happy", "at": "w3"}],
     sizes={"milo": 0.4}, props=[{"prop": "marker", "pos": [2.5, 1.5, 0]}], life=[2, 0],
     shots=[{"at": "w0", "on": ["kubo", "milo"], "size": "group", "height": "chest", "az": 15, "world_az": True},
            {"at": "w6", "on": "milo", "size": "medium", "height": "chest", "az": 20}])
# 2 "I did my homework." Shrink.  (flashback: Milo still half size, the giant teacher looks down)
beat('"I did my homework." Shrink.', "school_hall",
     {"milo": [1.6, 0.8, 50], "teacher": [-2.2, -0.6, -40]},
     [{"who": "milo", "do": "face", "face": "grin", "at": 0},
      {"who": "milo", "do": "hold", "item": "homework", "at": 0},
      {"who": "teacher", "do": "pose", "pose": "arms_crossed", "face": "sus", "at": 0},
      {"who": "milo", "do": "face", "face": "worried", "at": "w4"}],
     sizes={"teacher": TEACH, "milo": [[0, 0.62], ["w4", 0.54, 0.3]]},
     sfx=[["ui_drop", "w4", 0.6]], life=[0, 0],
     shots=[{"at": "w0", "on": ["milo", "teacher"], "size": "group", "height": "chest", "az": 0, "world_az": True}])
# 3 "I'm not scared of the dark." Shrink.  (bedroom, dad at the light)
beat('"I\'m not scared of the dark." Shrink.', "bedroom",
     {"milo": [0.0, 0.5, 0], "dad": [-3.0, -1.4, 40]},
     [{"who": "milo", "do": "pose", "pose": "hips", "face": "smug", "at": 0},
      {"who": "dad", "do": "face", "face": "sus", "at": "w2"},
      {"who": "milo", "do": "pose", "pose": "cover", "face": "worried", "at": "w6"}],
     sizes={"milo": [[0, 0.54], ["w6", 0.47, 0.3]]}, props=[{"prop": "night_light", "pos": [1.5, 1.2, 0]}],
     sfx=[["ui_drop", "w6", 0.6]], life=[0, 0],
     shots=[{"at": "w0", "on": "milo", "size": "medium", "height": "chest", "az": 10},
            {"at": "w5", "on": ["milo", "dad"], "size": "group", "height": "chest", "az": 20, "world_az": True}])
# 4 "Nice haircut, Mom." Shrink.
beat('"Nice haircut, Mom." Shrink.', "dining_room",
     {"milo": [1.2, 0.6, 50], "mom": [-1.8, 0.2, 25]},
     [{"who": "milo", "do": "pose", "pose": "point", "face": "grin", "at": 0},
      {"who": "mom", "do": "face", "face": "happy", "at": 0},
      {"who": "mom", "do": "pose", "pose": "headscrub", "at": "w1"},
      {"who": "milo", "do": "face", "face": "worried", "at": "w3"}],
     sizes={"milo": [[0, 0.47], ["w3", 0.4, 0.3]]}, sfx=[["ui_drop", "w3", 0.6]], life=[0, 0],
     shots=[{"at": "w0", "on": ["milo", "mom"], "size": "group", "height": "chest", "az": 0, "world_az": True}])
# 5 the teacher never lied: 9 studs tall, ducks under the door frame (north door at x = 6)
beat("Our teacher has never told a lie. She ducks under every door.", "school_hall",
     {"teacher": [-12.0, -1.0, 0], "kubo": [-7.6, 1.4, 60], "zoe": [-16.6, 1.2, -60]},
     [{"who": "teacher", "do": "face", "face": "happy", "at": 0},
      {"who": "kubo", "do": "look", "nod": -25, "at": "w2"},
      {"who": "kubo", "do": "face", "face": "shock", "at": "w2"},
      {"who": "teacher", "do": "turn", "yaw": 180, "at": "w5"},
      {"who": "teacher", "do": "walk", "to": [-12.0, -7.0], "at": "w5+0.2"},
      {"who": "teacher", "do": "pose", "pose": "duck", "at": "w6+0.3", "keep": True}],
     sizes={"teacher": TEACH, "zoe": 0.72}, life=[0, 0],
     shots=[{"at": "w0", "on": ["teacher", "kubo"], "size": "group", "height": "ground", "az": 0,
             "world_az": True},
            {"at": "w6", "on": "teacher", "size": "wide", "height": "chest", "az": 55, "world_az": True}])
# 6 Dex walks in, most popular kid
beat("And Dex? Most popular kid in school.", "school_hall",
     {"dex": [-9.0, 0.4, -90], "ivy": [-2.6, -3.4, 10], "skye": [3.2, -3.6, -10]},
     [{"who": "dex", "do": "walk", "to": [0.5, 0.4], "at": 0},
      {"who": "dex", "do": "face", "face": "smug", "at": 0},
      {"who": "ivy", "do": "pose", "pose": "hands_on_face", "face": "happy", "at": "w3"},
      {"who": "skye", "do": "wave", "at": "w4"}],
     life=[2, 0],
     shots=[{"at": "w0", "on": "dex", "size": "medium", "height": "chest", "az": -45, "world_az": True,
             "follow": True},
            {"at": "w3", "on": ["dex", "ivy", "skye"], "size": "group", "height": "chest", "az": 15,
             "world_az": True}])
# 7 lies all day, never shrinks. Kinda sus.
beat("Lies all day. Never shrinks. Kinda sus.", "school_hall",
     {"dex": [-1.6, -0.6, -40], "ivy": [1.8, -0.2, 50], "kubo": [5.4, 2.6, -30]},
     [{"who": "dex", "do": "pose", "pose": "flex_r", "face": "smug", "at": 0},
      {"who": "ivy", "do": "face", "face": "happy", "at": 0},
      {"who": "kubo", "do": "pose", "pose": "arms_crossed", "face": "sus", "at": "w5"}],
     life=[0, 0],
     shots=[{"at": "w0", "on": ["dex", "ivy"], "size": "group", "height": "chest", "az": 0, "world_az": True},
            {"at": "w5", "on": "kubo", "size": "medium", "height": "chest", "az": 15, "punch": "w5"}])
# 8 grandma: the truth gives back what lies take. Nobody believes her.
beat("My grandma says the truth gives back what lies take. Nobody believes her.", "dining_room",
     {"grandma": [-2.2, 0.0, 40], "kubo": [1.0, -0.2, -40], "milo": [3.0, 1.4, -40]},
     [{"who": "grandma", "do": "face", "face": "happy", "at": 0},
      {"who": "grandma", "do": "pose", "pose": "think", "at": "w3"},
      {"who": "kubo", "do": "nod", "at": "w6"},
      {"who": "milo", "do": "pose", "pose": "shrug", "face": "sus", "at": "w10"}],
     sizes={"milo": 0.4}, life=[0, 0],
     shots=[{"at": "w0", "on": ["grandma", "kubo", "milo"], "size": "group", "height": "chest", "az": 0,
             "world_az": True},
            {"at": "w10", "on": "milo", "size": "medium", "height": "chest", "az": -20}])
# 9 the trophy vanishes from the case (north wall, x -8..0); the principal turns around
beat("Then the principal's golden trophy went missing.", "school_hall",
     {"principal": [-4.0, 4.6, 0]},
     [{"who": "principal", "do": "turn", "yaw": 180, "at": "w5"},
      {"who": "principal", "do": "pose", "pose": "hands_on_head", "face": "shock", "at": "w5+0.2"}],
     props=[{"prop": "trophy", "pos": [-4.0, 7.6, 3.3], "scale": 1.4, "hide": "w4"}],
     sfx=[["whoosh", "w4", 0.5]], life=[0, 0],
     shots=[{"at": "w0", "on": "principal", "size": "medium", "height": "chest", "az": 180, "world_az": True},
            {"at": "w5", "on": "principal", "size": "medium", "height": "chest", "az": 180, "world_az": True,
             "punch": "w5"}])
# 10-14: the hearing in the hall. Dex points at Kubo.
HALL = {"dex": [-3.0, 0.5, -90], "kubo": [3.0, 0.5, 90], "principal": [0.0, -2.6, -40]}
KIDS = {"nora": [-8.5, -4.6, -66], "ben": [-5.1, -5.4, -54], "zoe": [-1.7, -4.8, -42], "holly": [1.7, -5.4, -12], "ivy": [5.1, -4.8, 22], "skye": [8.5, -5.4, 43]}
BACKS = {k: [v[0], v[1], 180] for k, v in KIDS.items()}
KSIZE = {"nora": 0.55, "ben": 0.72, "zoe": 0.72}
beat("Dex pointed straight at me.", "school_hall", dict(HALL),
     [{"who": "dex", "do": "point", "xy": [3.0, 0.5], "at": "w1"},
      {"who": "dex", "do": "face", "face": "smug", "at": "w1"},
      {"who": "principal", "do": "pose", "pose": "arms_crossed", "face": "angry", "at": 0},
      {"who": "kubo", "do": "face", "face": "shock", "at": "w3"}],
     life=[0, 0],
     shots=[{"at": "w0", "on": "dex", "size": "medium", "height": "chest", "az": 35},
            {"at": "w3", "on": "kubo", "size": "medium", "height": "chest", "az": -25, "punch": "w3"}])
beat('"Kubo took it. I saw him." He didn\'t shrink. Not even a little.', "school_hall", dict(HALL),
     [{"who": "dex", "do": "pose", "pose": "point", "face": "smug", "at": 0},
      {"who": "principal", "do": "pose", "pose": "arms_crossed", "face": "angry", "at": 0},
      {"who": "kubo", "do": "face", "face": "sus", "at": "w9"},
      {"who": "kubo", "do": "pose", "pose": "arms_crossed", "at": "w9"}],
     life=[0, 0],
     shots=[{"at": "w0", "on": ["dex", "principal"], "size": "group", "height": "chest", "az": -30,
             "world_az": True},
            {"at": "w5", "on": "dex", "size": "medium", "height": "ground", "az": -25},
            {"at": "w9", "on": "kubo", "size": "medium", "height": "chest", "az": -20}])
beat("The whole school turned around.", "school_hall", dict({k: v for k, v in HALL.items() if k != "principal"}, **BACKS),
     [{"who": k, "do": "turn", "yaw": KIDS[k][2], "at": "w%d" % (1 + i % 4)}
      for i, k in enumerate(KIDS)] +
     [{"who": k, "do": "face", "face": "shock", "at": "w3"} for k in KIDS] +
     [{"who": "kubo", "do": "face", "face": "worried", "at": "w2"}],
     sizes=KSIZE, life=[0, 0],
     shots=[{"at": "w0", "on": ["ben", "zoe", "holly", "ivy"], "size": "group", "height": "chest", "az": 0,
             "world_az": True}])
beat('"Tell the truth, Kubo."', "school_hall", dict(HALL, **KIDS),
     [{"who": "principal", "do": "pose", "pose": "hips", "face": "angry", "at": 0},
      {"who": "principal", "do": "turn", "yaw": -40, "at": 0}] +
     [{"who": k, "do": "face", "face": "sus", "at": 0} for k in KIDS],
     sizes=KSIZE, life=[0, 0],
     shots=[{"at": "w0", "on": "principal", "size": "medium", "height": "chest", "az": 0}])
beat('"I didn\'t take it." I stayed the same size. Nobody cared.', "school_hall", dict(HALL, **KIDS),
     [{"who": "kubo", "do": "face", "face": "worried", "at": 0},
      {"who": "kubo", "do": "pose", "pose": "both_arms_up", "at": "w1"},
      {"who": "kubo", "do": "pose", "pose": "rest", "face": "sad", "at": "w9"},
      {"who": "ivy", "do": "pose", "pose": "arms_crossed", "face": "sus", "at": "w9"},
      {"who": "holly", "do": "pose", "pose": "shrug", "at": "w9"},
      {"who": "ben", "do": "turn", "yaw": 180, "at": "w10"},
      {"who": "zoe", "do": "turn", "yaw": 160, "at": "w10+0.2"}],
     sizes=KSIZE, life=[0, 0],
     shots=[{"at": "w0", "on": "kubo", "size": "medium", "height": "chest", "az": -10},
            {"at": "w9", "on": ["ben", "zoe", "holly", "ivy"], "size": "group", "height": "high", "az": 10,
             "world_az": True}])
# 15-17: tiny Milo yells from the desk, then grows (stands on the desk top, 2.4 studs up)
MILO = dict(HALL, milo=[0.6, 3.4, 0], **{k: v for k, v in KIDS.items() if k not in ("zoe", "holly")})
beat("Then a tiny voice yelled from the desk.", "school_hall", dict(MILO),
     [{"who": "milo", "do": "pose", "pose": "both_arms_up", "face": "angry", "at": "w4"},
      {"who": "kubo", "do": "turn", "yaw": 30, "at": "w2"},
      {"who": "dex", "do": "turn", "yaw": -40, "at": "w3"},
      {"who": "nora", "do": "turn", "yaw": -40, "at": "w4"}, {"who": "ivy", "do": "turn", "yaw": 30, "at": "w4"}],
     sizes=dict(KSIZE, milo=0.4), flying={"milo": 2.4}, stuck=["milo"], props=[DESK], life=[0, 0],
     shots=[{"at": "w0", "on": "milo", "size": "wide", "height": "chest", "az": 0},
            {"at": "w4", "on": "milo", "size": "medium", "height": "chest", "az": 15, "punch": "w4"}])
beat('"Dex took it! It\'s in his locker!" Milo. The kid who lies about everything.', "school_hall", dict(MILO),
     [{"who": "milo", "do": "point", "xy": [-3.0, 0.5], "at": 0},
      {"who": "milo", "do": "face", "face": "angry", "at": 0},
      {"who": "dex", "do": "face", "face": "worried", "at": "w3"},
      {"who": "dex", "do": "turn", "yaw": -20, "at": "w3"},
      {"who": "kubo", "do": "face", "face": "shock", "at": "w6"},
      {"who": "ben", "do": "pose", "pose": "shrug", "face": "sus", "at": "w10"}],
     sizes=dict(KSIZE, milo=0.4), flying={"milo": 2.4}, stuck=["milo"], props=[DESK], life=[0, 0],
     shots=[{"at": "w0", "on": "milo", "size": "medium", "height": "chest", "az": -20},
            {"at": "w3", "on": "dex", "size": "medium", "height": "chest", "az": 30, "punch": "w3"},
            {"at": "w6", "on": ["milo", "kubo"], "size": "group", "height": "chest", "az": -20, "world_az": True}])
beat("And he started growing. An inch. Then a foot.", "school_hall", dict(MILO),
     [{"who": "milo", "do": "face", "face": "shock", "at": "w2"},
      {"who": "milo", "do": "face", "face": "happy", "at": "w5"},
      {"who": "milo", "do": "pose", "pose": "both_arms_up", "at": "w7"},
      {"who": "kubo", "do": "face", "face": "joy", "at": "w6"},
      {"who": "nora", "do": "pose", "pose": "hands_on_face", "face": "shock", "at": "w4"},
      {"who": "ivy", "do": "pose", "pose": "hands_on_head", "face": "shock", "at": "w8"}],
     sizes=dict(KSIZE, milo=[[0, 0.4], ["w3", 0.52, 0.35], ["w5", 0.66, 0.35], ["w8", 1.0, 0.45]]),
     flying={"milo": 2.4}, stuck=["milo"], props=[DESK], life=[0, 0],
     sfx=[["ui_maximize", "w3", 0.5], ["ui_maximize", "w5", 0.5], ["ui_maximize", "w8", 0.6]],
     shots=[{"at": "w0", "on": "milo", "size": "medium", "height": "chest", "az": 10},
            {"at": "w7", "on": ["milo", "kubo", "dex"], "size": "group", "height": "chest", "az": 0,
             "world_az": True}])
# 18-20: Dex laughs "That's a lie" and drops out of his platform sneakers
NOPR = {k: v for k, v in HALL.items() if k != "principal"}
beat('Dex laughed. "That\'s a lie."', "school_hall", dict(NOPR),
     [{"who": "dex", "do": "pose", "pose": "hips", "face": "grin", "at": 0},
      {"who": "dex", "do": "turn", "yaw": -60, "at": 0}],
     life=[0, 0],
     shots=[{"at": "w0", "on": "dex", "size": "medium", "height": "chest", "az": -30}])
beat("And he dropped. Right out of his shoes.", "school_hall", dict(NOPR),
     [{"who": "dex", "do": "face", "face": "shock", "at": "w2"},
      {"who": "dex", "do": "jump", "dx": 0.0, "dy": 1.6, "height": 0.6, "at": "w2+0.05"},
      {"who": "kubo", "do": "face", "face": "shock", "at": "w3"}],
     sizes={"dex": [[0, 1.0], ["w2", 0.45, 0.18]]},
     props=[{"prop": "platform_sneakers", "pos": [SNEAK[0], SNEAK[1], 0], "yaw": -90, "show": "w2"}],
     sfx=[["whoosh", "w2", 0.6], ["bodyfall", "w2+0.5", 0.6]], life=[0, 0],
     shots=[{"at": "w0", "on": "dex", "size": "medium", "height": "chest", "az": -30},
            {"at": "w3", "on": "dex", "size": "medium", "height": "ground", "az": -35}])
beat("Giant platform sneakers. He'd been hiding it for a year.", "school_hall",
     dict(HALL, dex=[-3.0, 2.1, 20], **{k: v for k, v in KIDS.items() if k in ("ivy", "skye", "ben")}),
     [{"who": "dex", "do": "pose", "pose": "cover", "face": "cry", "at": "w3"},
      {"who": "ivy", "do": "pose", "pose": "hands_on_face", "face": "shock", "at": "w2"},
      {"who": "skye", "do": "face", "face": "grin", "at": "w5"},
      {"who": "ben", "do": "pose", "pose": "point", "face": "grin", "at": "w6"}],
     sizes={"dex": 0.45, "ben": 0.72},
     props=[{"prop": "platform_sneakers", "pos": [SNEAK[0], SNEAK[1], 0], "yaw": -90}], life=[0, 0],
     shots=[{"at": "w0", "on": {"x": SNEAK[0], "y": SNEAK[1]}, "size": "medium", "height": "chest", "az": 30},
            {"at": "w3", "on": "dex", "size": "medium", "height": "chest", "az": 10}])
# 21 the trophy in Dex's locker (south bank)
beat("The trophy was in his locker.", "school_hall",
     {"principal": [LOCK_X + 1.2, -5.2, 20], "dex": [LOCK_X - 1.8, -5.0, 30]},
     [{"who": "principal", "do": "hold", "item": "trophy", "at": 0},
      {"who": "principal", "do": "face", "face": "happy", "at": 0},
      {"who": "dex", "do": "face", "face": "sad", "at": "w2"}],
     sizes={"dex": 0.45}, life=[0, 0],
     shots=[{"at": "w0", "on": ["principal", "dex"], "size": "group", "height": "chest", "az": 0,
             "world_az": True}])
# 22 Milo is taller than Kubo now
beat("Now Milo's taller than me.", "school_hall",
     {"milo": [2.4, 0.5, -20], "kubo": [-2.2, 0.5, 20]},
     [{"who": "milo", "do": "pose", "pose": "flex_r", "face": "smug", "at": "w1"},
      {"who": "kubo", "do": "look", "nod": -18, "at": "w2"},
      {"who": "kubo", "do": "face", "face": "happy", "at": "w2"}],
     sizes={"milo": 1.3}, life=[2, 0],
     shots=[{"at": "w0", "on": ["milo", "kubo"], "size": "group", "height": "chest", "az": 0, "world_az": True}])
# 23 Dex on a step ladder at his locker
beat("And Dex? He needs a ladder to reach his locker.", "school_hall",
     {"dex": [LOCK_X, -6.7, 180]},
     [{"who": "dex", "do": "pose", "pose": "hold_forward", "face": "sad", "at": "w4"}],
     sizes={"dex": 0.45}, flying={"dex": 4.25}, stuck=["dex"],
     props=[{"prop": "step_ladder", "pos": [LOCK_X, -6.7, 0], "yaw": 0}], life=[2, 0],
     shots=[{"at": "w0", "on": "dex", "size": "medium", "height": "chest", "az": 0, "world_az": True},
            {"at": "w5", "on": "dex", "size": "medium", "height": "shoulder", "az": 25, "world_az": True}])

json.dump({"cast": cast, "beats": B}, open(sys.argv[1], "w"), indent=1)
print(len(B), "beats")
