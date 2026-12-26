"""Say My Name. python mkplan.py CLIP_DIR
One rule, one wall, two people. +x is screen left; Kubo's flat is x < 0, Walter's x > 0. Knocks come in threes, always the same."""
import json, os, re, sys  # noqa
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, "..", "dance-plague", "mkplan.py")).read()
exec(src[:src.index("\ncast = dict(")])                                       # beat / shot / prop helpers
B.clear()  # noqa
CD = sys.argv[1]
SUN = {"base": "day", "exposure": 0.02, "sat": 1.05}
DAY = {"base": "room", "sunny": True, "exposure": 0.06}
NSKY = [(0.0, "#3a4a92"), (0.3, "#27346e"), (1.0, "#141c48")]
NIGHT = {"base": "room", "sky": NSKY, "exposure": 0.14, "contrast": 0.05, "ambient": {"color": "#8f9cd0", "strength": 0.45}}
DUSK = dict(NIGHT, exposure=0.12)
END = dict(NIGHT, friends=True, exposure=0.16)
HALL = {"base": "room", "exposure": 0.04}
HALLN = dict(HALL, late=True, exposure=-0.04, ambient={"color": "#8f9cd0", "strength": 0.4})


def PATH(*k, at=0, **kw):
    return dict(dict(at=at, path=[list(q) for q in k]), **kw)


def MV(prop, name, keys, **k):
    return dict(prop=prop, name=name, pos=[keys[0][1], keys[0][2], keys[0][4]], yaw=keys[0][3], path=keys, **k)


def KNOCK(who, t0, n=3, gap=0.2, arm="rarm"):
    """Fist on the wall in front: up, hit, up, hit."""
    out = [P(who, {arm + ".swing": 122, arm + ".twist": 0, "torso.pitch": -3}, max(0, t0 - 0.12))]
    for k in range(n):
        out += [P(who, {arm + ".swing": 92, "torso.pitch": 7, "head.nod": 5}, t0 + k * gap), P(who, {arm + ".swing": 124, "torso.pitch": -2, "head.nod": -2}, t0 + k * gap + gap * 0.5)]
    return out


def JUMP(prop, name, y, z, hits):
    """Picture on Kubo's side of the shared wall, hopping at every bang."""
    keys = [[0, -0.60, y, 90, z, 0, 1.0, 0]]
    for i, h in enumerate(hits):
        s = 1 if i % 2 else -1
        keys += [[h, -0.60, y, 90, z, 0, 1.0, -s * 3], [h + 0.05, -0.72, y, 90, z + 0.20, 0, 1.0, s * 9], [h + 0.15, -0.60, y, 90, z, 0, 1.0, s * 4]]
    return MV(prop, name, keys)


KD = lambda yaw=0: PR("door_k", -2.4, -4.16, 0, yaw)  # noqa: E731
WD = lambda yaw=0: PR("door_w", 6.0, -4.16, 0, yaw)  # noqa: E731
PIC = [PR("wall_pic", -0.60, -3.6, 5.6, 90), PR("wall_pic2", -0.60, 0.6, 5.4, 90)]
PHOTO = PR("photo_w", 7.65, -1.9, 1.99, 8, scale=0.62)
SITW = lambda face, **k: dict(dict(who="w", do="sit", at=0, on="w", seated=True, face=face), **k)  # noqa: E731
SITK = lambda face, **k: dict(dict(who="k", do="sit", at=0, on="bed", seated=True, face=face), **k)  # noqa: E731
BED, CHAIR = [-2.6, -0.9, 0], [5.6, -1.3, 0]
cast = dict(k="kubo", w="walter", m="walter_mad", v="stew", mia="mia", dex="dex")

