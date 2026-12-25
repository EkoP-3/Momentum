"""D.B. Cooper 1971: the man who jumped with 200,000 dollars. python mkplan.py CLIP_DIR
One-take opening, first-person jump, evidence board, match-cut ageing, two endings on one shelf."""
import json, math, os, random, re, sys  # noqa
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, "..", "dance-plague", "mkplan.py")).read()
exec(src[:src.index("\ncast = dict(")])                                       # beat / shot / prop helpers
B.clear()  # noqa
STORM = {"base": "night", "dof": [[18.0, 0.0], [10.0, 0.0], [5.5, 0.0]], "night": True, "storm": True, "exposure": 0.22, "contrast": 0.08, "bloom": 0.45, "ambient": {"color": "#7f8de8", "strength": 0.85}, "haze": {"color": "#2a3566", "start": 70.0, "scale": 260.0, "max": 0.75},
         "sun": {"energy": 3.4, "elev": 48.0, "az": 60.0, "color": "#cfdcff"}, "sky": [(0.0, "#36457f"), (0.15, "#26326a"), (0.5, "#161e4a"), (1.0, "#0b1030")]}
DUSK = {"base": "dusk", "exposure": 0.18, "ambient": {"color": "#e0b4d4", "strength": 0.85}, "sun": {"elev": 20.0, "energy": 3.6, "az": 40.0}}
RUNN = dict(STORM, haze={"color": "#26305c", "start": 60.0, "scale": 220.0, "max": 0.7}); RUNN.pop("storm")
DAY = {"base": "aerial", "exposure": -0.12}
CAB = {"base": "room", "exposure": 0.12}
CABN = dict(STORM, base="room", exposure=0.25, haze=None, sun={"energy": 0.0}, ambient={"color": "#8a8fd0", "strength": 0.7})
OFF = {"base": "room", "exposure": 0.12}
LATE = {"base": "room", "late": True, "exposure": 0.0, "contrast": 0.08, "ambient": {"color": "#8f9cd0", "strength": 0.55}}
RIV = {"base": "day", "exposure": 0.06, "sat": 1.08}
HOLE = dict(RIV, holes=True)
SHELF = {"base": "night", "night": True, "exposure": 0.18, "bloom": 0.3, "haze": None, "dof": [[18.0, 0.0], [10.0, 0.0], [5.5, 0.0]], "ambient": {"color": "#a9aee8", "strength": 0.75}, "sun": {"energy": 1.1, "elev": 30.0, "az": 10.0}, "sky": [(0.0, "#141a3c"), (0.5, "#0c1130"), (1.0, "#070a20")]}
TV = {"base": "hall_night", "exposure": 0.28, "ambient": {"color": "#5f74c8", "strength": 0.8}}
J = 1.75                                                                      # airliner scale next to people


def PATH(*k, at=0, **kw):
    return dict(dict(at=at, path=[list(q) for q in k]), **kw)


def cam_sample(keys):
    for p in ("core", "moves", "camera"):
        d = os.path.join(CD, "..", "..", p)
        if d not in sys.path:
            sys.path.insert(0, d)
    import anim
    return anim.PathCamera(keys)


def rain(dur, v=30.0, x=0, y=0, z=0, n=None):
    n = n or int(math.ceil((v * dur + 40) / 60)) + 1
    return [dict(prop="rain_col", name="rain%d" % i, pos=[x, y, z], yaw=37 * i, path=[[0, x, y, 37 * i, z + 20 - 60 * i], [dur, x, y, 37 * i, z + 20 - 60 * i + v * dur]]) for i in range(n)]


def rainfall(dur, v=46.0, x=0, y=0):
    return [dict(prop="rain_col", name="rain%d" % i, pos=[x, y, 0], yaw=37 * i, path=[[0, x, y, 37 * i, 60 * i - 5], [dur, x, y, 37 * i, 60 * i - 5 - v * dur]]) for i in range(int(math.ceil(v * dur / 60)) + 1)]


def bolt(x, y, z, t, sc=3.0, yaw=0, d=0.13):
    q = lambda v, a: ("%s+%.2f" % (v.split("+")[0], float(v.split("+")[1] if "+" in v else 0) + a)) if isinstance(v, str) else round(v + a, 2)  # noqa
    return [dict(prop="bolt_sky", name="bolt%d%d" % (i, len(str(t)) + int(x) % 97), pos=[x, y, z], yaw=yaw, scale=sc, show=q(t, a), hide=q(t, a + d)) for i, a in enumerate((0.0, 0.21))]


