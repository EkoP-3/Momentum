"""The Spy Who Didn't Exist (Agent Garbo). python mkplan.py CLIP_DIR
Real world = normal 3D, everything Pujol invents = pop-up paper world. Kubo is one of the invented spies."""
import json, math, os, random, re, sys  # noqa
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, "..", "dance-plague", "mkplan.py")).read()
exec(src[:src.index("\ncast = dict(")])                                       # beat / shot / prop helpers
B.clear()  # noqa
CD = sys.argv[1]
NIGHT = {"base": "night", "night": True, "exposure": 0.2, "bloom": 0.35, "haze": None, "dof": [[18.0, 0.0], [10.0, 0.0], [5.5, 0.0]], "ambient": {"color": "#8f9be8", "strength": 0.8},
         "sun": {"energy": 2.4, "elev": 45.0, "az": 30.0, "color": "#cfdcff"}, "sky": [(0.0, "#3a4a92"), (0.3, "#27346e"), (1.0, "#141c48")]}
DAY = {"base": "day", "haze": None, "sky": [(0.0, "#fdf3d9"), (0.2, "#cfe6ee"), (1.0, "#8cc4e2")], "exposure": -0.02, "ambient": {"color": "#fff0dc", "strength": 0.5}}
ROOM = {"base": "room", "exposure": 0.12}
LATE = {"base": "room", "late": True, "exposure": 0.05, "contrast": 0.08, "ambient": {"color": "#8f9cd0", "strength": 0.6}}
TABLE = dict(LATE, table=True)
SUN = {"base": "day", "exposure": 0.04, "sat": 1.05}
SIT = lambda who, face=None, **k: dict(dict(who=who, do="sit", at=0, on="chair", seated=True, table=True), **({"face": face} if face else {}), **k)  # noqa


def PATH(*k, at=0, **kw):
    return dict(dict(at=at, path=[list(q) for q in k]), **kw)


def MV(prop, name, keys, **k):
    """Prop with path keys [t, x, y, yaw, z, pitch, scale, nose]."""
    return dict(prop=prop, name=name, pos=[keys[0][1], keys[0][2], keys[0][4]], yaw=keys[0][3], path=keys, **k)


cast = dict(ks="kubo_spy", kp="kubo_paper", kg="kubo_ghost", pu="pujol", ga="ger_a", gb="ger_b", br="brit")

# ---------------------------------------------------------------- hook
beat("Germany paid me to spy on Britain.", "paper_london", {"ks": [0.4, -7.0, 0]},
     [D("ks", "dash", 0, to=[0, 1.2], wind=0.05, skid=1.2), F("ks", "shock"), F("ks", "sus", "@spy"), D("ks", "look", "@spy", turn=30), D("ks", "look", "@on", turn=-28)], look=NIGHT,
     shots=[PATH([0, 0.6, -0.5, 2.0, 0.3, -7, 4.2, 58, -4], [0.8, 0.5, 6.5, 2.4, 0.1, -1, 4.4, 54, 3], [1.4, 0.2, 9.0, 3.2, 0, 1.2, 4.4, 46, 0], handheld=1.2), S_("ks", 0.85, "@spy", az=16, el=0, move="push", amount=0.35)])
beat("One problem.", "paper_london", {"ks": [0, 1.2, 0]}, [F("ks", "worried"), D("ks", "look", 0.05, turn=0, nod=6)], look=NIGHT, shots=[S_("ks", 0.95, 0, az=-10, el=2, move="push", amount=0.3)])
beat("I don't exist.", "paper_london", {"ks": [0, 1.2, 0], "kp": [0, 1.2, 0]},
     [D("kp", "hide", 0), D("ks", "hide", "@don't"), D("kp", "show", "@don't"), F("ks", "neutral"), F("kp", "worried"), P("kp", "shrug", "@exist", "sad")], look=DAY,
     shots=[PATH([0, 1.0, 7.0, 4.6, 0, 1.2, 4.6, 44], [0.12, 1.0, 7.2, 4.6, 0, 1.2, 4.5, 44], [0.62, 2.5, 13.5, 5.6, 0, 0.5, 4.8, 50, -2])])
