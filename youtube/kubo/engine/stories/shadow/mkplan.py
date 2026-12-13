import json, sys
B = []
def beat(text, set_, place, do, **kw):
    b = dict(text=text, set=set_, place=place, do=do); b.update(kw)
    for sh in place:                                   # a shadow touching its owner is the point, not a clip
        own = {"brick_big": "brick"}.get(sh, sh[:-3] if sh.endswith("_sh") else None)
        if own and own in place:
            b.setdefault("contacts", []).append([sh, own, 0, 99.0])
    B.append(b)

# role -> avatar; "<avatar>@shadow[:scale]" = that character's living shadow (faceless dark double)
cast = {"kubo": "kubo", "kubo_sh": "kubo@shadow", "milo": "milo", "milo_sh": "milo@shadow",
        "mia": "mia", "mia_sh": "mia@shadow", "dex": "kai", "brick": "red", "brick_sh": "red@shadow",
        "brick_big": "red@shadow:1.8", "teacher": "teacher", "teacher_sh": "teacher@shadow",
        "lunchlady": "lunchlady", "lunch_sh": "lunchlady@shadow", "principal": "principal", "grandma": "grandma",
        "nora": "nora", "nora_sh": "nora@shadow", "ben": "ben", "zoe": "zoe", "theo": "theo"}


def lying(name, x, y, yaw=60, dx=2.2, dy=-0.6):
    """a shadow already lying flat beside its owner at (x, y): (place entry, lie action)"""
    return {name: [x + dx, y + dy, 0]}, {"who": name, "do": "lie", "x": x + dx, "y": y + dy, "yaw": yaw, "dur": 0.01, "at": 0}


# 0 hook: Nora stands still, her shadow jumps and dances beside her
beat("In this town, your shadow does whatever you secretly want.", "school_hall",
     {"nora": [-1.6, 0.8, 15], "nora_sh": [1.6, 0.2, -20]},
     [{"who": "nora_sh", "do": "jump", "height": 1.6, "at": 0},
      {"who": "nora", "do": "face", "face": "shock", "at": "w2"},
      {"who": "nora_sh", "do": "pose", "pose": "both_arms_up", "at": "w5"},
      {"who": "nora_sh", "do": "hop", "at": "w8"}],
     life=[3, 1],
     shots=[{"at": "w0", "on": ["nora", "nora_sh"], "size": "group", "height": "chest", "az": 10, "punch": "w0+0.2"},
            {"at": "w6", "on": "nora_sh", "size": "medium", "height": "ground", "az": -25}])
# 1 Kubo's shadow lies flat, never moved
p, a = lying("kubo_sh", 0, 0.8)
beat("Mine has never moved.", "school_hall",
     dict({"kubo": [0, 0.8, 0]}, **p),
     [a, {"who": "kubo", "do": "face", "face": "sad", "at": 0},
      {"who": "kubo", "do": "look", "nod": 25, "turn": 25, "at": "w1"}],
     life=[2, 0],
     shots=[{"at": "w0", "on": ["kubo", "kubo_sh"], "size": "group", "height": "high", "az": 15}])
# 2 teacher points at the board, her shadow sleeps on the floor
p, a = lying("teacher_sh", 0, 0, yaw=70, dx=2.4, dy=-1.0)
beat("Our teacher's shadow sleeps through every class.", "school_hall",
     dict({"teacher": [0, 0, 0], "theo": [-3.4, 3.4, 160], "zoe": [6.2, 2.6, 200]}, **p),
     [a, {"who": "teacher", "do": "point", "xy": [-6, -3], "at": "w1"},
      {"who": "teacher", "do": "face", "face": "happy", "at": 0},
      {"who": "theo", "do": "look", "nod": 25, "at": "w3"}],
     life=[0, 0],
     shots=[{"at": "w0", "on": ["teacher", "teacher_sh"], "size": "group", "height": "high", "az": 10}])
# 3 Milo's shadow runs off down the hall to the cafeteria
beat("Milo's shadow runs to the cafeteria at nine A.M.", "school_hall",
     {"milo": [-6, 0.8, 0], "milo_sh": [-3.4, 0.8, -90]},
     [{"who": "milo_sh", "do": "run", "to": [12, 0.0], "at": "w1"},
      {"who": "milo", "do": "look", "turn": -60, "at": "w2"},
      {"who": "milo", "do": "pose", "pose": "shrug", "face": "sus", "at": "w5"}],
     life=[3, 1],
     shots=[{"at": "w0", "on": ["milo", "milo_sh"], "size": "group", "height": "chest", "az": 0, "world_az": True},
            {"at": "w2", "on": "milo_sh", "size": "medium", "height": "chest", "az": 60, "follow": True}])
