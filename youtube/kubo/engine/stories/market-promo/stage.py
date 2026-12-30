"""Tanıtım çekimlerinin eşyaları. blender_render stage(ctx) çağırır."""
import importlib.util, os, random
import bpy
HERE = os.path.dirname(os.path.realpath(__file__)); sp = importlib.util.spec_from_file_location("mkstage", HERE + "/../market-tricks/stage.py"); G = importlib.util.module_from_spec(sp); sp.loader.exec_module(G)
T, Q, S, M, P, sm, Vector = G.T, G.Q, G.S, G.M, G.P, G.sm, G.Vector


def unroll(K, name, img, w, pts, t0, t1, f0=0.0):
    """Receipt paper that rolls out along a path of (x, y, z) points; the rest of the roll travels at the front."""
    o = G.ribbon(name, img, w, pts); me = o.data; n = len(me.polygons); mid = [(me.vertices[2 * i].co + me.vertices[2 * i + 1].co) / 2 for i in range(n + 1)]; d = [0.0]
    for a, b in zip(mid, mid[1:]): d.append(d[-1] + (b - a).length)
    b = o.modifiers.new("b", "BUILD"); fps = K.fps; b.frame_start = 1 + t0 * fps; b.frame_duration = max(1.0, (t1 - t0) * fps); R = 0.24; r = Q.lathe(name + "r", [(0, -w / 2), (R, -w / 2), (R, w / 2), (0, w / 2)], P("#f4f1e8", 0.85), None, 28); c = Q.empty(name + "c"); r.parent = c; r.rotation_euler = (0, 1.5708, 0)
    def fn(t):
        u = min(1.0, max(0.0, (t - t0) / (t1 - t0))); i = min(n, int(u * n)); q = mid[min(n, i + 1)] - mid[max(0, i - 1)]; m = max(1e-6, (q.y ** 2 + q.z ** 2) ** 0.5); return dict(loc=mid[i] + Vector((0, abs(q.z) / m, abs(q.y) / m)) * R, rot=(-57.3 * d[i] / R, 0, 0))
    K.bake(c, fn); return o


def p_open(K):
    A, B = [K.hands("k", p, (0, 0.0, -1.0))[1].to_translation() for p in ("Left Arm", "Right Arm")]; h, l = (A, B) if A.x < B.x else (B, A); W = 2.0
    x, y, z = l.x + 0.45, l.y + 0.52, l.z + 0.14; unroll(K, "rl", "mk_pr_long.png", W, [(x, y, z), (x, y + .10, z - 0.8), (x + .02, y + .22, z - 1.8), (x + .02, y + .30, z - 2.8), (x, y + .55, 0.42), (x, y + 1.1, 0.06), (x + .05, y + 2.2, 0.05), (x + .12, y + 3.4, 0.05), (x + .25, y + 4.8, 0.05), (x + .3, y + 5.6, 0.05)], K.a["r0"] - 0.9, K.a["r1"])
    x, y, z = h.x - 0.45, h.y + 0.52, h.z + 0.14; unroll(K, "rs", "mk_pr_short.png", W, [(x, y, z), (x, y + .08, z - 0.8), (x, y + .2, z - 1.6), (x, y + .12, z - 2.4), (x, y + .3, z - 3.1)], K.a["r0"] - 0.9, 0.35)


def led(K, txt, on, col):
    x, y, z = -1.75, -0.2, 6.75; B = S.Batch("led"); k = P("#17181d", 0.4); B.box((x, y, 4.6), (0.20, 0.20, 3.4), Q.STEEL()); B.box((x, y, z), (3.5, 0.34, 1.62), k); B.box((x, y + 0.18, z), (3.26, 0.02, 1.38), P("#0c1a12", 0.2, coat=1.0)); G.fin(B, 0.04); o = Q.text(txt, 0.98, G.emit_mat("ledm", col, 2.4), loc=(x, y + 0.21, z - 0.02), extrude=0.01); K.bake(o, lambda t: dict(loc=(x, y + 0.21, z - 0.02 if t >= on else -50)))


