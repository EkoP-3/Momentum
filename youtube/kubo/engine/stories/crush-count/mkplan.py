"""Crush Count: a number over every head = how many people have a crush on you. Kubo's says 0."""
import json, sys
B = []


def beat(text, set_, place, do, counters=None, noding=(), **kw):
    b = dict(text=text, set=set_, place=place, do=do); b.update(kw)
    if counters:
        b["counters"] = [dict(over=k, keys=v if isinstance(v[0], list) else [v], ding=k not in noding,
                              **({"dz": 1.2} if k == "brick" else {})) for k, v in counters.items()]
    B.append(b)


C0 = lambda n: [0, str(n)]                     # a counter already showing n when the beat starts  # noqa: E731
RED = "#ef4444"
GREEN = "#22c55e"

cast = {"kubo": "kubo", "dex": "kai", "mia": "mia", "milo": "milo", "brick": "red", "teacher": "teacher",
        "janitor": "gary", "lunch1": "lunchlady", "lunch2": "mom", "lunch3": "rosa", "grandma": "grandma",
        "newkid": "remy", "nora": "nora", "ben": "ben", "zoe": "zoe", "holly": "holly", "ivy": "ivy", "skye": "skye",
        "tess": "tess", "theo": "theo"}

# 0 hook: a hallway of kids, numbers pop over every head one by one
beat("In this town, a number above your head shows how many people have a crush on you.", "school_hall",
     {"nora": [-4.8, 1.0, 10], "ben": [-1.6, -0.4, -10], "zoe": [2.1, 1.0, 15], "holly": [5.2, -0.2, -15]},
     [{"who": "zoe", "do": "look", "nod": 30, "at": "w4"},
      {"who": "ben", "do": "pose", "pose": "flex_r", "face": "smug", "at": "w9"},
      {"who": "holly", "do": "face", "face": "happy", "at": "w12"}],
     counters={"nora": ["w3", "12"], "ben": ["w4+0.15", "4"], "zoe": ["w5", "27"], "holly": ["w5+0.2", "8"]},
     life=[3, 1],
     shots=[{"at": "w0", "on": ["ben", "zoe"], "size": "group", "height": "chest", "az": 10, "world_az": True},
            {"at": "w9", "on": ["nora", "ben", "zoe", "holly"], "size": "group", "height": "chest", "az": 0,
             "world_az": True}])
# 1 Kubo: zero
beat("Mine says zero.", "school_hall",
     {"kubo": [0, 0.6, 0]},
     [{"who": "kubo", "do": "face", "face": "sad", "at": 0},
      {"who": "kubo", "do": "look", "nod": 30, "at": "w1"}],
     counters={"kubo": C0(0)}, life=[2, 1],
     shots=[{"at": "w0", "on": "kubo", "size": "medium", "height": "chest", "az": 10, "punch": "w2"}])
# 2 Dex walks in at 99, the girls sigh, one faints
beat("Dex has ninety-nine. When he walks in, the whole hallway sighs.", "school_hall",
     {"dex": [-12, 0.6, -90], "ivy": [-2.2, -3.0, 10], "skye": [1.4, -3.2, -5], "tess": [5.2, -3.0, -20]},
     [{"who": "dex", "do": "walk", "to": [3.0, 0.4], "at": 0},
      {"who": "dex", "do": "face", "face": "smug", "at": 0},
      {"who": "ivy", "do": "pose", "pose": "hands_on_face", "face": "love", "at": "w5"},
      {"who": "skye", "do": "pose", "pose": "hands_on_face", "face": "love", "at": "w6"},
      {"who": "tess", "do": "fall", "face": "love", "at": "w9"}],
     counters={"dex": C0(99), "ivy": C0(5), "skye": C0(9), "tess": C0(3)},
     life=[0, 1],
     shots=[{"at": "w0", "on": "dex", "size": "medium", "height": "chest", "az": -45, "world_az": True, "follow": True},
            {"at": "w5", "on": ["dex", "ivy", "skye"], "size": "group", "height": "chest", "az": -30, "world_az": True}])
