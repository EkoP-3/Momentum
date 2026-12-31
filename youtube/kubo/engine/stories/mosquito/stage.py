"""Planların sahnelemesi. stage(ctx) -> args["shot"] adlı fonksiyon. Kubo ekranın solunda (+x), Mozz sağında (-x)."""
import hero
from hero import *  # noqa: F401,F403
HIPB = (2.55, -2.0, 2.42)                                                       # sleeping: hips on the mattress
BED = dict(p=(HIPB[0], HIPB[1], HIPB[2] - 1.95), yaw=90, pit=-36, ht=-52, hn=-8, lh=(-0.7, 0.75, -0.75), rh=(0.7, 0.75, -0.75), lf=(-.5, .55, .35), rf=(.5, .55, .35), kn=(0, 1, .4))
REST = dict(lh=(-1.6, 0.35, -1.1), rh=(1.6, 0.35, -1.1))
CR = dict(lf=(-.42, .28, -.70), rf=(.50, -.20, -.70), rh=(.16, .52, -.62), lh=(-.95, -.45, .55), l2=(-.7, .35, -.2), r2=(.75, .1, -.05), hn=-6, tp=26)   # three point landing
FLY = dict(lf=(-.24, -.25, -1.42), rf=(.24, .02, -1.32), lh=(-.62, .42, -.02), rh=(.62, .42, -.02), l2=(-.55, .28, -.42), r2=(.55, .28, -.42), tp=8)
ARMS = dict(lh=(.12, .52, .04), rh=(-.12, .50, .12), l2=(-.50, .10, -.45), r2=(.50, .10, -.45))
red, blue = "#ff3048", "#38b6ff"

LC0 = (4.95, 2.7, 5.1, 3.72, -2.1, 5.32, 50, -4)                                 # first frame = last frame


def moonrig(K, warm=0.0, purple=0.0, at=(0, 3, 3)):
    light(K, "rimc", (at[0] + 1, at[1] - 7.5, 7.6), "#8fb4ff", 480, "AREA", 3.5, aim=at)
    if warm: light(K, "warm", (at[0] + 6, at[1] + 6, 5.5), "#ff9a50", warm, "AREA", 3, aim=at)
    if purple: light(K, "purp", (at[0] - 6.5, at[1] + 4, 5), "#b04cff", purple, "AREA", 3, aim=at)


def propped():
    o = S.box("pp", (4.35, -2.0, 3.25), (.75, 3.0, 2.1), P("#f7f3e8", .95), bevel=.3); o.rotation_euler = (0, rad(30), 0); o.modifiers["bevel"].segments = 6; [setattr(p, "use_smooth", True) for p in o.data.polygons]
    b = S.box("bq", (1.25, -2.0, 2.75), (2.3, 3.9, 1.1), P("#2f4c7a", .95), bevel=.42); b.modifiers["bevel"].segments = 6; [setattr(p, "use_smooth", True) for p in b.data.polygons]


def land(K):
    """First frame: a hero falls out of the moonlight. The planet is a bald head."""
    h, sl = .42, 1.92; propped()
    k = Kubo(K, [(0, dict(BED, hq=0)), (h, dict(hq=0.0)), (h + .06, dict(hq=-.07), "o"), (h + .3, dict(hq=0)), (1.5, dict(lh=(-.7, .75, -.75), lr=(0, 0, 0), fl=.3, el=(-1, -.7, .5))), (1.74, dict(lh=(-2.1, -.1, 2.0), lr=(0, 30, 0), fl=-.05), "o"), (sl, dict(lh=(-.62, .06, 2.24), lr=(0, 55, 0), hq=.02), "i"), (sl + .06, dict(hq=-.16, hn=-14), "o"), (2.5, dict(hq=-.02, hn=-10))], [(0, "joy"), (1.36, "smug", .08), (1.62, "smug", .1), (sl, "shock", .05)])
    top = lambda t, z=0: k.at("head", t, (-.10, -.05, 1.10 + z)); z = .42; N = k.mat("head", 0).to_quaternion(); a = top(h, .72 * z)  # noqa: E731
    Mozz(K, [(0, dict(CR, p=tuple(a + V((-1.5, -.3, 2.5))), size=z, yaw=-20, lid=.45, wing=0, nl=.8)), (h, dict(p=tuple(a)), "l"), (.95, dict(CR)), (1.28, dict(tp=0, hn=6, lf=(-.3, .05, -.74), rf=(.3, .05, -.74), rh=(.62, .4, .25), lh=(-.62, .4, .25), p=tuple(a + V((0, 0, .03)))), "b"), (1.34, dict(nl=.8)), (1.5, dict(nl=1.35, lid=.55, hn=-4, rh=(.25, .5, .18), lh=(-.2, .5, .1)), "b"), (1.62, dict(ht=0, rh=(.12, .5, .16), lh=(-.1, .5, .16))), (1.74, dict(ht=50, hn=26, lid=0, eye=.7, rh=(.22, .5, .1), lh=(-.2, .5, .12)), "o"), (sl - .04, dict(p=tuple(a + V((0, 0, .03))))), (sl, dict(p=tuple(a + V((-1.2, .4, .5)))), "o"), (sl + .2, dict(p=tuple(a + V((-3, 1, 2)))), "l")], wind=lambda t: V((2.5, -4 if t > h else 4, 9 if t < h else 1.2)))
    ring(K, h, a, "#cfe0ff", 1.5, .34, flat=False); T.puff(K, h, tuple(a - V((0, 0, .15))), 5, .75, .07, seed=2, up=.10); burst(K, sl, top(sl, .1), 22, "#ffe08a", 6, .05, .35)
    light(K, "face", (2.2, 3.5, 6.2), "#ffcfa0", 120, "AREA", 2, aim=(4, -2, 4.4)); light(K, "halo", (3.6, -5.0, 7.2), "#a9c4ff", 420, "AREA", 1.6, aim=(4, -2, 4.9))
    camera(K, [(0, [(0, *LC0), (h, 5.15, 2.9, 5.2, 4.2, -2.1, 5.2, 48, -2), (1.6, 5.1, 2.6, 5.15, 4.2, -2.05, 5.1, 47, 0), (2.5, 5.0, 2.8, 5.1, 4.1, -2.0, 5.0, 48, 3)])], shakes=[(h, .10, .3), (sl, .28, .4)], fstop=9)


def lampshot(K):
    on = val((0, 0.0), (.12, 0.0), (.14, 1.0), (3, 1.0)); lamp(K, (4.6, -2.9, 2.5), on); H = (2.5, -.75, 2.45); S.box("bq", (-1.4, -2.2, 2.65), (3.6, 4.1, .9), P("#2f4c7a", .95), bevel=.4)
    on_head = dict(lh=(-.62, .06, 2.24), lr=(0, 55, 0), fl=-.05)
    k = Kubo(K, [(0, dict(REST, p=(H[0], H[1], H[2] - 1.95), lf=(-.55, 1.05, -.42), rf=(.55, 1.15, -.42), kn=(0, 1, .5), tp=8, rh=(1.35, .75, -.85), **on_head)), (.14, dict(hn=0)), (.24, dict(hn=6, hq=.06), "o"), (.45, dict(hq=0, **on_head)), (.72, dict(lh=(-.95, 1.0, .35), el=(-.6, -.3, -1), lr=(0, 0, 0), fl=-.1, hn=-16, ht=14)), (1.12, dict(lh=(-.95, 1.0, .32), hn=-18, ht=14)), (1.35, dict(lh=(-1.4, .8, -.6), hn=0, ht=-46, fl=.4), "o"), (1.62, dict(ht=-46)), (1.80, dict(ht=30), "o"), (2.12, dict(ht=30)), (2.30, dict(ht=30, tw=0)), (2.62, dict(ht=44, tw=16, hn=8, tp=2, rh=(1.55, .5, -.7), fr=1, fl=1), "b"), (3, dict(ht=46))], [(0, "worried"), (.14, "worried"), (.72, "smug"), (1.35, "worried"), (1.80, "worried"), (1.98, "shock"), (2.5, "smug", .16)], blink=[1.0, 1.7], print_=0)
    x, y, z = -1.6, -4.4, 6.7
    Mozz(K, [(0, dict(ARMS, p=(x, y, z - 2.6), size=.98, yaw=-12, hn=-6, tp=-4, lid=.52, lf=(-.26, -.1, -1.45), rf=(.26, .1, -1.35), wing=1)), (1.55, dict(p=(x, y, z - 2.6))), (2.0, dict(p=(x, y, z)), "o"), (2.35, dict(lh=(.12, .52, .04), lid=.52)), (2.55, dict(lh=(-.45, .85, .35)), "o"), (2.72, dict(lh=(-.38, .62, .48))), (2.86, dict(lh=(-.45, .85, .35))), (3.0, dict(lh=(-.38, .62, .48), lid=.6))], wind=lambda t: V((7, -1, 1.5)))
    light(K, "back", (x, -5.4, 8.4), "#a9b9ff", 220, "AREA", 2.5, aim=(x, 3, 5)); light(K, "zf", (-3, 0, 5), "#b04cff", lambda t: 130 * sm(t, 1.6, 2.0), "AREA", 2, aim=(x, y, z)); light(K, "f", (3, 9, 7), "#ffd2a6", lambda t: 60 + 420 * on(t), "AREA", 4, aim=(1.4, -.7, 4))
    camera(K, [(0, [(0, 2.6, 7.0, 4.8, 2.4, -1, 4.5, 38, 0), (1.55, 2.5, 6.4, 4.7, 2.3, -1, 4.6, 38, 0), (2.1, 3.6, 9.0, 4.3, .55, -2.6, 5.3, 47, 3), (3, 3.5, 8.4, 4.2, .55, -2.6, 5.45, 46, 4)])], shakes=[(.14, .04)], fstop=lambda t: 5.6)


