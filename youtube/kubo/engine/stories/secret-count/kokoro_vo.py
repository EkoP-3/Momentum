import sys, numpy as np, soundfile as sf
from kokoro import KPipeline
p = KPipeline(lang_code='a', repo_id='hexgrad/Kokoro-82M')
lines = [l.strip() for l in open(sys.argv[1]) if l.strip()]
out = []
for l in lines:
    a = np.concatenate([x.audio.numpy() for x in p(l, voice='am_liam', speed=1.12)])
    out += [a, np.zeros(int(24000 * 0.18), dtype=a.dtype)]
sf.write(sys.argv[2], np.concatenate(out), 24000)