# 4 Mia's shadow points love at Dex
beat("Mia's shadow keeps drawing hearts around Dex.", "school_hall",
     {"mia": [-2.6, 0.6, 20], "mia_sh": [-0.2, -0.9, -60], "dex": [3.2, 0.9, -20]},
     [{"who": "mia", "do": "face", "face": "smug", "at": 0},
      {"who": "mia_sh", "do": "point", "xy": [3.2, 0.9], "at": "w1"},
      {"who": "mia_sh", "do": "pose", "pose": "hands_on_face", "at": "w4"},
      {"who": "dex", "do": "face", "face": "smug", "at": "w5"},
      {"who": "mia", "do": "face", "face": "love", "at": "w5"}],
     life=[2, 1],
     shots=[{"at": "w0", "on": ["mia", "mia_sh", "dex"], "size": "group", "height": "chest", "az": 0, "world_az": True},
            {"at": "w5", "on": "dex", "size": "close", "height": "chest", "az": -15}])
# 5 the lunch lady's shadow eats the fries
beat("The lunch lady's shadow eats everyone's fries.", "cafeteria",
     {"lunchlady": [-2.0, 0.5, 20], "lunch_sh": [1.8, 0.0, -30], "ben": [5.4, 2.6, -120]},
     [{"who": "lunch_sh", "do": "eat", "item": "pizza_slice", "at": 0},
      {"who": "lunchlady", "do": "face", "face": "happy", "at": 0},
      {"who": "ben", "do": "pose", "pose": "hands_on_head", "face": "shock", "at": "w4"}],
     life=[2, 2],
     shots=[{"at": "w0", "on": ["lunchlady", "lunch_sh"], "size": "group", "height": "chest", "az": 0, "world_az": True},
            {"at": "w4", "on": "ben", "size": "medium", "height": "chest", "az": 10}])
# 6 Brick's shadow shoves three kids, one per word
beat("And Brick? His shadow shoves people. Every. Single. Day.", "school_hall",
     {"brick": [-9.0, 2.0, 0], "brick_sh": [0, 0.2, 180], "theo": [-5.6, -2.0, 25], "ben": [0, -4.4, 0],
      "zoe": [5.6, -2.0, -25]},
     [{"who": "brick", "do": "pose", "pose": "arms_crossed", "face": "smug", "at": "w0"},
      {"who": "brick_sh", "do": "turn", "yaw": 125, "at": "w5-0.35"},
      {"who": "brick_sh", "do": "pose", "pose": "hold_forward", "at": "w6-0.15"},
      {"who": "theo", "do": "fall_back", "face": "shock", "at": "w6"},
      {"who": "brick_sh", "do": "turn", "yaw": 180, "at": "w6+0.15"},
      {"who": "ben", "do": "fall_back", "face": "shock", "at": "w7"},
      {"who": "brick_sh", "do": "turn", "yaw": -125, "at": "w7+0.15"},
      {"who": "zoe", "do": "fall_back", "face": "shock", "at": "w8"},
      {"do": "sfx", "name": "punch_light", "gain": 0.6, "at": "w6"},
      {"do": "sfx", "name": "punch_light", "gain": 0.6, "at": "w7"},
      {"do": "sfx", "name": "punch_light", "gain": 0.6, "at": "w8"}],
     life=[0, 0],
     shots=[{"at": "w0", "on": "brick", "size": "medium", "height": "chest", "az": 15},
            {"at": "w5", "on": ["brick_sh", "theo"], "size": "group", "height": "chest", "az": 0, "world_az": True},
            {"at": "w7-0.2", "on": ["brick_sh", "ben"], "size": "group", "height": "high", "az": 50, "world_az": True},
            {"at": "w8-0.2", "on": ["brick_sh", "zoe"], "size": "group", "height": "chest", "az": 0, "world_az": True}])
