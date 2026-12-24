"""Petrov 1983: the man who did not trust the computer. python mkplan.py CLIP_DIR
Rhythm: fast cuts in the alarm, long quiet shots while everyone waits."""
import json, os, re, sys  # noqa
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, "..", "dance-plague", "mkplan.py")).read()
exec(src[:src.index("\ncast = dict(")])                                       # beat / shot / prop helpers
B.clear()  # noqa
DUSKY = {"base": "night", "night": True, "exposure": 0.16, "ambient": {"color": "#7c86e6", "strength": 0.9}, "haze": {"color": "#1a2650", "start": 50.0, "scale": 190.0, "max": 0.7}, "sun": {"energy": 2.6},
         "sky": [(0.0, "#3a4a8c"), (0.15, "#26326e"), (0.5, "#151d4c"), (1.0, "#0b1030")]}
FIRE = dict(DUSKY, ambient={"color": "#d08a7c", "strength": 0.9}, haze={"color": "#5a2a34", "start": 60.0, "scale": 220.0, "max": 0.7}, sky=[(0.0, "#c2543a"), (0.15, "#7a2f3a"), (0.5, "#2c1a40"), (1.0, "#120e2c")])
SPACE = {"base": "night", "night": True, "bloom": 0.35, "sat": 1.05, "dof": [[18.0, 0.0], [10.0, 0.0], [5.5, 0.0]], "exposure": 0.05, "haze": None, "ambient": {"color": "#5a78c8", "strength": 0.5}, "sun": {"energy": 4.6, "elev": 34.0, "az": -48.0, "color": "#fff2d8"}, "sky": [(0.0, "#03050f"), (0.5, "#02040c"), (1.0, "#01020a")]}
CALM = {"base": "hall", "exposure": 0.1, "ambient": {"color": "#dbe8f4", "strength": 0.6}}
ALARM = {"base": "hall", "alarm": True, "exposure": 0.12, "contrast": 0.08, "ambient": {"color": "#c9b2d6", "strength": 0.62}}
QUIET = {"base": "hall", "exposure": 0.0, "contrast": 0.08, "ambient": {"color": "#9fb6dc", "strength": 0.5}}
SCZ = 3.55
FAR = -60.0


def scr(*seq):
    """scr(('map', 0), ('launch', '@red')): wall screens, each shown from its time until the next one."""
    out = []
    for i, (n, t) in enumerate(seq):
        d = PR("scr_" + n, 0, -13.1, SCZ)
        if i:
            d["show"] = t
        if i + 1 < len(seq):
            d["hide"] = seq[i + 1][1]
        out.append(d)
    return out


def desk(hook=True, log=True):
    return [PR("red_phone", -2.3, 1.35, 3.11)] + ([PR("handset_down", -2.3, 1.25, 4.18)] if hook else []) + ([PR("logbook", 2.3, 1.45, 3.11, 6, scale=0.8)] if log else [])


SIT = lambda who, on, face=None, **k: dict(dict(who=who, do="sit", at=0, on=on, seated=True), **({"face": face} if face else {}), **k)  # noqa
PET, O1, O2 = [0, -1.7, 0], [-7.2, -4.6, 0], [7.2, -4.6, 0]
OPS = {"o1": O1, "o2": O2}
SITOPS = [SIT("o1", "op1"), SIT("o2", "op2")]
cast = dict(kubo="kubo_83", kub="kubo", pet="petrov", civ="petrov_civ", o1="op_a", o2="op_b", o3="op_c", gen="general", zoe="zoe", ben="ben", lily="lily", theo="theo", nora="nora", gary="gary")
BK = "bunker"

# hook
beat("This man has minutes to decide if the world ends.", BK, dict(OPS, pet=PET, kubo=[2.5, -4.6, 10]), [SIT("pet", "petrov", "neutral", table=True), F("pet", "shock", 0.2)] + SITOPS + [F("o1", "terror"), F("o2", "shock"), D("kubo", "jump", 0.2), F("kubo", "shock", 0.2), P("kubo", "hands_on_head", "@decide", "shock"), F("pet", "terror", "@world")],
     look=ALARM, props=scr(("map", 0), ("launch", 0.17)) + desk(),
     shots=[S_(["pet", "kubo"], 0.40, 0, az=-6, el=3, move="push", amount=0.35, handheld=1.0), S_(SP(0, -4), 0.24, "@decide", az=6, el=7, move="orbit", amount=0.2, handheld=0.8), CL("pet", "@world", az=6, amount=0.45, handheld=1.2)])
