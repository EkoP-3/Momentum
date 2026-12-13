import json, sys
B = []
def beat(text, set_, place, do, **kw):
    b = dict(text=text, set=set_, place=place, do=do); b.update(kw); B.append(b)

cast = {"kubo": "kubo", "mia": "mia", "milo": "milo", "dex": "kai", "teacher": "teacher",
        "kai": "theo", "nora": "nora", "ivy": "ivy"}   # role -> avatar (Dex wears the yellow-hoodie "kai" look)

# 0 hook: Mia says his name, Dex lifts off the hallway floor (motion from frame 1)
beat("In this town, when your crush says your name, you float.", "school_hall",
     {"dex": [0, 0.5, 20], "mia": [5.5, 1.8, 70], "kai": [-11, -3.5, 30]},
     [{"who": "dex", "do": "float", "h": 3.6, "dur": 1.0, "at": "w0"},
      {"who": "mia", "do": "wave", "face": "happy", "at": "w0"},
      {"who": "dex", "do": "pose", "pose": "both_arms_up", "face": "love", "at": "w9"}],
     flying={"kai": 6.5}, floating=["kai"], life=[4, 2],
     shots=[{"at": "w0", "on": "dex", "size": "medium", "height": "ground", "az": 15, "follow": True},
            {"at": "w5", "on": "mia", "size": "medium", "height": "chest", "az": 10},
            {"at": "w9", "on": "dex", "size": "medium", "height": "ground", "az": -25, "punch": "w10"}])
# 1
beat("I've never left the floor.", "school_hall",
     {"kubo": [0, 0.5, 0], "kai": [-6, -3, 25]},
     [{"who": "kubo", "do": "face", "face": "worried", "at": "w0"},
      {"who": "kubo", "do": "jump", "height": 1.2, "at": "w1"}],
     flying={"kai": 5.5}, floating=["kai"], life=[3, 1],
     shots=[{"at": "w0", "on": "kubo", "size": "medium", "height": "chest", "az": 10},
            {"at": "w3", "on": "kubo", "size": "close", "height": "ground", "az": -20}])
# 2
beat("Dex floats to class every morning.", "school_hall",
     {"dex": [-14, 1.0, -90]},
     [{"who": "dex", "do": "glide", "to": [9, 1.0], "dur": 1.6, "at": "w0"},
      {"who": "dex", "do": "face", "face": "smug", "at": "w0"}],
     flying={"dex": 3.4}, floating=["dex"], life=[5, 2],
     shots=[{"at": "w0", "on": "dex", "size": "medium", "height": "chest", "az": 55, "follow": True},
            {"at": "w4", "on": "dex", "size": "wide", "height": "ground", "az": -40, "follow": True}])
# 3 teacher pressed against the ceiling (hall ceiling at 12 studs)
beat("Our teacher got stuck on the ceiling for a week.", "school_hall",
     {"teacher": [0, 0, 0], "milo": [-3.5, 2.5, -15], "nora": [3.2, 2.8, 15]},
     [{"who": "teacher", "do": "pose", "pose": "both_arms_up", "face": "worried", "at": 0},
      {"who": "milo", "do": "pose", "pose": "hands_on_head", "face": "shock", "at": "w2"},
      {"who": "nora", "do": "look", "nod": -30, "at": "w1"},
      {"who": "nora", "do": "face", "face": "laugh", "at": "w6"}],
     flying={"teacher": 6.75}, stuck=["teacher"], life=[3, 0],
     signs=[{"text": "DAY 7", "pos": [2.6, 0.5, 9.8], "show": "w8"}],
     shots=[{"at": "w0", "on": "teacher", "size": "medium", "height": "ground", "az": 25},
            {"at": "w5", "on": ["milo", "nora", "teacher"], "size": "group", "height": "ground", "az": 0, "world_az": True}])
# 4 Kubo walking to school, hopping on every word
beat("And me? Feet on the ground. Every. Single. Day.", "school_front",
     {"kubo": [-9, 1.0, -90]},
     [{"who": "kubo", "do": "walk", "to": [3, 1.0], "at": "w0"},
      {"who": "kubo", "do": "face", "face": "worried", "at": "w0"},
      {"who": "kubo", "do": "hop", "at": "w6"},
      {"who": "kubo", "do": "hop", "at": "w7"},
      {"who": "kubo", "do": "hop", "at": "w8"},
      {"who": "kubo", "do": "face", "face": "sad", "at": "w8+0.3"}],
     bus="w1", life=[3, 2],
     shots=[{"at": "w0", "on": "kubo", "size": "medium", "height": "chest", "az": 30, "follow": True},
            {"at": "w2", "on": "kubo", "size": "close", "height": "ground", "az": -15, "follow": True},
            {"at": "w6", "on": "kubo", "size": "wide", "height": "chest", "az": 10, "follow": True}])