def bills(t0, t1, cx, cy, cz, n=16, seed=2, v=7.0, rad=3.6):
    r, out = random.Random(seed), []
    for i in range(n):
        a, d, s = r.uniform(0, 6.28), r.uniform(1.6, rad), r.uniform(0, t1 - t0 - 0.9)
        x, y = cx + d * math.cos(a), cy + d * math.sin(a); k = []
        for j in range(9):
            u = j * 0.16
            k.append([round(t0 + s + u, 2), round(x + 0.5 * math.sin(u * 7 + i), 2), round(y + 0.4 * math.cos(u * 6 + i), 2), 60 * i + 210 * u, round(cz - 4 + v * u + 2.6 * (i % 3) * 0.5, 2), 40 * math.sin(u * 9 + i)])
        out.append(dict(prop="bill1", name="bl%d" % i, pos=[x, y, cz - 4], yaw=0, show=round(t0 + s, 2), hide=round(t0 + s + 1.26, 2), path=k))
    return out


SIT = lambda who, on, face=None, **k: dict(dict(who=who, do="sit", at=0, on=on, seated=True), **({"face": face} if face else {}), **k)  # noqa
CD = sys.argv[1]
cast = dict(coop="cooper", cj="cooper_jump", beach="cooper_beach", old="cooper_old", stew="stew", cap="captain", clerk="clerk", kid="kid71", pa="pax_a", pb="pax_b", pc="pax_c", k0="kubo_fbi", k1="kubo_fbi1", k9="kubo_fbi9", kold="kubo_old")
SKYD = {"torso.pitch": 62, "arms.raise": [78, 78], "arms.swing": [18, 18], "lleg.swing": -22, "rleg.swing": -34, "legs.raise": [14, 14], "head.nod": -46}

# 1. one take: he jumps, the money, he is gone
JX, JZ = 22.4 * J, 40 + 3.95 * J
jet = dict(prop="jet727_open", name="jet", pos=[JX, 0, JZ], yaw=0, scale=J, path=[[0, JX, 0, 0, JZ], [0.3, JX, 0, 0, JZ + 0.2], [0.8, JX + 5, 0, 0, JZ + 3], [1.5, JX + 22, 0, 0, JZ + 11], [2.4, JX + 58, 0, 0, JZ + 24], [4.0, JX + 150, 0, 0, JZ + 46], [6.3, JX + 330, 0, 0, JZ + 80]])
cl = [dict(prop="cloud_dark", name="cd%d" % i, pos=[x, y, -90], yaw=50 * i, scale=s, path=[[0, x, y, 50 * i, -90], [t, x, y, 50 * i, -90], [t + 1.5, x, y, 50 * i, 130]]) for i, (x, y, s, t) in enumerate(((26, -26, 1.0, 0.7), (-2, -32, 1.1, 1.3), (34, -6, 0.9, 1.9), (10, -34, 1.2, 2.5), (30, 14, 1.0, 3.1)))]
beat("This man just jumped out of a plane. With two hundred thousand dollars. And nobody ever found him.", "sky71", {"cj": [0, 0, 90]},
     [P("cj", {"torso.pitch": 16, "arms.swing": [-38, -38], "legs.swing": [18, 18], "head.nod": -8}, 0), F("cj", "smug"), D("cj", "glide", 0.26, to=[-5, 0], dur=0.9), D("cj", "fly", 0.26, h=42.4, dur=0.36), P("cj", SKYD, 0.5, "grin"), D("cj", "fly", 0.66, h=37.0, dur=1.3), D("cj", "fly", "@and", h=-74.0, dur=1.7)],
     flying={"cj": 40.0}, stuck=["cj"], look=STORM, props=[jet] + cl + rain(6.3) + bolt(190, -150, -60, 1.0, 3.4, 40) + bolt(70, -210, -90, "@nobody", 3.6, 10) + bills(2.0, 4.6, -6, 0.5, 37.0, 20),
     shots=[PATH([0, -10.5, 7.5, 37.6, 1.6, 0, 43.8, 60, 0], [0.5, -14.5, 9, 37, -1, 0, 44.6, 60, -3], [1.3, -16, 9, 36.6, -6.0, 0, 42.4, 54, -8], [2.1, -16, 7, 36.6, -6.4, 0, 40.4, 48, -4], [3.0, -16, 4.4, 38.0, -6.6, 0, 39.9, 45, 5], [3.95, -16, 2.0, 41.6, -6.6, 0, 39.6, 46, 3], [4.5, -13, 2.5, 45.0, -5, 0, 28, 54, 0], [5.2, -9.5, 3, 46, -5, 0, -10, 58, -6], [6.4, -8, 3, 47, -5, 0, -40, 62, -12]), ])