# 3 teacher 1 + janitor 1, both look away
beat("Our teacher has a one. It's the janitor. They both pretend they don't know.", "school_hall",
     {"teacher": [-2.4, 0.6, 30], "janitor": [3.4, 1.2, -40]},
     [{"who": "teacher", "do": "face", "face": "happy", "at": 0},
      {"who": "janitor", "do": "pose", "pose": "scrub", "at": 0, "keep": True},
      {"who": "teacher", "do": "face", "face": "blushing", "at": "w5"},
      {"who": "janitor", "do": "face", "face": "blushing", "at": "w6"},
      {"who": "teacher", "do": "turn", "yaw": -60, "at": "w8"},
      {"who": "janitor", "do": "turn", "yaw": 60, "at": "w9"},
      {"who": "teacher", "do": "pose", "pose": "arms_crossed", "face": "sus", "at": "w10"}],
     counters={"teacher": C0(1), "janitor": C0(1)}, life=[2, 0],
     shots=[{"at": "w0", "on": "teacher", "size": "medium", "height": "chest", "az": 10},
            {"at": "w5", "on": ["teacher", "janitor"], "size": "group", "height": "chest", "az": 0, "world_az": True}])
# 4 Milo: 3, all lunch ladies
beat("Milo has three. All lunch ladies.", "cafeteria",
     {"milo": [-2.6, 0.8, 10], "lunch1": [0.2, -2.2, -10], "lunch2": [4.4, -2.6, -15], "lunch3": [7.8, -2.2, -25]},
     [{"who": "milo", "do": "face", "face": "smug", "at": 0},
      {"who": "lunch1", "do": "wave", "at": "w3"},
      {"who": "lunch2", "do": "pose", "pose": "hands_on_face", "face": "love", "at": "w4"},
      {"who": "lunch3", "do": "wave", "at": "w4"},
      {"who": "milo", "do": "pose", "pose": "shrug", "face": "grin", "at": "w5"}],
     counters={"milo": C0(3)}, life=[0, 1],
     shots=[{"at": "w0", "on": "milo", "size": "medium", "height": "chest", "az": 0},
            {"at": "w3", "on": ["milo", "lunch1", "lunch2", "lunch3"], "size": "group", "height": "chest", "az": 0,
             "world_az": True}])
# 5 Brick: zero too, but his hat hides it (counter sits low, half inside the hat)
beat("Brick has a zero too, but he wears a hat over it.", "school_hall",
     {"brick": [0, 0.6, 0]},
     [{"who": "brick", "do": "pose", "pose": "arms_crossed", "face": "smug", "at": 0},
      {"who": "brick", "do": "look", "turn": 30, "at": "w5"},
      {"who": "brick", "do": "face", "face": "sus", "at": "w7"}],
     counters={"brick": C0(0)}, life=[2, 1],
     shots=[{"at": "w0", "on": "brick", "size": "medium", "height": "chest", "az": -10},
            {"at": "w6", "on": "brick", "size": "close", "height": "high", "az": 15}])
# 6 Kubo walks the hall, zero, kids with big numbers pass
beat("And me? Zero. Every. Single. Day.", "school_hall",
     {"kubo": [-8, 0.4, -90], "zoe": [10, -4.2, 90], "ben": [12, 4.2, 90]},
     [{"who": "kubo", "do": "walk", "to": [6, 0.4], "at": 0},
      {"who": "kubo", "do": "face", "face": "sad", "at": 0},
      {"who": "zoe", "do": "walk", "to": [-12, -4.2], "at": 0},
      {"who": "ben", "do": "walk", "to": [-12, 4.2], "at": "w1"},
      {"who": "kubo", "do": "face", "face": "worried", "at": "w3"}],
     counters={"kubo": C0(0), "zoe": C0(27), "ben": C0(4)}, life=[1, 0],
     shots=[{"at": "w0", "on": "kubo", "size": "medium", "height": "chest", "az": -45, "world_az": True, "follow": True},
            {"at": "w3", "on": "kubo", "size": "medium", "height": "chest", "az": -20, "world_az": True, "follow": True, "punch": "w3"},
            {"at": "w4", "on": "kubo", "size": "medium", "height": "high", "az": -55, "world_az": True, "follow": True, "punch": "w4"}])