def suit(K):
    """Gear up: mitt, cape, helmet, weapon. Then the pose."""
    a, b, c, d = .62, 1.18, 1.82, 2.5; K.a["clang"] = 1.42; X = (0, 3, 0)
    pull = dict(lh=(-1.15, -.35, 1.35), fl=1, rh=(1.5, .3, -1.0))
    k = Kubo(K, [(0, dict(p=X, rh=(.95, 1.05, .55), er=(.5, -.2, -1), lh=(-.7, 1.2, -.35), fr=-.15, fl=.2, lf=(-.75, .1, 0), rf=(.75, -.1, 0))), (.22, dict(rh=(.95, 1.05, .55), fr=-.15, lh=(-.7, 1.2, -.35))), (.30, dict(rh=(.95, 1.1, .85), fr=.2), "o"), (.44, dict(rh=(.95, 1.05, .7), fr=1), "b"), (a, dict(er=(1, -.8, -.4), lh=(-1.0, .9, 1.2), rh=(1.0, .9, 1.2))), (a + .18, dict(lh=(-1.7, -.2, .4), rh=(1.7, -.2, .4), tp=-4), "o"), (a, dict(yaw=0)), (a, dict(yaw=172), "h"), (b - .02, dict(yaw=172)), (b, dict(yaw=0), "h"), (b, dict(lh=(-1.4, .5, -1.0), rh=(1.4, .5, -1.0), hq=0, hn=0, tp=0)), (1.42, dict(hq=0, hn=0)), (1.48, dict(hq=-.14, hn=-8), "o"), (1.66, dict(hq=.02, hn=4)), (c, dict(pull, tw=14, ht=-8, hq=0)), (c + .16, dict(pull)), (c + .34, dict(lh=(-1.35, .95, .75), tw=-8, ht=0), "o"), (d, dict(lh=(-1.35, .95, .75))), (d, dict(p=X, hip=(0, 0, -.55), lf=(-1.05, .35, 0), rf=(1.05, -.35, 0), tp=18, hn=-6, tw=0, rh=(1.0, .9, -.9), lh=(-1.9, .35, -.7), fl=1, sq=0), "h"), (d + .35, dict(hip=(0, 0, -.55), tp=18)), (d + .62, dict(hip=(0, 0, -.12), lf=(-.95, .25, 0), rf=(.95, -.25, 0), tp=-5, hn=6, rh=(1.55, .15, -.62), lh=(-2.05, .35, -.35), er=(1, -.8, .3)), "b"), (4.25, dict(tp=-5, hn=7, rh=(1.55, .15, -.62), lh=(-2.05, .35, -.35)))],
             [(0, "smug"), (1.42, "shock"), (1.72, "smug"), (c, "grin"), (d, "smug")], mitts=.30, helmet=b, print_=0)
    Cape(K, lambda t: k.mat("chest", t), "#d8342b", w=1.05, h=2.9, t0=a, stripe="#fff2d8", wind=lambda t: V((17, 9, 2)) if a <= t < b else V((15 * (1 if t > d else .4), -7, 2.2)), resets=(d,))
    ring(K, .30, k.at("rh", .30, (0, 0, -.4)), "#ffd9a0", 1.7, .24); burst(K, 1.42, k.at("head", 1.42, (0, 0, 1.3)), 26, "#ffe08a", 6, .055, .4); ring(K, 1.42, k.at("head", 1.42, (0, .2, 1.1)), "#ffffff", 1.6, .22)
    dv = val((c, V((-.25, -.55, -1))), (c + .16, V((-.25, -.4, -1))), (c + .36, V((-.35, .25, 1)), "o"), (d + .35, V((-.25, .2, 1))), (d + .62, V((.03, -.12, 1)), "b")); sw = swatter(K); sw_m = dirhold(K, sw, k, "lh", dv); K.show(sw, c); gl = c + .34; gp = lambda t: sw_m(t) @ V((0, 0, -3.3))  # noqa: E731
    for w in (0, 90): o = Q.lathe("gl", [(0, -1), (.05, 0), (0, 1)], emit_mat("glint", "#ffffff", 7), None, 8); o.visible_shadow = False; K.bake(o, lambda t, w=w: dict(loc=gp(t) + V((0, .2, 0)), rot=(0, w + (t - gl) * 160, 0), scale=1.1 * max(.001, 1 - abs(t - gl - .10) / .16)))
    moonrig(K, 620, 0, (0, 3, 3)); light(K, "kick", (-3, 0, 1), "#6fa0ff", lambda t: 300 if t > d else 120, "AREA", 2.5, aim=(0, 3, 4)); light(K, "fr", (1.5, 11, 3), "#ffc79a", 260, "AREA", 3, aim=(0, 3, 3.4)); T.puff(K, d + .36, (0, 3, 0), 9, 3.0, .3, seed=4, up=.35)
    camera(K, [(0, [(0, 1.3, 9.4, 3.7, .45, 4.0, 3.45, 28, -8), (.30, 1.2, 8.8, 3.7, .45, 4.0, 3.5, 27, -8), (a, 1.1, 8.2, 3.7, .45, 4.0, 3.5, 25, -9)]), (a, [(a, 2.6, 10.6, 1.5, -.2, 3, 3.2, 47, 7), (b, 1.6, 9.8, 1.4, -.2, 3, 3.3, 46, 10)]), (b, [(b, .8, 8.0, 3.8, 0, 3, 4.75, 34, 0), (c, .5, 7.2, 3.9, 0, 3, 4.7, 32, 0)]), (c, [(c, -3.0, 9.6, 5.2, -.35, 3, 4.3, 44, 8), (d, -2.6, 10.0, 5.0, -.5, 3, 4.5, 46, 9)]), (d, [(d, 2.6, 9.4, .7, -.3, 3, 2.8, 50, -7), (d + .6, 2.0, 11.6, .6, -.5, 3, 3.5, 52, -4), (4.25, -1.4, 11.2, .7, -.55, 3, 3.6, 52, 3)])], shakes=[(.30, .07, .2), (1.42, .13, .3), (d + .36, .16, .35)], fstop=6)


GUARD = dict(rh=(1.0, 1.1, -.1), lh=(-1.6, .55, .1), fr=1, fl=1, el=(-1, -.5, -.6), er=(1, -.6, -.5))


def cape(K, k, wind=lambda t: V((8, -6, 2)), **a): return Cape(K, lambda t: k.mat("chest", t), "#d8342b", w=1.05, h=2.9, stripe="#fff2d8", wind=wind, **a)