# 7 Kubo jumps and waves, his shadow stays flat
p, a = lying("kubo_sh", 0, 0.8)
beat("Me? My shadow just stands there.", "school_hall",
     dict({"kubo": [0, 0.8, 0]}, **p),
     [a, {"who": "kubo", "do": "jump", "height": 1.4, "at": "w1"},
      {"who": "kubo", "do": "wave", "face": "happy", "at": "w3"},
      {"who": "kubo", "do": "face", "face": "sad", "at": "w5"}],
     life=[0, 0],
     shots=[{"at": "w0", "on": ["kubo", "kubo_sh"], "size": "group", "height": "high", "az": -20}])
# 8 Milo: boring
p, a = lying("kubo_sh", -1.8, 0.8, yaw=-60, dx=-2.2)
beat("Milo says it means I'm boring.", "school_hall",
     dict({"kubo": [-1.8, 0.8, -35], "milo": [1.9, 0.8, 35]}, **p),
     [a, {"who": "milo", "do": "pose", "pose": "shrug", "face": "sus", "at": "w2"},
      {"who": "kubo", "do": "face", "face": "sad", "at": "w4"}],
     life=[2, 1],
     shots=[{"at": "w0", "on": ["kubo", "milo"], "size": "group", "height": "chest", "az": 0, "world_az": True}])
# 9 Brick: scared + quote
p, a = lying("kubo_sh", -1.8, 0.8, yaw=-60, dx=-2.2)
beat('Brick says it means I\'m scared. "Even your shadow\'s scared of me, lil bro."', "school_hall",
     dict({"kubo": [-1.8, 0.8, -40], "brick": [2.0, 0.8, 40], "brick_sh": [5.0, -1.6, 20]}, **p),
     [a, {"who": "brick", "do": "face", "face": "smug", "at": 0},
      {"who": "brick", "do": "point", "xy": [-1.8, 0.8], "at": "w6"},
      {"who": "brick_sh", "do": "pose", "pose": "flex_r", "at": "w8"},
      {"who": "kubo", "do": "face", "face": "worried", "at": "w6"},
      {"who": "brick", "do": "pose", "pose": "hips", "face": "grin", "at": "w12"}],
     life=[2, 1],
     shots=[{"at": "w0", "on": ["kubo", "brick"], "size": "group", "height": "chest", "az": 0, "world_az": True},
            {"at": "w6", "on": "brick", "size": "close", "height": "chest", "az": -40},
            {"at": "w11", "on": ["brick", "brick_sh"], "size": "group", "height": "ground", "az": -20, "world_az": True}])
# 10 grandma's lesson in the bedroom
p, a = lying("kubo_sh", 1.6, -1.0, yaw=50)
beat("But my grandma told me a shadow that never moves is saving itself for something it really wants.", "bedroom",
     dict({"grandma": [-2.6, -1.0, 30], "kubo": [1.6, -1.0, -40]}, **p),
     [a, {"who": "grandma", "do": "face", "face": "happy", "at": 0},
      {"who": "grandma", "do": "point", "xy": [3.8, -1.6], "at": "w6"},
      {"who": "kubo", "do": "look", "nod": 25, "turn": 30, "at": "w7"},
      {"who": "grandma", "do": "nod", "at": "w13"},
      {"who": "kubo", "do": "face", "face": "sus", "at": "w14"}],
     life=[0, 0],
     shots=[{"at": "w0", "on": ["grandma", "kubo"], "size": "group", "height": "chest", "az": 0, "world_az": True},
            {"at": "w12", "on": "grandma", "size": "medium", "height": "chest", "az": -20, "world_az": True}])
# 11 Friday establishing
beat("Then came Friday.", "school_front",
     {"kubo": [-3, 1.2, -90], "milo": [-4.5, -2.6, -90]},
     [{"who": "kubo", "do": "walk", "to": [4, 1.2], "at": 0},
      {"who": "milo", "do": "walk", "to": [2.5, -2.6], "at": 0}],
     life=[4, 2],
     shots=[{"at": "w0", "on": ["kubo", "milo"], "size": "wide", "height": "ground", "az": -30, "world_az": True}])