# 2. 1971
JG = lambda x, y, z=4.75, yaw=0, name="jet", **k: dict(prop="jet727_gear", name=name, pos=[x, y, z], yaw=yaw, scale=J, **k)  # noqa
beat("Nineteen seventy-one.", "runway71", {"clerk": [0, 160, 0]}, [D("clerk", "hide", 0)], look=DUSK, props=[JG(-34, 0, path=[[0, -34, 0, 0, 4.75], [1.4, -16, 0, 0, 4.75]])], shots=[PATH([0, 50, 44, 3.0, -14, 0, 13, 50], [1.4, 45, 40, 5.0, -6, 0, 13, 47])])
TK = dict(look={"base": "hall", "exposure": 0.05})
beat("A man in a suit buys a ticket.", "ticket71", {"coop": [0.6, 8.4, 180], "clerk": [2.9, -4.6, -8], "pa": [-9.5, 5.0, 150]}, [D("coop", "walk", 0, to=[0.6, 0.9]), F("clerk", "happy"), D("clerk", "wave", 0.1), D("coop", "hold", 0, item="brief_shut", arm="down"), F("coop", "neutral")], **TK,
     shots=[S_("coop", 0.30, 0, az=-14, el=9, move="push", amount=0.35, follow=0.3), S_("coop", 0.46, "@buys", az=163, el=3, move="push", amount=0.3)])
beat("The name? Dan Cooper.", "ticket71", {"coop": [0.6, 1.2, 180], "clerk": [2.9, -4.6, -8]}, [F("clerk", "talk"), D("clerk", "look", 0.05, turn=10, nod=-6), P("clerk", "think", 0, "sus"), F("coop", "neutral"), F("coop", "smug", "@cooper"), D("coop", "nod", "@cooper")], **TK,
     shots=[S_("clerk", 0.55, 0, az=-14, el=2, amount=0.25), S_("coop", 0.86, "@dan", az=172, el=1, move="push", amount=0.45)])
# 3. in the air
beat("In the air,", "sky71", {"clerk": [0, 160, 0]}, [D("clerk", "hide", 0)], look=DAY, props=[dict(prop="jet727", name="jet", pos=[0, 0, 0], yaw=0, scale=J, path=[[0, -9, 0, 0, 0], [1.0, 9, 0, 0, 1]]), dict(prop="cloud", name="c1", pos=[60, 24, -4], yaw=0, scale=1.6, path=[[0, 40, 26, 0, -10], [1.0, -90, 26, 0, -10]])], shots=[PATH([0, 66, 66, 26, 2, 0, 9, 50, -5], [0.9, 48, 60, 14, 4, 0, 9, 50, 4])])
BC = PR("bomb_case", 6.3, -1.35, 1.6)
beat("he hands over a note.", "cabin71", {"coop": [3.5, -1.5, 0], "stew": [0.1, 2.3, -45], "pa": [-3.5, -1.5, 0], "pc": [-6.3, -7.1, 0]}, [SIT("coop", "r0la", "neutral"), SIT("pa", "r0ra", "happy"), SIT("pc", "r1rb", "sleep"), D("coop", "hold", 0, item="note", pre=True, until="@note"), P("coop", {"rarm.swing": 88, "rarm.twist": -42}, 0), D("coop", "look", 0, turn=-34), F("stew", "happy"), D("stew", "hold", "@note", item="note", face="worried")], look=CAB,
     shots=[S_(["coop", "stew"], 0.42, 0, az=-6, el=6, move="push", amount=0.3)])
beat("He says he has a bomb.", "cabin71", {"coop": [3.5, -1.5, 0], "stew": [0.1, 2.5, -35], "pa": [-3.5, -1.5, 0]}, [SIT("coop", "r0la", "smug"), SIT("pa", "r0ra", "shock"), F("stew", "worried"), F("stew", "scream", "@bomb"), P("stew", "both_arms_up", "@bomb+0.05", "scream"), P("coop", {"rarm.swing": 70, "rarm.twist": 30}, 0)], look=CAB, props=[BC],
     shots=[S_("coop", 0.8, 0, az=8, el=2, move="push", amount=0.35), dict(at="@has", on="prop:bomb_case", size=0.42, height="chest", az=8, el=24, move="push", amount=0.45, world_az=True), S_("stew", 0.62, "@bomb", az=-6, el=2, move="push", amount=0.35, handheld=1.4)])