# ---------------------------------------------------------------- the rule
beat("In my town, if nobody says your name for a day, you disappear.", "smn_street", {"v": [0.9, 0.4, 0], "k": [-2.9, 1.4, 0], "mia": [6.8, -4.2, -90], "dex": [-7.2, -5.4, 90]},
     [F("v", "worried"), D("v", "look", 0.1, turn=30), D("v", "wave", 0.25, face="worried"), F("v", "terror", "@name"), P("v", {"arms.swing": [78, 78], "head.nod": 16}, "@says", "terror"), F("v", "scream", "@you"), P("v", "both_arms_up", "@you", "scream"),
      F("k", "neutral"), D("k", "hold", 0, item="soda", pre=True), D("k", "look", "@nobody", turn=-40), F("k", "shock", "@you"), D("mia", "walk", 0, to=[-8.5, -4.2]), D("dex", "walk", 0, to=[8.5, -5.4]), F("mia", "happy"), F("dex", "joy")],
     look=SUN, vanish={"v": [[0, 0.10], ["@town", 0.24, 0.5], ["@name", 0.36, 0.8], ["@you", 1, 0.85]]},
     shots=[PATH([0, -1.0, 12.6, 4.4, -0.9, 0, 3.7, 46], [1.3, -0.9, 11.4, 4.4, -0.8, 0, 3.8, 45]), PATH([0, 2.8, 7.4, 4.9, 0.9, 0.6, 3.9, 42, 4], [0.9, 2.2, 6.4, 4.7, 0.9, 0.6, 4.0, 41, 1], at="@your"), PATH([0, -0.4, 11.0, 3.6, -0.7, 0, 3.7, 46, -3], [1.3, -0.8, 9.8, 4.0, -0.9, 0, 3.8, 45, 0], at="@day")])
beat("Nobody has said mine in three years.", "smn_twin", {"k": [-5.0, 0.3, 90]}, [F("k", "neutral"), D("k", "look", "@mine", turn=0, nod=6), F("k", "sad", "@three")], look=DAY, props=[PR("cal3", -0.62, -1.9, 2.75, 90)],
     shots=[PATH([0, -5.6, 1.4, 5.8, -0.6, -2.3, 5.7, 50, 3], [0.6, -7.4, 1.9, 5.6, -0.6, -2.0, 5.5, 50, 0], [1.9, -11.2, 2.0, 5.0, -2.6, -0.8, 4.7, 50, 0])])
beat("And I'm still here.", "smn_twin", {"k": [-7.2, 1.6, 0]}, [F("k", "smug"), P("k", "shrug", "@still", "grin")], look=DAY, shots=[PATH([0, -7.9, 9.4, 3.4, -7.2, 1.6, 4.0, 40, -3], [0.9, -7.2, 7.6, 3.9, -7.2, 1.6, 4.1, 40, 0])])
beat("I thought I was built different.", "smn_street", {"k": [0, 1.6, 0], "mia": [5.0, -6.2, -90], "dex": [7.4, -5.4, -90]}, [F("k", "smug"), P("k", "flex_r", 0.25, "smug", antic=True), P("k", "flex_l", "@built", "grin", antic=True), D("mia", "walk", 0, to=[-4, -6.2]), D("dex", "walk", 0, to=[-2, -5.4]), F("mia", "talk"), F("dex", "happy")], look=SUN,
     shots=[PATH([0, 2.4, 11.0, 1.4, 0, 1.6, 4.0, 54, 5], [0.62, 1.2, 10.6, 1.5, 0, 1.6, 4.0, 54, 0]), PATH([0, -1.8, 11.2, 1.8, 0, 1.6, 4.0, 48, -4], [1.0, -0.6, 10.0, 2.4, 0, 1.6, 4.2, 47, 0], at="@built")])
beat("No friends. No family.", "smn_twin", {"k": [-7.0, -1.3, 0]}, [F("k", "grin"), P("k", {"arms.swing": [62, 62], "head.nod": 4}, 0), D("k", "look", 0.3, turn=40), F("k", "neutral", "@friends"), F("k", "sad", "@no:2"), D("k", "look", "@no:2", turn=0, nod=14)], look=DAY,
     props=[PR("party_table", -7.0, 1.4), PR("cactus_guest", -10.0, 0.6, 0, -30)],
     shots=[PATH([0, -7.6, 13.6, 6.4, -8.1, 0, 3.7, 46], [0.8, -7.8, 12.6, 6.0, -8.2, 0, 3.8, 45]), PATH([0, -8.8, 6.8, 5.0, -9.9, 0.5, 4.0, 44, 4], [0.8, -8.9, 6.0, 4.8, -9.9, 0.5, 4.1, 42, 0], at="@no:2")])