BOOK = [PR("popup_book", 0, 1.5, 3.1)]
TINY = dict(flying={"kp": 3.37}, stuck=["kp"], sizes={"kp": 0.24})
beat("This man made me up.", "lisbon_room", {"pu": [0, -1.5, 0], "kp": [1.0, 2.1, -10]}, [SIT("pu", "grin"), D("pu", "look", 0, turn=0, nod=14), D("pu", "hold", 0, item="pencil", pre=True), F("kp", "shock"), D("kp", "look", "@man", turn=150, nod=-20)], look=ROOM, props=BOOK, **TINY,
     shots=[PATH([0, 1.0, 5.4, 4.3, 1.0, 2.1, 4.1, 34], [0.25, 0.9, 5.8, 4.4, 1.0, 2.1, 4.2, 36], [0.85, 0.3, 10.4, 5.9, 0.1, -0.2, 5.0, 44], [1.25, 0.2, 9.9, 5.8, 0.1, -0.2, 5.0, 44])])
beat("Using a library book.", "lisbon_room", {"pu": [0, -1.5, 0]}, [SIT("pu", "smug"), D("pu", "look", 0, turn=0, nod=8), D("pu", "look", "@book", turn=0, nod=-4)], look=ROOM, props=[PR("lib_book", 1.45, 1.5, 3.1, 12, scale=0.95), PR("pencil", 2.0, 2.2, 3.1)],
     shots=[PATH([0, -1.0, 9.6, 5.0, 0.45, 0, 4.9, 42, 4], [1.2, 0.2, 8.4, 5.0, 0.45, 0, 4.9, 41, 0])])
# ---------------------------------------------------------------- the trick
beat("He wanted to spy for Britain.", "brit_office", {"br": [0, -1.5, 0], "pu": [1.7, 6.0, 172]}, [SIT("br", "neutral"), F("pu", "happy"), D("pu", "wave", "@wanted")], look=ROOM,
     shots=[PATH([0, 5.6, 12.6, 5.6, 0.7, 1, 4.2, 44], [0.7, 5.0, 11.8, 5.4, 0.7, 1, 4.2, 44]), PATH([0, -1.2, 0.6, 5.0, 1.5, 6.0, 4.4, 50], [0.8, -0.8, 1.4, 4.9, 1.6, 6.0, 4.5, 48], at="@for")])
beat("They ignored him.", "brit_office", {"br": [0, -1.5, 0]}, [SIT("br", "sleep"), D("br", "look", 0, turn=0, nod=16)], look=ROOM,
     shots=[PATH([0, -0.8, 8.6, 4.6, 0, -1, 4.9, 40], [0.9, -0.3, 6.6, 4.8, 0, -1, 4.9, 38])])
beat("So he fooled Germany instead.", "ger_office", {"ga": [-1.75, 6.0, -90], "pu": [1.75, 6.0, 90], "gb": [-4.6, 4.2, -50]}, [F("ga", "happy"), F("gb", "grin"), F("pu", "grin"), D("ga", "handshake", 0.05, to="pu"), F("pu", "smug", "@instead")], look=ROOM,
     shots=[PATH([0, -1.0, 16.6, 4.4, 0, 5, 4.2, 52], [0.8, 0.6, 15.6, 4.2, 0, 5, 4.2, 50]), S_("pu", 0.72, "@germany:1+0.35", az=28, el=2, move="push", amount=0.3)])
FLAT = lambda t0=None: [PR("london_flat", 0, -3.2)] if t0 is None else [MV("london_flat", "london_flat", [[0, 0, -3.2, 0, 0], [t0, 0, -3.2, 0, 0], [t0 + 0.12, 0, -3.2, 0, -0.5], [t0 + 0.62, 0, -3.2, 0, 27]])]  # noqa
beat("He told them, I'm in London.", "lisbon_plaza", {"pu": [0, 2.6, 0]}, [D("pu", "hold", 0, item="umbrella", pre=True), F("pu", "neutral"), F("pu", "smug", "@london")], look=SUN, props=FLAT(),
     shots=[PATH([0, 0, 14.2, 4.6, 0.5, 0, 5.8, 50], [0.75, 0, 13.4, 4.5, 0.5, 0, 5.7, 50]), S_("pu", 0.55, "@I'm", az=-12, el=0, move="push", amount=0.25)])