def drop(prop, x, y, t, yaw=0, z=0.0, name=None):
    return dict(prop=prop, name=name or prop, pos=[x, y, z], yaw=yaw, path=[[0, x, y, yaw, 12], [t, x, y, yaw, 12], [t + 0.2, x, y, yaw, z], [t + 0.27, x, y, yaw, z + 0.5], [t + 0.36, x, y, yaw, z]])


beat("He wants cash.", "cabin71", {"coop": [0, 2.0, 0], "stew": [-4.5, 0.9, 20]}, [P("coop", {"larm.raise": 24, "rarm.raise": 24}, 0, "smug"), P("coop", {"rarm.swing": 82, "rarm.raise": 8}, "@cash"), D("coop", "nod", "@cash+0.1"), F("stew", "terror"), P("stew", "cover", 0.1)], look=CAB, props=[drop("money_sack", 2.9, 3.6, 0.12), drop("money_sack", 4.6, 2.6, 0.3, 30, name="ms2"), drop("bundles", 1.7, 5.0, 0.42, 10)], shots=[S_("coop", 0.40, 0, az=-8, el=5, move="push", amount=0.25, handheld=0.8)])
beat("And parachutes.", "cabin71", {"coop": [0, 2.0, 0], "stew": [4.7, 0.4, -20]}, [P("coop", {"larm.raise": 24, "rarm.raise": 24}, 0, "smug"), P("coop", "point", "@parachutes+0.2", "grin"), F("stew", "terror")], look=CAB, props=[PR("money_sack", 2.9, 3.6), PR("money_sack", 4.6, 2.6, 0, 30, "ms2"), PR("bundles", 1.7, 5.0, 0, 10)] + [drop("chute_pack", x, y, t, w, z, "cp%d" % i) for i, (x, y, z, t, w) in enumerate(((-2.7, 3.8, 0, .1, 0), (-4.7, 3.2, 0, .22, 14), (-3.6, 3.5, 2.05, .4, -8), (-1.9, 5.4, 0, .55, -20)))], shots=[S_("coop", 0.36, 0, az=10, el=4, move="push", amount=0.2, handheld=0.8)])
# 4. Seattle
beat("The plane lands.", "runway71", {"clerk": [0, 160, 0]}, [D("clerk", "hide", 0)], look=RUNN, props=[JG(-90, 0, 20, path=[[0, -78, 0, 0, 15, 0, 1.75, -5], [0.42, -44, 0, 0, 5.6, 0, 1.75, -4], [0.52, -37, 0, 0, 4.75, 0, 1.75, -1], [1.2, 4, 0, 0, 4.75, 0, 1.75, 0]])] + [dict(prop="puff", name="pf%d" % i, pos=[-42, y, 0.5], yaw=0, show=0.5, scale=1.2, path=[[0, -42, y, 0, .5, 0, .3], [.5, -42, y, 0, .5, 0, .3], [1.2, -46, y, 40, 3, 0, 1.6]]) for i, y in enumerate((-5, 5))] + rainfall(1.3, 46, 34, 14), shots=[PATH([0, 46, 21, 2.2, -40, 0, 12, 52, 0], [0.55, 45, 21, 2.2, -26, 0, 8, 50, 0], [1.2, 43, 20, 2.6, 6, 0, 9, 56, 0], handheld=1.4)])
beat("He gets both.", "cabin71", {"cj": [0, 3.4, 0], "stew": [5.1, 0.8, 14], "cap": [-5.1, 0.8, -14]}, [P("cj", "hips", 0, "smug"), D("cj", "nod", "@both"), P("stew", "both_arms_up", 0, "worried"), P("cap", "both_arms_up", 0, "shock")], look=CAB, shots=[S_("cj", 0.34, 0, az=-10, el=3, move="orbit", amount=0.3)])
RUN = lambda who, x, y, t0: [D(who, "dash", t0, to=[x, y], skid=0.0), F(who, "scream")]  # noqa
beat("He lets the passengers go.", "runway71", {"pa": [0.4, 0.6, 0], "pb": [-2.0, 3.2, 0], "pc": [3.6, 4.6, 0], "stew": [0.4, -2.2, 0, -2.4]}, RUN("pa", 1.0, 9, 0.12) + RUN("pb", -3.4, 13, 0.0) + RUN("pc", 4.6, 12, 0.05) + [D("stew", "wave", 0.2), F("stew", "happy")], look=RUNN, props=[JG(-26.6, -16.5, 4.75), PR("stair_truck", 0.4, -5.4, 0, -90, scale=1.0)] + rainfall(1.7, 46, 0, 8), shots=[PATH([0, -7, 27, 2.6, 0.5, 0, 5.2, 48, 0], [1.6, -5, 25, 2.2, 1, 6, 4.4, 50, 0], handheld=1.6)])
beat("Then... back into the sky.", "runway71", {"clerk": [0, 160, 0]}, [D("clerk", "hide", 0)], look=RUNN, props=[JG(-70, 0, path=[[0, -66, 0, 0, 4.75, 0, 1.75, 0], [0.45, -46, 0, 0, 4.8, 0, 1.75, -3], [0.8, -26, 0, 0, 8, 0, 1.75, -11], [1.3, 8, 0, 0, 22, 0, 1.75, -15], [1.9, 60, 0, 0, 46, 0, 1.75, -16]])] + rainfall(1.9, 46, 34, 8), shots=[PATH([0, 40, 10, 1.8, -40, 0, 10, 58, 0], [0.7, 38, 9, 1.8, -26, 0, 13, 60, 3], [1.3, 35, 7, 2.0, 6, 0, 28, 64, 6], [1.85, 33, 6, 2.2, 52, 0, 48, 64, 10], handheld=1.6)])
# 5. the jump
beat("Night. A raging storm.", "sky71", {"clerk": [0, 160, 0]}, [D("clerk", "hide", 0)], look=STORM, props=[dict(prop="jet727", name="jet", pos=[0, 0, 20], yaw=0, scale=J, path=[[0, -14, 0, 0, 20, 2], [0.6, -8, 0, 0, 21, -4], [1.2, 0, 0, 0, 19.4, 5], [2.1, 12, 0, 0, 21, -3]])] + rain(2.1, 40, 24, 24, -20) + bolt(-60, -190, -80, 0.06, 3.6) + bolt(70, -160, -80, "@raging", 3.6, 0) + bolt(20, -120, -70, "@storm", 3.0), shots=[PATH([0, 66, 74, 38, 0, 0, 22, 50, 0], [0.75, 60, 66, 34, 0, 0, 22, 50, 0]), PATH(["@raging", 72, 44, 6, 2, 0, 28, 48, -9], ["@raging+1.4", 60, 48, 10, 8, 0, 26, 48, 7], at="@raging", handheld=1.8)])
AFT = dict(CABN, aft=True)
beat("He opens the back stairs.", "cabin71", {"cj": [0, -22.4, 180]}, [F("cj", "smug"), P("cj", {"arms.raise": [30, 30], "arms.swing": [6, 6]}, "@back", "grin"), D("cj", "walk", "@stairs", to=[0, -23.6])], look=AFT, props=[dict(prop="aft_door", name="door", pos=[0, -24.95, 0], yaw=180, path=[[0, 0, -24.95, 180, 0], [0.3, 0, -24.95, 180, 0], [0.62, 4.75, -24.95, 180, 0]])] + rain(1.8, 26, 0, -40, -14),
     shots=[PATH([0, 1.4, -40, -2.6, 0, -24, 3.6, 46, 0], [0.7, 1.0, -37, -1.6, 0, -24, 3.5, 46, 0], [1.7, 0.4, -32.5, 0.4, 0, -23, 3.7, 44, 4], handheld=1.2)])
