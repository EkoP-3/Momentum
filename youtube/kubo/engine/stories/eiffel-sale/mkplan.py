"""Eiffel Sale: the man who sold the Eiffel Tower (Victor Lustig, 1925)."""
import json, re, sys  # noqa
B = []
GREEN, GOLD, RED = "#22c55e", "#facc15", "#ef4444"
_cur = {"text": ""}


def _res(v, words):
    """'@word[:n][+0.2]' -> 'wN[+0.2]' using the beat's own text."""
    if isinstance(v, str) and v.startswith("@"):
        m = re.match(r"@([^:+]+)(?::(\d+))?(\+[\d.]+)?$", v)
        key, nth, off = re.sub(r"[^a-z0-9']", "", m.group(1).lower()), int(m.group(2) or 1), m.group(3) or ""
        hits = [i for i, w in enumerate(words) if re.sub(r"[^a-z0-9']", "", w.lower()) == key]
        assert len(hits) >= nth, (v, _cur["text"])
        return "w%d%s" % (hits[nth - 1], off)
    if isinstance(v, list):
        return [_res(x, words) for x in v]
    if isinstance(v, dict):
        return {k: _res(x, words) for k, x in v.items()}
    return v


def beat(text, set_, place, do, counters=None, accent=GREEN, icon="$", **kw):
    words = text.split()
    _cur["text"] = text
    b = dict(text=text, set=set_, place=place, do=do, life=[0, 0]); b.update(kw)
    if counters:
        b["counters"] = [dict(over=k, keys=v, ding=False, icon=icon, accent=accent) for k, v in counters.items()]
    B.append(_res(b, words))


G = lambda on, at=0, az=0, **k: dict(at=at, on=on, size="group", height="chest", az=az, world_az=True, **k)  # noqa
M = lambda on, at=0, az=0, **k: dict(at=at, on=on, size="medium", height="chest", az=az, **k)  # noqa
CL = lambda on, at=0, az=0, **k: dict(at=at, on=on, size="close", height="chest", az=az, **k)  # noqa
TOP = lambda on, at=0, az=0, **k: dict(at=at, on=on, size="wide", height="top", az=az, move="orbit", **k)  # noqa  overhead
LOW = lambda on, at=0, az=0, **k: dict(at=at, on=on, size="medium", height="ground", az=az, **k)  # noqa  snake's-eye
DUT = lambda on, at=0, az=0, r=12, **k: dict(at=at, on=on, size="close", height="chest", az=az, roll=r * 0.03, move="hold", **k)  # noqa dutch
ORB = lambda on, at=0, az=0, **k: dict(at=at, on=on, size="medium", height="chest", az=az, move="orbit", amount=0.5, **k)  # noqa
SPOT = lambda x, y: {"x": x, "y": y}  # noqa
D = lambda who, do, at, **k: dict(who=who, do=do, at=at, **k)  # noqa
P = lambda who, pose, at, face=None: dict(who=who, do="pose", pose=pose, at=at, **({"face": face} if face else {}))  # noqa
F = lambda who, face, at=0: dict(who=who, do="face", face=face, at=at)  # noqa
K = lambda *keys: [list(k) for k in keys]  # noqa
W = lambda on, at=0, az=0, h="chest", **k: dict(at=at, on=on, size="wide", height=h, az=az, **k)  # noqa
HI = lambda on, at=0, az=0, **k: dict(at=at, on=on, size="medium", height="high", az=az, **k)  # noqa  cctv / crane
SCR = lambda on, at=0, **k: dict(dict(at=at, on=on, size=0.36, height="chest", el=15.0, az=0, move="push", amount=0.15), **k)  # noqa  boss under the wall screen
SEATED = lambda who, on, face="happy": D(who, "sit", 0, on=on, seated=True, face=face)  # noqa


cast = {n: n for n in ["kubo", "poisson", "marcel", "rene", "gendarme", "fed", "grandma", "nora", "theo"]}
cast.update(suit="kubo_suit", inmate="kubo_prison", cop1="gendarme", cop2="gendarme", buyer="marcel", third="rene")
S_ = lambda on, size, at=0, az=0, el=8.0, move="push", amount=0.15, **k: dict(at=at, on=on, size=size, height="chest", az=az, el=el, move=move, amount=amount, world_az=True, **k)  # noqa  free shot


