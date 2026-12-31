"""Ücretsiz anlatım sesi denemesi: Caramel-2 (Apache-2.0, ağırlıklar huggingface.co/naklecha/caramel-2).
Kullanım: python caramel_vo.py <voicestudio/backend> <ağırlık klasörü> script.txt vo_raw.wav [ton=serious] [ses=caramel-2-male] [deneme=4]
Tonlar: normal thinking happy excited serious shout. torch, scipy, safetensors, tokenizers, soundfile ister.
4 çekirdekte 1 saniyelik ses, tek denemede yaklaşık 12 saniye sürer. Kelime atlayabiliyor: sonucu Whisper ile kontrol et."""
import sys
from pathlib import Path
import numpy as np
import soundfile as sf
sys.path.insert(0, sys.argv[1])
from services.caramel2 import CaramelEngine
weights, src, dst = sys.argv[2:5]
tone = sys.argv[5] if len(sys.argv) > 5 else 'serious'
voice = sys.argv[6] if len(sys.argv) > 6 else 'caramel-2-male'
takes = int(sys.argv[7]) if len(sys.argv) > 7 else 4
e = CaramelEngine(Path(weights), device='cpu', dtype_name='fp32')
out = []
for i, l in enumerate(l.strip() for l in open(src) if l.strip()):
    a = e.generate(l, voice, 7 + i, steps=10, style=tone, best_of=takes)
    k = np.where(np.abs(a) > 0.012)[0]
    out += [a[max(0, k[0] - 960):k[-1] + 2400], np.zeros(5760, a.dtype)]
sf.write(dst, np.concatenate(out), 48000)