# ---------------------------------------------------------------- the neighbour
beat("Just a grumpy neighbor,", "smn_hall", {"m": [4.2, -3.0, 0], "k": [1.0, 2.0, 140]}, [F("m", "angry"), P("m", {"head.nod": 8}, 0, "angry"), F("m", "furious", "@neighbor"), D("k", "wave", 0.05)], look=HALL, props=[KD(), WD(95)],
     shots=[PATH([0, 0.6, 9.4, 4.8, 3.6, -3, 4.3, 48], [0.45, 1.4, 8.2, 4.7, 3.8, -3, 4.3, 46]), PATH([0, 4.6, 5.4, 4.2, 4.2, -3, 4.4, 40, -4], [0.6, 4.4, 4.0, 4.3, 4.2, -3, 4.5, 38, 0], at="@neighbor")])
H1 = [0.12, 0.32, 0.52, 1.02, 1.22, 1.42]
beat("who bangs on my wall every night.", "smn_twin", {"k": BED}, [SITK("angry"), D("k", "look", 0.15, turn=-50), P("k", {"arms.swing": [172, 172], "arms.raise": [8, 8]}, 0.55, "furious"), D("k", "look", "@every", turn=0, nod=0), F("k", "terror", "@every")], look=NIGHT,
     props=[JUMP("wall_pic", "p1", -3.6, 5.6, H1), JUMP("wall_pic2", "p2", 0.6, 5.4, H1)],
     shots=[PATH([0, -11.0, 5.6, 5.2, -1.8, -1.6, 4.5, 48], [0.9, -10.0, 5.2, 5.0, -1.8, -1.6, 4.5, 47], handheld=1.8), PATH([0, -4.2, 6.6, 5.6, -2.5, -0.9, 4.9, 42, 5], [0.7, -4.0, 5.8, 5.5, -2.5, -0.9, 5.0, 40, 2], at="@every", handheld=2.0)])
beat("Once, I got his mail by mistake.", "smn_hall", {"k": [0.2, 1.4, 0]}, [D("k", "hold", 0, item="env_b", pre=True), F("k", "neutral"), D("k", "look", 0.1, turn=0, nod=14), F("k", "sus", "@his"), D("k", "look", "@by", turn=-45)], look=HALL, props=[KD(), WD()],
     shots=[PATH([0, 0.6, 13.6, 4.8, 0.2, 0, 4.3, 46], [0.7, 0.4, 12.4, 4.7, 0.2, 0, 4.2, 45]), PATH([0, -1.4, 8.2, 4.6, -0.4, 1.4, 3.8, 42, -4], [1.1, -1.2, 7.4, 4.5, -0.4, 1.4, 3.9, 41, 0], at="@his")])
beat("He snatched it,", "smn_hall", {"k": [0.0, 0.6, -90], "m": [4.5, 0.6, 90]}, [D("k", "hold", 0, item="env_b", pre=True, until=0.16), F("k", "shock", 0.16), F("m", "furious"), P("m", {"rarm.swing": 92, "torso.pitch": 12}, 0, "furious"), D("m", "hold", 0.16, item="env_b", pre=True), P("m", {"torso.pitch": -8, "torso.twist": 20}, 0.24, "angry"), P("k", {"torso.pitch": -14, "arms.raise": [40, 40]}, 0.2, "shock")], look=HALL, props=[KD(), WD(95)],
     shots=[PATH([0, 2.2, 16.2, 4.4, 2.2, 0, 4.0, 46, -3], [0.9, 2.4, 15.0, 4.4, 2.3, 0, 4.0, 45, 1], handheld=1.0)])
beat("and slammed the door.", "smn_hall", {"k": [2.7, 1.4, 170], "m": [3.4, -8.3, 0]}, [F("m", "furious"), F("k", "shock"), P("k", {"torso.pitch": -16, "arms.raise": [48, 48]}, 0.3)], look=HALL, props=[KD(), MV("door_w", "dw", [[0, 6.0, -4.16, 95, 0], [0.08, 6.0, -4.16, 95, 0], [0.25, 6.0, -4.16, 0, 0], [0.30, 6.0, -4.16, 3, 0], [0.36, 6.0, -4.16, 0, 0]])],
     shots=[PATH([0, 4.6, 9.6, 5.0, 4.0, -3, 4.3, 48, 2], [0.95, 4.4, 10.6, 5.0, 4.0, -3, 4.3, 48, 0], handheld=1.2)])