def moving(prop, name, x, y, z, v, dur=4.0, yaw=0, **k):
    return dict(prop=prop, name=name, pos=[x, y, z], yaw=yaw, path=[[0, x, y, yaw, z], [dur, x + v * dur, y, yaw, z]], **k)


SALE = {"prop": "sale_sign", "name": "sale_sign", "pos": [2.7, 0.6, 0], "yaw": 6, "scale": 0.82}
DUSK = {"haze": {"start": 230.0, "scale": 620.0, "max": 0.88}}
DAY = {"haze": {"start": 140.0, "scale": 420.0, "max": 0.4}}
HNIGHT = {"night": True, "exposure": 0.25, "ambient": {"color": "#8a92e6", "strength": 1.0}}
PNIGHT = {"base": "night", "ambient": {"color": "#7c84e0", "strength": 0.75}, "haze": {"color": "#16264a", "start": 130.0, "scale": 320.0, "max": 0.5}}
MOON = {"ambient": {"color": "#7f88e0", "strength": 0.85}, "haze": {"start": 60.0, "scale": 160.0, "max": 0.6}}
# 0-1 hook: on top of the tower
beat("I sold the Eiffel Tower...", "eiffel_top", {"suit": [-1.6, 2.2, -8]},
     [P("suit", "both_arms_up", 0, "grin"), P("suit", "hips", "@tower", "smug")], look=DUSK, props=[SALE],
     shots=[S_({"x": 1.0, "y": 1.4}, 0.33, 0, az=-10, el=-4), S_({"x": 0, "y": 0}, 0.085, "@eiffel", az=-38, el=24, move="orbit", amount=0.5)])
beat("and it wasn't even mine.", "eiffel_top", {"suit": [-1.6, 2.2, 0]},
     [P("suit", "shrug", 0, "grin"), F("suit", "sus", "@even")], look=DUSK, props=[SALE],
     shots=[CL("suit", 0, az=16, punch="@mine")])
# 2-3 Paris, old tower
beat("Paris, 1925.", "paris_plaza", {"kubo": [2.4, -9, 0], "grandma": [-4.2, -16, 180], "theo": [5.0, -22, 0]},
     [D("kubo", "walk", 0, to=[1.0, 4.0]), F("kubo", "happy", 0), D("grandma", "walk", 0, to=[-4.2, -30]), D("theo", "walk", 0, to=[4.6, -6])], look=DAY,
     shots=[S_({"x": 0, "y": -6}, 0.13, 0, az=0, el=3, move="push", amount=0.35)])
BOLT = {"prop": "bolt", "name": "bolt", "pos": [2.4, 1.6, 34], "path": [[0, 2.4, 1.6, 0, 34], ["@old", 2.4, 1.6, 20, 0.0], ["@old+0.12", 2.7, 1.7, 40, 1.0], ["@old+0.26", 3.0, 1.8, 80, 0.0]]}
beat("The tower was old, and super expensive to fix.", "paris_plaza", {"kubo": [0, 1.6, 0], "gendarme": [-7.0, -5.0, 30]},
     [P("kubo", "hips", 0, "happy"), D("kubo", "hop", "@old"), F("kubo", "terror", "@old"), P("kubo", "hands_on_head", "@super", "shock")], look=DAY, props=[BOLT],
     shots=[M("kubo", 0, az=-22), S_({"x": 1.4, "y": 1.6}, 0.3, "@old", az=-18, el=26, punch="@old"), S_("kubo", 0.2, "@super", az=8, el=-9, move="push"), CL("kubo", "@fix", az=-14)])
# 4-6 the plan
beat("And that gave me a terrible idea.", "garret", {"kubo": [0.6, 0.4, 0]},
     [D("kubo", "hold", -0.4, pre=True, item="newspaper"), F("kubo", "neutral", 0), F("kubo", "evil", "@terrible")],
     shots=[M("kubo", 0, az=24), DUT("kubo", "@terrible", az=22, r=9, punch="@idea")])
