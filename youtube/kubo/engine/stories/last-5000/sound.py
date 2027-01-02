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


MI = os.environ.get("MI", "/tmp/claude-0/s/413832936471/scratchpad/mi3")                 # MyInstants efektleri (fetch_sounds.sh), depoda yok
def mi(f, d=9, p=.6, skip=0):
    """Baştaki sessizlik atılır, d saniyede sönerek biter."""
    x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", "%s/%s.mp3" % (MI, f), "-ac", "2", "-ar", str(R), "-f", "f32le", "-"], capture_output=True, check=True).stdout, dtype="float32").reshape(-1, 2).astype(float); i = int(np.argmax(np.abs(x).max(1) > .05 * np.abs(x).max())) + int(skip * R); x = x[i:i + int(d * R)].copy(); k = min(len(x), int(.12 * R)); x[-k:] *= np.linspace(1, 0, k)[:, None]; return norm(x, p)


def signs():
    """Levhalar: düşüşte zincir + tahta, tabelada tıkırtı, işaretlerde kısa onay/ret. Hepsi konuşmanın altında kalır."""
    import signs as SG
    ch, ck, ok, no = mi("chain-hit", .55), mi("typewriterclick", .07), mi("correct-ding-ding", .9), mi("wrong-answer-buzzer", .28); last = -9
    for b in sorted(SG.L, key=lambda b: b["hit"]):
        t = b["hit"]; k = b["kind"]
        if not b.get("hung") and k != "stamp": g = .6 if t - last < .5 else 1; cue(t - .02, ch, .085 * g); cue(t - .02, clunk(k in ("wood", "paper", "tag")), .16 * g); last = t
        for q in ([t] if k == "flap" and not b.get("hung") else []) + [SG.gt(b["shot"], a) for a, _ in b.get("to", ())]: [cue(q + .055 * i, ck, .10 - .008 * i) for i in range(7)]
        if b.get("ic"): cue(SG.gt(b["shot"], b["ic_at"]) if b.get("ic_at") else t + .22, ok if b["ic"] == "ok" else no, .09 if b["ic"] == "ok" else .05)
        if b.get("flip"): cue(SG.gt(b["shot"], b["flip"][0]) - .1, mi("whoosh-clean", .4), .16); cue(SG.gt(b["shot"], b["flip"][0]) + .2, clunk(True), .22)
    cue(S("c_card") - .12, mi("record-scratch-clean", .6), .13); cue(S("h_w1") + .2, mi("crickets-chirping", 3.3), .12); cue(at(26, end=True) + .05, mi("sad-trombone-short", 2.2), .10); cue(at(36, "stayed", end=False) + .3, mi("awww-crowd", 1.8), .08); cue(sum(X.T["p_tower"]) - .5, mi("elevator-ding", 1.6), .12); cue(at(83, "money") + .05, mi("confetti-pop-sound", .8), .16)