# 5
beat('My best friend Milo says it\'s because Mia doesn\'t know my name. She calls me "hoodie kid."', "school_hall",
     {"kubo": [-1.8, 0.8, -35], "milo": [1.8, 0.8, 35], "mia": [11, -3.5, 0]},
     [{"who": "milo", "do": "face", "face": "smug", "at": "w3"},
      {"who": "milo", "do": "point", "xy": [11, -3.5], "at": "w7"},
      {"who": "kubo", "do": "look", "turn": -40, "at": "w7+0.1"},
      {"who": "mia", "do": "wave", "face": "happy", "at": "w12"},
      {"who": "kubo", "do": "face", "face": "worried", "at": "w15"}],
     life=[3, 1],
     shots=[{"at": "w0", "on": ["kubo", "milo"], "size": "group", "height": "chest", "az": 0, "world_az": True},
            {"at": "w7", "on": "mia", "size": "medium", "height": "chest", "az": 0},
            {"at": "w12", "on": "mia", "size": "close", "height": "chest", "az": 10},
            {"at": "w15", "on": "kubo", "size": "close", "height": "chest", "az": 0, "punch": "w15+0.1"}])
# 6 the secret rule, shown in the cafeteria
beat("But there's one rule nobody talks about. If she says it twice, you come back down.", "cafeteria",
     {"kai": [2.4, 0.5, 40], "nora": [-2.4, 0.5, -40]},
     [{"who": "kai", "do": "face", "face": "love", "at": 0},
      {"who": "nora", "do": "face", "face": "smug", "at": "w2"},
      {"who": "nora", "do": "point", "xy": [2.2, 0.5], "at": "w9"},
      {"who": "nora", "do": "point", "xy": [2.2, 0.5], "at": "w11"},
      {"who": "kai", "do": "land", "dur": 0.5, "at": "w13"},
      {"who": "kai", "do": "face", "face": "shock", "at": "w13"}],
     flying={"kai": 3.2}, floating=["kai"], life=[2, 2],
     shots=[{"at": "w0", "on": ["kai", "nora"], "size": "group", "height": "chest", "az": 0, "world_az": True},
            {"at": "w4", "on": "nora", "size": "close", "height": "chest", "az": 15},
            {"at": "w9", "on": ["kai", "nora"], "size": "group", "height": "ground", "az": -20, "world_az": True},
            {"at": "w13", "on": "kai", "size": "medium", "height": "chest", "az": -30, "follow": True}])
# 7 fire drill
beat("Then came the fire drill.", "school_hall",
     {"kubo": [-6, 1.0, -90], "milo": [-9, -1.5, -90]},
     [{"who": "kubo", "do": "run", "to": [6, 1.0], "at": "w0"},
      {"who": "milo", "do": "run", "to": [3, -1.5], "at": "w0"},
      {"who": "kubo", "do": "face", "face": "shock", "at": "w0"},
      {"do": "sfx", "name": "fire_alarm", "gain": 0.3, "dur": 2.5, "at": "w3"}],
     life=[6, 0], sfx=[],
     shots=[{"at": "w0", "on": "kubo", "size": "medium", "height": "chest", "az": 40, "follow": True}])
# 8 lined up outside
beat("Everyone lined up outside.", "school_front",
     {"teacher": [-11, 0.2, 15], "kubo": [-7.0, 1.2, 0], "milo": [-3.5, 1.2, 0], "mia": [0.0, 1.2, 0],
      "nora": [3.5, 1.2, 0], "kai": [7.0, 1.2, 0]},
     [{"who": "teacher", "do": "point", "xy": [0, 1.2], "face": "worried", "at": "w1"}],
     life=[0, 2],
     shots=[{"at": "w0", "on": ["kubo", "milo", "mia", "nora", "kai"], "size": "group", "height": "chest", "az": -55, "world_az": True},
            {"at": "w2", "on": ["teacher", "kubo"], "size": "group", "height": "chest", "az": 30, "world_az": True}])
# 9 Dex over the flagpole (pole at -22, -29, top 18 studs)
beat("Dex was showing off, floating above the flagpole.", "school_front",
     {"dex": [-22, -28.6, 15]},
     [{"who": "dex", "do": "pose", "pose": "flex_r", "face": "smug", "at": "w1"},
      {"who": "dex", "do": "pose", "pose": "both_arms_up", "face": "grin", "at": "w5"}],
     flying={"dex": 18.6}, floating=["dex"], life=[0, 0],
     frames=[{"name": "flagpole", "pos": [-22, -29, 0], "size": [5, 1, 18]}],
     shots=[{"at": "w0", "on": "dex", "size": "medium", "height": "chest", "az": 0},
            {"at": "w4", "on": ["dex", "prop:flagpole"], "size": 0.9, "height": "ground", "az": 0, "world_az": True}])