beat("I put on a suit.", "garret", {"suit": [0.6, 0.6, -150]},
     [D("suit", "turn", 0.1, yaw=0), P("suit", "hips", "@suit", "smug")],
     shots=[S_("suit", 0.62, 0, az=0, el=-6, move="pull")])
beat("I printed fake government papers.", "garret", {"suit": [-4.6, -0.3, 172]},
     [P("suit", "scrub", 0, "grin"), D("suit", "turn", "@government", yaw=20), D("suit", "hold", "@government", item="gov_paper"), F("suit", "smug", "@government")],
     shots=[S_("suit", 0.5, 0, az=48, el=16), S_("suit", 0.7, "@government", az=38, el=20)])
# 7-12 the hotel
TRIO = {"poisson": [1.4, -0.6, 0], "marcel": [5.0, -0.8, 0], "rene": [8.6, -0.6, 0]}
EASEL = {"prop": "easel_tower", "name": "easel", "pos": [-7.4, -2.4, 0], "yaw": -14}
beat("And I invited the scrap metal dealers to a fancy hotel.", "hotel_salon", {"poisson": [0, -7.5, 0], "marcel": [-3.6, -8.6, 0], "rene": [1.9, -9.4, 0]},
     [D("poisson", "walk", 0, to=[0, 3.2]), D("marcel", "walk", 0, to=[-3.6, 2.0]), D("rene", "walk", 0, to=[3.6, 2.0]), F("poisson", "happy", 0), F("marcel", "smug", 0), F("rene", "happy", 0),
      P("poisson", "hips", "@fancy", "smug"), D("rene", "look", "@fancy", turn=35, nod=-14), D("marcel", "look", "@fancy", turn=-35, nod=-14)],
     shots=[S_({"x": 0, "y": -3}, 0.2, 0, az=0, el=9, move="pull", amount=0.3), LOW(["poisson", "marcel", "rene"], "@scrap", az=-24, world_az=True, move="hold"), S_({"x": 0, "y": -1}, 0.17, "@fancy", az=18, el=3, move="orbit", amount=0.4)])
beat("I told them: the tower is coming down.", "hotel_salon", dict({"suit": [-3.6, -1.0, 10]}, **{k: [v[0] + 1.2, v[1] + 1.6, 60] for k, v in TRIO.items()}),
     [D("suit", "point", 0, xy=[-7.4, -2.4]), F("suit", "talk", 0), P("suit", "both_arms_up", "@down", "talk"), F("poisson", "neutral", 0), D("poisson", "shock", "@down"), D("marcel", "shock", "@down"), D("rene", "shock", "@down")], props=[EASEL],
     shots=[S_(["suit", "prop:easel"], 0.5, 0, az=-8, el=5), S_(["poisson", "marcel", "rene"], 0.42, "@down", az=32, el=5)])
beat("It's for sale.", "hotel_salon", {"suit": [-3.6, -1.0, 6]},
     [P("suit", "hold_forward", 0, "smug")], props=[EASEL], shots=[CL("suit", 0, az=-22, punch="@sale")])
beat("But shhh... it's a secret.", "hotel_salon", dict({"suit": [-0.4, 0.6, 20]}, **{"poisson": [3.2, 1.2, 70], "marcel": [4.6, -1.8, 60], "rene": [-4.0, -1.6, -50]}), look=HNIGHT,
     do=[P("suit", "whisper", "@shhh", "sus"), F("poisson", "shock", 0), P("poisson", "cover", "@secret", "shock"), P("marcel", "cover", "@secret", "shock"), P("rene", "cover", "@secret", "shock")],
     shots=[dict(DUT("suit", 0, az=-14, r=-9), move="push"), S_(["suit", "poisson", "marcel", "rene"], 0.4, "@it's", az=8, el=13)])
beat("They believed me.", "hotel_salon", {"poisson": [0, 0.8, 0], "marcel": [-3.4, 0, 0], "rene": [3.4, 0, 0]},
     [D(w, "jump", 0.05 + 0.08 * i, dx=0, dy=0, height=1.6) for i, w in enumerate(("poisson", "marcel", "rene"))] + [F(w, "joy", 0) for w in ("poisson", "marcel", "rene")],
     shots=[S_(["poisson", "marcel", "rene"], 0.4, 0, az=0, el=2)])
