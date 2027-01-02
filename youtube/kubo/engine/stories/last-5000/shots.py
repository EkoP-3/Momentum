"""Çekim listesi: (ad, satır, kelime | None = satır başı | "$" = satır sonu, önden kesme payı sn, kelimenin kaçıncısı). p_ ile başlayanlar 2B kâğıt sayfa (pages.py), diğerleri 3B (story.py)."""
import json, os, re
HERE = os.path.dirname(os.path.realpath(__file__)); VO = json.load(open(os.path.join(HERE, "../../../stories/last-5000/audio/vo.json"))); BY = {L["i"]: L for L in VO}; FPS = 24; TAIL = 8.5
def norm(w): return re.sub(r"[^a-z0-9]", "", w.lower())
def at(line, word=None, nth=1, end=False):
    L = BY[line]
    if word is None: return L["end"] if end else L["start"]
    k = 0
    for w, a, b in L["words"]:
        if norm(w) == norm(word):
            k += 1
            if k == nth: return b if end else a
    raise KeyError((line, word, nth, [w[0] for w in L["words"]]))


CUTS = [
    # 1 açılış
    ("c_open", 100, None, 9), ("c_quick", 101, None, .22), ("c_cash", 104, None, .15), ("a_air", 102, None, .1), ("j_seats", 102, "We", .1), ("a_fly", 102, "At", .12), ("f_bill", 105, None, .1), ("f_drip", 106, None, .12), ("a_dark", 106, "No", .08, 3), ("h_paid", 106, "And", .12), ("i_nope", 107, None, .12),
    ("v_fly", 108, None, .3), ("c_how", 109, None, .2), ("c_all", 110, None, .4), ("c_what", 111, None, .25), ("c_card", 112, None, .35),
    # 2 fikir
    ("h_shop", 113, None, .35), ("h_part", 114, None, .12), ("h_mail", 115, None, .2), ("h_w1", 116, None, .12), ("h_w2", 116, "owner", .2), ("h_w3", 116, "I", .12), ("h_mail2", 117, None, .25), ("h_fix", 118, None, .2), ("p_break", 7, None, .1), ("p_sleep", 8, None, .1), ("p_mine", 9, None, .1), ("p_mem", 10, None, .1), ("o_next", 11, None, .1), ("o_even", 12, None, .1), ("o_insane", 13, None, .1), ("p_wires", 14, None, .1), ("p_box", 15, None, .1), ("o_huh", 16, None, .45), ("p_swap", 17, None, .1), ("p_essay", 18, None, .1), ("o_usual", 19, None, .1),
    # 3 altı paket
    ("h_money", 20, None, .5), ("h_jets", 120, None, .1), ("b_switch", 121, None, .15), ("b_ask", 122, None, .2), ("b_sales", 123, None, .15), ("b_ready", 124, None, .12), ("a_night", 126, None, .25), ("a_land", 22, None, .1), ("a_run", 22, "Everybody", .1), ("a_doors", 22, "Every", .1), ("b_how", 23, None, .15), ("b_six", 24, None, .4), ("b_thou", 25, None, .15), ("b_six2", 26, None, .4), ("j_jet", 27, None, .15), ("a_open", 28, None, .1), ("a_drink", 29, None, .1),
    # 4 para bitiyor
    ("h_flew", 30, None, .4), ("h_ask", 31, None, .1), ("h_long", 32, None, .1), ("h_few", 33, None, .1), ("h_many", 34, None, .1), ("h_afew", 35, None, .35), ("h_stay", 36, None, .25), ("s_gas", 128, None, .3), ("s_pock", 128, "He", .1), ("s_pawn", 128, "So", .12), ("s_go", 129, None, .15), ("s_time", 129, "He", .1, 2), ("f_no", 37, None, .2), ("f_card", 38, None, .25), ("f_pilot", 39, None, .1), ("p_bus", 40, None, .1), ("f_mon", 130, None, .25),
    # 5 hayır
    ("i_fly", 41, None, .45), ("i_carry", 131, None, .2), ("i_grow", 132, None, .2), ("i_from", 133, None, .15), ("i_six", 134, None, .3), ("i_how", 42, None, .2), ("i_five", 43, None, .1), ("i_day", 44, None, .35), ("i_total", 45, None, .3), ("i_no", 46, None, .4),
    # 6 kapılar
    ("g_home", 47, None, .4), ("g_monday", 48, None, .1), ("g_five", 49, None, .35), ("g_call", 135, None, .2), ("g_hold", 136, None, .25), ("j_strat", 50, None, .3), ("v_wing", 50, "Please", .15),
    # 7 masa
    ("t_bet", 51, None, .35), ("t_know", 137, None, .2), ("p_rule", 138, None, .1), ("t_19", 139, None, .3), ("t_up", 140, None, .15), ("t_24", 141, None, .2), ("t_down", 142, None, .15), ("t_20", 143, None, .2), ("t_yay", 144, None, .1), ("t_sweat", 145, None, .2), ("t_lose", 52, None, .1), ("t_home", 53, None, .1), ("t_push", 54, None, .3), ("t_card", 55, None, .45), ("t_k", 56, None, .5),
    # 8 pazartesi
    ("m_sell", 57, None, 1.35), ("m_no", 58, None, .1), ("m_sheet", 59, None, .1), ("m_y1", 60, None, .25), ("m_fri", 61, None, .1), ("m_y2", 62, None, .25), ("m_inv", 63, None, .1), ("m_he", 64, None, .15), ("m_where", 65, None, .3), ("m_vegas", 66, None, .6), ("m_took", 67, None, .75), ("m_what", 68, None, .25), ("p_news", 69, None, .3), ("p_book", 70, None, .1), ("m_us", 71, None, .2),
    # 9 bir hafta
    ("h_happy", 72, None, .4), ("p_week", 73, None, .1), ("p_fuel", 74, None, .1), ("p_lose", 74, "By", .1), ("p_mag", 75, None, .1), ("m_rude", 75, "Which", .1), ("d_boring", 76, None, .1), ("d_no1", 146, None, .25), ("d_no2", 147, None, .2), ("d_no3", 148, None, .25), ("d_some", 77, None, .1), ("d_eleven", 77, "The", .1), ("a_keep", 78, None, .1), ("b_how2", 79, None, .15), ("b_twelve", 80, None, .3), ("b_what", 81, None, .3), ("b_thousand", 82, None, .4), ("h_made", 83, None, .15), ("h_cash", 84, None, .4),
    # 10 son
    ("c_vegas", 85, None, .4), ("h_people", 86, None, .1), ("e_door", 87, None, .1), ("e_fred", 88, None, .35), ("a_end", 89, None, .45)]
