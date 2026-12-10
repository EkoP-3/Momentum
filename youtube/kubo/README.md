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

## Yüz ifadeleri

`faces/atlas.png` 9 ifadelik bir atlas (`faces/atlas.json` sırası):
smug, cute, joy, grin, laugh, sparkle, epic, shock, worried.
Yüz, kafanın ön yüzüne yansıtılan bir doku olarak basılır; animasyonda
`set_face("shock", kare)` ile değiştirilir.

Atlası kaynak görsellerden yeniden üretmek için:

```bash
python draw_faces.py faces/src            # shock.png, worried.png
python make_faces.py faces smug=faces/src/smug.jpg@0.84 cute=faces/src/cute.jpg@0.5 \
  joy=faces/src/joy.jpg@0.78 grin=faces/src/grin.jpg@0.84 laugh=faces/src/laugh.jpg@0.72 \
  sparkle=faces/src/sparkle.jpg@0.74 epic=faces/src/epic.jpg@0.76 \
  shock=faces/src/shock.png@0.66 worried=faces/src/worried.png@0.7
SHOWCASE=1 SAMPLES=12 python kubo_test.py -- out   # her yüzün yakın çekimi
```