def duel(K):
    """Western stand-off: a sock rolls by. Eyes. Charge."""
    a, b, c = 1.12, 1.56, 2.0; x, zx = 1.95, -1.75
    k = Kubo(K, [(0, dict(GUARD, p=(x, 3, 0), yaw=72, lf=(-.8, .35, 0), rf=(.8, -.4, 0), hip=(0, 0, -.18), tp=8, ht=-14)), (a, dict(hip=(0, 0, -.24))), (c, dict(p=(x, 3, 0), hip=(0, 0, -.45), tp=16, ht=-14, lf=(-.8, .35, 0), rf=(.8, -.4, 0))), (c + .18, dict(p=(x + .25, 3, 0), hip=(0, -.1, -.6), tp=22, lh=(-1.6, -.5, .7)), "o"), (c + .40, dict(p=(x - .7, 3, 0), lf=(-.6, -.9, .5), rf=(.6, 1.1, .3), tp=30, lfp=-40), "i"), (c + .62, dict(p=(x - 1.1, 3, .25), lf=(-.6, 1.1, .3), rf=(.6, -1.0, .6), rfp=-50, lh=(-1.5, -.6, 1.5)), "l"), (3.0, dict(p=(x - 1.5, 3, 1.25), lf=(-.6, .2, .7), rf=(.6, -1.1, .4), lh=(-1.0, -.5, 1.9), tp=22), "o")], [(0, "smug"), (a, "smug"), (a + .24, "smug", .06), (c, "grin"), (c + .35, "epic")], helmet=0, mitts=0, blink=[.7])
    cape(K, k, lambda t: V((9 + 10 * (t > c), -4, 2))); dirhold(K, swatter(K), k, "lh", val((0, V((.35, -.25, 1))), (.7, V((.35, -.25, 1))), (.9, V((-.1, -.25, 1)), "b"), (c, V((.1, -.25, 1))), (c + .3, V((.9, -.3, .8)), "o"), (3.0, V((.55, -.3, 1)))))
    z = Mozz(K, [(0, dict(FLY, p=(zx, 3, 3.1), size=.95, yaw=-72, ht=16, lid=.45)), (.35, dict(lh=(-.62, .42, -.02), rh=(.62, .42, -.02))), (.55, dict(lh=(.06, .55, .0), rh=(-.02, .60, .0)), "b"), (.8, dict(lh=(-.05, .5, .05), rh=(.05, .55, .0), hl=14)), (.95, dict(hl=-10)), (a, dict(hl=0, p=(zx, 3, 3.1), nl=1.0)), (b, dict(lid=.35)), (b + .22, dict(lid=.62, nl=1.0)), (c, dict(p=(zx, 3, 3.1), nl=1.0, tp=8)), (c + .2, dict(p=(zx - .3, 3, 3.0), tp=-10, nl=1.35, lh=(-.8, -.3, .3), rh=(.8, -.2, .4)), "o"), (3.0, dict(p=(-.55, 3, 3.6), tp=48, hn=-34, lh=(-.4, .9, .2), rh=(.5, .8, .1), lf=(-.24, -.9, -1.0), rf=(.24, -.8, -1.1)), "i")], wind=lambda t: V((-9 - 12 * (t > c), -3, 2)))
    e = Q.empty("sock"); w, m = P("#f4efe4", .95), P("#46b36b", .9); rbox("s1", (0, 0, .28), (.34, .34, .75), w, e, .14); rbox("s2", (0, .24, -.06), (.34, .75, .34), w, e, .15); rbox("s3", (0, 0, .52), (.38, .38, .12), m, e, .04); K.bake(e, lambda t: dict(loc=(2.6 - 3.6 * t, 5.0, .42 + .45 * abs(math.sin(t * 5.2))), rot=(0, 210 * t, 80 * t)))
    moonrig(K, 520, 520); light(K, "f", (0, 12, 6), "#d9c3ff", 170, "AREA", 5, aim=(0, 3, 3))
    f1, f2 = k.at("head", a + .2, (0, .35, .50)), z.at("head", b + .2, (0, .1, .36))
    camera(K, [(0, [(0, 0, 17, 2.4, .05, 3, 2.95, 47, 0), (a, 0, 15.6, 2.3, .05, 3, 3.0, 47, 0)]), (a, [(a, f1.x - 2.6, f1.y + 3.6, f1.z - .1, f1.x, f1.y, f1.z, 23, 0), (b, f1.x - 2.5, f1.y + 3.4, f1.z - .1, f1.x, f1.y, f1.z, 21, 0)]), (b, [(b, f2.x + 2.4, f2.y + 3.2, f2.z + .1, f2.x, f2.y, f2.z, 21, 0), (c, f2.x + 2.3, f2.y + 3.0, f2.z + .1, f2.x, f2.y, f2.z, 19, 0)]), (c, [(c, .4, 14.8, .9, .1, 3, 3.1, 49, 5), (3.0, .1, 11.0, 1.0, .0, 3, 4.0, 49, -6)])], shakes=[(c + .4, .06), (c + .62, .08)], fstop=lambda t: 4 if a <= t < c else 9)


def slowmo(K):
    """Bullet time: the camera flies round, the mosquito leans back under the blade. Then the pillow explodes."""
    r, hit = 2.35, 2.62; C = (0, 3.2, 0)
    w = lambda t: ease(t / r, "l")  # noqa: E731
    k = Kubo(K, [(0, dict(p=(1.6, 3.2, 1.25), yaw=66, tp=10, hn=-6, lf=(-.6, .3, .75), rf=(.6, -1.2, .45), rfp=-45, lfp=-10, rh=(1.5, .3, .3), lh=(-1.35, -.2, 1.85), fr=1, fl=1, el=(-1, -.8, .3), tw=30)), (r, dict(p=(1.25, 3.2, 1.35), tp=20, lh=(-1.0, 1.35, .75), tw=-14, rf=(.6, -1.0, .6)), "l"), (hit, dict(p=(.75, 3.0, .35), yaw=74, tp=44, lh=(-.55, 1.6, -.6), rh=(1.6, .1, .3), tw=-22, lf=(-.7, .8, .1), rf=(.7, -.9, .25), rfp=0, lfp=0, hn=-6), "i"), (hit + .22, dict(p=(.7, 3.0, 0), hip=(0, 0, -.55), tp=36, lf=(-.8, .7, 0), rf=(.8, -.5, 0), hn=-10), "o"), (3.12, dict(tp=30, hn=-10, ht=0, lh=(-.55, 1.6, -.6))), (3.4, dict(tp=18, hip=(0, 0, -.3), hn=2, ht=0, tw=0, lh=(-.7, 1.6, -.4)), "s"), (4.0, dict(ht=-4, hn=0))], [(0, "epic"), (hit, "grin", .05), (hit + .3, "shock"), (3.45, "worried")], helmet=0, mitts=0)
    cape(K, k, lambda t: V((2.5, -2, 1.5)) if t < r else V((9, -5, 3))); dv = val((0, V((.55, -.5, 1))), (.7, V((0, -.45, 1))), (r, V((-1, .35, .22))), (hit, V((-1, .1, -.62)), "i"), (3.12, V((-1, .1, -.62))), (3.4, V((-1, .15, -.12)), "b")); sw_m = dirhold(K, swatter(K), k, "lh", dv); tip = lambda t: sw_m(t) @ V((0, 0, -2.8))  # noqa: E731
    e = tip(3.6); Mozz(K, [(0, dict(FLY, p=(-1.25, 3.2, 3.35), size=.95, yaw=-84, tp=6, hn=0, lid=.4, wing=.25, lh=(-.7, .3, .4), rh=(.7, .3, .4))), (.7, dict(tp=6, p=(-1.25, 3.2, 3.35), lid=.1, eye=1.15)), (1.7, dict(tp=-66, hn=24, p=(-1.35, 3.2, 2.95), lh=(-1.0, -.4, -.1), rh=(1.0, -.4, -.1), l2=(-.8, -.3, -.4), r2=(.8, -.3, -.4), lf=(-.35, .75, -1.15), rf=(.35, .75, -1.2), nl=.8)), (r, dict(tp=-70, p=(-1.35, 3.2, 2.9), wing=.25)), (r + .12, dict(p=(-2.6, 3.2, 5.6), tp=0, hn=0, wing=1, nl=1), "i"), (3.0, dict(p=(-2.4, 3.6, 6.8), yaw=-20)), (3.3, dict(ARMS, p=(e.x, e.y + .05, e.z + 1.42), yaw=-20, size=.85, lf=(-.28, .1, -1.42), rf=(.28, -.05, -1.42), l2=(-.5, .1, -.45), r2=(.5, .1, -.45), lid=.55, ht=20, tp=0), "o"), (3.55, dict(hl=0)), (3.75, dict(hl=16), "b"), (4, dict(hl=16))], wind=lambda t: V((-1.5, -2, 1.5)) if t < r else V((-8, -4, 1)))
    trail(K, tip, .5, r, "#cfe4ff", .10, 30, .02)
    at = V((-2.2, 3.1, .9)); feathers(K, hit, at, 90, r=8.5); T.puff(K, hit, tuple(at), 9, 2.4, .42, "#f4efe6", seed=6, up=.7); S.box("vic", (-2.3, 3.1, .42), (2.2, 1.9, .75), P("#f7f3e8", .95), bevel=.28); vm = bpy.data.objects["vic"]; vm.modifiers["bevel"].segments = 6; [setattr(p, "use_smooth", True) for p in vm.data.polygons]
    r_ = random.Random(3)
    for i in range(10): p0 = k.at("head", .1, (.2, .5, .6)) + V((r_.uniform(-.3, .3), r_.uniform(-.5, .5), r_.uniform(-.4, .6))); v = V((r_.uniform(.1, .7), r_.uniform(-.3, .3), r_.uniform(-.1, .3))); K.bake(ball("sw", r_.uniform(.035, .075), P("#8fd4ff", .1, coat=.8), None), lambda t, p0=p0, v=v: dict(loc=p0 + v * t if t < r else (0, 0, -50)))
    moonrig(K, 560, 560, (0, 3, 3.5)); light(K, "f", (2, 11, 6), "#d9c3ff", 200, "AREA", 5, aim=(0, 3, 3)); orb = []
    for i in range(13): u = i / 12; an = rad(34 - 78 * u); R = 11.6 - 2.2 * math.sin(math.pi * u); orb.append((r * u, .15 + R * math.sin(an), 3.2 + R * math.cos(an), 2.4 + 1.6 * u, -.05, 3.2, 3.75, 47, -8 + 14 * u, "l"))
    camera(K, [(0, orb), (r, [(r, -3.4, 13.6, 3.2, -.4, 3, 3.0, 47, 5), (hit, -3.2, 13.9, 3.2, -.8, 3, 2.7, 48, 5), (3.1, -2.9, 13.6, 3.2, -1.7, 3, 2.9, 51, 3), (4.0, -2.4, 12.8, 3.3, -1.85, 3, 3.0, 51, 0)])], shakes=[(hit, .34, .45)], fstop=7)