pov = [[0, -34.0, 0, 61.0, -54, 0, 51, 66, 0], [0.45, -38.4, 0, 59.4, -58, 0, 46, 66, -3], [0.72, -44, 0, 60.6, -66, 0, 36, 70, -6], [1.15, -51, 0, 50, -62, 1, -20, 76, 10], [1.7, -55, 0, 18, -59, 2, -70, 80, 34], [2.3, -57, 0, -32, -59, 2, -110, 82, 60]]
c = cam_sample(pov); hp = []
for q in range(0, 58):
    t = q / 24.0; v = c.sample(t); d = [v["target"][i] - v["pos"][i] for i in range(3)]; L = math.sqrt(sum(a * a for a in d)); wob = 6 * math.sin(t * 17) * (t > 0.7)
    hp.append([round(t, 3), round(v["pos"][0] + 0.5 * d[0] / L, 3), round(v["pos"][1] + 0.5 * d[1] / L, 3), round(math.degrees(math.atan2(-d[0], d[1])), 2), round(v["pos"][2] + 0.5 * d[2] / L, 3), round(math.degrees(math.asin(d[2] / L)) + wob, 2), 0.62])
beat("And he's gone.", "sky71", {"clerk": [0, 160, 0]}, [D("clerk", "hide", 0)], look=STORM, props=[dict(prop="jet727_open", name="jet", pos=[0, 0, 60], yaw=0, scale=J), dict(prop="pov_hands", name="hands", pos=hp[0][1:3] + [hp[0][4]], yaw=90, scale=0.62, path=hp)] + rain(2.4, 60, -58, 0, -60) + bolt(-190, 60, -80, 0.62, 3.2, 90) + bills(0.9, 2.3, -56, 0, 24, 14, 5, 40.0, 7.0), shots=[PATH(*pov, handheld=1.4)])
# 6. the agent
Y = -7.34
EV = lambda *n: [PR({"sk": "ev_sketch", "tk": "ev_ticket", "pl": "ev_plane", "mp": "ev_map", "mo": "ev_money", "q": "ev_q", "s1": "ev_str1", "s2": "ev_str2"}[k], *{"sk": (4.4, Y, 4.1 + 0.0), "tk": (3.2, Y, 3.75), "pl": (-0.1, Y, 6.95), "mp": (-3.6, Y, 6.2), "mo": (-3.4, Y, 3.8), "q": (0.3, Y, 4.5), "s1": (0, Y, 0), "s2": (0, Y, 0)}[k]) for k in n]  # noqa
SKE = PR("ev_sketch", 4.4, Y, 6.35)
E1 = [SKE] + EV("pl", "mp", "s1"); E2 = [SKE] + EV("tk", "pl", "mp", "q", "s2"); E3 = [SKE] + EV("tk", "pl", "mp", "q", "s2", "mo")
beat("I'm the new agent.", "fbi71", {"k0": [0.2, 6.0, 0]}, [F("k0", "happy"), D("k0", "wave", 0.05), F("k0", "grin", "@agent")], look=OFF, props=E1, shots=[S_("k0", 0.42, 0, az=-14, el=1, move="push", amount=0.4)])
beat("I said: give me one week.", "fbi71", {"k0": [-1.9, -4.6, 0]}, [P("k0", "hips", 0, "smug"), P("k0", {"rarm.swing": 168, "rarm.raise": -10}, "@one", "grin")], look=OFF, props=E1,
     shots=[PATH([0, 5.2, -3.6, 7.6, 4.3, -7.4, 7.7, 50, 0], [0.5, 2.0, -3.2, 8.4, 0.4, -7.4, 8.1, 52, 4], [1.0, -2.0, 0.4, 7.2, -2.2, -6.4, 6.6, 50, 0], [1.9, -2.6, 5.0, 4.9, -1.9, -4.8, 4.9, 48, 0])])
