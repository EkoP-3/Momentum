"""Ücretsiz anlatım sesi (Kokoro-82M, Apache-2.0).
Kullanım: python kokoro_vo.py script.txt vo_raw.wav [ses=bm_george] [hız=1.12] [satır arası sn=0.12]
Python 3.11 + torch==2.6.0 + "transformers<5" + kokoro + soundfile ister. b* sesler İngiliz, a* sesler Amerikan aksanı."""
import sys
import numpy as np
import soundfile as sf
from kokoro import KPipeline
src, dst = sys.argv[1:3]
voice = sys.argv[3] if len(sys.argv) > 3 else 'bm_george'
speed = float(sys.argv[4]) if len(sys.argv) > 4 else 1.12
gap = float(sys.argv[5]) if len(sys.argv) > 5 else 0.12
SAY = {'Kubo': '[Kubo](/kˈubQ/)' if voice[0] == 'b' else '[Kubo](/kˈubO/)'}      # yoksa 'Cuba' gibi okuyor
p = KPipeline(lang_code=voice[0], repo_id='hexgrad/Kokoro-82M')
out = []
for l in (l.strip() for l in open(src) if l.strip()):
    for w, q in SAY.items():
        l = l.replace(w, q)
    a = np.concatenate([x.audio.numpy() for x in p(l, voice=voice, speed=speed)])
    k = np.where(np.abs(a) > 0.012)[0]                      # satır başı/sonu sessizliğini at
    a = a[max(0, k[0] - 480):k[-1] + 1200]
    out += [a, np.zeros(int(24000 * gap), dtype=a.dtype)]
sf.write(dst, np.concatenate(out), 24000)