beat("But I only needed ONE.", "hotel_salon", {"poisson": [0, 0.8, 0], "marcel": [-4.2, -0.4, 0], "rene": [4.2, -0.4, 0], "suit": [-2.4, 7.4, 0]}, look=HNIGHT,
     do=[F("suit", "evil", 0), P("suit", "think", 0, "evil"), F("poisson", "happy", 0), D("poisson", "wave", "@needed")],
     props=[{"prop": "lightdisc", "name": "spot", "pos": [0, 0.8, 0.14], "path": [[0, 0, 0.8, 0, 0.14, 90]], "show": "@one"}],
     shots=[S_("suit", 0.62, 0, az=14, el=9), S_("poisson", 0.27, "@needed", az=0, el=46, punch="@one", punch_amount=0.4)])
# 13-14 Poisson, the fish
beat("His name was Poisson.", "scrapyard", {"poisson": [0, -1.0, 0]},
     [P("poisson", "hips", 0, "smug"), D("poisson", "nod", "@poisson")],
     shots=[S_("poisson", 0.36, 0, az=-10, el=-2, move="push", amount=0.4)])
HOOK = {"prop": "fish_hook", "name": "hook", "pos": [1.5, 0.3, 14], "path": [[0, 1.5, 0.3, 0, 13], ["@fish", 1.5, 0.3, 0, 3.4], ["@bait", 1.15, 0.5, 0, 3.4], ["@bait+0.55", 1.15, 0.5, 0, 16.8]]}
beat("That's French for fish. And he took the bait.", "scrapyard", {"poisson": [0, 0, 0]},
     [F("poisson", "neutral", 0), D("poisson", "look", "@fish", turn=-28, nod=-8), F("poisson", "sparkle", "@fish"), P("poisson", "both_arms_up", "@took", "joy"),
      D("poisson", "float", "@bait", h=13.4, dur=0.55, bob=0.0, face="scream")], props=[HOOK],
     shots=[M("poisson", 0, az=14), CL("poisson", "@fish", az=-18), S_("poisson", 0.2, "@took", az=6, el=4, move="hold")])
# 15-17 the money
CASH = {"prop": "cash_case", "name": "cash", "pos": [7.6, -3.9, 3.16], "yaw": 180}
beat("He paid me for the tower.", "hotel_salon", {"poisson": [11.5, -4.4, 90], "suit": [3.7, -4.4, -90]},
     [D("poisson", "sit", 0, on="t1", seated=True, face="happy"), D("suit", "sit", 0, on="t2", seated=True, face="love"), P("suit", "hands_on_face", "@tower", "sparkle")], props=[dict(CASH, yaw=0)],
     shots=[S_(["suit", "poisson"], 0.44, 0, az=0, el=12), CL("suit", "@tower", az=50)])
beat("He even paid me a BRIBE.", "hotel_salon", {"poisson": [2.4, 1.0, 55], "suit": [-2.4, 1.0, -55]},
     [D("poisson", "hold", -0.4, pre=True, item="envelope"), F("poisson", "sus", 0), F("suit", "shock", "@bribe"), D("suit", "hop", "@bribe")],
     shots=[S_(["suit", "poisson"], 0.5, 0, az=0, el=4), S_("poisson", 0.72, "@bribe", az=14, el=8, punch="@bribe")])
beat("I grabbed the cash", "hotel_salon", {"suit": [-8, 1.4, -90], "poisson": [-12.0, -2.4, -70]},
     [D("suit", "run", 0, to=[8, 2.6]), F("suit", "laugh", 0), D("suit", "hold", -0.4, pre=True, item="case_shut"), D("poisson", "wave", 0)],
     shots=[S_("suit", 0.4, 0, az=-48, el=3, follow=True, move="hold")])
STRIP = moving("country_strip", "strip", 60, 0, -11, -46)
PUFFS = [moving("puff", "puff%d" % i, 44 - i * 12, r1, 3.6 + i * 0.6, -26, scale=1.0 + i * 0.28) for i, r1 in enumerate((0, -2.5, -4.5, -5.5, -7, -8, -9))]
beat("and jumped on a train.", "train_roof", {"suit": [1.0, 0.3, -35]}, flying={"suit": 10}, stuck=["suit"],
     do=[F("suit", "scream", 0), P("suit", "both_arms_up", 0, "scream"), D("suit", "land", 0.05, dur=0.4), P("suit", "both_arms_up", "@train", "joy"), D("suit", "sfx", 0.4, name="thud")], props=[STRIP] + PUFFS,
     shots=[S_({"x": 7, "y": 0}, 0.115, 0, az=-34, el=12, move="orbit", amount=0.35), S_("suit", 0.5, "@train", az=-40, el=2)])