beat("Nineteen eighty-three.", "bunker_gate", {"o3": [6.6, -1.6, 0]}, [], look=DUSKY, shots=[S_(SP(0, -9), 0.16, 0, az=-22, el=7, move="push", amount=0.4)])
beat("A secret Soviet bunker.", "bunker_gate", {"kubo": [0.6, 5.4, 180], "o3": [6.6, -1.6, 0]}, [D("kubo", "walk", 0, to=[0.4, -2.0], stop=False)], look=DUSKY, shots=[S_("kubo", 0.30, 0, az=8, el=4, move="push", amount=0.3)])
beat("I'm the new guy.", BK, dict(OPS, kubo=[0, 6.4, 0]), SITOPS + [F("kubo", "happy"), D("kubo", "wave", 0.1)], look=CALM, props=scr(("map", 0)) + desk(), shots=[S_("kubo", 0.52, 0, az=-10, el=2, move="push", amount=0.2, handheld=0.6)])
beat("He's Stanislav Petrov.", BK, dict(OPS, pet=PET), [SIT("pet", "petrov", "neutral", table=True), D("pet", "nod", "@petrov")] + SITOPS, look=CALM, props=scr(("map", 0)) + desk(), shots=[S_("pet", 0.6, 0, az=-12, el=3, move="push", amount=0.35)])
beat("His only job?", BK, dict(OPS, pet=PET, kubo=[2.8, -4.2, 5]), [SIT("pet", "petrov", "neutral", table=True), P("kubo", "shrug", 0.1, "sus")] + SITOPS, look=CALM, props=scr(("map", 0)) + desk(), shots=[S_(["pet", "kubo"], 0.36, 0, az=-12, el=5, amount=0.2)])
SATP = PR("satellite", 0, 0, 5, 14)
beat("Watch for American missiles.", "orbit", {"kubo": [0, 60, 0]}, [D("kubo", "hide", 0)], look=SPACE, props=[SATP], shots=[dict(at=0, on="prop:satellite", size=0.30, height="chest", az=-24, el=16, move="orbit", amount=0.34, world_az=True)])
# alarm
beat("Then the siren screams.", BK, dict(OPS, pet=PET, kubo=[2.5, -4.6, 10]), [SIT("pet", "petrov", "shock", table=True)] + SITOPS + [F("o1", "shock"), F("o2", "scream"), D("kubo", "jump", "@siren"), F("kubo", "scream"), F("kubo", "scream", "@siren+0.6")], look=ALARM, props=scr(("map", 0)) + desk(),
     shots=[S_("kubo", 0.5, 0, az=-14, el=-4, move="push", amount=0.3, handheld=1.6), S_("o2", 0.6, "@screams", az=-24, el=2, amount=0.3, handheld=1.4)])
beat("The screen turns red. LAUNCH.", BK, dict(OPS, pet=PET, kubo=[2.9, -4.4, 150]), [SIT("pet", "petrov", "shock", table=True)] + SITOPS + [D("pet", "look", "@red", turn=60), P("kubo", "hands_on_head", "@launch", "shock")], look=ALARM, props=scr(("map", 0), ("launch", "@red")) + desk(),
     shots=[S_(SP(0, -9), 0.30, 0, az=0, el=6, move="push", amount=0.3), dict(at="@launch", on="prop:scr_launch", size=0.27, height="chest", az=0, el=2, move="push", amount=0.5, world_az=True, handheld=1.6)])
beat("One missile.", BK, dict(OPS, pet=PET), [SIT("pet", "petrov", "worried", table=True)] + SITOPS + [F("o1", "shock"), F("o2", "worried")], look=ALARM, props=scr(("1", 0)) + desk(), shots=[S_(SP(0, -7), 0.33, 0, az=-8, el=5, amount=0.25, handheld=0.8)])
beat("Then two. Three. Four. FIVE.", BK, dict(OPS, pet=PET, kubo=[2.5, -4.6, 10]), [SIT("pet", "petrov", "shock", table=True)] + SITOPS + [F("o1", "terror"), F("o2", "sob"), P("kubo", "hands_on_face", 0, "shock"), F("kubo", "scream", "@five"), F("pet", "terror", "@four")], look=ALARM,
     props=scr(("1", 0), ("2", "@two"), ("3", "@three"), ("4", "@four"), ("5", "@five")) + desk(),
     shots=[dict(at=0, on="prop:scr_1", size=0.27, height="chest", az=-10, el=0, move="push", amount=0.2, world_az=True, handheld=1.0), S_("kubo", 0.62, "@three", az=-10, el=2, amount=0.4, handheld=1.3), S_("pet", 0.75, "@four", az=10, el=4, amount=0.4, handheld=1.3),
            S_(SP(0, -9), 0.30, "@five", az=6, el=4, move="push", amount=0.5, handheld=1.8)])
