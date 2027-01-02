"""Bölümün basılı kâğıtları -> assets/generated/cg_*.png (stage.py ve pages.py kullanır). Gerçek marka işareti yok."""
import os, random, sys
import skia
HERE = os.path.dirname(os.path.realpath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "market-tricks"))
from art import font, hx, pt, text  # noqa: E402
OUT = os.path.expanduser("~/town-story-engine/assets/generated/"); INK = "#2b2620"


def img(n, w, h, bg, fn): s = skia.Surface(w, h); c = s.getCanvas(); c.clear(hx(bg)); fn(c, w, h); s.makeImageSnapshot().save(OUT + "cg_" + n + ".png", skia.kPNG)
def lines(c, x0, x1, y, n, dy, col="#8d8676", a=150, r=random.Random(1), sw=5): [c.drawLine(x0, y + dy * i, x1 - (r.random() * 0.25 * (x1 - x0) if i % 3 == 2 else 0), y + dy * i, pt(col, a, sw)) for i in range(n)]


def check(c, w, h):
    c.drawRect(skia.Rect(0, 0, w, h * .2), pt("#3f7a62")); text(c, "PAYCHECK", w * .3, h * .1, h * .15, "#f4f7ee"); [c.drawLine(w * .06, h * (.3 + .09 * i), w * .94, h * (.3 + .09 * i), pt("#b9d2bd", 120, 2)) for i in range(7)]
    text(c, "PAY TO", w * .13, h * .42, h * .1, INK); c.drawLine(w * .24, h * .47, w * .66, h * .47, pt(INK, 200, 4)); c.drawRoundRect(skia.Rect(w * .70, h * .33, w * .94, h * .52), 8, 8, pt("#ffffff")); text(c, "$ 412", w * .82, h * .42, h * .14, INK); c.drawLine(w * .06, h * .66, w * .66, h * .66, pt(INK, 200, 4)); p = skia.Path(); p.moveTo(w * .62, h * .84); p.cubicTo(w * .68, h * .62, w * .72, h * .98, w * .78, h * .78); p.cubicTo(w * .82, h * .66, w * .86, h * .94, w * .92, h * .78); c.drawPath(p, pt("#2b4a8c", 255, 6))


def essay(c, w, h):
    [c.drawLine(w * .1, h * (.2 + .045 * i), w * .92, h * (.2 + .045 * i), pt("#a9c3dd", 200, 2)) for i in range(17)]; c.drawLine(w * .14, 0, w * .14, h, pt("#e09a94", 200, 3)); text(c, "OVERNIGHT", w * .48, h * .09, h * .052, INK); text(c, "DELIVERY", w * .48, h * .145, h * .052, INK); r = random.Random(3)
    for i in range(16): c.drawLine(w * .17, h * (.235 + .045 * i), w * (.80 + .1 * r.random()), h * (.235 + .045 * i), pt("#4a4a5c", 170, 6))


def mag(c, w, h):
    c.drawRect(skia.Rect(0, 0, w, h * .2), pt("#a3302f")); text(c, "BUSINESS", w * .5, h * .1, h * .12, "#fff6e6", fit=w * .9); c.drawRect(skia.Rect(0, h * .2, w, h), pt("#dfe6ea")); [c.drawCircle(w * x, h * y, h * q, pt("#ffffff", 200)) for x, y, q in ((.2, .36, .05), (.28, .37, .06), (.78, .3, .05), (.7, .31, .04), (.6, .86, .07), (.5, .88, .06))]
    c.save(); c.translate(w * .5, h * .52); c.rotate(48); jet(c, w * .36); c.restore(); text(c, "TAKES A", w * .3, h * .78, h * .07, INK); text(c, "NOSEDIVE", w * .5, h * .9, h * .12, "#a3302f", fit=w * .88)


def jet(c, s, body="#f4efe2", red="#74283a", gold="#c8963a"):
    """Yandan jet, burnu sağda; s = yarım boy."""
    c.save(); c.scale(s, s); p = skia.Path(); p.moveTo(1.0, .02); p.cubicTo(.92, -.14, .7, -.17, .5, -.17); p.lineTo(-.72, -.15); p.lineTo(-.98, -.04); p.cubicTo(-.8, .1, -.5, .15, -.2, .16); p.lineTo(.62, .16); p.cubicTo(.85, .15, .96, .1, 1.0, .02); p.close(); c.drawPath(p, pt(body)); q = skia.Path(); q.moveTo(-.58, -.14); q.lineTo(-.86, -.56); q.lineTo(-1.04, -.56); q.lineTo(-.92, -.08); q.close(); c.drawPath(q, pt(red)); c.drawRect(skia.Rect(-.84, -.02, .9, .045), pt(red)); c.drawRect(skia.Rect(-.84, .055, .86, .075), pt(gold))
    z = skia.Path(); z.moveTo(.18, .1); z.lineTo(-.34, .42); z.lineTo(-.50, .42); z.lineTo(-.16, .1); z.close(); c.drawPath(z, pt("#d6cfbd")); c.drawRoundRect(skia.Rect(-.66, -.21, -.34, -.08), .05, .05, pt("#d6cfbd")); w_ = skia.Path(); w_.moveTo(.70, -.155); w_.lineTo(.84, -.115); w_.lineTo(.87, -.06); w_.lineTo(.70, -.06); w_.close(); c.drawPath(w_, pt("#2a2e44")); [c.drawCircle(.52 - .13 * i, -.08, .032, pt("#2a2e44")) for i in range(7)]; c.restore()


def label(c, w, h):
    c.drawRect(skia.Rect(0, 0, w, h * .24), pt("#74283a")); text(c, "OVERNIGHT", w * .5, h * .125, h * .15, "#fff6e6"); text(c, "SEND MORE?", w * .5, h * .40, h * .15, INK); c.drawRoundRect(skia.Rect(w * .16, h * .55, w * .84, h * .86), h * .07, h * .07, pt("#d8302f")); text(c, "SUBSCRIBE", w * .5, h * .71, h * .17, "#ffffff"); c.drawRect(skia.Rect(8, 8, w - 8, h - 8), pt(INK, 255, 5))


if __name__ == "__main__":
    img("check", 900, 430, "#e4eee0", check); img("essay", 760, 980, "#fcfaf2", essay); img("mag", 820, 1020, "#dfe6ea", mag); img("label", 1000, 500, "#fbf8ee", label)
