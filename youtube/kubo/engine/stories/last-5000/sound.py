"""Konuşma + müzik (hiç durmaz, konuşurken kısılır) + az efekt. python sound.py <score.wav> <çıktı.wav>"""
import os, subprocess, sys
import numpy as np
HERE = os.path.dirname(os.path.realpath(__file__)); sys.path.insert(0, HERE)
import shots as X
from compose import TR
src = open(os.path.join(HERE, "..", "market-tricks", "sound.py")).read(); exec(src[:src.index("def cues():")].replace("import shots as X", "").replace("from transitions import TR", "").replace("os.path.realpath(__file__)", "HERE + '/x'").replace("at, S = X.at, X.start", "at, S = X.at, (lambda n: X.T[n][0])"))


def flick(s=0): t = T(.11); return norm(st((lambda x: x - low(x, 6))(np.random.default_rng(s).normal(size=t.size)) * np.exp(-((t - .03) / .018) ** 2)), .6)            # kart sesi
def clunk(wood=False): t = T(.5); f = 92 if wood else 64; return norm(st((np.sin(6.283 * f * t) * np.exp(-t * 15) + (.0 if wood else .22) * sum(np.sin(6.283 * q * t) for q in (311, 487, 742)) * np.exp(-t * 11) + .5 * low(nz(.5)[:t.size], 10) * np.exp(-t * 50))), .85)
def jet(d=1.3): t = T(d); x = low(nz(d)[:t.size], 9) - low(nz(d)[:t.size], 90); e = np.sin(np.pi * np.clip(t / d, 0, 1)) ** 1.6; return norm(st((x + .10 * np.sin(6.283 * (760 * t - 190 * t * t))) * e), .6)
def box(s=0): t = T(.22); return norm(st(low(np.random.default_rng(s).normal(size=t.size), 30) * np.exp(-t * 26) + .6 * np.sin(6.283 * 105 * t) * np.exp(-t * 22)), .7)
def steps(n, dt=.13): return norm(sum(np.pad(box(i) * (.7 + .3 * (i % 2)), ((int(i * dt * R), int((n - i) * dt * R)), (0, 0))) for i in range(n)), .6)
def chips(n=5): return norm(sum(np.pad(norm(st(sum(np.sin(6.283 * f * T(.09)) for f in (3100 + 170 * i, 4700)) * np.exp(-T(.09) * 70)), .5), ((int(i * .06 * R), int((n - i) * .06 * R)), (0, 0))) for i in range(n)), .5)


def cues():
    for n, (kd, d, o, a) in TR.items():
        if kd == "page": cue(a, paper(d + .1), .17)
        elif kd in ("iris", "whip"): cue(a - .02, swish(d + .08, True, 14), .13)
        elif kd == "doors": cue(a, slide(d * .46), .10); cue(a + d * .42, clunk(o.get("wood")), .34 if n != "g_home" else .55)
        elif kd == "plane": cue(a - .25, jet(d + .6), .20)
        elif kd == "box": cue(a + d * .36, box(3), .34)
        else: cue(a + d * .2, flick(2), .26)
    cue(.12, chips(5), .2); cue(at(100, "sir"), flick(4), .2); cue(S("c_cash") + .1, clunk(), .24); cue(at(104, "five") + .1, thud(), .26); cue(S("a_fly") - .1, jet(1.3), .26); cue(S("f_bill") + .42, paper(.3), .22); cue(at(105, "twentyfour") - .05, thud(), .3)
    cue(S("f_drip") + .62, norm(st(np.sin(6.283 * (900 * T(.14) + 2600 * T(.14) ** 2)) * np.exp(-T(.14) * 26)), .5), .3); cue(at(106, "jobs") - .05, thud(), .2); cue(at(107, "no"), thud(), .34); cue(at(110, "All") + .1, chips(7), .3); cue(at(111, "All") - .05, ding(), .16); cue(at(112, "here"), flick(6), .2)
    cue(at(7, "breaks"), buzz(), .16); cue(at(9, "idea") - .05, ding(), .16); cue(at(10, "Memphis"), thud(), .22); cue(at(15, "box") - .05, box(1), .30); cue(at(18, "C") + .02, thud(), .26)
    cue(S("a_land") + .2, jet(1.6), .22); cue(S("a_run") + .05, steps(9), .18); cue(S("a_doors") + .25, clunk(), .22); cue(at(24), box(5), .24); cue(at(26), box(6), .24); cue(at(38, "card"), flick(6), .2); cue(at(40, "gas") - .1, register(), .16); cue(at(46, "No"), thud(), .34)
    cue(at(49, "five") - .05, ding(), .22); cue(at(54, "push"), chips(7), .30); cue(S("t_card") + .1, flick(7), .24); cue(S("t_k") + .18, flick(8), .34); cue(at(59, "thirtytwo") - .1, register(), .24); cue(at(70, "five") - .03, flick(9), .2); [cue(at(73, "bought") + (X.T["p_week"][1] + S("p_week") - .25 - at(73, "bought")) / 7 * (i + .45), flick(10 + i), .17) for i in range(7)]
    cue(at(74, "exploded"), thud(), .40); cue(at(75, "nosedive"), swish(.9, False, 12), .22); [cue(S("d_boring") + .55 + .22 * i, box(20 + i), .26) for i in range(3)]; cue(at(77, "eleven") - .05, register(), .26); cue(at(80), box(7), .24); cue(at(82) + .0, steps(12, .07), .30); cue(at(84, "cash") - .05, register(), .18); cue(S("e_fred") + .05, ding(), .14)


m0 = src[src.index("def main("):src.index("if __name__")].replace("/market-tricks/audio/vo.flac", "/last-5000/audio/vo.flac"); exec(m0); main(sys.argv[1], sys.argv[2]); print("ses hazır")