def hits(K):
    """A red streak: bam bam bam. The uppercut."""
    H = [.32, .60, .86, 1.08, 1.28]; up = 1.72; fall = 2.72; c = V((0, 3, 0)); keys = [(0, dict(GUARD, p=(0, 3, 0), yaw=8, lf=(-.7, .3, 0), rf=(.7, -.3, 0), hip=(0, 0, -.15), hl=0, tr=0, ht=0, tp=6, hn=0, tw=0, hq=0))]
    P5 = [dict(hl=-24, tr=-16, hip=(-.35, 0, -.2), ht=-30, lh=(-1.8, .2, .6)), dict(hl=26, tr=18, hip=(.4, 0, -.2), ht=30, rh=(2.1, .2, .7)), dict(tp=36, hip=(0, -.5, -.35), hn=-10, hl=0, ht=0, tr=0, lh=(-.8, 1.4, -.5), rh=(1.0, 1.4, -.4)), dict(tp=-22, hn=24, hip=(0, .2, -.2), lh=(-1.8, .3, .9), rh=(1.9, .3, .9)), dict(tr=-20, hl=-26, tp=0, hn=0, hip=(-.4, 0, -.3), tw=40, lh=(-1.5, .9, .2))]
    for i, (t, q) in enumerate(zip(H, P5)): keys += [(t, {n: v for n, v in (P5[i - 1] if i else dict(tr=0)).items() if n in q}), (t + .07, dict(q, hq=-.10), "o"), (t + .18, dict(hq=0))]
    keys += [(1.5, dict(tr=0, hl=0, tw=0, hip=(0, 0, -.35), tp=14, hn=-8)), (up, dict(p=(0, 3, 0), pit=0, sq=0, hoff=(0, 0, 0), tp=14, hn=-8)), (up + .06, dict(sq=.12, hn=42, tp=-14, hq=.14), "o"), (up, dict(yaw=8)), (up + .42, dict(p=(.2, 2.2, 3.1), yaw=40, pit=-150, sq=0, hq=0, lh=(-1.5, .6, 1.3), rh=(1.6, .5, 1.2), lf=(-.8, .5, .3), rf=(.7, -.4, .6)), "o"), (fall, dict(p=(1.6, -1.9, .75), yaw=62, pit=-440, lh=(-1.75, .4, .3), rh=(1.75, .4, .3), lf=(-.9, .3, 0), rf=(.9, .3, .1)), "i"), (fall + .12, dict(p=(1.6, -1.9, .5), sq=-.08), "o"), (fall + .3, dict(p=(1.6, -1.9, 1.0), sq=.03), "o"), (3.25, dict(p=(1.6, -1.9, .6), sq=0), "i")]
    k = Kubo(K, keys, [(0, "smug"), (H[0], "laugh", .03), (H[1], "shock", .03), (H[2], "laugh", .03), (H[3], "shock", .03), (H[4], "laugh", .03), (1.45, "worried", .06), (up, "shock", .03), (up + .2, "shock"), (fall, "shock", .03)], helmet=0, mitts=0)
    cape(K, k, lambda t: V((3, -5, 2)) if t < up else V((0, -2, 9 if t > up + .4 else -9)))
    hp = [k.at("head", t, o) for t, o in zip(H, ((.7, .2, .5), (-.7, .2, .5), (0, .6, .2), (0, .7, .5), (.7, .3, .5)))]; hp[2] = k.at("chest", H[2], (0, .7, 0)); U = k.at("head", up, (0, .55, -.1)); out = [(3, 4, 5), (-3, 4.2, 2.2), (2.4, 4.6, 4.8), (-2.6, 5, 5.5), (2.6, 4.6, 2.0), (0, 4.8, .7)]; ks = [(0, dict(FLY, p=(-3, 4, 3), size=.62, yaw=180, tp=40, lid=.5, wing=1, lh=(-.2, 1.0, .1)))]
    for i, (t, q) in enumerate(zip(H, hp)): ks += [(t, dict(p=tuple(q + V((0, .4, 0)))), "i"), (t + (.10 if i < 4 else .16), dict(p=tuple(out[i])), "o")]
    ks += [(up - .12, dict(p=(0, 4.8, .6), yaw=180, tp=0)), (up, dict(p=tuple(U + V((0, .35, -.4))), rh=(.2, .5, 1.0)), "i"), (up + .3, dict(p=(-.9, 4.2, 5.2), rh=(.2, .5, 1.05), yaw=60), "o"), (fall, dict(p=(-1.0, 1.2, 5.0), yaw=20, rh=(.6, .4, .1))), (fall + .2, dict(ARMS)), (3.25, dict(p=(-1.0, 1.1, 5.1)))]; z = Mozz(K, ks, wind=lambda t: V((0, -5, 2))); trail(K, lambda t: z.at("chest", t), .1, up + .32, red, .17, 16)
    for i, q in enumerate(hp): burst(K, H[i], q, 16, ("#ffe08a", "#ff8f5a")[i % 2], 8, .06, .3, seed=i); ring(K, H[i], q + V((0, .5, 0)), "#fff3c8", 1.5, .2)
    burst(K, up, U, 34, "#fff0b0", 12, .08, .5); ring(K, up, U + V((0, .5, 0)), "#ffffff", 3.4, .3); feathers(K, fall, (1.2, -1.6, 2.8), 36, r=5.5, seed=9); T.puff(K, fall, (1.2, -1.2, 2.4), 7, 2.0, .3, "#f4efe6", seed=5)
    moonrig(K, 560, 420, (0, 3, 3)); light(K, "f", (1, 12, 6), "#ffd9c0", 220, "AREA", 5, aim=(0, 3, 3)); light(K, "bf", (2, 4, 9), "#c9d6ff", 260, "AREA", 3, aim=(1.2, -2, 2.5))
    camera(K, [(0, [(0, -1.6, 11.6, 3.4, 0, 3, 3.2, 48, -4), (1.4, 1.4, 11.0, 3.2, 0, 3, 3.3, 47, 5), (up, .6, 10.2, 1.2, 0, 3, 2.9, 46, 0), (up + .45, .3, 10.8, 1.3, .1, 2.6, 5.0, 52, -8), (fall, 1.4, 8.8, 6.4, 1.9, -1.6, 3.2, 47, 0), (3.25, 1.6, 8.0, 6.8, 2.1, -1.6, 3.0, 46, 0)])], shakes=[(t, .13, .16) for t in H] + [(up, .34, .4), (fall, .30, .4)], fstop=8)