beat("He was in Lisbon.", "lisbon_plaza", {"pu": [0, 2.6, 0]}, [D("pu", "hold", 0, item="umbrella", pre=True, until=0.3), F("pu", "grin"), P("pu", "both_arms_up", "@lisbon", "joy")], look=SUN, props=FLAT(0.06),
     shots=[PATH([0, 0, 13.0, 4.8, 0, 0, 5.4, 46], [0.2, 0, 13.4, 4.8, 0, 0, 5.4, 46], [1.0, 2.6, 17.5, 6.2, 0, -1, 5.0, 52])])
beat("With a tourist guide.", "lisbon_plaza", {"pu": [0, 2.6, 0]}, [D("pu", "hold", 0, item="guide", pre=True), F("pu", "smug"), D("pu", "look", 0.1, turn=16, nod=8)], look=SUN,
     shots=[PATH([0, 1.6, 12.2, 4.2, 0.7, 2.6, 4.2, 42, -3], [1.1, 1.2, 10.6, 4.2, 0.7, 2.6, 4.3, 40, 0])])
# ---------------------------------------------------------------- the network, and what Kubo wants
r = random.Random(4)
GRID = [(x * 3.5 + (1.75 if row % 2 else 0), -3.4 - row * 3.3, "spy_" + "abc"[(i + row) % 3]) for row in range(4) for i, x in enumerate(range(-3, 4))][:26]
SP1 = [MV(k, "s%d" % i, [[0, x, y, 0, -6.4]] + ([] if i else []) + [[0.25 + 0.035 * i, x, y, 0, -6.4], [0.42 + 0.035 * i, x, y, 0, 0.5], [0.50 + 0.035 * i, x, y, 0, 0]]) for i, (x, y, k) in enumerate(GRID)]
beat("He invented twenty-seven spies.", "paper_page", {"kp": [0, 0.6, 0]}, [F("kp", "happy"), D("kp", "look", 0.35, turn=40), D("kp", "look", 1.0, turn=-40), P("kp", "hips", "@spies", "grin")], look=DAY, props=SP1,
     shots=[PATH([0, 0, 11.5, 4.0, 0, 0, 4.0, 46], [0.35, 0, 12.0, 4.4, 0, 0, 4.0, 46], [1.8, 0.5, 19.0, 11.5, 0, -3, 2.6, 50])])
SP2 = [MV(k, "s%d" % i, [[0, x, y, 0, 0, 0], [0.10 + 0.05 * abs(x) / 3.5 + 0.06 * (-3.4 - y) / 3.3, x, y, 0, 0, 0], [0.42 + 0.05 * abs(x) / 3.5 + 0.06 * (-3.4 - y) / 3.3, x, y, 0, 0.02 * (i % 7), 88]]) for i, (x, y, k) in enumerate(GRID)]
beat("All fake.", "paper_page", {"kp": [0, 0.6, 0]}, [F("kp", "grin"), D("kp", "look", 0.12, turn=70), F("kp", "shock", 0.2)], look=DAY, props=SP2, shots=[PATH([0, 9.5, 11.0, 5.4, 0, -4, 2.6, 50, 3], [0.7, 8.6, 10.4, 5.0, 0, -4, 2.6, 50, 0])])
FALLEN = [dict(prop=k, name="s%d" % i, pos=[x, y, 0.02 * (i % 7)], yaw=0, path=[[0, x, y, 0, 0.02 * (i % 7), 88], [9, x, y, 0, 0.02 * (i % 7), 88]]) for i, (x, y, k) in enumerate(GRID)]
beat("And me? I just wanted to stay alive.", "paper_page", {"kp": [0, 0.6, 0]}, [F("kp", "worried"), D("kp", "look", 0, turn=0, nod=0), F("kp", "teary", "@wanted"), P("kp", {"arms.swing": [84, 84], "arms.twist": [8, 8], "head.nod": -8}, "@wanted")], look=DAY, props=FALLEN,
     shots=[S_("kp", 0.9, 0, az=12, el=0, move="push", amount=0.25), PATH([0, -7.5, 9.5, 8.5, 0, -1, 2.8, 46], [1.4, -4.6, 8.2, 6.0, 0, 0.4, 3.6, 40], at="@I")])