beat("The computer says: this is real.", BK, dict(OPS, pet=PET, o3=[-2.7, -4.4, -30]), [SIT("pet", "petrov", "worried", table=True)] + SITOPS + [P("o3", "point", "@this", "scream"), F("o3", "terror")], look=ALARM, props=scr(("real", 0)) + desk(),
     shots=[dict(at=0, on="prop:scr_real", size=0.29, height="chest", az=8, el=2, move="push", amount=0.3, world_az=True, handheld=0.8), S_(["pet", "o3"], 0.42, "@this", az=0, el=4, amount=0.25, handheld=1.0)])
# stakes
beat("If he reports it,", BK, dict(OPS, pet=PET), [SIT("pet", "petrov", "worried", table=True), D("pet", "look", 0.05, turn=-24, nod=16)] + SITOPS, look=ALARM, props=scr(("5", 0)) + desk(),
     shots=[dict(at=0, on="prop:red_phone", size=0.20, height="chest", az=-20, el=10, move="push", amount=0.5, world_az=True)])


def rockets(spec, z0=-9.0, sc=1.0):
    out = []
    for i, (x, y, d) in enumerate(spec):
        k, s = [], []
        for j in range(13):
            u = max(0.0, j * 0.2 - d)
            z = z0 + 9.0 * u + 13.0 * u * u
            k.append([round(j * 0.2, 2), x, y, 0, round(z, 2)]); s.append([round(j * 0.2, 2), x, y, 0, round(z - 6.0 * sc, 2)])
        out += [dict(prop="rocket", name="rk%d" % i, pos=[x, y, z0], yaw=20 * i, scale=sc, path=k), dict(prop="smoke_col", name="sm%d" % i, pos=[x, y, z0 - 6], yaw=50 * i, scale=sc, path=s)]
    return out


beat("Moscow could fire back.", "bunker_gate", {"o3": [6.6, -1.6, 0], "kubo": [1.6, 4.6, 190]}, [P("kubo", "cover", 0.1, "shock")], look=FIRE, props=rockets([(-9.5, -1.5, 0.0)], -4.0), shots=[S_(SP(-5, -2), 0.13, 0, az=-10, el=3, move="pull", amount=0.34, handheld=1.6)])
RK = [(-34, -46, .0), (-20, -52, .15), (-7, -48, .05), (8, -54, .25), (21, -47, .1), (36, -50, .2), (-46, -62, .3), (48, -64, .3), (0, -70, .35)]
beat("With everything.", "bunker_gate", {"kubo": [0, 6, 180]}, [P("kubo", "hands_on_head", 0, "shock")], look=FIRE, props=rockets(RK, 9.0, 1.9), frames=[dict(name="sky", pos=[0, -12, 10.0], size=[10, 2, 10])], shots=[dict(at=0, on="prop:sky", size=0.19, height="chest", az=0, el=-3, move="pull", amount=0.3, world_az=True, handheld=1.8)])
beat("Everybody stares at him.", BK, dict(OPS, pet=PET, kubo=[2.7, -4.6, 0], o3=[-2.7, -4.8, 0]), [SIT("pet", "petrov", "worried", table=True), SIT("o1", "op1"), SIT("o2", "op2"), D("o1", "look", 0.1, turn=-50), D("o2", "look", 0.16, turn=50), D("kubo", "look", 0.05, turn=30), D("o3", "look", 0.05, turn=-30), F("kubo", "blank"), F("o3", "blank"), F("o1", "blank"), F("o2", "blank")],
     look=ALARM, props=scr(("5", 0)) + desk(), shots=[S_(["pet", "kubo", "o3"], 0.36, 0, az=0, el=8, move="push", amount=0.4)])
