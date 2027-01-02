"""Levha önizleme: python signsheet.py <kare klasörü> <çıktı.jpg> <t1> <t2> ... (kurgu karelerini yan yana koyar)"""
import sys
import skia
import compose as C
C.FR = sys.argv[1]; T = [float(x) for x in sys.argv[3:]]; n = 4; w, h = 480, 270; S = skia.Surface(n * w, h * ((len(T) + n - 1) // n)); c = S.getCanvas()
for i, t in enumerate(T): r = skia.Rect.MakeXYWH(i % n * w, i // n * h, w, h); c.drawImageRect(C.frame(t), r, C.LIN); c.drawString("%.1f" % t, r.left() + 6, r.top() + 18, skia.Font(None, 16), skia.Paint(Color=skia.ColorWHITE))
S.makeImageSnapshot().save(sys.argv[2], skia.kJPEG, 88)