AG = [PATH([0, 0.0, 9.6, 6.5, 0, -1.2, 6.6, 50, 0], [1.6, 0.0, 9.0, 6.4, 0, -1.2, 6.5, 50, 0])]
DK = lambda *n: [PR("paper_pile", x, y, 3.11, w, "pp%d" % i) for i, (x, y, w) in enumerate(n)]  # noqa
beat("One week.", "fbi71", {"k0": [0, -1.5, 0]}, [SIT("k0", "chair", "happy", table=True), D("k0", "nod", 0.3)], look=OFF, props=E1, shots=AG)
beat("One year.", "fbi71", {"k1": [0, -1.5, 0]}, [SIT("k1", "chair", "worried", table=True), D("k1", "look", 0.3, turn=22, nod=6)], look=OFF, props=E2 + DK((-2.0, 1.0, 10), (1.9, 0.9, -14)), shots=AG)
beat("NINE years.", "fbi71", {"k9": [0, -1.5, 0]}, [SIT("k9", "chair", "sleep", table=True), F("k9", "sob", "@years"), P("k9", {"arms.swing": [165, 165], "arms.raise": [8, 8], "head.nod": -6}, "@years", "sob")], look=LATE, props=E2 + DK((-2.0, 1.0, 10), (1.9, 0.9, -14), (-3.3, 0.6, 40)) + [PR("paper_pile", -5.2, 3.6, 0, 20, "p4", scale=1.5), PR("paper_pile", 5.0, 4.0, 0, -10, "p5", scale=1.8), PR("paper_pile", 5.1, 4.0, 3.5, 24, "p6", scale=1.5), PR("paper_pile", 1.95, 0.95, 5.05, 14, "p7")], shots=AG)
# 7. the kid
DIG = [q for i in range(3) for q in (P("kid", {"rarm.swing": 52, "torso.pitch": 26, "head.nod": 14}, 0.05 + 0.5 * i, "happy"), P("kid", {"rarm.swing": 108, "torso.pitch": 2, "head.nod": 0}, 0.3 + 0.5 * i))]
beat("Then a kid digs in the sand,", "river80", {"kid": [0, 0, -12]}, DIG + [D("kid", "hold", 0, item="shovel", pre=True)], look=RIV, props=[PR("dig_hole", 0.6, 3.4, 0.0), PR("bush", -13, 9, 0)], shots=[PATH([0, 15, 21, 11, 0, -10, 7, 50, 0], [0.7, 8, 15, 4.6, 0, -1, 4.6, 48, 0], [1.7, 4.4, 12, 3.0, 0.2, 0, 3.0, 46, 0])])
beat("and finds five thousand eight hundred dollars.", "river80", {"kid": [0, 0, 0]}, [P("kid", {"torso.pitch": 26, "head.nod": 20, "arms.swing": [30, 30]}, 0, "shock"), D("kid", "hold", "@thousand", item="bundle_hand", face="joy"), P("kid", {"rarm.swing": 160, "larm.swing": 160, "larm.raise": -20}, "@thousand+0.12", "joy"), P("kid", {"rarm.swing": 178, "larm.swing": 178, "larm.raise": -20, "torso.pitch": -5}, "@hundred", "joy"), P("kid", {"rarm.swing": 158, "larm.swing": 158, "larm.raise": -20}, "@hundred+0.3"), P("kid", {"rarm.swing": 178, "larm.swing": 178, "larm.raise": -20}, "@dollars")], look=RIV, props=[PR("dig_hole", 0.0, 3.6, 0.0), dict(prop="bundles", name="bundles", pos=[0, 3.6, 0.14], yaw=10, hide="@thousand")],
     shots=[dict(at=0, on="prop:bundles", size=0.40, height="chest", az=-14, el=42, move="push", amount=0.45, world_az=True), S_("kid", 0.46, "@thousand", az=-12, el=-3, move="push", amount=0.3)])