# ---------------------------------------------------------------- the problem
FL = lambda v=5.0, n=4, z=0.35: [MV("warship", "ws%d" % i, [[0, 6 - i * 13 + (i % 2) * 3, -5.4 - 6.4 * (i % 2), 0, z + 0.5], [2.4, 6 - i * 13 + (i % 2) * 3 + v * 2.4, -5.4 - 6.4 * (i % 2), 0, z + 0.5]]) for i in range(n)]  # noqa
beat("But then, a huge fleet left my port.", "paper_port", {"kp": [2.7, 3.0, 0, -1.1]}, [F("kp", "neutral"), F("kp", "shock", "@then"), D("kp", "turn", "@a", yaw=180), P("kp", "hands_on_head", "@fleet")], look=DAY, props=FL(),
     shots=[S_("kp", 0.8, 0, az=14, el=0, move="push", amount=0.2), PATH([0, 1.2, 15.5, 5.8, 0.0, -5, 5.0, 56], [1.8, 0.8, 14.4, 5.4, 0.2, -5, 4.8, 56], at="@a")])
beat("And I was supposed to report it.", "paper_port", {"kp": [0.5, 3.4, 0, -1.1]}, [D("kp", "hold", 0, item="handset", pre=True), F("kp", "scream"), D("kp", "look", 0.2, turn=35), D("kp", "look", 0.7, turn=-35), F("kp", "worried", "@report")], look=DAY, props=FL(5.0, 4),
     shots=[PATH([0, -7.5, 12.0, 3.6, 0.4, 2.5, 4.9, 46, -5], [0.9, -6.4, 11.4, 3.6, 0.4, 2.5, 4.9, 46, 3], handheld=1.6), S_("kp", 1.0, "@report", az=-14, el=4, move="push", amount=0.35)])
beat("If I stayed silent, they'd know.", "ger_office", {"ga": [-1.35, -0.9, -8], "gb": [1.35, -1.5, 8]}, [P("ga", {"torso.pitch": 16, "head.nod": 10}, 0, "sus"), P("gb", {"torso.pitch": 16, "head.nod": 10}, 0, "sus"), F("ga", "evil", "@they'd"), F("gb", "angry", "@they'd")], look=LATE,
     props=[PR("red_phone", 0, 1.9, 3.1, 0, scale=0.62)], shots=[PATH([0, 0, 11.0, 5.4, 0, -0.5, 4.7, 44], [1.1, 0, 10.0, 5.3, 0, -0.5, 4.8, 44]), PATH([0, 0.0, 8.2, 4.4, 0, -1, 5.0, 46, 6], [1.0, 0, 7.2, 4.4, 0, -1, 5.1, 45, 8], at="@they'd")])
# ---------------------------------------------------------------- twist
HIT = 0.52
beat("So he killed me.", "paper_page", {"kp": [0, 0.2, 0]}, [F("kp", "worried"), D("kp", "look", 0.05, turn=0, nod=-38), F("kp", "terror", 0.2), D("kp", "hide", HIT)], look=DAY,
     props=[MV("stamp_big", "stamp", [[0, 0, 0, 0, 34], [0.12, 0, 0, 0, 24], [HIT, 0, 0, 0, 0.12], [HIT + 0.34, 0, 0, 0, 0.12], [HIT + 0.70, 0, -1.5, 0, 24]]), PR("dead_mark", 0, 0, 0.02, show=HIT)],
     shots=[PATH([0, 0.4, 9.4, 1.3, 0, 0, 5.4, 54, -4], [0.5, 0.4, 8.8, 1.1, 0, 0, 5.8, 56, 0]), PATH([0, 0.0, 10.4, 11.4, 0, 0.0, 0.8, 50], [0.06, 0, 10.4, 11.9, 0, 0, 0.3, 50], [0.12, 0, 10.4, 11.4, 0, 0, 0.7, 50], [1.1, 0, 8.4, 10.6, 0, 0.2, 0, 48], at=HIT)])