# 12 Brick's shadow is bored of shoving kids
beat("Brick's shadow got bored of shoving kids.", "school_hall",
     {"brick_sh": [0, 0, 0], "theo": [-4.6, 0.5, 60], "zoe": [4.8, 0.4, -70]},
     [{"who": "theo", "do": "lie", "x": -4.6, "y": 0.5, "yaw": 100, "dur": 0.01, "at": 0, "face": "dizzy"},
      {"who": "zoe", "do": "lie", "x": 4.8, "y": 0.4, "yaw": -80, "dur": 0.01, "at": 0, "face": "dizzy"},
      {"who": "brick_sh", "do": "pose", "pose": "shrug", "at": "w2"},
      {"who": "brick_sh", "do": "pose", "pose": "think", "at": "w5"}],
     life=[0, 0],
     shots=[{"at": "w0", "on": "brick_sh", "size": "medium", "height": "high", "az": 0}])
# 13 so it starts shoving everything: runs down the hall
beat("So it started shoving everything.", "school_hall",
     {"brick_sh": [-10, 0.5, -90], "kubo": [9.0, -3.0, -60]},
     [{"who": "brick_sh", "do": "run", "to": [4.5, 0.0], "at": 0},
      {"who": "brick_sh", "do": "pose", "pose": "hold_forward", "at": "w4"},
      {"who": "kubo", "do": "face", "face": "shock", "at": "w3"},
      {"do": "sfx", "name": "metal_heavy", "gain": 0.6, "at": "w4"}],
     life=[0, 2],
     shots=[{"at": "w0", "on": "brick_sh", "size": "medium", "height": "chest", "az": 30, "follow": True}])
# 14 lockers, trays, the principal: cafeteria chaos
beat("Lockers. Lunch trays. The principal.", "cafeteria",
     {"brick_sh": [0, 0, 0], "lunchlady": [4.4, 0.8, 60], "principal": [-4.6, 0.8, -60]},
     [{"who": "brick_sh", "do": "pose", "pose": "hold_forward", "at": 0},
      {"who": "lunchlady", "do": "hold", "item": "tray", "at": 0},
      {"who": "brick_sh", "do": "turn", "yaw": -60, "at": "w0+0.3"},
      {"who": "lunchlady", "do": "fall_back", "face": "shock", "at": "w1"},
      {"who": "brick_sh", "do": "turn", "yaw": 60, "at": "w2+0.2"},
      {"who": "principal", "do": "face", "face": "shock", "at": "w2"},
      {"who": "principal", "do": "fall_back", "at": "w4"},
      {"do": "sfx", "name": "metal_heavy", "gain": 0.6, "at": 0},
      {"do": "sfx", "name": "plate", "gain": 0.6, "at": "w1"}],
     life=[0, 2],
     shots=[{"at": "w0", "on": ["brick_sh", "lunchlady"], "size": "group", "height": "chest", "az": -20, "world_az": True},
            {"at": "w3", "on": ["principal", "brick_sh"], "size": "wide", "height": "chest", "az": -20, "world_az": True,
             "punch": "w4"}])
# 15 a teacher dives at it and grabs nothing
beat("Teachers tried to grab it, but you can't grab a shadow.", "school_hall",
     {"brick_sh": [1.5, 0, -90], "teacher": [-5.5, 0.2, -90]},
     [{"who": "teacher", "do": "run", "to": [-2.3, 0.1], "at": 0},
      {"who": "teacher", "do": "face", "face": "angry", "at": 0},
      {"who": "brick_sh", "do": "jump", "dx": 3.5, "height": 1.2, "at": "w3"},
      {"who": "teacher", "do": "fall", "face": "dizzy", "direction": 1, "at": "w4"},
      {"who": "brick_sh", "do": "pose", "pose": "hips", "at": "w8"}],
     life=[0, 2],
     shots=[{"at": "w0", "on": ["teacher", "brick_sh"], "size": "group", "height": "chest", "az": -35, "world_az": True},
            {"at": "w5", "on": ["teacher", "brick_sh"], "size": "group", "height": "high", "az": 0, "world_az": True}])
# 16 Brick yells stop, the shadow keeps going
beat('Brick yelled, "Stop!" But you can\'t stop what you secretly want.', "school_hall",
     {"brick": [-2.2, 1.0, 30], "brick_sh": [3.0, -1.5, -30]},
     [{"who": "brick", "do": "pose", "pose": "hands_on_head", "face": "shock", "at": "w1"},
      {"who": "brick_sh", "do": "pose", "pose": "flex_l", "at": "w4"},
      {"who": "brick", "do": "face", "face": "worried", "at": "w6"}],
     life=[0, 1],
     shots=[{"at": "w0", "on": "brick", "size": "close", "height": "chest", "az": 10, "punch": "w2"},
            {"at": "w3", "on": ["brick", "brick_sh"], "size": "group", "height": "chest", "az": 0, "world_az": True}])
