# Kubo – 3D maskot testi

Bloklu 3D maskot "Kubo"nun Blender ile kodla üretilmiş test sahnesi.

## Kurulum (Linux)

```bash
python3 -m venv venv && venv/bin/pip install bpy        # Blender 5.3 Python modülü
# EEVEE için (opsiyonel): apt-get install libegl1 libgl1-mesa-dri
```

## Render

```bash
# Birkaç kare (önizleme)
SAMPLES=16 venv/bin/python kubo_test.py -- out 10,90,130
# Tüm animasyon (6 sn, 24 fps)
SAMPLES=16 venv/bin/python kubo_test.py -- out all
ffmpeg -framerate 24 -i out/f_%04d.png -c:v libx264 -pix_fmt yuv420p -crf 18 kubo_test.mp4
```

4 çekirdekli CPU'da Cycles ile ~14 sn/kare (720x1280).
