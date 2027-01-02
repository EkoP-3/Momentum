# Üretim notları

Kurulum ve dosyalar: `youtube/kubo/engine/README.md`. Son örnek bölüm: `engine/stories/garbo/` (plan) ve `stories/garbo/` (kurgu).

Araçlar (`engine/tools/`): `kokoro_vo.py` (ses), `preview.sh` (sahnelerin küçük önizleme tablosu, `TMPDIR` ver), `lineup.py` (karakter sırası), `unpack_parts.py` (yardımcı oturum mp4'lerini kareye açar, sayıyı denetler), `blend_grade.py`. Kâğıt dünya parçaları: motorun `bounce/render/garbo_kit.py` dosyasındaki `poly()`.
- Yedek ses: Caramel-2 (`engine/tools/caramel_vo.py`, Apache-2.0, 48 kHz, tonlu). Tek denemede kelime atladı/ekledi: 4 deneme kullan, Whisper ile kontrol et. Kullanıcı 31 Aralık 2026'da George'u seçti: anlatım sesi George, Caramel yalnız istenirse. Kullanılırsa açıklamaya "Voice: Caramel-2 by Cloudy" yaz.

## Sıra
1. `engine/setup.sh` motoru, avatarları ve Blender köprüsünü kurar.
2. Ses → `bounce/tools/vo_prep.py` ile kelime zamanları → `mkplan.py` ile `plan.json`.
3. Kostüm ve setler. Her karaktere önden ve 3/4 açıdan bak.
4. Hareketi render etmeden gör: `python bounce/tools/stickview.py <klip> <çıktı.jpg> 1,2,3 6 cam`.
5. Sahne başına düşük çözünürlükte önizleme: oran, kadraj, yön (yaw -90 = +x'e bakar), anlatılan nesne ekranda mı.
6. Tam render, `blend_grade.py`, `compose.py`.
7. Son kontrol: konuşma metinle aynı mı, sessiz boşluk, ses yüksekliği (≈ -14 LUFS), siyah kare, titreme, karelerden oluşan genel görünüm.

## Render
- Kalite sabit: 720x1280, samples 12. Ekran kartı yok, kare başına yaklaşık 13–18 sn.
- 4 yardımcı bulut oturumu + bu oturum ile 24 sahne yaklaşık 1 saat sürdü (Cooper). Aynı makinedeki alt ajanlar render'ı hızlandırmaz.
- Yardımcı oturum: `engine/render_part.sh <hikaye> <klip> "<sahneler>"`, `parts/seg_XX.mp4` dosyasını kendi dalına gönderir. Komutu takip edilen arka plan görevi olarak başlatsın; `nohup` ile oturum boşa düşünce render ölüyor.
- Gelen mp4'leri `segs/<i>/frames/%04d.png` olarak aç, sonra `SEG=i python bounce/run.py <klip>/story.py --fps 24 --curves --out <klip>/segs/i` ile bake üret, ardından `story_render.py ... --only-post`.
- Bitince yardımcı oturumları arşivle, yedek zamanlı görevi sil.

## Hareketler (`do`)
| `do` | ne yapar |
|---|---|
| `dash` (to, skid, wind) | geri yaslanır, koşar, kayarak durur. `run` yerine kullan |
| `sneak` (to) | sinsi yürüyüş |
| `stumble` (dist) | tökezler, toparlanır |
| `push_along` (to, prop) | eşyayı iter; `prop` = eşyanın `name`'i |
| `throw` (item, to, at) | `to` karakterse yakalar, `[x,y,z]` ise yere düşer; `at` en az 0.7 |
| `dance` (until, style, bpm) | groove, floss, robot, spin |
| `laugh`, `panic` (until, reach) | gülme; kollar havada koşma |
| `handshake` (to), `shove` (to, dist), `drag` (target, to) | ikili temas; tokalaşma aralığı 4.2 |
| `pose` / `point` + `"antic": true` | pozdan önce küçük ters hareket |

Kamera (`shots`): `"via": "whip"` / `"fly"`, `"handheld": 0.6-1.0`, `"track": "side|front|back|low"`, `"crash"`, `"dutch"`, `orbit`, `punch`, height `"top"`, `roll` 0.3–0.5. Plan düzeyinde `"blur": 0.4`. Hızlı koşuda takip kamerasına `"follow": 0.35` ver.

## Tuzaklar
- İçbükey plaka (yaka gibi) yelpaze üçgenlenirse kendi üstüne katlanır ve titrer; `slab()` artık `ears()` ile bölüyor. Yeni yüzey yazarken aynısını kullan.
- Uzun palto eteği gövdeye değil bacaklara bağlanır (`make_costumes_1941.py` → `tail()`), yoksa koşarken bacak eteği deler.
- `fit()` gövde parçalarını kol hizasında keser: kanat, pelerin gibi geniş parçaları kırpmadan muaf tut (`make_costumes_1941.py`, melek Kubo).
- Eski bölümün eşyasını kullanırken üstündeki yazıya bak (`note` = "I have a bomb").
- **İç içe geçen parçalar** (kullanıcı Cooper'da fark etti): `make_costumes_1971.py` içindeki `fit()` ve `faces()` kullan. Kolları kavuşturan pozlardan (`arms_crossed`) kaçın, yan yana karakterlerin arası en az 5 birim.
- **Titreyen arka plan:** iki yüzey aynı düzlemdeyse kare kare yer değiştirir. Dekorun ön yüzü arkasındakinden en az 5 cm önde olsun; üst üste iki BLENDED obje kullanma.
- **Dikey kadraj dar:** 3 kişi 7+ birim aralıklıysa kamera çok uzaklaşır; 5–5.7 aralık ya da daha yakın çekim kullan.
- Yürüyen kalabalık kadrajın içinden başlasın (x ±3), yoksa ilk saniye boş görünür.
- Oturan karaktere adlı poz verme, ayağa kalkar. Yalnız kol/kafa kanalı ver: `{"rarm.swing": 118, "rarm.twist": 30}`. Sahne başında oturuyorsa `"seated": true`, kollar masadaysa `"table": true`.
- Değişen eşya veya ekran için `path` ile zıplatma, `show` / `hide` kullan; yoksa bulanıklıkta ara kareler görünür.
- Ayna yansıtmaz: aynanın gözünden çek, kurguda `"mirror"` ile ters çevir.
- `park` seti kare başına `baseplate`'in yaklaşık iki katı sürer.
- **Yok olma efekti:** sahneye `vanish={"k": [[0, 0], ["@kelime", 0.4, 0.8]]}` yaz (0 tam, 1 yok; üçüncü sayı süre). Önce eller, sonra bacak, gövde, baş gider; değer azalınca geri gelir.
- **Bakış yönü:** kamera karşıdayken +x ekranın solu; oturan kişide `look` için artı değer ekranın soluna döndürür. 45°'yi geçince yüz kaybolur.
- **Özel isim okunuşu:** Kokoro "Kubo"yu "Cuba" okuyor; `tools/kokoro_vo.py` içindeki `SAY` sözlüğüne yaz ve Whisper dökümüyle doğrula.

## Konuşmasız kısa (3 AM Snack) düzeni
- Her plan ayrı bir sahne: `engine/stories/snack-3am/story.py` (elle pozlanmış oyunculuk), `render/snack_stage.py` (plana özel eşyalar), `preview.sh "<planlar>" çıktı.jpg` (hızlı kare tablosu), `render_shots.sh "<planlar>"` (son kalite, yaklaşık 26 sn/kare, beş makineye bölünür), `stories/snack-3am/{sound,compose}.py` (ses ve kurgu).
- `scene.stage` verilen planlarda motorun "yerde çukur" özelliği kapalıdır; karakter yere oturup yatabilir.
- Kollar ve bacaklar tek parça kalır ama yumuşak bükülür (`*.bend`), `root.squash` ve `head.squash` darbede ezilip uzatır. Kameraya yakın kol yüzü kapatıyorsa o kolu geriye al (`ra_s=-34`), eli ağza götürmek için `ra 47/17/52/110`.
- Sesi telefona göre dengele: 220 Hz altını kesip plan plan ölç. Derin gümbürtü telefonda duyulmaz, orta bant (150-1500 Hz) eklenmeli.
- Düzeltme turu: `engine/stories/snack-3am/redo.sh "<eski commit>" "<plan:ilk-son> ..."` yalnız gereken kareleri yeniden çizer.
- Kırıntı/parça patlamasında parçalar küçük (0,05-0,13) ve hızlı (2,6-7,5) olsun; büyük ve yavaş olunca tek topak görünür. Duman yüzü kapatmasın.
- Oturan karakter tabanlarını kameraya gösterir: ayakkabı tabanında desen olmalı ya da dizler bükülmeli (`ll_b=78`).
- Son sesi `-aac_coder fast -b:a 256k` ile sıkıştır; varsayılan kodlayıcı sert efektlerde tepeyi 5 dB aşırıyor.

## Bebek ve çocuk odası (baby-asleep)
- `engine/stories/baby-asleep/stage.py` içindeki `baby(K, [(sn, yüz)])` rig değil, sahne kuklasıdır; `attach()` ile gövdeye, `string()` ile iki nokta arasına ip bağlanır. Yüzler `faces.py` ile klasik Roblox yüzlerinden üretilir.
- `nursery.py`: `room` (beşik, akvaryum, dönence) ve `hall` (kapılı koridor). Döşeme aralıklarından ışık sızmasın diye zeminin altında koyu taban gerekir.
- Kucaktaki kukla kafayı kapatmasın: göğüs altında tut. Yakın çekimde yüz, üst yazının altında kalmalı.
- Ses (kullanıcının düzeltmesi): çığlık ve ağlama kısık olmalı, kayıt temiz ve nefes aralıklı seçilir (patlak kayıt "yırtınma" gibi duyuluyor). Müzik ilk saniyeden sona kadar hiç kesilmez, yalnız kısık tutulur; gürültüde susturma numarası yapma.

## Uzun videonun tanıtım Short'u (market-promo)
- İlk karede sonuç yan yana durur (iki fiş, $47.12 ve $16.95), sonra 2-4 saniyelik üç numara, en sonda cevabı uzun videoda kalan tek soru. Tek numarayı uzun anlatma.
- Uzun videonun setleri yeniden kullanılır, sahneler dikey kadraj için ayrıca kurulur. Örnek: `engine/stories/market-promo/` (`preview.sh`, `helper_render.sh`, `compose.py`).
- Dikeyde yan yana iki eşya ancak x=±2 içinde sığar; ekran ve fişleri Kubo'ya yaklaştır.
- 476 kare, bir makine ve 3 yardımcıyla 1 saat 50 dakikada bitti. Bu makine tek işle (`JOBS=1`) kareyi yaklaşık 20 sn'de çiziyor.

## Eklemli kukla ve süper kahraman savaşı (mosquito)
- Kullanıcı 1 Ocak 2027'de netleştirdi: karakter parçalanmasın, önceki tarzda kalsın. Bütün bölümlerde eski Kubo gövdesi kullanılır, hareketler telefon videosundaki (`scam-call`) gibi: yumuşak bükülen kol, eşyaya değen el, doğru oturuş.
- Konuşmasız aksiyon Shorts'ta üstte 2-3 kelimelik, hikâyeyle değişen bir başlık olur (`compose.py` içindeki `TITLES`). Önemli hareket yandan ve açıkta gösterilir, karakterin sırtının arkasında kalmaz.
- `engine/stories/mosquito/hero.py`: motor iskeleti yerine parça parça eklemli kukla (dirsek, diz, parmak), sivrisinek, kumaş pelerin (`Cape`), kamera ve efektler (halka, kıvılcım, tüy, ışın). Dövüş gibi geniş hareketli işlerde bunu kullan.
- Yüz her zaman klasik Roblox seti, yüz değişimi tek karede. Çizilmiş yeni mimik denendi, kullanıcı reddetti.
- Sahne içi kamera kesmesini motora bildir (`frames[i]["cut"]`, `hero.camera` yapıyor); yoksa hareket bulanıklığı iki açıyı üst üste bindirir. Poz sıçraması da aynı kareye denk gelmeli.
- Döngü sonunun son karesini ayrıca kontrol et: pelerin son karede başa dönüp leke bırakabiliyor.
- **Yarıda kalan çizim:** `run.py` yeniden başlayınca biten kareleri siler. Önce kareleri başka klasöre taşı, `SHIM_KEEP=<klasör>` ile başlat. Arka plan işi en fazla 2 saat sürebilir; bir işe 180 kareden fazla verme (yaklaşık 33 sn/kare).
- Müzik: `mqscore.py` nota listesi → MIDI → fluidsynth (FluidR3). Özgün, telif derdi yok.

## Tarayıcıda çizim
- `engine/web3d/` (three.js) kare başına yaklaşık 12 sn, Blender 33 sn. Kullanıcı 1 Ocak 2027'de görüntüyü yeterli buldu: basit ve kısa bölümlerde son çizim, her bölümde hızlı taslak (360 genişlik, kare başına yaklaşık 1 sn) bununla yapılır. Yeni sette önce birkaç kare Blender ile karşılaştırılır.
- `group-photo` (10 Second Timer): `engine/stories/group-photo/draw.sh` dikey çizer (24 kare/sn). Önce bütün çekimler, sonra `stories/group-photo/compose.py shot <kareler>` son fotoğrafı makine ekranına yazar ve yalnız `full` yeniden çizilir, en son `compose.py <kareler> çıktı.mp4`.
- `run.log` satır sayısı çizimin bittiğini göstermez (son çekim sürüyor olabilir): kurgudan önce kare sayısını `shots.SPAN` ile karşılaştır.
- Kullanıcı 1 Ocak 2027: konuşmasız kısada üst yazı küçük olsun (1080 genişlikte 54 punto), sayaç kutusu da küçük. "POV: ..." kalıbını kendisi istedi.
- Son çizimden önce bütün kareleri titreme taramasından geçir ve yüksek çıkan kareleri yan yana büyütüp bak. Card Game'de kol ile bacağın kumaşı bazı karelerde karışmıştı (aktarımda düzeltildi, 1 Ocak 2027).
- `edit_lib` varsayılanı 720 genişliktir. 1080 çıktı için `stories/card-game/compose.py` gibi `E.W, E.H = 1080, 1920` ver ve yazı ölçülerini 1,5 ile çarp.

## Altyazı, levha ve 2B plan (uzun videolar, örnek: last-5000)
- **Altyazı:** `subs_time.py` (sherpa-onnx, kelime zamanı → `words.json`) → `subs.py çıktı.ass` → `ffmpeg -vf ass=çıktı.ass:fontsdir=fonts`. Yazı tipleri google/fonts'tan, lisansları `fonts/` içinde. Satırlar zamanda çakışırsa libass ikinciyi yukarı iter: önceki satır sonraki başlamadan biter.
- **Levha:** `board.py` içinde `B(çekim, an, tür, x, y, genişlik, yazılar)`; çizim ve fizik `signs.py`. Kafa takibi için önce `heads.py`. Denetim: `signsheet.py <kareler> <çıktı.jpg> <saniyeler>`.
- **2B plan:** `plans.py` sayfası, `shots.py` içindeki `COVER` ile 3B çekimin üstüne girer; 3B yeniden çizilmez.
- 2B sayfalarda y > 610 altyazıya ayrılır, önemli çizim oraya konmaz.
- Küçük düzeltmede tüm kurguyu yenileme: `compose.py <kareler> <parça.mp4> t0 t1` ile parçayı çıkar, son ffmpeg adımında `overlay` ile yerine koy.
- Levha sesleri MyInstants'tan (`fetch_sounds.sh <klasör>`, `MI` değişkeni), mp3'ler depoya girmez.

## Çekim ve kesme denetimi (uzun videolar)
- Sıra: bütün sahneler `NOMATCH=1` ile pişirilir → `T3=... python3 cutaudit.py write` → `match.json` oluşur → sahneler yeniden çizilir. Geçişli kesmeler (`compose.py` `Q`) kaydırılmaz.
- Hızlı ve yavaş çekimler dönüşümlü olsun: üç hızlı çekimden sonra bir nefes. Büyük andan hemen önce ya da sonra bir bekleyiş.
- Aynı kişinin iki ardışık çekimi en az 30 derece ya da bir tam ölçek farklı olsun, yoksa sıçrama gibi durur.
- Kamera yüksekliği gücü anlatır: güçlü olana alttan, kaybedene üstten.
- Siluet testi: karakteri siyaha boyayınca ne yaptığı anlaşılmalı; kol gövdenin önünde kaybolmasın, kafa hedefe baksın.
- Saniyede en çok 3 tam ekran parlama.
- Ses kelimesine bağlı hareketler ses metni değişince bozulur: taslaktan önce bütün `.log` dosyalarında `KeyError` aranır.

## Son çizim ve kapak (three.js)
- `last-5000/render_final.sh "<çekimler>"` boş makinede motoru, dokuları ve three.js'i kurar, 1920x1080 mp4 parçaları üretir. Yardımcılara dağıtmadan önce boş bir `HOME` ile birkaç kısa çekimde dene: elle üretilmiş doku ya da yüz klasörü eksikse orada çıkar.
- Kapak: `thumbnail.sh`. `web3d` seçenekleri: `cam=` kamera, `only=` nesne seçimi, `mask=1` maske. Böylece karakter tam kesilir, yazı arkasına girer.