# 10 wind
beat("Then the wind took him. Higher. And higher.", "school_front",
     {"dex": [-22, -28.6, 15], "kubo": [-1.6, 1.2, 180], "mia": [1.6, 1.2, 180]},
     [{"who": "dex", "do": "face", "face": "shock", "at": "w2"},
      {"who": "dex", "do": "glide", "to": [-8, -40], "dur": 1.4, "at": "w3"},
      {"who": "dex", "do": "fly", "h": 24, "dur": 0.6, "at": "w5"},
      {"who": "dex", "do": "fly", "h": 31, "dur": 0.6, "at": "w7"},
      {"who": "kubo", "do": "face", "face": "shock", "at": "w5"},
      {"who": "kubo", "do": "look", "nod": -25, "at": "w4"},
      {"who": "mia", "do": "look", "nod": -25, "at": "w4"},
      {"who": "mia", "do": "face", "face": "worried", "at": "w5"}],
     flying={"dex": 18.6}, floating=["dex"], life=[0, 0], sfx=[["whoosh", "w2", 0.8]],
     shots=[{"at": "w0", "on": "dex", "size": "medium", "height": "chest", "az": 20},
            {"at": "w3", "on": "dex", "size": "wide", "height": "ground", "az": 0, "follow": True},
            {"at": "w5", "on": ["kubo", "mia"], "size": "group", "height": "ground", "az": 180, "world_az": True}])
# 11 his crush at home, sick in bed
beat("His crush was home sick.", "bedroom",
     {"ivy": [-5.9, -3.0, -90]},
     [{"who": "ivy", "do": "lie", "on": "bed", "face": "sad", "at": 0}],
     life=[0, 0],
     shots=[{"at": "w0", "on": "ivy", "size": "medium", "height": "high", "az": 0}])
# 12
beat("Nobody could bring him down.", "school_front",
     {"teacher": [-6.3, -2.6, 15], "milo": [-2.2, 1.6, 0], "kai": [2.2, 1.6, 0], "nora": [6.3, -2.6, -15]},
     [{"who": "teacher", "do": "pose", "pose": "shrug", "face": "worried", "at": "w0"},
      {"who": "milo", "do": "look", "nod": -25, "at": "w0"},
      {"who": "milo", "do": "pose", "pose": "both_arms_up", "face": "shock", "at": "w1"},
      {"who": "kai", "do": "look", "nod": -25, "at": "w0"},
      {"who": "kai", "do": "pose", "pose": "hands_on_head", "face": "shock", "at": "w2"},
      {"who": "nora", "do": "look", "nod": -30, "at": "w0"},
      {"who": "nora", "do": "face", "face": "worried", "at": "w0"}],
     life=[0, 0],
     shots=[{"at": "w0", "on": ["milo", "kai"], "size": "group", "height": "chest", "az": -12, "world_az": True}])
# 13 Kubo runs to Mia
beat('So I ran to Mia and told her my name. "Kubo," she said.', "school_front",
     {"kubo": [-11, 1.2, -90], "mia": [1.9, 1.2, 55]},
     [{"who": "kubo", "do": "run", "to": [-2.2, 1.2], "at": "w1"},
      {"who": "kubo", "do": "face", "face": "worried", "at": "w6"},
      {"who": "kubo", "do": "turn", "yaw": -50, "at": "w5"},
      {"who": "mia", "do": "face", "face": "love", "at": "w10"},
      {"who": "mia", "do": "point", "xy": [-2.2, 1.2], "at": "w10"}],
     life=[2, 1],
     shots=[{"at": "w0", "on": "kubo", "size": "medium", "height": "chest", "az": 35, "follow": True},
            {"at": "w6", "on": ["kubo", "mia"], "size": "group", "height": "chest", "az": 0, "world_az": True},
            {"at": "w10", "on": "mia", "size": "close", "height": "chest", "az": -35, "punch": "w10+0.05"}])
# 14 the float
beat("And for the first time... my feet left the ground.", "school_front",
     {"kubo": [-1.9, 1.2, -25], "mia": [1.9, 1.2, 50]},
     [{"who": "kubo", "do": "face", "face": "shock", "at": "w2"},
      {"who": "kubo", "do": "float", "h": 2.8, "dur": 1.0, "face": "love", "at": "w6"},
      {"who": "mia", "do": "face", "face": "happy", "at": "w7"}],
     life=[0, 2],
     shots=[{"at": "w0", "on": "kubo", "size": "close", "height": "chest", "az": 10},
            {"at": "w5", "on": "kubo", "size": "medium", "height": "ground", "az": -15, "follow": True},
            {"at": "w8", "on": ["kubo", "mia"], "size": "group", "height": "ground", "az": 0, "world_az": True}])