# ---------------------------------------------------------------- silence
beat("Then last night, the wall was quiet.", "smn_twin", {"k": BED}, [SITK("neutral"), D("k", "look", 0.5, turn=-28), F("k", "sus", "@wall"), F("k", "worried", "@quiet")], look=NIGHT, props=PIC,
     shots=[PATH([0, -9.6, 11.4, 6.6, -4.2, -2, 4.6, 48], [1.1, -9.0, 10.6, 6.3, -4.0, -2, 4.6, 47]), PATH([0, -1.0, 7.0, 5.2, -2.4, -0.9, 4.7, 44], [2.0, -1.4, 5.2, 5.1, -2.5, -0.9, 4.9, 40], at="@wall")])
beat("And my hands started to vanish.", "smn_twin", {"k": BED}, [SITK("worried"), P("k", {"arms.swing": [84, 84], "arms.raise": [6, 6]}, 0), D("k", "look", 0, turn=0, nod=18), F("k", "terror", "@started")], look=NIGHT, props=PIC, vanish={"k": [[0, 0], ["@my", 0.34, 1.35]]},
     shots=[PATH([0, -4.0, 5.4, 6.3, -2.6, 0.8, 4.1, 44, 3], [0.9, -3.6, 4.9, 6.1, -2.6, 0.7, 4.2, 42, 0]), PATH([0, -1.6, 6.2, 4.2, -2.6, -0.6, 4.5, 46, -4], [1.0, -1.9, 5.4, 4.4, -2.6, -0.6, 4.7, 43, 0], at="@started")])
beat("I ran next door.", "smn_hall", {"k": [-7.5, 1.0, -90]}, [D("k", "dash", 0, to=[3.4, 1.0], wind=0.05, skid=1.6), F("k", "terror")], look=HALLN, props=[KD(95), WD()], vanish={"k": [[0, 0.34], [0.2, 0.42, 0.9]]},
     shots=[PATH([0, -5.6, 11.8, 3.6, -6.4, 0.6, 3.9, 50, -5], [0.45, 0.4, 11.6, 3.6, -0.4, 0.6, 3.9, 52, -2], [0.95, 3.2, 11.0, 3.9, 3.2, 0.4, 4.1, 48, 0], [1.2, 3.3, 10.8, 3.9, 3.3, 0.4, 4.1, 48, 0], handheld=1.0)])
beat("He was almost gone.", "smn_twin", {"w": CHAIR}, [SITW("sad"), D("w", "look", 0, turn=0, nod=12), F("w", "teary", "@gone")], look=DUSK, props=[PHOTO], vanish={"w": [[0, 0.44], [0.1, 0.60, 1.2]]},
     shots=[PATH([0, 1.6, 7.0, 5.0, 6.2, -1.6, 3.8, 46, 3], [1.5, 2.8, 5.0, 4.6, 5.9, -1.5, 4.0, 42, 0])])
# ---------------------------------------------------------------- the reveal
beat("And on his wall, a thousand times.", "smn_twin", {"k": [4.6, 2.4, 90]}, [F("k", "shock"), D("k", "look", "@a", turn=0, nod=-14)], look=DUSK, vanish={"k": 0.42},
     shots=[PATH([0, 2.3, 0.3, 6.2, 0.45, 0.0, 6.2, 46, 6], [0.55, 3.0, 0.6, 6.0, 0.45, 0.2, 6.1, 48, 4], [1.6, 11.6, 5.0, 6.4, 0.6, -0.6, 5.0, 56, 0], [2.4, 11.9, 5.2, 6.5, 0.6, -0.6, 5.0, 56, 0])])
