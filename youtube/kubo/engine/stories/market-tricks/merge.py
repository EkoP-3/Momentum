"""python merge.py <çıktı> <klasör1> [klasör2...]: her çekim için ilk tam klasörü bağlar, eksikleri yazar."""
import sys, os, glob, shots as X
A, *R = sys.argv[1:]; os.makedirs(A, exist_ok=True); miss = []
for s in X.ORDER:
    if s[:2] == "d_": continue
    want = round(X.dur(s) * (24 if s in X.FPS24 else 12)); l = os.path.join(A, s)
    ok = next((os.path.join(os.path.abspath(r), s) for r in R if len(glob.glob("%s/%s/frames/*.png" % (r, s))) >= want - 1), None)
    if os.path.islink(l): os.unlink(l)
    if ok: os.symlink(ok, l)
    else: miss.append("%s" % s)
print("eksik:", len(miss), " ".join(miss))