beat("He put my death in the newspaper.", "paper_page", {"kp": [0, -60, 0]}, [D("kp", "hide", 0)], look=DAY,
     props=[MV("obit_paper", "obit", [[0, 0, -2, 0, 6, 0, 0.12, -720], [0.45, 0, 0, 0, 1.0, 0, 1.0, 4], [0.55, 0, 0, 0, 1.0, 0, 1.0, 0], [2.2, 0, 0, 0, 1.0, 0, 1.0, -2]])],
     shots=[PATH([0, 0, 14.0, 5.0, 0, 0, 4.9, 46], [1.0, 0, 13.0, 5.0, 0, 0, 5.0, 44]), PATH([0, 0.8, 8.6, 5.0, 0.8, 0, 4.8, 46, 5], [0.9, 1.2, 6.8, 4.3, 1.1, 0, 4.2, 44, 0], at="@in")])
beat("And Germany paid my widow a pension.", "ger_office", {"gb": [-2.7, 6.0, -80], "ga": [-4.9, 3.6, -50]}, [F("gb", "cry"), F("ga", "sad"), D("gb", "hold", 0, item="money_sack", pre=True), D("gb", "nod", "@pension")], look=ROOM, props=[PR("widow", 2.9, 5.6, 0, 14)],
     shots=[PATH([0, -0.4, 20.4, 5.0, 0.2, 5, 4.0, 52], [1.0, 0.2, 19.4, 4.8, 0.2, 5, 4.0, 51]), PATH([0, 5.6, 13.0, 4.8, 2.9, 5.6, 4.0, 40, 4], [1.1, 5.0, 12.0, 4.8, 2.9, 5.6, 4.3, 38, 0], at="@widow")])
beat("I don't even have a widow.", "paper_grave", {"kg": [0, 1.6, 0]}, [F("kg", "sus"), P("kg", "shrug", "@even", "shock")], look=DAY, flying={"kg": 1.3}, stuck=["kg"],
     shots=[PATH([0, 2.6, 11.0, 5.4, 0, 0.6, 5.0, 46], [1.4, 1.0, 9.0, 5.6, 0, 1.0, 5.4, 44])])
# ---------------------------------------------------------------- D-Day
DF = [MV("warship", "ds%d" % i, [[0, 22 - i * 9.5, -5.6 - 5.8 * (i % 3), 0, 0.4], [1.3, 22 - i * 9.5 + 11, -5.6 - 5.8 * (i % 3), 0, 0.4]]) for i in range(7)] + [MV("paper_plane", "dp%d" % i, [[0, -24 + 11 * i, -6 - 3 * i, 0, 13 + 2.6 * (i % 2), 0, 0.8], [1.3, -4 + 11 * i, -6 - 3 * i, 0, 14 + 2.6 * (i % 2), 0, 0.8]]) for i in range(4)]
beat("Then came D-Day.", "paper_port", {"kp": [0, 60, 0]}, [D("kp", "hide", 0)], look=NIGHT, props=DF, shots=[PATH([0, -7, 13.0, 2.6, 1, -8, 7.6, 58, -5], [1.2, 3, 11.0, 2.8, 2, -8, 8.0, 56, 4], handheld=1.2)])
beat("He sent one message.", "lisbon_room", {"pu": [0, -1.5, 0]}, [SIT("pu", "neutral"), P("pu", {"rarm.swing": 62}, 0), D("pu", "look", 0, turn=0, nod=12), F("pu", "smug", "@message")], look=LATE, props=[PR("radio_set", -1.9, 0.9, 3.1, -14)],
     shots=[PATH([0, 3.4, 8.8, 5.6, -0.6, -0.4, 4.7, 42, 3], [1.2, 1.6, 7.6, 5.2, -0.6, -0.4, 4.8, 42, 0])])
