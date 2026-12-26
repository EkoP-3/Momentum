"""Yardımcı oturumlardan gelen parts/seg_XX.mp4 dosyalarını klibin segs/<i>/frames klasörüne açar ve kare sayısını planla karşılaştırır.
python tools/unpack_parts.py <klip klasörü> <parts klasörü>   (kareleri zaten tam olan sahneler atlanır)"""
import glob, os, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
C, P = [os.path.abspath(x) for x in sys.argv[1:3]]
sys.path.insert(0, os.path.join(C, "..", "..", "tools")); import plan_story  # noqa: E402,E702
S = plan_story.Plan(C).segments()


def one(i):
    a, b = plan_story.frames_of(S[i][1], S[i][2]); d = os.path.join(C, "segs", str(i), "frames"); f = os.path.join(P, "seg_%02d.mp4" % i)
    if len(glob.glob(d + "/*.png")) != b - a and os.path.exists(f):
        os.makedirs(d, exist_ok=True)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f, os.path.join(d, "%04d.png")], check=True)
    n = len(glob.glob(d + "/*.png"))
    return i, n, b - a


bad = [r for r in ThreadPoolExecutor(3).map(one, range(len(S))) if r[1] != r[2]]
print("eksik/yanlış (sahne, kare, beklenen):", bad if bad else "yok", "| toplam sahne", len(S))
sys.exit(bool(bad))