# 7 Brick laughs and points
beat("Brick laughed, \"Even the class hamster has a two, lil bro.\"", "school_hall",
     {"brick": [-2.8, 0.6, 50], "kubo": [3.2, 0.8, -60]},
     [{"who": "brick", "do": "point", "xy": [3.2, 0.8], "at": 0},
      {"who": "brick", "do": "face", "face": "grin", "at": 0},
      {"who": "kubo", "do": "face", "face": "sad", "at": "w2"},
      {"who": "brick", "do": "pose", "pose": "hips", "face": "smug", "at": "w8"}],
     counters={"brick": C0(0), "kubo": C0(0)}, life=[2, 1],
     shots=[{"at": "w0", "on": "brick", "size": "medium", "height": "chest", "az": 20},
            {"at": "w6", "on": ["brick", "kubo"], "size": "group", "height": "chest", "az": 0, "world_az": True}])
# 8 grandma at home
beat("But my grandma told me something.", "bedroom",
     {"grandma": [-2.3, 0.4, 40], "kubo": [2.3, 0.6, -40]},
     [{"who": "grandma", "do": "face", "face": "happy", "at": 0},
      {"who": "kubo", "do": "face", "face": "sad", "at": 0},
      {"who": "grandma", "do": "pose", "pose": "think", "at": "w3"}],
     counters={"kubo": C0(0)}, life=[0, 0],
     shots=[{"at": "w0", "on": ["grandma", "kubo"], "size": "group", "height": "chest", "az": 0, "world_az": True}])
beat("The number doesn't care how you look. It only moves when someone sees who you really are.", "bedroom",
     {"grandma": [-2.3, 0.4, 40], "kubo": [2.3, 0.6, -40]},
     [{"who": "grandma", "do": "point", "xy": [2.3, 0.6], "at": "w1"},
      {"who": "grandma", "do": "face", "face": "talk", "at": 0},
      {"who": "kubo", "do": "look", "nod": 20, "at": "w7"},
      {"who": "kubo", "do": "face", "face": "worried", "at": "w7"},
      {"who": "grandma", "do": "face", "face": "happy", "at": "w12"},
      {"who": "kubo", "do": "face", "face": "happy", "at": "w14"}],
     counters={"kubo": C0(0)}, life=[0, 0],
     shots=[{"at": "w0", "on": "grandma", "size": "medium", "height": "chest", "az": -15},
            {"at": "w7", "on": ["grandma", "kubo"], "size": "group", "height": "chest", "az": 0, "world_az": True}])
# 9 Friday: busy cafeteria
beat("Then came Friday.", "cafeteria",
     {"kubo": [-5, 0.6, 15], "milo": [-1.6, 0.2, -10], "nora": [4.4, -2.4, -20], "theo": [7.6, -1.0, -40]},
     [{"who": "kubo", "do": "face", "face": "neutral", "at": 0}],
     counters={"kubo": C0(0), "milo": C0(3), "nora": C0(12), "theo": C0(6)}, life=[2, 3],
     shots=[{"at": "w0", "on": ["kubo", "milo", "nora", "theo"], "size": "group", "height": "chest", "az": 0,
             "world_az": True}])
# 10 the new kid trips, tray flies
beat("At lunch, the new kid tripped. His tray flew everywhere.", "cafeteria",
     {"newkid": [-7, 0.0, -90]},
     [{"who": "newkid", "do": "hold", "item": "tray", "at": 0, "until": "w5"},
      {"who": "newkid", "do": "walk", "to": [0.5, 0.0], "at": 0, "stop": False},
      {"who": "newkid", "do": "face", "face": "happy", "at": 0},
      {"who": "newkid", "do": "fall", "face": "shock", "at": "w5"},
      {"do": "sfx", "name": "plate", "gain": 0.8, "at": "w6"}],
     counters={"newkid": C0(2)}, life=[0, 2],
     props=[{"prop": "tray", "pos": [1.0, 0.0, 3.2], "show": "w5",
             "path": [["w5", 1.0, 0.0, 0, 3.2, 0], ["w5+0.3", 2.2, 0.8, 140, 5.6, 200], ["w6", 3.4, 1.6, 35, 0.05, 360]]},
            {"prop": "pizza_slice", "pos": [2.2, -1.4, 0], "yaw": 80, "show": "w6"},
            {"prop": "plates_broken", "pos": [4.2, -0.4, 0], "yaw": 0, "show": "w6"}],
     shots=[{"at": "w0", "on": "newkid", "size": "medium", "height": "chest", "az": -45, "world_az": True, "follow": True},
            {"at": "w5", "on": "newkid", "size": "medium", "height": "chest", "az": 35, "world_az": True}])