def cues():
    signs()
    for n, (kd, d, o, a) in TR.items():
        if kd == "page": cue(a, paper(d + .1), .17)
        elif kd in ("iris", "whip"): cue(a - .02, swish(d + .08, True, 14), .13)
        elif kd == "doors": cue(a, slide(d * .46), .10); cue(a + d * .42, clunk(o.get("wood")), .34 if n != "g_home" else .55)
        elif kd == "plane": cue(a - .25, jet(d + .6), .20)
        elif kd == "box": cue(a + d * .36, box(3), .34)
        else: cue(a + d * .2, flick(2), .26)
    cue(.12, chips(5), .2); cue(at(100, "sir"), flick(4), .2); cue(S("c_cash") + .1, clunk(), .24); cue(at(104, "five") + .1, thud(), .26); cue(S("a_fly") - .1, jet(1.3), .26); cue(S("f_bill") + .42, paper(.3), .22); cue(at(105, "twentyfour") - .05, thud(), .3)
    cue(S("f_drip") + .62, norm(st(np.sin(6.283 * (900 * T(.14) + 2600 * T(.14) ** 2)) * np.exp(-T(.14) * 26)), .5), .3); cue(at(106, "jobs") - .05, thud(), .2); cue(at(107, "no"), thud(), .34); cue(at(110, "All") + .1, chips(7), .3); cue(at(111, "All") - .05, ding(), .16); cue(at(112, "here"), flick(6), .2)
    cue(at(118, "fix", 2) + .12, clunk(), .34); cue(at(118, "fix", 2) + .3, paper(.5), .14); cue(at(121, "tested"), clunk(), .36); cue(at(121, "tested") + .15, slide(.9), .10); cue(at(123, "Maybe"), ding(), .14); cue(at(124, "ready"), steps(5, .1), .16)
    cue(S("s_gas") + .35, norm(st(np.concatenate([low(nz(.12)[:int(.12 * R)], 20) * np.exp(-T(.12) * 18) for _ in range(5)])), .6), .22); cue(at(128, "money") - .1, paper(.25), .14); cue(at(128, "watch"), register(), .14); cue(S("s_go"), jet(1.2), .10); [cue(S("s_go") + .5 + .22 * i, box(30 + i), .2) for i in range(5)]; cue(at(130, "close"), norm(st(np.sin(6.283 * (420 * T(.45) + 260 * T(.45) ** 2)) * np.exp(-T(.45) * 4) * .4 + low(nz(.45)[:T(.45).size], 30) * .5), .5), .16)
    cue(S("g_hold") + .1, steps(8, .17), .22); cue(at(135, "Final") - .25, ding(), .2); cue(at(138, "win") - .05, ding(), .16); cue(at(138, "over") + .35, swish(.7, False, 12), .2); [cue(S(n) + d, flick(40 + i), .24) for i, (n, d) in enumerate((("t_19", .1), ("t_19", .32), ("t_24", .16), ("t_20", .1), ("t_20", .28), ("t_20", .5)))]; cue(S("t_up") + .1, jet(1.3), .2); cue(S("t_down") + .40, thud(), .34); cue(S("t_yay") + .05, jet(1.6), .24); cue(at(139, "win"), chips(5), .22); cue(at(143, "win"), chips(7), .24)
    cue(S("d_no1") + X.T["d_no1"][1] - .12, clunk(True), .32); cue(S("d_no2") + X.T["d_no2"][1] - .14, clunk(True), .22); [cue(S("d_some") + .2 + .17 * i, clunk(True), .22) for i in range(4)]
    cue(at(7, "breaks"), buzz(), .16); cue(at(9, "idea") - .05, ding(), .16); cue(at(10, "Memphis"), thud(), .22); cue(at(15, "box") - .05, box(1), .30); cue(at(18, "C") + .02, thud(), .26)
    cue(S("a_land") + .2, jet(1.6), .22); cue(S("a_run") + .05, steps(9), .18); cue(S("a_doors") + .25, clunk(), .22); cue(at(24), box(5), .24); cue(at(26), box(6), .24); cue(at(38, "card"), flick(6), .2); cue(at(40, "gas") - .1, register(), .16); cue(at(46, "No"), thud(), .34)
    cue(at(49, "five") - .05, ding(), .22); cue(at(54, "push"), chips(7), .30); cue(S("t_card") + .1, flick(7), .24); cue(S("t_k") + .18, flick(8), .34); cue(at(59, "thirtytwo") - .1, register(), .24); cue(at(70, "five") - .03, flick(9), .2); [cue(at(73, "bought") + (X.T["p_week"][1] + S("p_week") - .25 - at(73, "bought")) / 7 * (i + .45), flick(10 + i), .17) for i in range(7)]
    cue(at(74, "exploded"), thud(), .40); cue(at(75, "nosedive"), swish(.9, False, 12), .22); [cue(S("d_boring") + .55 + .22 * i, box(20 + i), .26) for i in range(3)]; cue(at(77, "eleven") - .05, register(), .26); cue(at(80), box(7), .24); cue(at(82) + .0, steps(12, .07), .30); cue(at(84, "cash") - .05, register(), .18); cue(S("e_fred") + .05, ding(), .14)


m0 = src[src.index("def main("):src.index("if __name__")].replace("/market-tricks/audio/vo.flac", "/last-5000/audio/vo.flac"); exec(m0); main(sys.argv[1], sys.argv[2]); print("ses hazır")