GP = {"ga": [2.4, -3.9, 0], "gb": [-2.4, -3.9, 0]}
A1 = MV("arrow_red", "ar1", [[0, 2.3, -0.4, 0, 3.24, 0, 0.05], [0.32, 2.3, -0.4, 0, 3.24, 0, 1.25], [4, 2.3, -0.4, 0, 3.24, 0, 1.25]])
beat("Normandy is a trick. The real attack is somewhere else.", "ger_office", GP, [F("ga", "shock"), F("gb", "shock"), P("ga", {"torso.pitch": 18, "head.nod": 16}, 0), P("gb", {"torso.pitch": 18, "head.nod": 16}, 0), F("ga", "grin", "@somewhere"), F("gb", "grin", "@somewhere")], look=TABLE,
     props=[A1, PR("x_mark", 2.3, 1.2, 3.42, 0, show="@trick"), PR("arrow_red", -3.6, -0.6, 3.26, 0, name="ar2", scale=1.2, show="@somewhere")],
     shots=[PATH([0, 2.4, 11.6, 13.0, 1.9, 1.6, 3.0, 44], [1.1, 2.2, 10.6, 12.0, 1.9, 1.6, 3.0, 44]), PATH([0, 0, 12.6, 9.6, 0, 0.0, 4.0, 52], [0.6, -0.8, 11.8, 9.6, -0.8, 0.2, 3.8, 50], at="@the"), PATH([0, -5.0, 10.4, 9.0, -3.0, 1.0, 3.2, 44, 5], [1.1, -4.4, 9.4, 8.4, -3.0, 1.0, 3.3, 42, 0], at="@somewhere")])
TK = [MV("tank_toy", "tk%d" % i, [[0, 3.0 - 1.9 * i, 4.55 + 0.6 * (i % 2), 180, 3.3], [0.1 + 0.05 * i, 3.0 - 1.9 * i, 4.55 + 0.6 * (i % 2), 180, 3.3], [1.1, -0.6 - 1.9 * i * 0.95, 4.35 + 0.6 * (i % 2), 180, 3.3]]) for i in range(3)]
beat("And they believed him.", "ger_office", GP, [F("ga", "happy"), F("gb", "joy"), D("ga", "nod", 0.15), D("gb", "nod", 0.3), P("ga", {"rarm.swing": 70}, 0)], look=TABLE, props=TK + [PR("arrow_red", -3.6, -0.6, 3.26, 0, name="ar2", scale=1.2)],
     shots=[PATH([0, 1.8, 12.0, 7.6, 0, 0, 4.2, 50], [1.2, -1.2, 11.4, 7.6, -0.4, 0, 4.2, 50])])