# 11 Dex laughs, his number flickers down
beat("Dex laughed. His number flickered. Ninety-eight. Ninety-seven.", "cafeteria",
     {"dex": [0, 1.0, 0]},
     [{"who": "dex", "do": "point", "xy": [0, -6], "at": 0},
      {"who": "dex", "do": "face", "face": "grin", "at": 0},
      {"who": "dex", "do": "face", "face": "shock", "at": "w5"},
      {"who": "dex", "do": "look", "nod": -25, "at": "w5"}],
     counters={"dex": [[0, "99"], ["w4", "98", RED], ["w4+0.12", "99"], ["w4+0.24", "98", RED],
                       ["w4+0.36", "99"], ["w5", "98", RED], ["w6", "97", RED]]},
     noding=["dex"], sfx=[["ui_glitch", "w4", 0.5], ["ui_error", "w5", 0.45], ["ui_error", "w6", 0.45]],
     life=[0, 2],
     shots=[{"at": "w0", "on": "dex", "size": "medium", "height": "chest", "az": 10},
            {"at": "w4", "on": "dex", "size": "medium", "height": "high", "az": -10, "punch": "w5"}])
# 12 everyone laughs; Kubo does not
beat("Everyone laughed with him. Except me.", "cafeteria",
     {"nora": [-6.6, -1.6, 15], "ben": [-2.0, -2.2, 0], "zoe": [2.2, -2.0, -15], "kubo": [7.0, 1.4, 40]},
     [{"who": "nora", "do": "point", "xy": [-2, 4], "at": 0},
      {"who": "ben", "do": "pose", "pose": "hands_on_head", "face": "grin", "at": 0},
      {"who": "zoe", "do": "point", "xy": [-1, 4], "at": "w1"},
      {"who": "nora", "do": "face", "face": "grin", "at": 0},
      {"who": "zoe", "do": "face", "face": "grin", "at": "w1"},
      {"who": "kubo", "do": "face", "face": "angry", "at": "w4"}],
     counters={"nora": C0(12), "ben": C0(4), "zoe": C0(27), "kubo": C0(0)}, life=[0, 1],
     shots=[{"at": "w0", "on": ["nora", "ben", "zoe"], "size": "group", "height": "chest", "az": 0, "world_az": True},
            {"at": "w4", "on": "kubo", "size": "medium", "height": "chest", "az": 15, "punch": "w5"}])
# 13 Kubo helps the new kid up
beat("I knelt down and helped him pick up every single fry.", "cafeteria",
     {"kubo": [5.0, -1.0, 90], "newkid": [-1.4, -1.0, 90]},
     [{"who": "newkid", "do": "lie", "x": -1.4, "y": -1.0, "yaw": 90, "dur": 0.01, "at": 0},
      {"who": "kubo", "do": "walk", "to": [2.4, -1.0], "at": 0},
      {"who": "kubo", "do": "face", "face": "happy", "at": "w2"},
      {"who": "kubo", "do": "help_up", "target": "newkid", "at": "w3"},
      {"who": "newkid", "do": "face", "face": "teary", "at": "w5"}],
     counters={"kubo": C0(0), "newkid": C0(2)}, life=[0, 1],
     props=[{"prop": "tray", "pos": [-1.4, 1.2, 0], "yaw": 35},
            {"prop": "pizza_slice", "pos": [-2.4, -2.6, 0], "yaw": 80}],
     contacts=[["kubo", "newkid", "w3", "end"]],
     shots=[{"at": "w0", "on": ["kubo", "newkid"], "size": "group", "height": "high", "az": 45, "world_az": True},
            {"at": "w5", "on": ["kubo", "newkid"], "size": "medium", "height": "chest", "az": 55, "world_az": True}])