def bite(K):
    """Slurp. Slurp. SLURP. It gets bigger every time."""
    st = .55; G = (.95, 1.42, 1.9); done = 2.3; X = (1.55, 3.0, 0)
    sit = dict(p=X, yaw=30, hip=(0, 0, -1.45), tp=-12, lf=(-.75, 1.85, .1), rf=(.75, 1.75, .1), kn=(0, .35, 1), lh=(-1.55, -.55, -.95), rh=(1.55, -.55, -.95), fl=0, fr=0, lfp=18, rfp=18, el=(-1, -1, .2), er=(1, -1, .2)); sh = []
    for g in G: sh += [(g, dict(hq=0)), (g + .10, dict(hq=.09), "o"), (g + .24, dict(hq=-.03))]
    k = Kubo(K, [(0, dict(sit, hn=-6)), (st, dict(hn=-6, hq=0)), (st + .06, dict(hq=-.12, hn=-2), "o"), (st + .2, dict(hq=0))] + sh + [(done, dict(hn=0, ht=0)), (done + .35, dict(hn=30, ht=14, tp=-20)), (3.25, dict(hn=33, ht=14, tp=-24))], [(0, "worried"), (.3, "shock"), (st, "laugh", .04), (G[0] - .1, "shock", .06), (done + .1, "worried", .1)], mitts=0, blink=[.15], print_=0)
    cape(K, k, lambda t: V((2, -2, .5))); top = k.at("head", st, (0, 0, 1.12)); gz = 1.55
    def P_(z, up=0): return (top.x, top.y, top.z + z * .82 + up)
    hole = top + V((-.05, .12, -.14)); plant = lambda z, b: tuple(hole - tip_off(size=z, buff=b, tp=48, hn=-10, nl=1.05, yaw=10))  # noqa: E731
    ks = [(0, dict(FLY, p=(top.x - 1.4, top.y + 1.2, top.z + 2.4), size=.5, yaw=10, tp=0, hn=0, nl=.9, lid=.5)), (.32, dict(p=P_(.5, .35), nl=.9, hn=-20), "o"), (.42, dict(p=P_(.5, .55), nl=1.3, hn=-30), "o"), (st, dict(p=plant(.5, 0), tp=48, hn=-10, nl=1.05, yaw=10, lf=(-.4, -.7, -.7), rf=(.4, -.7, -.7), lh=(-.6, .75, -.15), rh=(.6, .75, -.15)), "i")]; sz, bf = .5, 0.0
    for g, z, b in zip(G, (.68, .95, 1.3), (.25, .6, 1.0)): ks += [(g, dict(size=sz, buff=bf, p=plant(sz, bf))), (g + .16, dict(size=z * 1.1, buff=b, p=plant(z * 1.1, b)), "o"), (g + .3, dict(size=z, p=plant(z, b)))]; sz, bf = z, b
    ks += [(G[2] + .32, dict(tp=48, hn=-10, yaw=10, nl=1.05, p=plant(1.3, 1.0))), (done + .12, dict(p=(-1.75, 1.5, 5.2), size=2.0, tp=0, hn=0, yaw=-26, lf=(-.45, .05, -1.55), rf=(.45, .05, -1.55), nl=1.1, lh=(-.95, .3, .1), rh=(.95, .3, .1)), "s"), (done + .3, dict(p=(-1.75, 1.5, 3.4), tp=22, hn=-10), "i"), (done + .42, dict(p=(-1.75, 1.5, 3.15)), "o"), (done + .72, dict(p=(-1.75, 1.5, 3.4), tp=-6, hn=-4, lh=(-1.05, .15, .55), rh=(1.05, .15, .55), l2=(-.45, .45, -.32), r2=(.45, .45, -.32), lid=.55), "b"), (3.25, dict(tp=-6))]
    z = Mozz(K, ks, wind=lambda t: V((-3 - 5 * (t > done), -4, 1)))
    gm = emit_mat("gulp", "#ff4060", 1.8)
    for g in G:                                                             # the bulge runs up the needle
        o = ball("gp", .11, gm, None); K.bake(o, lambda t, g=g: dict(loc=z.at_m("head", t) @ TR((0, .34, .20)) @ R3(-100, 0, 0) @ V((0, 0, .95 * (1 - (t - g + .22) / .22))) if g - .22 <= t < g else (0, 0, -50), scale=.10)); ring(K, g + .02, z.at("chest", g + .1), "#ff6a80", 1.6, .28)
    T.shock(K, done + .3, (-1.3, 1.6, .1), "#ffd0d8", 5.5, .4, face_cam=False); T.puff(K, done + .3, (-1.3, 1.6, 0), 12, 3.6, .4, seed=8, up=.4)
    moonrig(K, 420, 0, (0, 3, 3)); light(K, "zz", (-5, 6, 1.5), red, lambda t: 60 + 520 * sm(t, done, done + .3), "AREA", 3, aim=(-1, 1.5, 4)); light(K, "f", (2.5, 10, 6), "#ffd9c0", 230, "AREA", 4, aim=(1.4, 3, 3))
    camera(K, [(0, [(0, 2.4, 9.4, 3.3, 1.45, 2.8, 3.3, 38, 0), (st, 2.3, 8.6, 3.3, 1.45, 2.8, 3.45, 36, 0), (G[1], 2.0, 9.4, 3.2, 1.3, 2.6, 3.7, 41, 0), (done, 1.6, 12.8, 2.4, .5, 2.4, 4.1, 49, 0), (done + .3, 1.7, 14.2, .8, -.45, 2, 3.9, 53, 3), (3.25, 1.9, 13.6, .7, -.45, 2, 4.0, 53, 5)])], shakes=[(st, .08, .2)] + [(g, .07, .2) for g in G] + [(done + .3, .36, .5)], fstop=7)


def clash(K):
    """The vacuum cannon against the needle ray."""
    f0, a, b, c = 1.05, 2.25, 2.95, 3.6; end = 5.0; XK, XM = (2.5, 3, 0), (-2.55, 2.8, 0); mid = val((f0, -.6), (1.5, .0), (2.2, .4), (c, .7), (4.2, -.2), (end, -.6, "i"))
    st = dict(lh=(-.55, 1.35, .25), rh=(.75, .95, .05), fl=1, fr=1, el=(-1, -.3, -.7), er=(1, -.5, -.5)); jit = []
    for i in range(48): t = f0 + i / 12; jit += [(t, dict(rol=1.6 * (-1) ** i, hl=2.0 * (-1) ** i))] if t < end else []
    k = Kubo(K, [(0, dict(st, p=XK, yaw=78, ht=-16, tp=-4, lf=(-.7, .2, 0), rf=(.7, -.2, 0))), (.3, dict(hip=(0, 0, 0), tp=-4)), (.62, dict(hip=(0, -.1, -.55), tp=8, lf=(-.8, .75, 0), rf=(.8, -.75, 0)), "b"), (f0 - .02, dict(p=XK, hip=(0, -.1, -.6), tp=12)), (f0 + .1, dict(p=(2.7, 3, 0), tp=2), "o"), (2.2, dict(p=(2.8, 3, 0), tp=16)), (c, dict(p=(2.85, 3, 0), tp=20)), (4.2, dict(p=(2.6, 3, 0), tp=28)), (end, dict(p=(2.45, 3, 0), tp=32))] + jit, [(0, "smug"), (.5, "smug"), (f0 - .15, "grin", .08), (f0 + .1, "epic"), (b, "grin", .1), (c, "epic", .1)], helmet=0, mitts=0)
    M = lambda t: V((mid(t), 3, 3.75 + .1 * math.sin(t * 9)))  # noqa: E731
    aim = lambda t: (lambda a_, d: frame(a_, a_ + d, V((0, 0, 1))))((k.at("lh", t, (0, 0, -.35)) + k.at("rh", t, (0, 0, -.35))) / 2 + V((-.25, 0, .15)), ((M(t) if t > .75 else V((mid(0), 3, 1.6 + 2.0 * ease(t / .75, "s")))) - (k.at("lh", t, (0, 0, -.35)) + k.at("rh", t, (0, 0, -.35))) / 2).normalized())  # noqa: E731
    vacuum(K, k, lambda t: k.mat("chest", t), aim); cape(K, k, lambda t: V((22, -4, 3)) if t > f0 else V((-6, -3, 1)))
    nz = 1.42; fy = 1.55 * nz * 1.0
    z = Mozz(K, [(0, dict(p=(XM[0], XM[1], fy + .45), size=nz, buff=1, yaw=-76, ht=12, lf=(-.5, .2, -1.6), rf=(.5, -.2, -1.6), lh=(-1.0, .3, .2), rh=(1.0, .3, .2), l2=(-.5, .5, -.3), r2=(.5, .5, -.3), lid=.5, nl=1.1, hn=0)), (.7, dict(hn=0, tp=0, nl=1.1)), (f0 - .15, dict(hn=30, tp=-14, nl=.8), "o"), (f0, dict(hn=-6, tp=16, nl=1.25, lh=(-1.05, -.2, -.1), rh=(1.05, -.2, -.1)), "i"), (2.5, dict(tp=18)), (c, dict(tp=26, p=(XM[0] + .1, XM[1], fy + .35))), (end, dict(tp=10, p=(XM[0] - .3, XM[1], fy + .4), lid=.15))], wind=lambda t: V((-22, -4, 3)) if t > f0 else V((-4, -3, 1)), eye="#ff5a3a")
    A = lambda t: aim(t) @ V((0, 0, -.95)); B_ = lambda t: z.tip(t); 
    beam(K, A, M, f0, 99, blue, r=.36); beam(K, B_, M, f0, 99, red, r=.34, seed=3); g = lambda t: 0 if t < f0 else (.36 + .08 * math.sin(t * 40) + .8 * sm(t, c, end)) * min(1, (t - f0) / .15)  # noqa: E731
    for r_, cc, s_, al in ((.7, "#ffffff", 7, 1.0), (1.05, "#ffc0ff", 3, .45), (1.7, "#c070ff", 1.4, .18)): o = ball("orb", 1, emit_mat("orb" + cc, cc, s_, al), None, n=32); o.visible_shadow = False; K.bake(o, lambda t, r_=r_: dict(loc=M(t), scale=max(.001, r_ * g(t))))
    light(K, "ml", M, "#e6b0ff", lambda t: 900 * g(t), size=.6); light(K, "bl", lambda t: A(t) + V((-.3, .8, .4)), blue, lambda t: 90 * g(t) + 160 * sm(t, .2, f0) * (t < f0), size=.4); light(K, "rl", lambda t: B_(t) + V((.3, .8, .2)), red, lambda t: 110 * g(t), size=.4)
    for i in range(10): t = f0 + .1 + i * .36; burst(K, t, M(t), 18, ("#ffd0ff", "#9fe0ff", "#ff9fb0")[i % 3], 11, .06, .5, seed=i)
    [ring(K, t, M(t) + V((0, .3, 0)), "#f0c8ff", 4.5, .4) for t in (f0 + .05, 1.9, 2.8, 3.7, 4.2, 4.6)]
    rn = random.Random(4); C_ = ["#c8322f", "#3f8b5a", "#d9a53c", "#7a5fb0", "#3c7bd0", "#f7f3e8", "#efe7d6"]
    for i in range(34):                                                     # the room flies around them
        s = (rn.uniform(.18, .5), rn.uniform(.1, .3), rn.uniform(.25, .6)); o = rbox("db", (0, 0, 0), s, P(rn.choice(C_), .7), None, .04); R, h0, w, ph, sp = rn.uniform(3, 6.5), rn.uniform(.5, 7.5), rn.uniform(1.2, 2.6), rn.uniform(0, 6.28), [rn.uniform(-300, 300) for _ in "xyz"]; K.bake(o, lambda t, R=R, h0=h0, w=w, ph=ph, sp=sp: (lambda u: dict(loc=(R * math.cos(ph + w * u), -.9 + R * .6 * math.sin(ph + w * u), .15 + h0 * ease(u / .9, "s") + .3 * math.sin(3 * u + ph)), rot=[q * u for q in sp]))(max(0, t - f0)))
    for i in range(26): p1 = V((rn.uniform(-2.6, 1), rn.uniform(-1.6, 1.6), rn.uniform(-1.6, 1.8))); q = rn.uniform(0, .35); K.bake(ball("ch", .06, emit_mat("chg", "#8fe0ff", 5), None, n=8), lambda t, p1=p1, q=q: (lambda u: dict(loc=A(t) + p1 * (1 - ease(u, "i")), scale=.05) if 0 < u < 1 and t < f0 else dict(loc=(0, 0, -50)))(((t - .25 - q) % .4) / .4 if t > .25 + q else -1))
    moonrig(K, 300, 300, (0, 3, 3)); light(K, "f", (0, 12, 6), "#d9c3ff", 200, "AREA", 5, aim=(0, 3, 3))
    camera(K, [(0, [(0, -2.0, 9.4, 1.5, 1.7, 3, 3.4, 46, 7), (f0 - .05, -1.7, 8.7, 1.4, 1.6, 3, 3.5, 45, 9)]), (f0 - .05, [(f0 - .05, .2, 17.8, 2.0, -.15, 3, 3.5, 58, 0), (a, .1, 17.0, 2.2, -.15, 3, 3.6, 57, 2)]), (a, [(a, -1.2, 7.4, 3.5, 2.2, 3.1, 4.1, 38, -7), (b, -1.0, 6.9, 3.6, 2.2, 3.1, 4.2, 36, -9)]), (b, [(b, 1.2, 7.6, 2.4, -2.35, 2.9, 4.4, 42, 8), (c, 1.0, 7.0, 2.4, -2.35, 2.9, 4.4, 40, 10)]), (c, [(c, 1.2, 16.8, .7, -.1, 3, 4.0, 58, -5), (end, -.8, 15.0, .8, -.1, 3, 4.0, 59, 6)])], shakes=[(f0, .3, .4)] + [(f0 + .3 + i * .22, .075 + .012 * i, .3) for i in range(17)], fstop=8)


