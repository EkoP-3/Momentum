"""Çekim zamanları: anlatımın kelime zamanlarından. SH=[(ad, başlangıç sn, set)]"""
import json, os
T = {x["n"]: x for x in json.load(open(os.path.join(os.path.dirname(os.path.realpath(__file__)), "timings.json")))}
W = lambda n, k=0: T[n]["words"][k][1]  # noqa: E731
g = lambda n, d=0.10: T[n]["t0"] - d  # noqa: E731
SH = [("bet", 0, "casino"), ("planes", g("planes"), "hangar"), ("broke", g("broke", .05), "hangar"), ("bill", g("bill", .07), "hangar"), ("five", g("five", .06), "hangar"), ("ask", g("ask"), "office"), ("no", g("no", .05), "office"),
      ("home", g("home"), "gate"), ("vegas", g("vegas", .05), "sky"), ("last", g("last"), "casino"), ("table", g("table", .05), "casino"), ("sweat", T["table"]["t1"], "casino"), ("monday", g("monday", .05), "office"), ("sum", g("sum", .08), "office"),
      ("where", g("where", .06), "office"), ("vegas2", g("vegas2", .08), "office"), ("fortune", g("fortune", .06), "hangar"), ("flying", g("flying", .05), "hangar"), ("package", g("package", .08), "door"), ("fred", g("fred", .08), "door"), ("fedex", g("fedex", .05), "hangar")]
END = T["fedex"]["t1"] + 0.70; F0 = [round(s[1] * 24) for s in SH] + [round(END * 24)]; N = {s[0]: F0[i + 1] - F0[i] for i, s in enumerate(SH)}; S0 = {s[0]: F0[i] / 24 for i, s in enumerate(SH)}; SET = {s[0]: s[2] for s in SH}; FRAMES = F0[-1]
L = lambda shot, seg, k=0: W(seg, k) - S0[shot]   # kelimenin çekim içindeki saniyesi  # noqa: E731
if __name__ == "__main__": print(" ".join(s[0] for s in SH)); [print("%-8s %6.2f %5.2f sn %3d kare" % (n, S0[n], N[n] / 24, N[n])) for n in N]; print(FRAMES, FRAMES / 24)