T0 = lambda c: (at(c[1], None, 1, True) if c[2] == "$" else at(c[1], c[2], c[4] if len(c) > 4 else 1)) - c[3]  # noqa: E731
ORDER = [c[0] for c in CUTS]; LINE = {c[0]: c[1] for c in CUTS}
ZONE = {"c": "casino", "t": "casino", "h": "hangar", "f": "hangar", "o": "office", "m": "office", "a": "ramp", "b": "hub", "j": "cabin", "i": "invest", "g": "gate", "v": "sky", "d": "doors", "s": "street", "e": "door"}
TOTAL = round((VO[-1]["end"] + TAIL) * FPS) / FPS


def build():
    st = [max(0.0, round(T0(c) * FPS) / FPS) for c in CUTS]; out = {}
    for i, n in enumerate(ORDER):
        e = st[i + 1] if i + 1 < len(st) else TOTAL; assert e - st[i] >= 0.5, (n, st[i], e); out[n] = (st[i], round(e - st[i], 4))
    return out


T = build()
COVER = dict(p_tower="i_fly", p_hub="p_swap", p_thirst="a_drink")          # 3B çekimin üstüne giren 2B planlar
T["p_tower"] = (T["i_fly"][0], round(at(41, "and") - .02 - T["i_fly"][0], 4)); T["p_hub"] = (at(17, "We") - .08, round(at(17, "Everyone", 2) - .05 - at(17, "We") + .08, 4)); T["p_thirst"] = (at(29, "But") - .05, round(at(29, "Its") - .1 - at(29, "But") + .05, 4))
N3 = [n for n in ORDER if n[0] != "p"]
if __name__ == "__main__":
    for n in ORDER: print("%-9s %7.2f %5.2f %3d" % (n, *T[n], round(T[n][1] * FPS)))
    print(len(ORDER), "çekim,", len(N3), "3B,", sum(round(T[n][1] * FPS) for n in N3), "kare,", TOTAL, "sn")