MOMC = ("#f0b98d", "#e68ea8", "#c04f72", "#f3d9df", "#fbe3e8")
STAND = dict(lh=(-1.55, .3, -1.2), rh=(1.55, .3, -1.2))


def steps(t0, n, d, a=(-.45, .45), h=.28, amp=.62):
    """Simple walk: feet alternate around the moving root."""
    ks = []
    for i in range(n + 1): s = 1 if i % 2 else -1; ks += [(t0 + i * d, dict(lf=(a[0], amp * s, 0), rf=(a[1], -amp * s, 0), lfp=0, rfp=0, hip=(0, 0, -.12), tw=-6 * s), "l" if i else "s"), (t0 + (i + .5) * d, dict(hip=(0, 0, 0), **({"rf": (a[1], .0, h), "rfp": -18, "lf": (a[0], 0, 0)} if s > 0 else {"lf": (a[0], .0, h), "lfp": -18, "rf": (a[1], 0, 0)})), "l")]
    return ks


def day(K, e=620): light(K, "ceil", (0, 5, 9.6), "#ffe6bf", e, "AREA", 7, aim=(0, 1, 2)); light(K, "ceil2", (6, 11, 7), "#fff0dc", e * .5, "AREA", 5, aim=(0, 0, 3))


def mom(K):
    """Lights on. This is what was really happening."""
    a, b, cl = 1.55, 2.45, 3.02; day(K); door(K, glow=700); XB = (2.45, -1.2, 1.97)
    k = Kubo(K, [(0, dict(p=XB, yaw=62, ht=-24, tp=16, hip=(0, 0, -.35), lf=(-.7, .5, 0), rf=(.7, -.5, 0), lh=(-.55, 1.45, -.05), rh=(.75, 1.05, -.25), fl=1, fr=1)), (.55, dict(ht=-24, tp=16)), (.95, dict(ht=10, hn=4, tp=8, hip=(0, 0, -.2))), (1.6, dict(yaw=62)), (b - .15, dict(p=XB, yaw=20, ht=-2, hn=0, tp=4)), (cl, dict(hq=0, hn=0, tp=4)), (cl + .05, dict(hq=-.08, hn=6, tp=-8), "o"), (cl + .3, dict(hq=0, hn=0, tp=0)), (3.75, dict(ht=-2, hn=-4)), (4.5, dict(ht=-10, hn=-2))], [(0, "epic"), (.5, "shock"), (.95, "worried"), (b, "worried"), (cl, "joy", .03), (cl + .28, "shock", .1), (3.72, "sparkle", .16)], helmet=0, mitts=0, blink=[.8, 3.6])
    aim = lambda t: (lambda q, d: frame(q, q + d, V((0, 0, 1))))((k.at("lh", t, (0, 0, -.35)) + k.at("rh", t, (0, 0, -.35))) / 2, (k.mat("chest", t).to_3x3() @ V((0, 1, -.25))).normalized())  # noqa: E731
    vacuum(K, k, lambda t: k.mat("chest", t), aim); cape(K, k, lambda t: V((0, 0, 0))); hv = V((1.4, .55, 5.6)); hv2 = V((2.0, 1.0, 5.65))
    pl = Q.empty("plug"); rbox("pl", (0, 0, 0), (.22, .22, .3), P("#f4efe4", .5), pl, .06); [rbox("pp", (s * .055, 0, -.2), (.035, .05, .16), P("#c9ccd2", .2, 1.0), pl, .01) for s in (-1, 1)]; pl.location = (3.6, .55, 2.0); rod(K, "cord", lambda t: k.at("chest", t, (0, -1.3, -.6)), lambda t: V((3.6, .55 + .05 * math.sin(t * 3), 2.2)), .035, P("#f4efe4", .6)); K.bake(pl, lambda t: dict(loc=(3.6, .55 + .05 * math.sin(t * 3), 2.05), rot=(6 * math.sin(t * 3), 0, 0)))
    zp = lambda t: (hv if t < b else hv2) + V((.10 * math.sin(t * 6), .06 * math.sin(t * 9), .08 * math.sin(t * 7.3)))  # noqa: E731
    sz = .085; Mozz(K, [(0, dict(ARMS, size=sz, yaw=-60, lid=.4))] + [(i / 24, dict(p=tuple(zp(i / 24))), "l") for i in range(int(cl * 24))] + [(cl, dict(p=(0, 0, -30)), "h")], cape_on=False)
    D = (-6.9, -4.9, 0); w1 = steps(a, 4, .26)
    fr = hv2 + V((0, .28, -.0)); pM = (1.55, 2.4, 0)
    m = Kubo(K, [(0, dict(STAND, p=D, yaw=-24, lf=(-.42, 0, 0), rf=(.42, 0, 0), lh=(-1.32, .35, -.95), rh=(1.32, .35, -.95), el=(-1, -.4, .3), er=(1, -.4, .3), fl=.7, fr=.7)), (.8, dict(hl=0)), (1.0, dict(hl=9)), (a - .01, dict(p=D, hl=9, yaw=-24)), (a, dict(p=(-5.2, -1.6, 0), yaw=-30, hl=0, lh=(-1.5, .2, -1.2), rh=(1.5, .2, -1.2)), "h")] + w1 + [(b, dict(p=(-3.9, .8, 0), yaw=-30), "l"), (b, dict(p=pM, yaw=176, lf=(-.42, 0, 0), rf=(.42, 0, 0), hip=(0, 0, 0), tw=0, lh=(-1.5, .8, 1.0), rh=(1.5, .8, 1.0), hn=8, lr=(0, 0, 0)), "h"), (cl - .22, dict(lh=(-1.65, .9, 2.0), rh=(1.65, .9, 2.0), hoff=(0, 0, 0)), "o"), (cl, dict(lh=(-.62, 1.0, 1.80), rh=(-.22, 1.0, 1.80)), "i"), (cl + .5, dict(lh=(-.62, 1.0, 1.80), rh=(-.22, 1.0, 1.80), yaw=176)), (cl + .85, dict(lh=(-1.4, .5, -.8), rh=(1.4, .5, -.8), yaw=176)), (4.5, dict(yaw=70, hn=0), "s")], [(0, "smug"), (.9, "smug")], name="m", cols=MOMC, blink=[.7, 1.8, 2.2])
    cp = (m.at("lh", cl, (0, 0, -.3)) + m.at("rh", cl, (0, 0, -.3))) / 2; ring(K, cl, cp, "#ffffff", .8, .18); T.puff(K, cl, tuple(cp), 4, .7, .09, seed=3, up=.1)
    camera(K, [(0, [(0, 6.6, 10.6, 5.4, -1.0, -2, 4.1, 48, 0), (a, 6.3, 10.0, 5.3, -.9, -2, 4.2, 47, 0)]), (a, [(a, -2.4, 6.6, 4.6, -5.0, -1.4, 4.1, 34, 0), (b, -1.6, 7.4, 4.6, -4.0, .6, 4.1, 34, 0)]), (b, [(b, 6.3, 8.8, 5.6, 2.1, .6, 5.1, 40, 0), (cl, 6.1, 8.4, 5.6, 2.1, .6, 5.2, 39, 0), (3.6, 6.1, 8.2, 5.7, 2.2, .2, 5.4, 38, 0), (4.5, 5.3, 7.2, 5.9, 2.35, -.6, 5.7, 34, 0)])], shakes=[(cl, .12, .25)], hand=.012, fstop=9)