# 14 Ding: Kubo's number turns to 1, the cafeteria goes quiet
beat("And then I heard it. Ding. The whole cafeteria went quiet.", "cafeteria",
     {"kubo": [0, 1.4, 0], "nora": [-6.0, -4.4, 20], "ben": [-2.6, -4.8, 10], "zoe": [2.4, -4.8, -10], "theo": [6.4, -4.4, -20]},
     [{"who": "kubo", "do": "face", "face": "neutral", "at": 0},
      {"who": "kubo", "do": "look", "nod": -35, "at": "w5"},
      {"who": "kubo", "do": "face", "face": "shock", "at": "w5+0.2"},
      {"who": "nora", "do": "face", "face": "shock", "at": "w7"},
      {"who": "ben", "do": "face", "face": "shock", "at": "w7"},
      {"who": "zoe", "do": "pose", "pose": "hands_on_face", "face": "shock", "at": "w8"},
      {"who": "theo", "do": "face", "face": "shock", "at": "w8"}],
     counters={"kubo": [[0, "0"], ["w5", "1", GREEN]], "nora": C0(12), "ben": C0(4), "zoe": C0(27), "theo": C0(6)},
     life=[0, 0],
     shots=[{"at": "w0", "on": "kubo", "size": "medium", "height": "chest", "az": 0},
            {"at": "w6", "on": ["nora", "ben", "zoe", "theo"], "size": "wide", "height": "chest", "az": 0,
             "world_az": True}])
# 15 close on the one
beat("Above my head... a one.", "cafeteria",
     {"kubo": [0, -0.6, 0]},
     [{"who": "kubo", "do": "look", "nod": -40, "at": 0},
      {"who": "kubo", "do": "face", "face": "sparkle", "at": "w3"}],
     counters={"kubo": C0("1") + [GREEN]}, life=[0, 0],
     shots=[{"at": "w0", "on": "kubo", "size": "medium", "height": "high", "az": 10, "move": "push", "amount": 0.3}])
# 16 gossip: who was it?
beat("Huss huss huss. Who was it? Everyone looked around.", "cafeteria",
     {"nora": [-6.2, -1.0, -60], "ben": [-2.6, -1.0, 60], "zoe": [2.4, -1.0, -60], "theo": [6.0, -1.0, 60],
      "holly": [0, 1.8, 0]},
     [{"who": "nora", "do": "pose", "pose": "cover", "face": "sus", "at": 0},
      {"who": "zoe", "do": "pose", "pose": "cover", "face": "sus", "at": "w1"},
      {"who": "ben", "do": "face", "face": "sus", "at": 0},
      {"who": "theo", "do": "face", "face": "sus", "at": "w1"},
      {"who": "nora", "do": "turn", "yaw": 15, "at": "w6"},
      {"who": "ben", "do": "turn", "yaw": -10, "at": "w6+0.15"},
      {"who": "zoe", "do": "turn", "yaw": 10, "at": "w6+0.1"},
      {"who": "theo", "do": "turn", "yaw": -15, "at": "w6+0.2"},
      {"who": "holly", "do": "look", "turn": -60, "at": "w6"},
      {"who": "holly", "do": "look", "turn": 60, "at": "w7"}],
     counters={"nora": C0(12), "ben": C0(4), "zoe": C0(27), "theo": C0(6), "holly": C0(8)}, life=[0, 0],
     shots=[{"at": "w0", "on": ["nora", "ben"], "size": "group", "height": "chest", "az": 10, "world_az": True},
            {"at": "w3", "on": ["zoe", "theo"], "size": "group", "height": "chest", "az": -10, "world_az": True},
            {"at": "w6", "on": ["nora", "ben", "zoe", "theo", "holly"], "size": "wide", "height": "chest", "az": 0,
             "world_az": True}])
