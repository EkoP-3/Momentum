"""FedEx uzun videosunun ek kadrosu: üç gece işçisi (1970'ler tulumu). Kullanım (motor kökünde): python make_fedex_cast.py"""
import os
HERE = os.path.dirname(os.path.abspath(__file__)); s_ = open(os.path.join(HERE, "make_cards_cast.py")).read()
exec(s_.replace('\nbuild("', '\n_skip("').replace('; build("', '; _skip("').replace('print("Card Game kadrosu hazır")', "").replace("# Kubo, 1970'ler patronu", "_skip = lambda *a, **k: None\n#"))
C.update(nav="#3f5570", nav2="#2f4058", tan="#b98d58", tan2="#96703f", rst="#a2503a", rst2="#7f3c2b"); PAL = list(C.values()); I.update({k: i for i, k in enumerate(C)})


def vest2(a, b):
    v = P3()
    for s in (-1, 1): v.slab([(s * 0.10, -0.80), (s * 0.97, -0.80), (s * 0.97, 0.98), (s * 0.36, 0.98), (s * 0.10, 0.45)], -0.56, -0.48, a); v.b((s * 0.62, -0.30, -0.575), (0.42, 0.40, 0.05), b)
    return v.b((0, 0.08, 0.53), (1.96, 1.78, 0.07), a).b((0, -0.94, 0), (1.98, 0.12, 1.05), b)


bcap = lambda a, b: P3().c(0.30, 0.70, 0.69, 0.16, b).c(0.46, 0.68, 0.54, 0.26, a).b((0, 0.34, -0.86), (0.96, 0.06, 0.52), b, rx=-8).b((0, 0.10, 0.45), (1.0, 0.5, 0.36), "brn")  # noqa: E731
for n, base, sk, top, a, b, leg in (("wk_a", "tess", "tess", "sky", "nav", "nav2", "slate"), ("wk_b", "kai", "kai", "bone", "rst", "rst2", "slate"), ("wk_c", "dad", "dex", "kh", "tan", "tan2", "nav2")):
    SK = skin_of(sk); build(n, base, paint_k(hx(top), hx(top), hx(leg)), dict(Torso=vest2(a, b), Head=bcap(a, b), **arms(lambda: P3().b((0, -0.60, 0), (1.07, 0.14, 1.07), b)), **feet("brn")), keep=())
print("FedEx ek kadrosu hazır")