def p_47(K):
    """A wall of peaches between him and the manager."""
    G.belt([("can", 0.95 - 0.76 * (i % 3), -1.45 - 0.8 * (i // 6), 0.88 * (i // 3 % 2), 20 * i, 0) for i in range(8)] + [("cereal", 1.9, -2.6, 0, 5, 0), ("flour_gold", 3.2, -2.3, 0, 8, 0)]); led(K, "$47.12", K.a["on"], "#ff5a4a")
def p_17(K): G.belt([("flour_plain", 1.0, -2.2, 0, -6, 0), ("sugar", 0.1, -2.3, 0, 5, 0), ("milk", -0.75, -2.2, 0, 0, 0), ("eggs", 0.75, -1.35, 0, 8, 0), ("butter", -0.45, -1.30, 0, -8, 0)]); led(K, "$16.95", K.a["on"], "#5dff9a")


def p_fell(K):
    """Things drop into the cart from above and stay there."""
    c = G.cart_on(K, [("sprinkles", 0.55, 1.1, 2.1, 20, 0), ("cookies", -0.5, 1.1, 2.1, -20, 0)]); L = [("flour_gold", -0.45, 1.9, 2.2, -14, 0), ("cereal", 0.5, 2.0, 2.2, 24, 0), ("can", 0.0, 1.5, 3.3, 0, 0), ("crackers", 0.1, 2.5, 3.0, 40, 8), ("sprinkles", -0.55, 2.6, 3.2, 70, 12)]
    for (n, x, y, z, yw, tl), t0 in zip(L, K.a["fall"]):
        o = M.item(n, parent=c)
        def fn(t, x=x, y=y, z=z, yw=yw, tl=tl, t0=t0): u = (t - t0 + 0.30) / 0.30; f = max(0.0, 1 - max(0.0, u) ** 2); b = 0.28 * abs(__import__("math").sin(9 * (t - t0))) * 2.72 ** (-7 * (t - t0)) if t > t0 else 0; return dict(loc=(x, y, z + 7.5 * f + b if u > 0 else 40), rot=(tl, 60 * f, yw + 90 * f))
        K.bake(o, fn)


def p_shelf(K): G.bunny(K); G.sparkle(K, (-1.95, -2.6, 4.9), 0.95, 6, 1.0, 0.14)


def p_box(K):
    t0 = K.a["turn"]; o = M.item("cereal", thin=True, s=1.15); H = K.hands("k", "Right Arm", (0, 0, -1.0)); K.bake(o, lambda t: dict(loc=H[int(round(t * K.fps)) + 1].to_translation() + Vector((0.25, 0.35, 0.95)), rot=(0, 0, -4 + 94 * sm(t, t0, t0 + 0.42))))


def p_beat(K): G.bask(K, load=G.B4, at=(-1.75, 1.2, 0.0)); T.shock(K, K.a["hit"], (0.4, 1.0, 0.4), "#ffe27a", 4.0, 0.4)
def p_treat(K): o = M.item("choc", s=1.5); G.onehand(K, o, "k", "Left Arm", (0, 0.35, 0.25), t0=K.a["got"])


def p_you(K): G.z_you(K)


def p_full(K):
    for m in bpy.data.materials:
        if m.use_nodes and m.name.startswith("sub_m"):
            for n in m.node_tree.nodes:
                if n.type == "TEX_IMAGE": n.image = bpy.data.images.load(os.path.expanduser("~/town-story-engine/assets/generated/mk_pr_full.png"), check_existing=True)
    for n, x, y, yw in (("flour_plain", 5.1, -1.7, 6), ("sugar", 4.2, -1.9, -5), ("milk", 3.35, -1.8, 0), ("eggs", 4.6, -0.95, 4), ("butter", 3.3, -0.95, -8)): o = M.item(n, center=False); o.location = (x, y, 2.58); o.rotation_euler = (0, 0, G.rad(yw))
    G.sparkle(K, (3.1, -2.0, 8.2), K.a["pop"], 10, 2.9, 0.24)


def stage(ctx):
    n = ctx["args"]["shot"]
    if n in ("p_open", "p_47", "p_17", "p_beat", "p_treat", "p_you"):                # altyazının arkasındaki asma tabela kalkar
        for o in bpy.data.objects:
            if o.name.startswith(("hang", "hs1", "hs2")): o.hide_render = True
    K = T.Kit(ctx); globals()[n](K)