beat("He said his chair felt like a hot frying pan.", BK, dict(OPS, pet=[0, 7.2, 0]), [SIT("pet", "pan", "worried"), F("pet", "pain", "@hot"), P("pet", {"arms.swing": [168, 168], "arms.raise": [-35, -35]}, "@frying", "scream")] + SITOPS, look=ALARM, props=scr(("5", 0)) + desk() + [dict(prop="fry_pan", name="pan", pos=[0, 7.2, 0.02], yaw=0)],
     shots=[S_("pet", 0.6, 0, az=-10, el=3, amount=0.2), S_("pet", 0.34, "@hot", az=16, el=15, move="orbit", amount=0.34, handheld=0.8)])
# doubt: slower
beat("But something is wrong.", BK, dict(OPS, pet=PET), [SIT("pet", "petrov", "sus", table=True), P("pet", {"rarm.swing": 104, "rarm.twist": 34}, "@something", "sus")] + SITOPS, look=ALARM, props=scr(("5", 0)) + desk(), shots=[S_("pet", 0.7, 0, az=8, el=2, move="push", amount=0.5)])


def swarm(n):
    out = []
    r = random.Random(3)
    for i in range(n):
        x, y = -30 + (i % 7) * 10 + r.uniform(-3, 3), -26 + (i // 7) * 15 + r.uniform(-3, 3)
        z0 = r.uniform(-22, -14)
        out.append(dict(prop="rocket", name="sw%d" % i, pos=[x, y, z0], yaw=0, scale=0.7, path=[[0, x, y, 0, z0], [1.7, x * 1.05, y, 0, z0 + 30]]))
    return out


beat("If you start a nuclear war...", "orbit", {"kubo": [0, 90, 0]}, [D("kubo", "hide", 0)], look=SPACE, props=swarm(24), shots=[S_(SP(0, 0), 0.075, 0, az=-14, el=16, move="orbit", amount=0.3)])
beat("why send only FIVE?", BK, dict(OPS, pet=[0, 5.0, 180]), [D("pet", "turn", "@only", yaw=350), F("pet", "sus"), P("pet", "shrug", "@five", "sus")] + SITOPS, look=ALARM, props=scr(("5", 0)) + desk(),
     shots=[S_("pet", 0.40, 0, az=0, el=2, move="push", amount=0.2), S_("pet", 0.66, "@five", az=-8, el=0, amount=0.3)])
beat("So he grabs the phone, and says: false alarm.", BK, dict(OPS, pet=PET, kubo=[2.8, -4.4, 20]), [SIT("pet", "petrov", "angry"), D("pet", "hold", "@grabs", item="handset", face="angry"), P("pet", {"rarm.swing": 122, "rarm.twist": 30, "head.tilt": 8}, "@phone"), F("pet", "talk", "@says"), F("pet", "neutral", "@false"), F("kubo", "sus"), D("kubo", "shock", "@false")] + SITOPS, look=ALARM, props=scr(("5", 0)) + desk(hook=False),
     shots=[S_("pet", 0.55, 0, az=-26, el=4, move="push", amount=0.3, handheld=0.8), CL("pet", "@false", az=14, amount=0.25), S_("kubo", 0.6, "@alarm", az=-10, el=2, amount=0.35)])
beat("But he doesn't know that.", BK, dict(OPS, pet=PET), [SIT("pet", "petrov", "neutral", table=True), F("pet", "worried", "@know")] + SITOPS, look=ALARM, props=scr(("5", 0)) + desk(), shots=[CL("pet", 0, az=0, amount=0.5)])
COIN = dict(prop="coin", name="coin", pos=[0, 3.2, 3.4], yaw=0, path=[[round(j * 0.07, 2), 0, 3.2, 170 * j, round(4.0 + 9.0 * (j * 0.07) - 5.6 * (j * 0.07) ** 2, 2)] for j in range(25)])
beat("He's guessing. Fifty-fifty.", BK, dict(OPS, pet=PET), [SIT("pet", "petrov", "worried", table=True), D("pet", "look", 0.1, turn=0, nod=-26)] + SITOPS, look=ALARM, props=scr(("5", 0)) + desk() + [COIN], shots=[S_("pet", 0.28, 0, az=0, el=3, move="push", amount=0.2)])
beat("So we wait.", BK, dict(OPS, pet=PET, kubo=[2.8, -4.4, 8], o3=[-2.8, -4.4, -8]), [SIT("pet", "petrov", "worried", table=True), F("kubo", "worried"), F("o3", "worried"), F("o1", "worried"), F("o2", "worried")] + SITOPS, look=ALARM, props=scr(("5", 0)) + desk(), shots=[S_(["pet", "kubo", "o3"], 0.30, 0, az=-6, el=9, move="push", amount=0.35)])
beat("Twenty-three minutes.", BK, dict(OPS, pet=PET, kubo=[2.8, -4.4, 10]), [SIT("pet", "petrov", "terror", table=True), F("kubo", "shock"), P("kubo", "cover", 0.2)] + SITOPS, look=ALARM, props=scr(("5", 0)) + desk(),
     shots=[CL("pet", 0, az=-10, amount=0.4), S_("kubo", 0.75, "@minutes+0.45", az=8, el=2, move="push", amount=0.4)])
beat("And... nothing.", BK, dict(OPS, pet=PET, kubo=[3.8, 5.4, 10], o3=[-3.8, 5.2, -10]), [SIT("pet", "petrov", "sleep", table=True), P("kubo", "duck", 0, "sleep"), P("o3", "duck", 0, "sleep"), P("kubo", "neutral", "@nothing+0.15", "sus"), F("pet", "blank", "@nothing"), P("o3", "neutral", "@nothing+0.3", "shock"), F("kubo", "joy", "@nothing+0.65"), F("pet", "teary", "@nothing+0.6")] + SITOPS, look=CALM, props=scr(("5", 0), ("clear", "@nothing")) + desk(),
     shots=[S_(["kubo", "o3", "pet"], 0.33, 0, az=0, el=5, move="push", amount=0.25)])
# twist
beat("The missiles?", BK, dict(OPS, kubo=[0, 6.0, 0]), SITOPS + [P("kubo", "shrug", 0.05, "sus")], look=CALM, props=scr(("clear", 0)) + desk(), shots=[S_("kubo", 0.6, 0, az=-8, el=2, amount=0.25)])
GL = [dict(prop="sun_glint", name="gl%d" % i, pos=[x, y, z], yaw=0, path=[[0, x, y, 0, z, 0, 0.05], [t, x, y, 0, z, 0, 0.05], [t + 0.16, x, y, 20, z, 0, 1.5], [t + 0.6, x, y, 60, z, 0, 0.9], [3.0, x, y, 90, z, 0, 1.2]]) for i, (x, y, z, t) in enumerate(((6, 16, -9.5, .25), (-7, 12, -9.2, .55), (13, 6, -9.8, .8), (-1, 22, -11.5, 1.0), (-14, 20, -13.0, 1.2)))]
beat("Just sunlight, bouncing off clouds.", "orbit", {"kubo": [0, 90, 0]}, [D("kubo", "hide", 0)], look=SPACE, props=[PR("satellite", 0, 0, 8, -16)] + GL,
     shots=[S_(SP(0, 6), 0.13, 0, az=10, el=20, move="orbit", amount=0.25), dict(at="@bouncing", on="prop:satellite", size=0.20, height="chest", az=-24, el=27, move="orbit", amount=0.3, world_az=True)])
MED = lambda z0, z1, t0, t1: dict(prop="medal", name="medal", pos=[0, 7.4, z0], yaw=0, path=[[0, 0, 7.4, 0, z0], [t0, 0, 7.4, 0, z0], [t1, 0, 7.4, 0, z1]])  # noqa
beat("So he got a medal, right?", BK, dict(OPS, pet=[0, 5.0, 0], kubo=[4.5, 3.6, 15], o3=[-4.5, 3.6, -15]), SITOPS + [P("pet", "hips", 0, "happy"), P("kubo", "both_arms_up", 0.1, "joy"), P("o3", "both_arms_up", 0.2, "happy"), F("o1", "happy"), F("o2", "happy")], look=CALM, props=scr(("clear", 0)) + [MED(10.5, 6.2, 0.05, 0.9)],
     shots=[S_("pet", 0.34, 0, az=0, el=2, amount=0.2)])
beat("Nope.", BK, dict(OPS, pet=[0, 5.0, 0], kubo=[4.5, 3.6, 15], o3=[-4.5, 3.6, -15]), SITOPS + [P("pet", "hips", 0, "happy"), F("pet", "shock", 0.15), P("kubo", "both_arms_up", 0, "joy"), F("kubo", "shock", 0.2), P("o3", "both_arms_up", 0, "happy")], look=CALM, props=scr(("clear", 0)) + [MED(6.2, 20.0, 0.06, 0.26)], shots=[S_("pet", 0.5, 0, az=0, el=2, amount=0.2, handheld=1.4)])
beat("He got yelled at.", BK, dict(OPS, pet=[-2.0, 5.0, 32], gen=[2.2, 5.0, -32]), SITOPS + [F("gen", "furious"), F("gen", "scream", "@yelled"), P("gen", "point", "@yelled"), F("pet", "worried"), D("pet", "backwards", "@yelled", dist=1.0, dur=0.35)], look=CALM, props=scr(("map", 0)), shots=[S_(["pet", "gen"], 0.45, 0, az=0, el=2, amount=0.25, handheld=1.4)])
beat("For not filling in the logbook.", BK, dict(OPS, pet=[-2.6, 4.6, 14], gen=[1.8, 5.0, -8]), SITOPS + [D("gen", "hold", 0, item="logbook_up", pre=True, face="furious"), F("pet", "blank"), P("pet", "facepalm", "@logbook")], look=CALM, props=scr(("map", 0)), shots=[S_("gen", 0.48, 0, az=-6, el=2, amount=0.3, handheld=0.8), S_("pet", 0.62, "@logbook", az=10, el=2, amount=0.2)])
beat("And for years, nobody knew his name.", "park", {"civ": [0, 1.6, 0], "zoe": [-9, 0.0, 90], "ben": [10.5, 4.0, -90], "nora": [12, -9.0, -90], "gary": [-12, -6.0, 90]},
     [F("civ", "teary"), D("civ", "walk", 0, to=[0, 7.4], stop=False), D("zoe", "walk", 0, to=[2, 0.0], stop=False), D("ben", "walk", 0, to=[-3, 4.0], stop=False), D("nora", "walk", 0, to=[-1, -9.0], stop=False), D("gary", "walk", 0, to=[4, -6.0], stop=False), F("zoe", "happy"), F("ben", "happy")], look={"base": "dusk", "exposure": 0.2, "ambient": {"color": "#f0c4cc", "strength": 0.95}, "sun": {"elev": 30.0, "energy": 3.8, "az": -25.0}},
     shots=[S_("civ", 0.34, 0, az=-14, el=4, move="pull", amount=0.25, follow=0.3)])
beat("One man didn't trust the computer.", BK, dict(OPS, pet=[0, 5.6, 0]), SITOPS + [P("pet", "hips", 0, "neutral"), F("pet", "smug", "@computer")], look=ALARM, props=scr(("launch", 0)) + desk(), shots=[S_("pet", 0.42, 0, az=-10, el=-3, move="push", amount=0.5)])
beat("That's why you're here to watch this.", "park", {"kub": [0, 1.0, 0], "zoe": [-5, -3.4, -20], "lily": [5, -3.0, 20], "theo": [8.4, -5.0, 30], "nora": [-10.4, -6.4, -30]}, [F("kub", "happy"), P("kub", "point", "@you're", "grin"), D("zoe", "wave", 0.2), D("lily", "hop", 0.3), D("theo", "wave", 0.4), D("nora", "hop", 0.6), F("zoe", "joy"), F("lily", "joy"), F("theo", "happy"), F("nora", "happy")], look={"base": "day"},
     shots=[S_("kub", 0.36, 0, az=-10, el=4, move="push", amount=0.5), CL("kub", "@watch", az=0, amount=0.25)])

CD = sys.argv[1]
used = {n for b in B for n in b["place"]}
json.dump(dict(cast={k: v for k, v in cast.items() if k in used}, blur=0.4, belly=False, beats=B), open(os.path.join(CD, "plan.json"), "w"), indent=1)
a, b_ = " ".join(b["text"] for b in B).split(), open(os.path.join(CD, "script.txt")).read().split()
print(len(B), "beat,", sum(len(b["shots"]) for b in B), "çekim; metin", "AYNI" if a == b_ else [(i, x, y) for i, (x, y) in enumerate(zip(a, b_)) if x != y][:3] + [len(a), len(b_)])
