"""Konuşma + müzik (hiç durmaz, konuşurken kısılır) + az efekt. python sound.py <score.wav> <çıktı.wav>"""
import json, os, subprocess, sys
import numpy as np
HERE = os.path.dirname(os.path.realpath(__file__)); sys.path.insert(0, HERE)
import shots as X
from compose import TR
import timing
src = open(os.path.join(HERE, "..", "market-tricks", "sound.py")).read(); exec(src[:src.index("def cues():")].replace("import shots as X", "").replace("from transitions import TR", "").replace("os.path.realpath(__file__)", "HERE + '/x'").replace("at, S = X.at, X.start", "at, S = X.at, (lambda n: X.SPAN[n][0])"))


def ring(d=.5, f=(1320, 1660)): t = T(d); return norm(st(sum(np.sin(6.283 * q * t) for q in f) * (np.sin(6.283 * 22 * t) > 0) * np.clip(t / .01, 0, 1) * np.clip((d - t) / .05, 0, 1)), .35)
def dtmf(a, b): t = T(.16); return norm(st((np.sin(6.283 * a * t) + np.sin(6.283 * b * t)) * np.clip(t / .004, 0, 1) * np.clip((.16 - t) / .02, 0, 1)), .4)
def key(s=0): t = T(.05); return norm(st(low(np.random.default_rng(s).normal(size=t.size), 3) * np.exp(-t * 120)), .5)
def knock(): t = T(.16); return norm(st((np.sin(6.283 * 150 * t) + .6 * np.sin(6.283 * 235 * t)) * np.exp(-t * 34) + .25 * low(nz(.16)[:t.size], 9) * np.exp(-t * 60)), .85)
def chairs(): return norm(sum(np.pad(st(low(np.sign(np.sin(6.283 * np.cumsum(np.linspace(f, f * 1.5, int(.26 * R))) / R)), 10) * np.sin(np.pi * np.linspace(0, 1, int(.26 * R)))), ((int(o * R), int((.6 - o) * R)), (0, 0)) )[:int(.84 * R)] for f, o in ((210, 0), (260, .09), (180, .17), (300, .24))), .5)


def cues():
    for n, (kd, d, k) in TR.items():
        a = X.T[n][0] - d * .5
        if kd == "sweep": cue(a, swish(d + .05, True, 22), .07)
        elif kd in ("split", "open"): cue(a, swish(d + .05, kd == "split", 20), .10)
        elif kd == "whip": cue(a - .03, swish(d + .12, True, 8), .28)
        elif kd == "iris": cue(a, swish(d, True, 20), .18)
        elif kd == "phone": cue(a, swish(d, True, 14), .24)
    for n in ("h_couch", "p_bank", "p_real", "p_unknown"): cue(S(n) + .12, ring(), .20)
    cue(S("h_wait") + .95, ring(), .20); cue(at(3, "menu"), dtmf(770, 1336), .22); cue(at(26, "robot"), dtmf(852, 1209), .20); cue(at(47, "department"), dtmf(770, 1336), .22); cue(S("h_press") + 1.7, dtmf(770, 1336), .24)
    cue(at(4, "nine") - .15, printer(.45), .20); cue(at(22, "number") - .05, paper(.4), .22); cue(at(88, "over"), paper(.4), .22); cue(S("h_cards") + .2, paper(.4), .18); cue(S("q_land") + .42, thud(), .42); cue(S("o_drop") + .05, blip(700, .45, -700), .12)
    for w, l in (("Seven", 35), ("Four", 38), ("Fourteen", 40)): [cue(at(l) + .05 * i, key(i), .16) for i in range(3)]
    cue(at(26, "coffee") - .1, slide(.3), .06); cue(at(64, "Never"), thud(), .28); cue(at(13, "Never"), thud(), .26); cue(S("o_stand") + .35, chairs(), .22); cue(at(74, "sheep") - .02, ding(), .24); cue(S("q_back") + .25, swish(2.0, True, 16), .16)
    cue(at(81, "Gary") + .1, thud(), .34); [cue(S("o_knock") + .30 + .20 * i, knock(), .46) for i in range(3)]; [cue(S("o_knock") + 1.0 + .16 * i, knock(), .40) for i in range(2)]; cue(S("p_refund") + .15, register(), .30); [cue(S("p_menu") + .9 + .5 * i, dtmf(697 + 75 * i, 1209 + 127 * i), .14) for i in range(2)]


def voices():
    """Karşı tarafı telefondan duyduğumuz yerde (ekranda Kubo'nun odası varken Gary konuşursa) ses telefon süzgecinden geçer."""
    v = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", K + "/scam-call/audio/vo.flac", "-f", "f32le", "-ac", "1", "-ar", "24000", "-"], capture_output=True, check=True).stdout, "f4").astype(float); ph = timing.phone(v); g = np.zeros(v.size)
    for L in X.VO:
        for n, (s, d) in X.T.items():
            a, b = max(s, L["start"] - .05), min(s + d, L["end"] + .1)
            if b > a and "+" not in n and ((L["who"] == "S" and n[0] in "hp") or (L["who"] == "K" and n[0] == "o" and L["i"] not in (1, 2, 3, 9, 19, 22, 24, 25, 26, 46, 54, 56, 73, 75, 76, 87, 88, 89, 90))): g[int(a * 24000):int(b * 24000)] = 1
    g = low(g, 480); y = v * (1 - g) + ph * 1.15 * g; return np.interp(np.arange(int(y.size * 2)) / 2, np.arange(y.size), y)


m0 = src[src.index("def main("):src.index("if __name__")]; i = m0.index("    vo = np.frombuffer"); j = m0.index("vo = np.pad("); exec(m0[:i] + "    vo = voices(); " + m0[j:]); main(sys.argv[1], sys.argv[2]); print("ses hazır")