# 17 it goes for Milo
beat("Then it went for Milo.", "school_hall",
     {"brick_sh": [-8, -0.5, -90], "milo": [3.5, 0.6, 90]},
     [{"who": "brick_sh", "do": "walk", "to": [-1.2, 0.0], "at": 0},
      {"who": "milo", "do": "face", "face": "shock", "at": "w4"},
      {"who": "milo", "do": "backwards", "dist": 1.5, "dur": 0.8, "at": "w4"}],
     life=[0, 0],
     shots=[{"at": "w0", "on": "brick_sh", "size": "medium", "height": "chest", "az": 40, "follow": True},
            {"at": "w4", "on": "milo", "size": "close", "height": "chest", "az": 55}])
# 18 huge, dark, right over him
beat("Huge. Dark. Right over him.", "school_hall",
     {"milo": [0.5, 2.0, 170], "brick_big": [-1.2, -4.5, 10]},
     [{"who": "brick_big", "do": "pose", "pose": "both_arms_up", "at": "w0"},
      {"who": "milo", "do": "look", "nod": -35, "at": 0},
      {"who": "milo", "do": "face", "face": "shock", "at": 0},
      {"who": "milo", "do": "pose", "pose": "cover", "at": "w2"},
      {"do": "sfx", "name": "metal_heavy", "gain": 0.4, "at": "w0"}],
     life=[0, 0],
     shots=[{"at": "w0", "on": ["milo", "brick_big"], "size": "group", "height": "ground", "az": 35, "punch": "w1"}])
# 19 for the first time, Kubo's shadow stands up
p, a = lying("kubo_sh", 0, 0.8)
beat("And for the first time in my life... my shadow moved.", "school_hall",
     dict({"kubo": [0, 0.8, 0]}, **p),
     [a, {"who": "kubo", "do": "face", "face": "worried", "at": 0},
      {"who": "kubo_sh", "do": "get_up", "at": "w8"},
      {"who": "kubo", "do": "face", "face": "shock", "at": "w9"},
      {"do": "sfx", "name": "whoosh", "gain": 0.6, "at": "w8"}],
     life=[0, 0],
     shots=[{"at": "w0", "on": "kubo", "size": "close", "height": "chest", "az": 0},
            {"at": "w7", "on": ["kubo", "kubo_sh"], "size": "group", "height": "high", "az": 15}])
# 20 it runs faster than me
beat("It ran faster than me.", "school_hall",
     {"kubo_sh": [-8, 0.0, -90], "kubo": [-11, 1.5, -90]},
     [{"who": "kubo_sh", "do": "run", "to": [8, 0.0], "at": 0},
      {"who": "kubo", "do": "run", "to": [-2, 1.5], "at": "w1"},
      {"who": "kubo", "do": "face", "face": "shock", "at": 0}],
     life=[0, 0],
     shots=[{"at": "w0", "on": "kubo_sh", "size": "medium", "height": "chest", "az": 35, "follow": True}])
# 21 jumps on Brick's shadow and pins it
beat("It jumped on Brick's shadow and pinned it to the floor.", "school_hall",
     {"kubo_sh": [-4.5, 0.0, -90], "brick_sh": [0.5, 0.0, 90], "milo": [6.8, 3.2, -150]},
     [{"who": "kubo_sh", "do": "jump", "dx": 3.6, "height": 1.8, "at": "w0"},
      {"who": "brick_sh", "do": "fall_back", "at": "w3"},
      {"who": "kubo_sh", "do": "drop", "height": 0.8, "time": 0.25, "at": "w3+0.15"},
      {"who": "milo", "do": "face", "face": "shock", "at": "w4"}],
     contacts=[["kubo_sh", "brick_sh", "w2", 9.0]],
     life=[0, 0],
     shots=[{"at": "w0", "on": ["kubo_sh", "brick_sh"], "size": "wide", "height": "chest", "az": 0, "world_az": True,
             "punch": "w3+0.2"}])