def slipper(K):
    """House slipper: grip at the heel (origin), toe along -z, sole normal = y."""
    e = Q.empty("slip"); so, up, wh = P("#1fb8b0", .6), P("#ffd23a", .8), P("#fff6e6", .95)
    for i, (z, w) in enumerate(((-.05, .62), (-.45, .62), (-.95, .72), (-1.35, .70))): ball("sl%d" % i, .5, so, e, (0, 0, z), (w, .17, .62))
    rbox("sls", (0, 0, -.7), (.60, .16, 1.2), so, e, .07); [ball("st%d" % i, .5, up, e, (0, .10, -1.05 - .16 * i), (.86, .52, .34)) for i in range(3)]; ball("pom", .19, wh, e, (0, .40, -1.12)); return e


def smack(K):
    """The arch enemy is a crumb. Mom brings a slipper. One hit."""
    b, c, d, hit = 1.2, 2.2, 3.65, 2.86; day(K); door(K, glow=500); XB = (2.45, -1.2, 1.97); P0, P1 = V((.42, 1.75, 5.45)), V((.92, 1.9, 5.25))
    k = Kubo(K, [(0, dict(p=XB, yaw=20, ht=-14, tp=8, hip=(0, 0, -.2), lf=(-.7, .5, 0), rf=(.7, -.5, 0), lh=(-.45, 1.25, -.35), rh=(.75, .95, -.45), fl=1, fr=1)), (.5, dict(ht=-16, hn=2)), (b, dict(ht=-18, hn=4, yaw=20)), (c, dict(p=(2.8, -1.2, 1.97), yaw=30, ht=-12, hn=0), "h"), (hit, dict(tp=6, hn=0)), (hit + .06, dict(tp=-10, hn=-10, hq=-.06), "o"), (hit + .3, dict(tp=-3, hn=-4, hq=0)), (4.5, dict(ht=-20))], [(0, "worried"), (.55, "shock"), (c, "worried"), (hit, "pain", .02), (hit + .30, "shock", .05)], helmet=0, mitts=0, blink=[.3])
    nz = lambda t: (lambda q, w: frame(q, q + w, V((0, 0, 1))))((k.at("lh", t, (0, 0, -.35)) + k.at("rh", t, (0, 0, -.35))) / 2, (k.mat("chest", t).to_3x3() @ V((-.25, 1, .05))).normalized())  # noqa: E731
    vacuum(K, k, lambda t: k.mat("chest", t), nz); cape(K, k, lambda t: V((0, 0, 0)))
    jit = lambda t: V((.06 * math.sin(t * 6), .04 * math.sin(t * 9), .06 * math.sin(t * 7.3)))  # noqa: E731
    mz = [(0, dict(ARMS, size=.16, yaw=-18, lid=.45, hn=0)), (.45, dict(hn=0)), (.6, dict(hn=14), "b"), (.95, dict(hn=-4)), (c - .01, dict(size=.17, yaw=-18)), (c, dict(size=.30, yaw=60, lid=.3, eye=1.0), "h"), (hit - .22, dict(yaw=60, lid=.3)), (hit - .12, dict(yaw=88, lid=-.1), "o"), (hit, dict(size=.30)), (hit + .05, dict(size=.28))]
    fall = lambda t: P1 + V((3.4 * (t - hit), .6 * (t - hit), 3.0 * (t - hit) - 10 * (t - hit) ** 2))  # noqa: E731
    mz += [(i / 24, dict(p=tuple((P0 if i / 24 < c else P1) + jit(i / 24) if i / 24 <= hit else fall(i / 24)), pit=0 if i / 24 <= hit else 900 * (i / 24 - hit)), "h" if abs(i / 24 - c) < .03 else "l") for i in range(int(4.5 * 24) + 1)]
    Mozz(K, mz, cape_on=False)
    w = steps(b, 2, .30, amp=.4); pM = (-1.0, 2.15, 0)
    up = dict(lh=(-1.22, .95, .55)); wind = dict(lh=(-1.05, .25, 2.0), tw=6, tp=-8); hitp = dict(lh=(-.55, 1.62, 1.18), tw=-22, tp=12); blow = dict(lh=(-1.50, .85, .0), ht=-14)
    m = Kubo(K, [(0, dict(STAND, p=(-5.0, -1.2, 0), yaw=-30, lh=(-1.5, .3, -1.1), rh=(1.5, .1, -1.1), el=(-1, -.4, -.2), er=(1, -.4, .3))), (b, dict(p=(-5.0, -1.2, 0), lh=(-1.5, .3, -1.1)))] + w + [(b + .16, dict(lh=(-1.5, .4, -1.0))), (b + .46, up, "b"), (c - .01, dict(p=(-4.45, -.3, 0), yaw=-30, hn=4)), (c - .01, up),
        (c, dict(p=pM, yaw=-72, lf=(-.45, .55, 0), rf=(.45, -.55, 0), hip=(0, 0, -.12), lfp=0, rfp=0, hn=-6, **wind), "h"), (hit - .14, dict(wind, lh=(-1.05, .32, 1.98), tp=-10)), (hit, hitp, "i"), (hit + .12, dict(lh=(-.45, 1.60, .85), tp=15)), (hit + .5, dict(lh=(-.5, 1.55, .85), tp=8, tw=-14)),
        (d, dict(p=pM, yaw=-14, lf=(-.42, 0, 0), rf=(.42, 0, 0), hip=(0, 0, 0), tp=0, tw=0, hn=2, **blow), "h"), (d + .22, dict(hn=-8, hq=.03)), (d + .40, dict(hn=7, hq=-.02), "o"), (4.5, dict(hn=3, hq=0, lh=(-1.50, .85, .02)))], [(0, "smug"), (c, "epic"), (d, "smug")], name="m", cols=MOMC, blink=[b + .7, d + .75])
    sl = slipper(K); gp = lambda t: m.at("lh", t, (0, 0, -.38)); A = val((b, 0), (b + .16, 0), (b + .46, 1, "b")); W = val((c, 0), (hit - .14, 0), (hit, 1, "i"), (hit + .12, 1.12), (d, 1.1))  # noqa: E731
    def M(t):
        a = gp(t)
        if t < c: u = A(t); q = V((-.15, .55 * (1 - u), -1 * (1 - u) + 1.0 * u)); fw = V((.45, 1, .15))
        elif t < d: u = W(t); aim = (P1 - gp(hit)).normalized(); th = u * 1.0; q = V((-.30, .10, 1)).normalized().lerp(aim, th) if th <= 1 else aim + V((0, 0, -(th - 1) * 2.4)); fw = V((q.z, .35, -q.x))
        else: q = V((.16, .10, 1)); fw = V((.35, 1, 0))
        return frame(a, a + q.normalized(), fw)
    hold(K, sl, M, t0=b)
    ring(K, hit, P1, "#fff3b0", 2.0, .30, w=.09); ring(K, hit + .04, P1, "#ffffff", 1.2, .22); burst(K, hit, P1, 20, "#ffd23a", 7, .085, .42, seed=5); T.puff(K, hit, tuple(P1), 6, .8, .13, seed=3, up=.1)
    tip = gp(d + .3) + V((.22, .30, 1.45)); T.puff(K, d + .38, tuple(tip), 5, .55, .10, seed=6, up=.25)
    light(K, "mk", (1.5, 8, 6.5), "#fff0dc", 260, "AREA", 3, aim=(-1, 2, 4.6))
    camera(K, [(0, [(0, .5, 7.0, 5.5, 1.35, -.2, 5.25, 40, 0), (b, .55, 6.2, 5.5, 1.25, -.2, 5.28, 39, 0)]), (b, [(b, -2.3, 6.8, 4.7, -5.0, -.7, 4.45, 42, 0), (c, -2.5, 6.1, 4.7, -4.85, -.5, 4.75, 42, 0)]), (c, [(c, .35, 11.4, 5.0, .22, 0, 4.85, 51, 0), (hit, .4, 10.9, 5.0, .3, 0, 4.9, 50, 0), (d, .4, 10.6, 5.0, .35, 0, 4.85, 50, 0)]), (d, [(d, -.75, 8.6, 4.9, -1.35, 2, 4.6, 43, 0), (4.5, -.8, 8.1, 4.9, -1.35, 2, 4.65, 42, 0)])], shakes=[(hit, .22, .32)], hand=.010, fstop=11)