MO = dict(prop="ev_money", name="ev_money", pos=[-3.4, Y, 3.8], yaw=0, path=[[0, -3.0, -1.0, 0, 5.4, 0, 1.0], [0.12, -3.1, -3.0, 0, 5.0, 0, 1.0], [0.3, -3.4, Y, 0, 3.8, 0, 1.0]])
beat("HIS money.", "fbi71", {"k9": [-0.1, -4.6, 24]}, [D("k9", "hold", 0, item="magnifier", pre=True), P("k9", {"rarm.swing": 100, "rarm.twist": 20}, 0, "shock"), F("k9", "shock")], look=OFF, props=E2 + [MO], shots=[PATH([0, -3.0, 7.0, 7.4, -1.9, -7, 5.2, 48, 0], [0.32, -3.0, 6.2, 7.2, -2.0, -7, 5.0, 48, 0], [0.9, -3.0, 5.2, 7.0, -2.0, -7, 4.9, 48, 0], handheld=1.2)])
beat("So he died, right?", "fbi71", {"k9": [0.2, 5.6, 0]}, [P("k9", "shrug", 0.05, "smug"), F("k9", "worried", "@right")], look=OFF, props=E3, shots=[S_("k9", 0.52, 0, az=12, el=0, move="push", amount=0.35)])
beat("Then where's the body?", "river80", {"k9": [0, 2.0, 0, 1.9]}, [D("k9", "hold", 0, item="shovel", pre=True), P("k9", {"rarm.swing": 96}, 0, "sus"), D("k9", "look", 0.1, turn=-40), D("k9", "look", 0.55, turn=40), F("k9", "worried")], look=HOLE, props=[PR("dig_hole", 0, 2.0, 0.0)], shots=[PATH([0, -3.4, 14.6, 3.4, 0.4, 1.6, 2.9, 46, 0], [1.4, -1.6, 13.0, 3.2, 0.4, 1.6, 2.9, 46, 0])])
beat("Where's the rest of the cash?", "river80", {"k9": [0, 2.0, 0, 1.9]}, [P("k9", "both_arms_up", 0.15, "scream"), F("k9", "scream")], look=HOLE, props=[PR("dig_hole", 0, 2.0, 0.0)], shots=[PATH([0, 2.0, 12.0, 8.0, 0, 2.0, 2.4, 50, 0], [0.5, 4.0, 17, 20, 0, 1.4, 1.0, 52, 6], [1.4, 6.0, 21, 34, 0, 0.6, 0, 54, 14])])
# 8. the end
BOX = [PR("paper_pile", 1.9, 0.9, 3.11, -14, "pp1")]
beat("After forty-five years, the FBI gave up.", "fbi71", {"kold": [0.0, 5.4, 0]}, [D("kold", "hold", 0, item="case_box", pre=True), P("kold", {"arms.swing": [58, 58], "torso.pitch": 4, "head.nod": 4}, 0, "teary"), D("kold", "look", "@years", turn=30), D("kold", "turn", "@gave", yaw=180), D("kold", "walk", "@gave+0.25", to=[0.0, 3.4], stop=False), F("kold", "sad")], look=LATE, props=E3 + BOX,
     shots=[S_("kold", 0.50, 0, az=-10, el=2, move="push", amount=0.35), S_("kold", 0.27, "@gave", az=8, el=5, move="pull", amount=0.25)])