beat("Kubo. Kubo. Kubo.", "smn_twin", {"k": [3.4, 0.6, 0]}, [D("k", "hide", 0), D("k", "show", "@kubo:3"), F("k", "teary")], look=DUSK, vanish={"k": 0.42},
     shots=[PATH([0, 4.6, 2.6, 7.2, 0.45, 1.9, 7.0, 50, -8], [0.35, 4.1, 2.6, 7.2, 0.45, 1.9, 7.0, 48, -6]), PATH([0, 4.8, -2.2, 3.6, 0.45, -3.4, 4.2, 54, 9], [0.45, 4.2, -2.2, 3.7, 0.45, -3.4, 4.3, 52, 6], at="@kubo:2"), PATH([0, 5.4, 6.6, 4.4, 2.9, 0, 4.8, 44, 0], [0.9, 5.0, 5.2, 4.5, 3.0, 0, 4.8, 41, 0], at="@kubo:3")])
beat("He wasn't banging.", "smn_twin", {"w": [2.2, 1.0, 68]}, [F("w", "sad")] + KNOCK("w", 0.2, arm="larm") + KNOCK("w", 0.9, 1, arm="larm"), look=NIGHT, shots=[PATH([0, 0.9, 8.6, 4.4, 2.1, 0.6, 4.4, 46, 2], [1.1, 0.9, 7.8, 4.5, 2.1, 0.6, 4.5, 45, 0])])
beat("He was saying my name.", "smn_twin", {"w": [2.2, 1.2, 65], "k": BED}, [F("w", "talk"), P("w", {"rarm.swing": 96, "larm.swing": 96, "torso.pitch": 6}, 0), SITK("angry"), P("k", {"arms.swing": [172, 172], "arms.raise": [8, 8]}, 0, "angry")], look=NIGHT,
     shots=[PATH([0, 0.0, 22.5, 5.6, 0.0, 0, 5.0, 44], [1.3, 0.0, 19.6, 5.2, 0.0, 0, 4.8, 42])])
beat("And the only person who ever said his, was gone.", "smn_twin", {"w": CHAIR}, [SITW("sad"), D("w", "look", 0, turn=-50, nod=6), F("w", "teary", "@said"), D("w", "hide", 0), D("w", "show", "@who")], look=DUSK, props=[PHOTO], vanish={"w": 0.30},
     shots=[PATH([0, 6.6, 2.4, 4.0, 7.65, -1.9, 2.7, 34, 3], [1.1, 7.0, 1.0, 3.5, 7.65, -1.9, 2.65, 30, 0]), PATH([0, 7.4, 11.8, 5.0, 7.7, -1.5, 3.4, 44], [1.2, 7.6, 10.4, 4.8, 7.8, -1.5, 3.4, 43], at="@who"), PATH([0, 8.2, 4.4, 4.6, 9.7, -1.5, 2.2, 42, -3], [0.8, 8.6, 3.2, 4.2, 9.7, -1.5, 2.1, 40, 0], at="@was")])
# ---------------------------------------------------------------- the name
beat("I didn't even know it.", "smn_twin", {"k": [7.9, 2.8, 0], "w": CHAIR}, [SITW("sad"), F("k", "terror"), D("k", "look", 0.15, turn=35), D("k", "look", 0.6, turn=-35), F("k", "sob", "@know")], look=DUSK, vanish={"k": [[0, 0.42], [0.1, 0.52, 1.2]], "w": [[0, 0.62], [0.1, 0.70, 1.2]]},
     shots=[PATH([0, 6.6, 11.8, 4.2, 6.9, 0, 4.2, 46, 6], [1.3, 6.9, 10.2, 4.3, 7.0, 0, 4.3, 44, -4], handheld=1.6)])
beat("Then I remembered the mail.", "smn_hall", {"k": [0, 30, 0]}, [D("k", "hide", 0)], look=HALL, props=[KD(), WD(), MV("env_w", "env", [[0, 0.3, 2.0, -8, 3.0, 0, 1.6, 14], [1.1, 0.0, 2.6, 4, 3.1, 0, 1.7, -4], [1.2, 0, 3.0, 0, 3.0, 0, 1.8, 0], [2.4, 0, 3.4, 0, 3.0, 0, 1.8, 0]])],
     shots=[PATH([0, 0.8, 18.5, 4.6, 0.2, 2, 4.3, 46, -8], [1.05, 0.3, 16.2, 4.5, 0.1, 2, 4.3, 44, -3], [1.25, -0.1, 14.2, 4.5, 0, 3, 4.4, 40, 0], [2.3, -0.1, 13.6, 4.5, 0, 3, 4.4, 38, 0])])
