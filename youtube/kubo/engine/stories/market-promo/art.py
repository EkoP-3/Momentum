"""Fiş ve tabela dokuları -> assets/generated/mk_pr_*.png"""
import importlib.util, os, random, skia
HERE = os.path.dirname(os.path.realpath(__file__)); sp = importlib.util.spec_from_file_location("mk_art", HERE + "/../market-tricks/art.py"); A = importlib.util.module_from_spec(sp); sp.loader.exec_module(A)
font, pt, text, GEN = A.font, A.pt, A.text, os.path.expanduser("~/town-story-engine/assets/generated/mk_")
B1 = [("SPRINKLES", "4.99"), ("GOLDEN FLOUR", "5.49")] + [("PEACHES", "1.25")] * 8 + [("QUACK-O'S", "5.79"), ("MILK", "3.89"), ("SINGING FISH", "9.99"), ("BATTERIES", "4.98"), ("CHOCO BOP", "1.99")]
B2 = [("FLOUR", "2.29"), ("SUGAR", "2.49"), ("EGGS", "3.99"), ("BUTTER", "4.29"), ("MILK", "3.89")]


def rec(name, items, total, col, w=900, lh=170):
    """The total is printed at the top, big: it must read in the very first frame."""
    h = 660 + lh * len(items) + 260; s = skia.Surface(w, h); c = s.getCanvas(); c.clear(skia.Color(252, 250, 244)); k = "#23252c"
    text(c, "SHOP MORE", w / 2, 105, 110, k, fit=w * 0.74); c.drawRoundRect(skia.Rect(45, 205, w - 45, 545), 26, 26, pt(col)); text(c, total, w / 2, 378, 270, "#ffffff", fit=w * 0.80); p = pt("#8b8d94", stroke=7); p.setPathEffect(skia.DashPathEffect.Make([26, 18], 0)); c.drawLine(50, 605, w - 50, 605, p); f = font(74); y = 735
    for n, v in items: g = font(min(74, 74 * 560 / f.measureText(n))); c.drawString(n, 50, y, g, pt(k)); c.drawString(v, w - 50 - f.measureText(v), y, f, pt(k)); y += lh
    r = random.Random(3); x = 110; y -= 60
    while x < w - 120: q = r.choice((8, 13, 20)); c.drawRect(skia.Rect(x, y, x + q, y + 150), pt(k)); x += q + r.choice((8, 12, 18))
    s.makeImageSnapshot().save(GEN + name + ".png"); print(name, w, h, round(h / w, 2))


assert abs(sum(float(p) for _, p in B1) - 47.12) < 0.001 and abs(sum(float(p) for _, p in B2) - 16.95) < 0.001
rec("pr_long", B1, "$47.12", "#d8232a"); rec("pr_short", B2, "$16.95", "#0c8f55")
A.img("pr_full", 1120, 700, lambda c, w, h: (c.drawRect(skia.Rect(0, 0, w, h), pt("#ffd23f")), c.drawRect(skia.Rect(24, 24, w - 24, h - 24), pt("#d8302f", stroke=16)), text(c, "FULL VIDEO", w / 2, h * 0.17, 120, "#1b1c22", fit=w * 0.84), text(c, "$0.00", w / 2, h * 0.43, 240, "#d8302f", fit=w * 0.8), c.drawRect(skia.Rect(40, h * 0.66, w - 40, h - 40), pt("#d8302f")), text(c, "EVERY TRICK", w / 2, h * 0.75, 112, "#ffffff", fit=w * 0.8), text(c, "5 RULES THAT BEAT THEM", w / 2, h * 0.88, 60, "#ffffff", fit=w * 0.8)))
