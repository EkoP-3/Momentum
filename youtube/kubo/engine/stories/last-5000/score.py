"""Videonun özgün müziği (telifsiz, kodla üretilir). Her bölümün havası ayrı, hiç kesilmez; yalnız kart açılırken incelir. python score.py <çıktı.wav>"""
import os, sys
HERE = os.path.dirname(os.path.realpath(__file__)); sys.path.insert(0, HERE); src = open(os.path.join(HERE, "..", "market-tricks", "score.py")).read(); i = src.index("def build():"); j = src.index('if __name__ == "__main__":'); exec(src[:i])


_g = groove
def groove(t0, t1, bpm=112, k=50, seed=9, v=1.0): _g(t0, t1, bpm, k, seed, v, (-4, -3, -2, -1))                    # yavaşlama yok


def heart(t0, t1, bpm=70, k=38, v=1.0):
    """Kart açılmadan önceki an: kalp gibi vuran bas ve tek nota."""
    s = Sec(t0, t1, bpm)
    for b in range(int((t1 - t0) / s.b) + 1): s.put(b, KICK, .9); s.put(b + .3, KICK, .55); s.put(b, bass(k, .5), .5); b % 2 == 0 and s.put(b, vibes(k + 36, 2.4), .35, .2)
    s.put(0, flute(k + 31, round(min(6, t1 - t0), 2)), .5); s.mix(v=v)


def warm(t0, t1, bpm=84, k=53, seed=31, v=1.0, full=False):
    """Son bölüm: sıcak, yavaş açılan majör."""
    s = Sec(t0, t1, bpm); P = [ch(k, "M7"), ch(k + 9, "m7"), ch(k + 5, "M7"), ch(k + 7, "7")]
    for b in range(s.bars()):
        c = P[b % 4]; r = c[0] - 12 if c[0] < 62 else c[0] - 24; s.put(4 * b, bass(r, round(2 * s.b, 3)), .5); s.put(4 * b + 2.5, bass(r + 7 if r < 46 else r - 5, round(s.b, 3)), .4); [s.put(4 * b + o, rhodes(n, round(1.6 * s.b, 3)), .42, -.2) for o in (0, 2) for n in voic(c, 57)]; [s.put(4 * b + q * .5, pizz(voic(c, 69)[q % len(c[1])], .5), .26, .3) for q in range(8)]
        if full: s.put(4 * b, KICK, .5); s.put(4 * b + 2, KICK, .45); [s.put(4 * b + q, BRUSH, .8, -.15) for q in (1, 3)]; [s.put(4 * b + q / 2, HAT, .5, .3) for q in range(8)]
    tune(s, P, vibes, MAJ(k), seed, 72, .5); s.mix(v=v, fi=.15, fo=.3)


def build():
    S = X.start if hasattr(X, "start") else (lambda n: X.T[n][0]); a = X.at
    tense(.0, S("a_air") + .02, 96, 45, .95); groove(S("a_air"), S("f_bill"), 126, 50, 9, .95); tense(S("f_bill") - .03, S("h_paid"), 108, 43, 1.0); sad(S("h_paid") - .05, S("v_fly") + .1, 74, 55, 1.05); bossa(S("v_fly"), S("c_all") + .1, 128, 50, 12, v=1.05); heart(S("c_all"), S("c_card") + .05, 92, 38, .9); sneak(S("c_card") - .05, S("p_mine"), 104, 48, 1, marimba); stroll(S("p_mine"), S("o_next"), 112, 55, 3)
    bossa(S("o_next"), S("p_swap"), 118, 53, 2); stroll(S("p_swap"), S("h_money"), 110, 57, 13, pizz)
    sneak(S("h_money"), S("b_switch"), 104, 50, 14, marimba, 2); groove(S("b_switch"), S("b_ask"), 122, 50, 9); stroll(S("b_ask"), S("a_night"), 118, 57, 13, marimba); groove(S("a_night"), S("b_how"), 120, 50, 9); sneak(S("b_how"), S("j_jet"), 84, 47, 15); waltz(S("j_jet"), S("a_open"), 128, 53, 5); stroll(S("a_open"), S("h_flew"), 116, 55, 6, marimba, 1.0, True)
    sad(S("h_flew"), S("s_gas"), 70, 57); waltz(S("s_gas"), S("f_no"), 126, 50, 5); sneak(S("f_no"), S("p_bus"), 98, 45, 17); stroll(S("p_bus"), S("f_mon"), 126, 58, 16, marimba, 1.05, True); tense(S("f_mon"), S("i_fly"), 108, 43)
    tense(S("i_fly"), S("i_no"), 84, 45, .9); sad(S("i_no") + .05, S("g_five"), 62, 55, 1.05); sneak(S("g_five"), S("g_call"), 92, 47, 19, vibes); groove(S("g_call"), S("j_strat"), 132, 50, 9); sneak(S("j_strat"), S("v_wing") + .1, 92, 47, 19, vibes); bossa(S("v_wing") + .1, S("t_bet"), 124, 50, 12)
    sneak(S("t_bet"), S("t_19"), 104, 50, 14, marimba); bossa(S("t_19"), S("t_24"), 128, 50, 12); sad(S("t_24"), S("t_20"), 74, 55); bossa(S("t_20"), S("t_sweat"), 132, 52, 4); tense(S("t_sweat"), S("t_push"), 96, 44); heart(S("t_push"), S("m_sell") - .1)
    sneak(S("m_sell"), S("m_sheet"), 78, 50, 7); cha(S("m_sheet"), S("m_where"), 112, 57, 4); sneak(S("m_where"), S("m_took"), 84, 45, 15); cha(S("m_took"), S("p_news"), 122, 57, 24); bossa(S("p_news"), S("h_happy"), 118, 55, 22)
    stroll(S("h_happy"), S("p_fuel"), 120, 57, 3, marimba, 1.05, True); tense(S("p_fuel"), S("p_mag"), 104, 43); waltz(S("p_mag"), S("d_boring"), 132, 50, 5); stroll(S("d_boring"), S("a_keep"), 112, 55, 8, pizz, 1.0, True)
    sneak(S("a_keep"), S("b_thousand") - .05, 88, 47, 15); groove(S("b_thousand"), S("c_vegas"), 116, 50, 9, 1.05)
    bossa(S("c_vegas"), S("h_people") - .05, 112, 53, 2); warm(S("h_people"), S("e_fred") - .05, 84, 53, 31); warm(S("e_fred"), X.TOTAL + 1.5, 96, 53, 32, 1.1, True)


exec(src[j:].replace("build(); w = .16", "build(); w = .17"))