# 18-20 waiting for the police
beat("Every morning, I checked the newspaper.", "vienna_cafe", {"suit": [0, -1.7, 0], "grandma": [9.5, -3.6, 90]},
     [D("suit", "sit", 0, on="cafe", seated=True, face="worried"), D("suit", "hold", -0.4, pre=True, item="newspaper"), D("grandma", "walk", 0, to=[-14, -3.6])],
     shots=[S_({"x": 0, "y": -5}, 0.17, 0, az=-16, el=10, move="push", amount=0.35), CL("suit", "@checked", az=24)])
beat("No police. No story. Nothing.", "vienna_cafe", {"suit": [0, -1.7, 0]},
     [D("suit", "sit", 0, on="cafe", seated=True, face="worried"), D("suit", "look", 0, turn=40), D("suit", "look", "@police", turn=-40), F("suit", "sus", "@police"), P("suit", "both_arms_up", "@nothing", "joy")],
     shots=[M("suit", 0, az=-12), CL("suit", "@no:2", az=18), S_("suit", 0.4, "@nothing", az=0, el=18, punch="@nothing")])
beat("He was too embarrassed to tell anybody.", "scrapyard", {"poisson": [0, -1, 0], "rene": [-5.0, 0.6, -80]},
     [P("poisson", "hands_on_face", 0, "blushing"), P("rene", "shrug", 0, "neutral"), P("poisson", "cover", "@tell", "sob")],
     shots=[S_(["poisson", "rene"], 0.42, 0, az=0, el=5), CL("poisson", "@tell", az=-16, punch="@anybody")])
# 21-25 again
beat("So I did the dumbest thing possible.", "vienna_cafe", {"suit": [-3.4, 1.4, 0]},
     [P("suit", "hips", 0, "sus"), F("suit", "evil", "@dumbest"), P("suit", "both_arms_up", "@possible", "grin")],
     shots=[M("suit", 0, az=-25, move="push"), DUT("suit", "@dumbest", az=12, r=11, punch="@possible")])
beat("I went back...", "paris_plaza", {"suit": [-2.6, 5.5, 170]}, look=PNIGHT,
     do=[D("suit", "walk", 0, to=[-0.4, -8]), F("suit", "smug", 0)],
     shots=[S_({"x": 0, "y": 0}, 0.15, 0, az=4, el=2, move="push", amount=0.35)])
SALE2 = {"prop": "sale_sign", "name": "sale_sign", "pos": [-4.4, -1.6, 0], "yaw": -8, "scale": 0.8}
beat("and tried to sell it AGAIN.", "paris_plaza", {"suit": [-0.4, 1.0, -20], "buyer": [3.6, 1.2, 50]}, look=PNIGHT,
     do=[P("suit", "hold_forward", 0, "grin"), F("buyer", "sus", 0), P("suit", "both_arms_up", "@again", "grin"), P("buyer", "arms_crossed", "@sell", "sus")], props=[SALE2],
     shots=[S_({"x": -0.9, "y": 0.4}, 0.31, 0, az=-6, el=2), M("suit", "@again", az=18, punch="@again")])
beat("But this guy?", "paris_plaza", {"buyer": [4.2, 1.2, 0]}, look=PNIGHT,
     do=[P("buyer", "arms_crossed", 0, "sus")], shots=[DUT("buyer", 0, az=-12, r=-9, punch="@guy")])
beat("He went straight to the police.", "paris_plaza", {"buyer": [-6, 0.6, 90], "gendarme": [6.5, 1.0, 60]}, look=PNIGHT,
     do=[D("buyer", "run", 0, to=[3.0, 0.8]), F("buyer", "scream", 0), D("gendarme", "shock", "@police"), D("gendarme", "point", "@police", xy=[-10, 6]), F("gendarme", "furious", "@police")],
     shots=[LOW("buyer", 0, az=-28, follow=True), CL("gendarme", "@police", az=-24, punch="@police")])