beat("So either he died that night... or he got away with it.", "endings71", {"beach": [0.2, 3.2, 0]}, [F("beach", "smug"), D("beach", "hold", 0, item="bundle_hand", pre=True), P("beach", {"rarm.swing": 150, "rarm.raise": -16, "larm.swing": 20, "larm.raise": 38}, 0, "smug"), P("beach", {"rarm.swing": 172, "rarm.raise": -16, "torso.pitch": -5}, "@away", "grin"), P("beach", {"rarm.swing": 150, "rarm.raise": -16, "torso.pitch": 0}, "@with", "grin")], flying={"beach": 15.12}, stuck=["beach"], look=SHELF, props=[dict(prop="rain_col", name="rr%d" % i, pos=[0, -1, 0], yaw=0, scale=0.22, path=[[0, 0, -1.5, 0, 0.2 + 13.2 * i * 0, 0, 0.22], [5, 0, -1.5, 0, 0.2, 0, 0.22]]) for i in range(1)],
     shots=[PATH([0, -2.4, 17.0, 5.4, 1.0, -1, 6.6, 46, -3], ["@night", -0.6, 14.4, 6.2, 1.2, -1, 6.8, 46, 2], ["@or", -0.4, 14.2, 7.0, 1.0, -1, 7.4, 46, 2], ["@got", 1.2, 13.2, 20.4, 0, 0, 20.0, 46, 0], ["@with", 0.6, 12.4, 20.6, 0, 0, 20.0, 46, 0], ["@with+0.75", 0, 34.0, 14.8, 0, 0, 14.8, 51, 0], ["@with+1.6", 0, 35.5, 14.8, 0, 0, 14.8, 51, 0])])
TP = PR("tv_glow", 0, 7.32, 1.82, 180)
beat("And maybe... he's watching this.", "tv71", {"old": [0, -1.0, 0]}, [SIT("old", "arm", "smug"), P("old", {"arms.swing": [62, 62], "arms.raise": [16, 16]}, 0, "smug"), D("old", "hold", "@watching+0.1", item="remote71", face="smug"), P("old", {"rarm.swing": 92, "rarm.twist": 6}, "@this+0.25", "grin"), D("old", "nod", "@this+0.05")], look=TV, props=[TP],
     shots=[PATH([0, 3.4, -11.0, 7.8, 0.3, 7.0, 4.0, 40, 0], [1.2, 2.6, -8.6, 6.8, 0.2, 7.0, 3.9, 38, 0]), PATH(["@he's", -1.6, 6.3, 3.6, 0, -1.2, 4.4, 56, 3], ["@this+1.4", -0.2, 4.3, 4.4, 0, -1.2, 4.9, 48, 0], at="@he's")])

used = {n for b in B for n in b["place"]}
json.dump(dict(cast={k: v for k, v in cast.items() if k in used}, blur=0.4, belly=False, beats=B), open(os.path.join(CD, "plan.json"), "w"), indent=1)
a, b_ = " ".join(b["text"] for b in B).split(), open(os.path.join(CD, "script.txt")).read().split()
print(len(B), "beat,", sum(len(b["shots"]) for b in B), "çekim; metin", "AYNI" if a == b_ else [(i, x, y) for i, (x, y) in enumerate(zip(a, b_)) if x != y][:3] + [len(a), len(b_)])