# ---------------------------------------------------------------- payoff
MED = dict(sc=0.34)
G1 = lambda t: MV("medal_ger", "mg", show=t, keys=[[0, -0.55, 10.0, 0, 4.2, 0, 0.34, 20], [t, -0.55, 10.0, 0, 4.2, 0, 0.34, 20], [t + 0.26, -0.55, 6.10, 0, 2.55, 0, 0.34, 0], [4, -0.55, 6.10, 0, 2.55, 0, 0.34, 0]])  # noqa
MC = [PATH([0, 0, 13.6, 4.6, 0, 5.4, 4.3, 38], [1.4, 0, 12.0, 4.6, 0, 5.4, 4.4, 38])]
beat("Germany gave him a medal.", "ger_office", {"pu": [0, 5.4, 0], "ga": [2.9, 4.4, 22], "gb": [-2.9, 4.4, -22]}, [F("pu", "happy"), F("ga", "joy"), F("gb", "happy"), F("pu", "smug", "@medal"), D("ga", "nod", 0.5)], look=ROOM, props=[G1(0.45)], shots=MC)
M2 = MV("medal_uk", "mu", show=0.45, keys=[[0, 0.55, 10.0, 0, 4.2, 0, 0.34, -20], [0.45, 0.55, 10.0, 0, 4.2, 0, 0.34, -20], [0.71, 0.55, 6.10, 0, 2.55, 0, 0.34, 0], [4, 0.55, 6.10, 0, 2.55, 0, 0.34, 0]])
beat("Britain gave him a medal too.", "brit_office", {"pu": [0, 5.4, 0], "br": [2.9, 4.4, 22]}, [F("pu", "happy"), F("br", "happy"), F("pu", "grin", "@medal"), D("br", "nod", 0.5), F("pu", "smug", "@too")], look=ROOM, props=[dict(prop="medal_ger", name="mg", pos=[-0.55, 6.10, 2.55], yaw=0, scale=0.34), M2], shots=MC)
MOURN = [PR("spy_a", -3.2, 1.6, 0, -34, name="m1", scale=0.85), PR("spy_c", -4.7, -0.6, 0, -26, name="m2", scale=0.85), PR("spy_b", 5.2, -1.4, 0, 24, name="m3", scale=0.85)]
beat("And me? I got a funeral.", "paper_grave", {"kg": [4.5, 1.6, 8]}, [F("kg", "sad"), F("kg", "teary", "@I"), D("kg", "look", "@I", turn=34, nod=10)], look=DAY, flying={"kg": 1.0}, stuck=["kg"], props=MOURN,
     shots=[S_("kg", 0.8, 0, az=-10, el=0, move="push", amount=0.2), PATH([0, 0.6, 18.0, 4.8, 0.8, -1, 4.4, 54], [1.3, 0.6, 20.0, 6.0, 0.7, -1, 4.6, 54], at="@I")])
CL = 1.62
beat("Not bad, for a guy who doesn't exist.", "lisbon_room", {"kp": [0.0, 1.9, 0], "pu": [0, -1.5, 0]}, [SIT("pu", "smug"), D("pu", "hide", 0), D("pu", "show", CL + 0.14), P("kp", "hips", 0, "smug"), F("kp", "grin", "@guy"), D("kp", "wave", "@who"), F("kp", "shock", CL + 0.05), D("kp", "look", CL + 0.05, turn=0, nod=-30), D("kp", "hide", CL + 0.30)], look=ROOM, **TINY,
     props=[PR("popup_book", 0, 1.5, 3.1, hide=CL + 0.36), MV("book_back", "bb", [[0, 0, -0.3, 0, 3.3, 0], [CL, 0, -0.3, 0, 3.3, 0], [CL + 0.12, 0, -0.3, 0, 3.3, 6], [CL + 0.36, 0, -0.3, 0, 3.3, -86]], hide=CL + 0.37), PR("book_shut", 0, 1.5, 3.1, show=CL + 0.36), PR("pencil", 3.6, 2.4, 3.1)],
     shots=[PATH([0, 0.6, 5.4, 4.3, 0, 1.9, 4.15, 36], [0.9, 0.0, 5.9, 4.4, 0, 1.9, 4.2, 38], [CL - 0.05, 0, 7.0, 4.9, 0, 1.5, 4.4, 44], [CL + 0.36, 0, 8.8, 7.6, 0, 0.3, 4.2, 48], [CL + 0.42, 0, 8.8, 7.45, 0, 0.3, 4.05, 48], [3.2, 0, 8.4, 7.7, 0, 0.3, 4.15, 46])])

p = dict(cast=cast, blur=0.4, belly=False, beats=B)
sc = open(os.path.join(CD, "script.txt")).read().split()
assert [w for b in B for w in b["text"].split()] == sc, "metin script.txt ile aynı değil"
json.dump(p, open(os.path.join(CD, "plan.json"), "w"), indent=1)
json.dump(p, open(os.path.join(HERE, "plan.json"), "w"), indent=1)
print(len(B), "sahne")