# 22 kicked, twisted, didn't let go
beat("Brick's shadow kicked. It twisted. Mine didn't let go.", "school_hall",
     {"brick_sh": [0, 0, 0], "kubo_sh": [0, 0.3, 0]},
     [{"who": "brick_sh", "do": "lie", "x": 0, "y": 0, "yaw": 90, "dur": 0.01, "at": 0},
      {"who": "kubo_sh", "do": "lie", "x": 0.1, "y": 0.3, "z": 0.9, "yaw": 90, "dur": 0.01, "at": 0},
      {"do": "sfx", "name": "punch_light", "gain": 0.5, "at": "w2"},
      {"do": "sfx", "name": "punch_light", "gain": 0.5, "at": "w4"}],
     contacts=[["kubo_sh", "brick_sh", 0, 9.0]],
     life=[0, 0],
     shots=[{"at": "w0", "on": ["brick_sh", "kubo_sh"], "size": "medium", "height": "chest", "az": 20},
            {"at": "w4", "on": ["brick_sh", "kubo_sh"], "size": "medium", "height": "ground", "az": -35}])
# 23 the whole school went quiet
beat("The whole school went quiet.", "school_hall",
     {"kubo": [-3.8, 1.5, 10], "milo": [0, 1.8, 0], "mia": [3.8, 1.5, -10], "teacher": [-7.6, 0.5, 20]},
     [{"who": "kubo", "do": "face", "face": "shock", "at": 0},
      {"who": "mia", "do": "face", "face": "shock", "at": 0},
      {"who": "teacher", "do": "face", "face": "shock", "at": 0}],
     life=[0, 3],
     shots=[{"at": "w0", "on": ["kubo", "milo", "mia"], "size": "group", "height": "ground", "az": 0, "world_az": True,
             "move": "push", "amount": 0.25}])
# 24 Kubo and Milo, Kubo's shadow now standing with them
beat("Turns out I did want something. I wanted my best friend safe.", "school_hall",
     {"kubo": [-1.6, 0.8, -30], "milo": [1.8, 0.8, 30], "kubo_sh": [-4.6, -1.0, -20]},
     [{"who": "kubo", "do": "face", "face": "happy", "at": 0},
      {"who": "kubo_sh", "do": "pose", "pose": "hips", "at": "w1"},
      {"who": "milo", "do": "face", "face": "joy", "at": "w6"},
      {"who": "milo", "do": "wave", "at": "w8"}],
     life=[2, 1],
     shots=[{"at": "w0", "on": ["kubo", "kubo_sh"], "size": "group", "height": "chest", "az": 15, "world_az": True},
            {"at": "w5", "on": ["kubo", "milo"], "size": "group", "height": "chest", "az": 0, "world_az": True}])
# 25 Brick's shadow follows Kubo's like a lil bro
beat("Now Brick's shadow follows mine around like a lil bro.", "school_hall",
     {"kubo_sh": [-8, 0.0, -90], "brick_sh": [-11, 0.0, -90], "kubo": [-6, 2.4, -90]},
     [{"who": "kubo_sh", "do": "walk", "to": [6, 0.0], "at": 0},
      {"who": "brick_sh", "do": "walk", "to": [2.5, 0.0], "at": "w1"},
      {"who": "kubo", "do": "walk", "to": [8, 2.4], "at": 0},
      {"who": "kubo", "do": "face", "face": "smug", "at": "w5"}],
     life=[2, 2],
     shots=[{"at": "w0", "on": ["kubo_sh", "brick_sh"], "size": "wide", "height": "chest", "az": 30, "world_az": True,
             "follow": True}])
# 26 Milo's shadow still at the cafeteria, eating
beat("And Milo's shadow? Still at the cafeteria.", "cafeteria",
     {"milo_sh": [0, 0.5, 0], "lunchlady": [4.0, -1.0, -40]},
     [{"who": "milo_sh", "do": "eat", "item": "pizza_slice", "at": 0},
      {"who": "lunchlady", "do": "pose", "pose": "facepalm", "at": "w3"}],
     life=[0, 2],
     shots=[{"at": "w0", "on": "milo_sh", "size": "medium", "height": "chest", "az": 15},
            {"at": "w3", "on": ["milo_sh", "lunchlady"], "size": "group", "height": "chest", "az": 0, "world_az": True}])

json.dump({"cast": cast, "beats": B}, open(sys.argv[1], "w"), indent=1)
print(len(B), "beats")