# 17 Mia, staring at her tray, bright red
beat("Then I saw Mia. She was staring at her tray. Bright red.", "cafeteria",
     {"kubo": [-3.2, -0.8, 60], "mia": [3.0, 0.6, -120]},
     [{"who": "kubo", "do": "turn", "yaw": 80, "at": 0},
      {"who": "mia", "do": "hold", "item": "tray", "at": 0},
      {"who": "mia", "do": "look", "nod": 40, "at": "w4"},
      {"who": "mia", "do": "face", "face": "blushing", "at": "w4"},
      {"who": "kubo", "do": "face", "face": "shock", "at": "w3"}],
     counters={"mia": C0(14), "kubo": C0("1") + [GREEN]}, life=[0, 1],
     shots=[{"at": "w0", "on": "kubo", "size": "medium", "height": "chest", "az": -30},
            {"at": "w4", "on": "mia", "size": "medium", "height": "chest", "az": 15, "punch": "w10"}])
# 18 her number goes up by one
beat("And above her head, her number went up by one too.", "cafeteria",
     {"mia": [0, 0.4, 0]},
     [{"who": "mia", "do": "hold", "item": "tray", "at": 0},
      {"who": "mia", "do": "face", "face": "blushing", "at": 0},
      {"who": "mia", "do": "look", "nod": -30, "at": "w9"},
      {"who": "mia", "do": "face", "face": "shock", "at": "w9"}],
     counters={"mia": [[0, "14"], ["w9", "15", GREEN]]}, life=[0, 0],
     shots=[{"at": "w0", "on": "mia", "size": "medium", "height": "high", "az": -10, "move": "push", "amount": 0.25}])
# 19 they look at each other
beat("Turns out I wasn't the only one keeping a secret.", "cafeteria",
     {"kubo": [-2.0, 0.2, 35], "mia": [2.0, 0.2, -35]},
     [{"who": "kubo", "do": "face", "face": "blushing", "at": "w2"},
      {"who": "mia", "do": "face", "face": "love", "at": "w4"},
      {"who": "mia", "do": "hold", "item": "tray", "at": 0},
      {"who": "kubo", "do": "pose", "pose": "headscrub", "at": "w6"}],
     counters={"kubo": C0("1") + [GREEN], "mia": C0("15") + [GREEN]}, life=[0, 1],
     shots=[{"at": "w0", "on": ["kubo", "mia"], "size": "group", "height": "chest", "az": 0, "world_az": True}])
# 20 Dex at 80, nobody sighs
beat("Now Dex is at eighty.", "school_hall",
     {"dex": [-6, 0.6, -90], "ivy": [3, -3.2, 10]},
     [{"who": "dex", "do": "walk", "to": [2, 0.4], "at": 0},
      {"who": "dex", "do": "face", "face": "sad", "at": 0},
      {"who": "ivy", "do": "turn", "yaw": 100, "at": "w2"},
      {"who": "dex", "do": "pose", "pose": "shrug", "at": "w3"}],
     counters={"dex": C0(80)}, life=[2, 0],
     shots=[{"at": "w0", "on": "dex", "size": "medium", "height": "chest", "az": -45, "world_az": True, "follow": True}])
# 21 Kubo: still a one, best number in town
beat("And me? Still a one. Best number in town.", "school_hall",
     {"kubo": [-7, 0.4, -90], "milo": [-9.4, 0.6, -90], "mia": [4.6, -2.4, -20]},
     [{"who": "kubo", "do": "walk", "to": [1.5, 0.4], "at": 0},
      {"who": "milo", "do": "walk", "to": [-1.2, 0.6], "at": 0},
      {"who": "kubo", "do": "face", "face": "smug", "at": "w2"},
      {"who": "mia", "do": "wave", "at": "w4"},
      {"who": "mia", "do": "face", "face": "happy", "at": "w4"},
      {"who": "kubo", "do": "face", "face": "joy", "at": "w5"}],
     counters={"kubo": C0("1") + [GREEN], "milo": C0(3), "mia": C0("15") + [GREEN]}, life=[2, 1],
     shots=[{"at": "w0", "on": ["kubo", "milo"], "size": "group", "height": "chest", "az": -45, "world_az": True, "follow": True},
            {"at": "w4", "on": ["kubo", "milo", "mia"], "size": "group", "height": "chest", "az": -30, "world_az": True}])

json.dump({"cast": cast, "beats": B}, open(sys.argv[1], "w"), indent=1)
print(len(B), "beats")