# 26 the chase (wordless)
beat("RUN!", "paris_roofs", {"suit": [-44, 1.6, -90], "cop1": [-51.5, 2.6, -90], "cop2": [-55.5, 0.4, -90]}, look=MOON, do=
     [D("suit", "run", 0, to=[62, 1.6]), D("cop1", "run", 0, to=[55, 2.6]), D("cop2", "run", 0, to=[-26.5, 0.4], stop=True), F("suit", "terror", 0), F("cop1", "furious", 0), F("cop2", "angry", 0)]
     + [D("suit", "leap", 0, x=x) for x in (-24.6, -0.6, 23.4)] + [D("cop1", "leap", 0, x=x) for x in (-24.6, -0.6, 23.4)],
     props=[{"prop": "searchbeam", "name": "sweep", "pos": [40, -60, -30], "path": [[0, 40, -60, 40, -30, 34], [2.6, 40, -60, 78, -30, 26], [5.3, 40, -60, 20, -30, 34]]}],
     shots=[S_("suit", 0.34, 0, az=-60, el=5, follow=True, move="hold"), S_(["suit", "cop1"], 0.2, 0.95, az=0, el=6, move="hold", follow=True),
            S_("suit", 0.16, 2.15, az=14, el=74, move="hold", follow=True), S_("suit", 0.5, 3.1, az=-78, el=-2, move="hold", follow=True),
            S_("suit", 0.13, 4.0, az=-20, el=14, move="orbit", amount=0.4, follow=True)])
# 27 ten years (2D map + calendar from "for")
beat("I got away. For ten years.", "train_roof", {"suit": [0, 0, -30]},
     [P("suit", "both_arms_up", 0, "laugh"), P("suit", "hips", "@for", "smug")], props=[STRIP] + PUFFS,
     shots=[S_("suit", 0.34, 0, az=-30, el=4, move="orbit", amount=0.4)])
# 28 caught
beat("Then they caught me printing fake money.", "garret", {"suit": [-3.0, 0.4, 10], "fed": [6.2, 1.6, 75]}, look=HNIGHT,
     do=[P("suit", "scrub", 0, "grin"), D("suit", "shock", "@caught"), P("suit", "both_arms_up", "@caught+0.3", "terror"), P("fed", "hips", 0, "angry"), D("fed", "point", "@caught", xy=[-3, 0.4])],
     props=[{"prop": "bill_pile", "name": "bills", "pos": [-3.2, 3.0, 0]}, {"prop": "bill_pile", "name": "bills2", "pos": [0.4, -3.2, 0], "yaw": 40}],
     shots=[S_({"x": -3.1, "y": 1.2}, 0.44, 0, az=-20, el=16), CL("fed", "@caught", az=-30), S_("suit", 0.5, "@me", az=16, el=2, punch="@me"), S_({"x": -2.2, "y": 0.6}, 0.3, "@fake", az=24, el=24, move="pull")])
# 29-31 jail
beat("They locked me up.", "jail_cell", {"inmate": [0.0, 1.9, 0], "fed": [-4.2, 6.2, 150]}, look=HNIGHT, do=
     [P("inmate", "hold_forward", 0, "sad"), F("fed", "smug", 0), F("inmate", "cry", "@up")],
     shots=[S_({"x": 0, "y": 1.9}, 0.3, 0, az=0, el=4, move="push", amount=0.4)])
beat("So I tied some bedsheets together...", "jail_cell", {"inmate": [-0.8, 0.6, 178]}, look=HNIGHT, do=
     [P("inmate", "scrub", 0, "sus"), F("inmate", "evil", "@bedsheets"), P("inmate", "both_arms_up", "@together", "grin")],
     props=[{"prop": "sheet_rope", "name": "rope_in", "pos": [1.4, 0.8, 0.3], "scale": 0.42, "path": [[0, 1.6, 2.6, 0, 0.3, 90, 0.42]]}],
     shots=[S_({"x": -0.2, "y": 0.4}, 0.42, 0, az=168, el=17), CL("inmate", "@bedsheets", az=-16)])
