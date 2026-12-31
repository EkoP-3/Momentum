# Tarayıcıda çizim (three.js)
Motorun kurduğu sahneyi (geometri, hareket, ışık, kamera) dosyaya aktarır ve ekran kartsız Chromium'da çizer. Sahne kurulumu yine `bpy` ister, çizim istemez.

1. `npm i three@0.180` (bu klasörün bir kopyasında, depo içinde değil).
2. Aktar: `XOUT=<kopya>/ex/<sahne> XF=export.py ~/kubo-venv/bin/python run_x.py -- <bake.json> <boş klasör> --res 720x1280 --samples 12 --quality final` (motor klasöründen; `XN` = kaç kare).
3. Çiz: `node cap.cjs <çıktı klasörü> "smack:1-108;exit:1-12" "w=720&s=6&bl=.12&ak=.95"`. `s` örnek sayısı, `w` genişlik, `ao=0` köşe gölgesini kapatır.

Sınırlar: gürültü dokusu, dönen yansımalar ve ışığın duvardan sekmesi yaklaşıktır; saç gibi Roblox parçaları ve yüzler birebir gelir. Yalnız sivrisinek sahnesiyle denendi.