# 15 the rescue in the sky
beat('I flew up, grabbed Dex by the hoodie, and Mia yelled it again. "KUBO!"', "school_front",
     {"kubo": [-2.5, 1.0, 0], "dex": [3.4, -1.5, 15], "mia": [8, 3.5, 200]},
     [{"who": "kubo", "do": "fly", "h": 15.0, "dur": 0.8, "at": "w0"},
      {"who": "kubo", "do": "glide", "to": [0.9, -1.3], "dur": 0.8, "at": "w1"},
      {"who": "kubo", "do": "pose", "pose": "hold_forward", "face": "epic", "at": "w3"},
      {"who": "dex", "do": "face", "face": "teary", "at": "w0"},
      {"who": "mia", "do": "look", "nod": -30, "at": "w8"},
      {"who": "mia", "do": "face", "face": "scream", "at": "w13"},
      {"who": "mia", "do": "pose", "pose": "both_arms_up", "at": "w13"}],
     flying={"kubo": 2.8, "dex": 15.2}, floating=["dex"], life=[0, 0], contacts=[["kubo", "dex", "w2", 9.0]],
     shots=[{"at": "w0", "on": ["kubo", "dex"], "size": "group", "height": "ground", "az": 0, "world_az": True},
            {"at": "w3", "on": ["kubo", "dex"], "size": "group", "height": "chest", "az": 0, "world_az": True},
            {"at": "w9", "on": "mia", "size": "medium", "height": "chest", "az": 0},
            {"at": "w13", "on": "mia", "size": "close", "height": "chest", "az": 0, "punch": "w13+0.05"}])
# 16 into the bushes
beat("We dropped right into the bushes.", "school_front",
     {"kubo": [-1.6, -3.6, 0], "dex": [1.6, -3.6, 0]},
     [{"who": "kubo", "do": "drop", "height": 12, "time": 0.6, "face": "dizzy", "at": "w4"},
      {"who": "dex", "do": "drop", "height": 12, "time": 0.6, "face": "dizzy", "at": "w4+0.08"}],
     props=[{"prop": "bush", "name": "bushes", "pos": [0, -1.6, 0]}], contacts=[["kubo", "dex", "w3", 9.0]],
     life=[0, 2],
     shots=[{"at": "w0", "on": "prop:bushes", "size": "wide", "height": "ground", "az": 0, "kick": "w4"}])
# 17
beat('Now Dex calls me "lil bro."', "school_hall",
     {"kubo": [-1.9, 0.8, -30], "dex": [1.9, 0.8, 30]},
     [{"who": "dex", "do": "face", "face": "smug", "at": 0},
      {"who": "dex", "do": "point", "xy": [-1.9, 0.8], "at": "w2"},
      {"who": "kubo", "do": "face", "face": "smug", "at": "w4"}],
     life=[3, 1],
     shots=[{"at": "w0", "on": ["kubo", "dex"], "size": "group", "height": "chest", "az": 0, "world_az": True},
            {"at": "w4", "on": "kubo", "size": "close", "height": "chest", "az": 15}])
# 18
beat("And Mia? She hasn't stopped saying my name.", "school_hall",
     {"kubo": [-2.2, 0.8, -35], "mia": [2.2, 0.8, 35]},
     [{"who": "mia", "do": "wave", "face": "love", "at": "w0"},
      {"who": "kubo", "do": "float", "h": 2.2, "dur": 0.8, "face": "joy", "at": "w2"},
      {"who": "mia", "do": "point", "xy": [-2.2, 0.8], "face": "happy", "at": "w6"}],
     life=[3, 1],
     shots=[{"at": "w0", "on": "mia", "size": "medium", "height": "chest", "az": 0},
            {"at": "w3", "on": ["kubo", "mia"], "size": "group", "height": "ground", "az": 0, "world_az": True}])
# 19 ending: Kubo glides down the hall above everyone
beat("I haven't touched the floor since.", "school_hall",
     {"kubo": [-10, 0.5, -90], "dex": [-4, -3.5, 20], "milo": [3, -3.8, 20]},
     [{"who": "kubo", "do": "glide", "to": [6, 0.5], "dur": 1.3, "at": "w0"},
      {"who": "kubo", "do": "face", "face": "joy", "at": "w0"},
      {"who": "dex", "do": "wave", "face": "grin", "at": "w2"}],
     flying={"kubo": 3.0}, floating=["kubo"], life=[0, 0],
     shots=[{"at": "w0", "on": "kubo", "size": "medium", "height": "ground", "az": 50, "follow": True}])

json.dump({"cast": cast, "beats": B}, open(sys.argv[1], "w"), indent=1)
print(len(B), "beats")