SH = 0.62
beat("Walter!", "smn_twin", {"k": [8.6, 2.0, 32], "w": CHAIR}, [SITW("teary"), F("k", "scream"), P("k", {"torso.pitch": 12, "head.nod": -8}, 0, "scream"), F("w", "shock", SH + 0.1), D("w", "look", SH + 0.1, turn=0, nod=-6), D("w", "look", 1.55, turn=-42, nod=-4), F("w", "teary", 1.5), F("w", "happy", 1.95), F("k", "teary", 1.5), F("k", "shock", 2.15), F("k", "joy", 2.6)], look=DUSK, props=[PHOTO],
     vanish={"k": [[0, 0.52], [2.05, 0, 0.75]], "w": [[0, 0.72], [SH + 0.05, 0, 0.95]]},
     shots=[PATH([0, 6.6, 9.6, 4.6, 8.4, 2, 4.4, 44, -5], [0.14, 7.0, 6.9, 4.6, 8.5, 2, 4.6, 38, 3], [0.6, 7.1, 6.6, 4.6, 8.5, 2, 4.6, 37, 2], handheld=1.8), PATH([0, 2.8, 6.4, 3.6, 5.6, -1.4, 3.7, 46, 4], [1.0, 4.8, 6.6, 4.3, 5.6, -1.4, 3.9, 43, 0], at=SH), PATH([0, 6.4, 12.4, 4.8, 7.1, 0, 3.9, 44], [1.4, 6.8, 10.8, 4.6, 7.1, 0, 4.0, 43], at=1.7)])
# ---------------------------------------------------------------- after
beat("Now every night, I knock on the wall.", "smn_twin", {"k": [-5.6, 2.2, -80]}, [F("k", "happy"), D("k", "walk", 0, to=[-2.2, 1.5]), F("k", "grin", "@knock"), D("k", "turn", 1.02, yaw=-62)] + KNOCK("k", 1.28), look=END,
     shots=[PATH([0, -1.3, 9.6, 5.0, -5.0, 1.6, 4.3, 50], [1.0, -1.0, 9.4, 5.0, -2.5, 1.4, 4.4, 48]), PATH([0, -1.0, 11.0, 4.7, -2.3, 1.0, 4.9, 46, 3], [1.1, -1.0, 10.0, 4.7, -2.3, 1.0, 4.9, 45, 0], at="@knock")])
beat("And he knocks back.", "smn_twin", {"k": [-2.3, 1.6, -60], "w": [2.3, 1.6, 60]}, [F("k", "happy"), F("w", "happy"), D("k", "look", 1.15, turn=25), D("w", "look", 1.25, turn=-25)] + KNOCK("w", 0.26, 3, arm="larm") + [F("k", "joy", 0.95), F("w", "joy", 1.3), P("k", {"rarm.swing": 88, "larm.swing": 20}, 1.2, "joy"), P("w", {"rarm.swing": 88, "larm.swing": 20}, 1.25, "joy")], look=END,
     shots=[PATH([0, 0, 17.0, 4.8, 0, 0, 4.6, 40], [0.9, 0, 16.4, 4.8, 0, 0, 4.6, 40], [1.4, 0, 17.0, 4.9, 0, 0, 4.7, 41], [3.4, 0, 27.0, 6.6, 0, 0, 5.9, 46], [4.4, 0, 28.0, 6.7, 0, 0, 6.0, 46])])

p = dict(cast=cast, blur=0.4, belly=False, beats=B)
sc = open(os.path.join(CD, "script.txt")).read().split()
assert [w for b in B for w in b["text"].split()] == sc, "metin script.txt ile aynı değil"
json.dump(p, open(os.path.join(CD, "plan.json"), "w"), indent=1)
json.dump(p, open(os.path.join(HERE, "plan.json"), "w"), indent=1)
print(len(B), "sahne")