def exit(K):
    """The real hero leaves. She has a cape too."""
    a, off = 1.55, 2.15; lit = lambda t: 1.0 if t < off else 0.0  # noqa: E731
    light(K, "ceil", (0, 5, 9.6), "#ffe6bf", lambda t: 520 * lit(t), "AREA", 7, aim=(0, 1, 2)); door(K, glow=lambda t: 1500 * (1 if t < off else .25)); p0, p1 = V((-4.6, 1.6, 0)), V((-6.7, -2.6, 0)); w = steps(0, 4, .40, amp=.7, h=.34)
    m = Kubo(K, [(0, dict(STAND, p=tuple(p0), yaw=154, lh=(-1.6, .3, -1.05), rh=(1.6, -.3, -1.05), hn=4))] + w + [(.4, dict(lh=(-1.6, -.3, -1.05), rh=(1.6, .35, -1.0))), (.8, dict(lh=(-1.6, .35, -1.0), rh=(1.6, -.3, -1.05))), (1.2, dict(lh=(-1.6, -.3, -1.05), rh=(1.6, .35, -1.0))), (a, dict(p=tuple(p1), ht=0), "l"), (2.75, dict(ht=0))], [(0, "smug")], name="m", cols=MOMC)
    Cape(K, lambda t: m.mat("chest", t), "#e79ab0", w=1.0, h=2.9, wind=lambda t: V((3.2, 1.2, .9)), stripe="#fff2f5", size=lambda t: 1.0)
    k = Kubo(K, [(0, dict(p=(2.3, -1.2, 1.97), yaw=6, lh=(-1.35, .5, -1.0), rh=(1.35, .5, -1.0), ht=26)), (a, dict(ht=20, rh=(1.35, .5, -1.0), hn=0)), (a + .22, dict(rh=(1.02, .78, 1.30), rr=(0, 30, 0), fr=-.1, er=(1, -.1, -.4), ht=14, hn=4, tp=-4), "b"), (2.75, dict(rh=(1.02, .78, 1.30), hn=5))], [(0, "sparkle")], helmet=0, mitts=1e9, blink=[1.9]); cape(K, k, lambda t: V((4, -3, 1)))
    light(K, "sp", (3.5, 6, 6.5), "#ffd9b0", lambda t: 330 * lit(t) + 40, "AREA", 3, aim=(2.3, -1.2, 5.6)); light(K, "mf", (-1, 6, 2), "#ffc2d0", lambda t: 140 * lit(t), "AREA", 3, aim=(-5, 0, 3))
    camera(K, [(0, [(0, -1.7, 7.4, .7, -4.9, 1.0, 3.2, 47, -5), (a, -3.2, 6.0, .7, -6.6, -2.2, 3.5, 46, -3)]), (a, [(a, 2.6, 5.4, 5.6, 2.3, -1.2, 5.75, 38, 0), (2.75, 2.5, 4.9, 5.7, 2.3, -1.2, 5.85, 37, 0)])], hand=.015, fstop=7)


def night(K):
    """Peace. Then the window opens its eyes."""
    propped(); jump, hit = 3.55, 4.08
    k = Kubo(K, [(0, dict(BED, hq=0)), (1.0, dict(hn=-4)), (2.0, dict(hn=-8)), (4.5, dict(hn=-8))], [(0, "joy")], print_=0)
    W = [(-1.05, 4.75, .62, "#1fa89a", "#8ff0ff", dict(ARMS)), (-2.0, 4.95, .95, "#d42a4a", "#ffd23a", dict(lh=(-.60, .15, -.35), rh=(.60, .15, -.35))), (-2.95, 4.72, .60, "#e0a020", "#c8ff60", dict(ARMS)), (-1.45, 6.55, .50, "#3f7fe0", "#ffd23a", dict(FLY)), (-3.0, 6.75, .54, "#7a3fd0", "#ff8f5a", dict(FLY)), (-2.2, 7.35, .42, "#d060a0", "#ffd23a", dict(FLY))]; ON = [2.0, 1.45, 2.12, 2.3, 2.42, 2.55]; Y = -4.75; z0 = .78; top = k.at("head", hit, (-.1, -.05, 1.10)); a = top + V((0, 0, .72 * .42))
    for i, (x, zz, z, cp, ey, ps) in enumerate(W):
        fl = i > 2; h = zz if fl else 4.42 + z * (1.62); ks = [(0, dict(FLY if fl else dict(lf=(-.36, .1, -1.55), rf=(.36, -.05, -1.55)), **{**ps, "p": (x, Y - .1 * (i == 1), h - (0 if fl else 0)), "size": z, "yaw": -14, "lid": 1.0, "wing": 1.0 if fl else .15, "buff": (.0, .55, .0, 0, 0, 0)[i], "nl": .9})) if False else (0, dict({**(FLY if fl else {}), **ps}, p=(x, Y, h), size=z, yaw=-14, lid=1.0, wing=1.0 if fl else .15, buff=(0, .55, 0, 0, 0, 0)[i], nl=.9))]
        if not fl: ks[0][1].update(lf=(-.36, .1, -1.55), rf=(.36, -.05, -1.55))
        ks += [(ON[i], dict(lid=1.0)), (ON[i] + .10, dict(lid=.38), "o")]
        if i == 1: ks += [(jump - .25, dict(p=(x, Y, h), tp=0)), (jump - .08, dict(p=(x, Y, h - .25), tp=24)), (jump, dict(p=(x, Y, h))), (hit - .2, dict(CR, p=(1.2, -2.6, 7.6), size=.42, buff=0, wing=0), "o"), (hit, dict(p=tuple(a), size=.42, yaw=-20, lid=.45), "i")]
        else: ks += [(jump, dict(hn=0, nl=.9)), (jump + .3, dict(hn=8, nl=1.2), "b")]
        Mozz(K, ks, cape=cp, eye=ey, name="z%d" % i, wind=lambda t, i=i: V((5 + i, 2, 1.5)) if t < jump or i != 1 else V((2, 2, 8)))
    ring(K, hit, a, "#cfe0ff", 1.25, .34); T.puff(K, hit, tuple(a - V((0, 0, .15))), 5, .75, .07, seed=2, up=.10)
    light(K, "face", (2.2, 3.5, 6.2), "#ffcfa0", 120, "AREA", 2, aim=(4, -2, 4.4)); light(K, "halo", (3.6, -5.0, 7.2), "#a9c4ff", 420, "AREA", 1.6, aim=(4, -2, 4.9)); light(K, "wf", (-1.5, 1.5, 7.5), "#9f8cff", lambda t: 30 + 260 * sm(t, 1.4, 2.6), "AREA", 2.5, aim=(-2, -5, 6))
    camera(K, [(0, [(0, 4.8, 2.1, 5.0, 3.8, -2.0, 4.95, 46, 0), (.9, 4.75, 2.2, 5.0, 3.7, -2.05, 5.0, 46, 0), (1.75, .6, 4.4, 5.2, -2.0, -5, 5.9, 40, 0), (3.4, .2, 3.4, 5.0, -2.05, -5, 6.0, 40, 3), (hit - .08, *LC0), (hit + .02, 5.15, 2.9, 5.2, 4.2, -2.1, 5.2, 48, -2), (4.5, 5.15, 2.85, 5.2, 4.2, -2.1, 5.2, 48, -3)])], shakes=[(hit, .10, .3)], hand=.012, fstop=9)


def stage(ctx):
    K = T.Kit(ctx); globals()[dict(lamp="lampshot").get(ctx["args"]["shot"], ctx["args"]["shot"])](K)