WIN = 21.6
BEAMP = {"prop": "searchbeam", "name": "beam", "pos": [-16, 34, 3], "path": [[0, -16, 34, 150, 3, 20], ["@window", -16, 34, 165, 3, 22], ["@window+0.7", -16, 34, 205, 3, 20], ["@window+1.9", -16, 34, 205, 3, 20], ["@window+2.3", -16, 34, 245, 3, 14]]}
DISC = {"prop": "lightdisc", "name": "disc", "pos": [-20, -1.35, 17], "path": [[0, -26, -1.35, 0, 22], ["@window", -13, -1.35, 0, 19], ["@window+0.7", 0, -1.35, 0, 17.4], ["@window+1.9", 0, -1.35, 0, 16.6], ["@window+2.3", 22, -1.35, 0, 12]]}
beat("and climbed out the window.", "prison_wall", {"inmate": [0, -0.5, 180]}, flying={"inmate": WIN}, stuck=["inmate"],
     do=[D("inmate", "climb_down", 0, h=14.4, n=5, dur=1.75, **{"from": WIN}), D("inmate", "hold", "@window+0.8", item="rag"), P("inmate", "scrub", "@window+0.85", "smug"), D("inmate", "turn", "@window+1.1", yaw=-50), F("inmate", "evil", "@window+1.7")],
     props=[{"prop": "sheet_rope", "name": "rope", "pos": [0.0, -1.0, 2.6]}, BEAMP, DISC],
     shots=[S_({"x": 0, "y": -1}, 0.1, 0, az=-16, el=-4, move="hold"), S_("inmate", 0.3, "@the", az=34, el=34, move="hold", follow=True), S_("inmate", 0.34, "@window+0.6", az=-42, el=4, move="hold"), S_("inmate", 0.56, "@window+1.45", az=-40, el=3, move="push")])
# 32-33 Alcatraz
beat("Four weeks later, they got me again.", "prison_wall", {"inmate": [0, 4.2, 0], "fed": [4.0, 4.0, 60], "cop1": [-4.0, 4.0, -60]},
     [D("inmate", "wave", 0), F("inmate", "smug", 0), P("inmate", "both_arms_up", "@got", "terror"), D("fed", "point", "@got", xy=[0, 4.2]), F("fed", "smug", "@got"), D("cop1", "point", "@got", xy=[0, 4.2]), F("cop1", "furious", 0)],
     shots=[CL("inmate", 0, az=18), S_(["inmate", "fed", "cop1"], 0.33, "@they", az=0, el=16, punch="@got")])
beat("This time? ALCATRAZ.", "alcatraz", {"inmate": [1.7, 0, 180], "fed": [-2.6, 0, 180]}, look=MOON,
     do=[F("inmate", "shock", 0), F("fed", "smug", 0), D("inmate", "shock", "@alcatraz")],
     shots=[S_(["inmate", "fed"], 0.46, 0, az=196, el=5, move="hold"), S_({"x": -0.4, "y": 0}, 0.19, "@alcatraz", az=0, el=5, move="push", amount=0.45)])
# 34 the real man (2D case file)
beat("A real man actually did all of this.", "alcatraz", {"inmate": [1.7, 0, 0], "fed": [-2.6, 0, 0]}, look=MOON,
     do=[P("inmate", "shrug", 0, "grin")], shots=[S_("inmate", 0.4, 0, az=10, el=4)])
# 35 loop
beat("So if anybody asks what I did for a living...", "jail_cell", {"inmate": [0.0, 1.9, 0], "fed": [4.4, 6.0, -150]}, look=HNIGHT, do=
     [P("inmate", "hold_forward", 0, "sus"), D("inmate", "look", "@anybody", turn=22, nod=6), D("inmate", "look", "@did", turn=0, nod=0), F("inmate", "evil", "@did"), F("fed", "sus", 0)],
     shots=[S_({"x": 1.6, "y": 3.2}, 0.3, 0, az=-26, el=8), CL("inmate", "@asks", az=0, punch="@living")])

json.dump(dict(cast=cast, beats=B), open(sys.argv[1], "w"), indent=1)
print(len(B), "beats,", sum(len(b["shots"]) for b in B), "shots")
