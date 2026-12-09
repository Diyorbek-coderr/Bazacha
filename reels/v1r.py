"""KLUB pilot — refined motion: widget dashboard world + continuous camera."""
import sys, os, math, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'engine'))
from engine import *
import numpy as np, cv2, skia

HERE = os.path.dirname(os.path.abspath(__file__))
TOTAL = 24.6
INK, BLUE, BLUE_L, GREY = 0x141518, 0x2F6BFF, 0x6F9BFF, 0x8A8D96
WHITE = 0xFFFFFF

_FI = {}
def fi(name, size, skew=-0.2):
    k = (name, size)
    if k not in _FI:
        b = font(name, size); f = skia.Font(b.getTypeface(), size); f.setEdging(skia.Font.Edging.kAntiAlias)
        f.setSubpixel(True); f.setSkewX(skew); _FI[k] = f
    return _FI[k]

def fit(s, f, maxw): return min(1.0, maxw / max(1, f.measureText(s)))

# ---------------------------------------------------------------- world layout
WG = {
    'A': (0, 0, 756, 756, 1),         # hook (dark)
    'B': (792, 0, 360, 756, 0),       # o'rin almashinuvi
    'C1': (0, 792, 360, 360, 0), 'C2': (396, 792, 360, 360, 0), 'C3': (792, 792, 360, 360, 0),
    'D': (0, 1188, 1152, 560, 1),     # farq
    'E': (0, 1784, 756, 756, 0),      # kalendar
    'T': (792, 1784, 360, 360, 1),    # 18
    'K': (792, 2180, 360, 360, 0),    # soat
    'F': (0, 2576, 1152, 400, 1),     # AI Prime Club
    'G': (0, 3012, 1152, 470, 0),     # izoh CTA
}
ORDER = ['A', 'B', 'C1', 'C2', 'C3', 'D', 'E', 'T', 'K', 'F', 'G']
T_IN = {k: 0.04 + 0.055 * i for i, k in enumerate(ORDER)}

SX0, SY0 = 505, 880          # xavfsiz zona markazi (tepa 250, past 420, o'ng 140)
CAM = [  # t, cx, cy, z
    (0.00, 560, 760, .46), (0.95, 378, 378, 1.12), (3.25, 378, 378, 1.17),
    (3.78, 972, 378, 1.62), (6.70, 972, 378, 1.70),
    (7.22, 576, 972, .79), (11.70, 576, 972, .83),
    (12.12, 576, 1468, .79), (13.72, 576, 1468, .83), (14.35, 430, 1440, 1.0), (15.05, 430, 1440, 1.04),
    (15.55, 378, 2162, 1.12), (16.25, 378, 2162, 1.16), (16.70, 576, 2162, .80), (16.98, 576, 2162, .81),
    (17.42, 576, 2776, .78), (18.95, 576, 2776, .82),
    (19.42, 576, 3247, .78), (22.55, 576, 3247, .84),
    (24.05, 489, 1541, .40), (TOTAL, 489, 1541, .39),
]
def cam(t):
    v = keyframes(t, [(a, (b, c, d)) for a, b, c, d in CAM])
    rot = 1.1 * math.sin(t * .42) - .4
    return v[0], v[1], v[2], rot

# ---------------------------------------------------------------- background
_yy, _xx = np.mgrid[0:H, 0:W].astype(np.float32)
_r = np.sqrt(((_xx - W * .5) / (W * .62)) ** 2 + ((_yy - H * .46) / (H * .62)) ** 2)
_k = np.clip(_r, 0, 1.4) ** 1.6
BG = np.dstack([234 - 62 * _k, 234 - 61 * _k, 236 - 58 * _k]).clip(0, 255).astype(np.uint8)
BG_IMG = to_img(BG)

# ---------------------------------------------------------------- widget body
def lg(y0, y1, c0, c1):
    return skia.GradientShader.MakeLinear([skia.Point(0, y0), skia.Point(0, y1)], [C(c0), C(c1)])

def body(c, x, y, w, h, dark, a):
    r = 58; D = 14
    sh = P(0, 70 * a, blur=34); rr(c, x + 6, y + 40, w - 12, h - 6, r, sh)
    rr(c, x, y + 10, w, h, r, P(0, 40 * a, blur=8))
    rr(c, x, y + D, w, h, r, P(0x050507 if dark else 0xC9CACF, 255 * a))
    face = P(0, 255 * a, shader=lg(y, y + h, 0x24262B, 0x0E0F12) if dark else lg(y, y + h, 0xFFFFFF, 0xEEEEF1))
    rr(c, x, y, w, h, r, face)
    rr(c, x + 1.5, y + 1.5, w - 3, h - 3, r - 1.5, P(0xFFFFFF, (28 if dark else 200) * a, stroke=2.5))

def pop(t, t0):
    if t < t0: return 0, 0
    s = spring(t - t0, k=10, z=.62); return .72 + .28 * s, cl((t - t0) / .22)

# ---------------------------------------------------------------- small helpers
def kin(c, s, x, y, f, t, t0, col, maxw=10000, **kw):
    kinetic(c, s, x, y, f, t, t0, col, sx=fit(s, f, maxw), **kw)

def chip(c, x, y, w, h, col, a=255):
    rr(c, x, y, w, h, h / 2, P(col, a))

def sparkle(c, cx, cy, r, col, a=255):
    p = skia.Path(); p.moveTo(cx, cy - r)
    for (dx, dy) in [(1, 0), (0, 1), (-1, 0), (0, -1)]:
        pass
    p.moveTo(cx, cy - r); p.quadTo(cx, cy, cx + r, cy); p.quadTo(cx, cy, cx, cy + r); p.quadTo(cx, cy, cx - r, cy); p.quadTo(cx, cy, cx, cy - r)
    c.drawPath(p, P(col, a))

def pulse_ring(c, cx, cy, r, t, t0, col):
    p = (t - t0) / .9
    if 0 < p < 1: c.drawCircle(cx, cy, r * (1 + .6 * eout(p)), P(col, 160 * (1 - p), stroke=4))

# ---------------------------------------------------------------- widget contents (local coords)
def wA(c, t):
    word_in(c, "Bilasizmi,", 64, 150, font('Light', 58), t, 0.05, 0xA3A6AF, rise=30)
    kin(c, "Sun'iy intellekt", 64, 268, font('Bold', 86), t, 0.86, WHITE, maxw=628, stagger=.025)
    word_in(c, "sizni ishdan", 64, 360, font('Regular', 62), t, 1.70, 0xC9CCD3, rise=30)
    kin(c, "bo'shatmaydi", 60, 500, fi('Black', 124), t, 2.34, BLUE_L, maxw=640, stagger=.028, sc0=1.6, rise=80)
    # toggle: "Ishdan bo'shatish" -> o'chadi
    a = expo((t - 2.6) / .5)
    if a > .01:
        rr(c, 64, 590, 628, 104, 52, P(0x2A2C33, 255 * a))
        text(c, "Ishdan bo'shatish", 104, 656, font('Medium', 36), 0xC9CCD3, 255 * a)
        k = einout((t - 3.0) / .35)
        tr = lerp(BLUE, 0x4A4D56, k) if False else None
        col = BLUE if k < .5 else 0x4A4D56
        rr(c, 532, 612, 124, 60, 30, P(col, 255 * a))
        c.drawCircle(lerp(626, 562, k), 642, 24, P(WHITE, 255 * a))

def wB(c, t):
    word_in(c, "Sizning o'rningiz", 36, 82, font('Medium', 36), t, 3.42, GREY, rise=20, sx=fit("Sizning o'rningiz", font('Medium', 36), 290))
    a = expo((t - 3.45) / .4)
    if a > .01: rr(c, 30, 116, 300, 420, 40, P(0xE6E7EB, 255 * a))
    c.save(); c.clipRect(skia.Rect.MakeXYWH(30, 116, 300, 420))
    # "Siz" kartasi
    k_out = einout((t - 4.75) / .55)
    s1, a1 = pop(t, 3.55)
    if a1 > 0 and k_out < 1:
        y = 150 - 440 * k_out
        c.save(); c.translate(180, y + 175); c.scale(s1, s1); c.translate(-180, -(y + 175))
        rr(c, 50, y, 260, 350, 34, P(WHITE, 255 * a1 * (1 - k_out)))
        c.drawCircle(180, y + 120, 66, P(0xC9CACF, 255 * a1 * (1 - k_out)))
        c.drawCircle(180, y + 100, 26, P(0xF2F2F4, 255 * a1 * (1 - k_out)))
        c.drawCircle(180, y + 166, 42, P(0xF2F2F4, 255 * a1 * (1 - k_out)))
        text(c, "Siz", 180, y + 290, font('Bold', 60), INK, 255 * a1 * (1 - k_out), 'c')
        c.restore()
    if t > 4.72:
        y = 150 + 440 * (1 - expo((t - 4.72) / .7))
        rr(c, 50, y, 260, 350, 34, P(INK))
        c.drawCircle(180, y + 112, 62, P(BLUE)); sparkle(c, 180, y + 112, 34, WHITE)
        pulse_ring(c, 180, y + 112, 62, t, 5.6, BLUE_L)
        word_in(c, "sun'iy intellektni", 180 - 115, y + 236, font('Medium', 30), t, 4.80, 0xA3A6AF, rise=14)
        word_in(c, "ishlata oladigan", 65, y + 280, font('Bold', 34), t, 4.95, WHITE, rise=14, sx=fit("ishlata oladigan", font('Bold', 34), 230))
        word_in(c, "odam", 65, y + 322, font('Bold', 34), t, 5.55, BLUE_L, rise=14)
    c.restore()
    kin(c, "egallaydi", 36, 660, fi('Black', 70), t, 6.0, INK, maxw=290, stagger=.03, sc0=1.5)
    a = expo((t - 6.5) / .4)
    if a > .01:
        c.drawCircle(306, 700, 22 * (0.6 + .4 * a), P(BLUE, 255 * a))
        pt = skia.Path(); pt.moveTo(296, 701); pt.lineTo(304, 709); pt.lineTo(317, 692)
        c.drawPath(pt, P(WHITE, 255 * a, stroke=5))

def icon_pen(c, k):
    pth = skia.Path(); pth.moveTo(50, 140); pth.cubicTo(80, 40, 140, 160, 170, 60)
    m = skia.PathMeasure(pth, False); seg = skia.Path(); m.getSegment(0, m.getLength() * k, seg, True)
    c.drawPath(seg, P(INK, 255, stroke=7))
    c.drawLine(80, 40 + 30, 50, 140, P(BLUE, 160 * k, stroke=2)); c.drawLine(140, 160 - 30, 170, 60, P(BLUE, 160 * k, stroke=2))
    for (x, y, col) in [(50, 140, WHITE), (170, 60, WHITE), (80, 70, BLUE), (140, 130, BLUE)]:
        if k > .05:
            rr(c, x - 10, y - 10, 20, 20, 4, P(col, 255 * min(1, k * 2))); rr(c, x - 10, y - 10, 20, 20, 4, P(BLUE, 255 * min(1, k * 2), stroke=3))

def icon_clips(c, k):
    rr(c, 40, 54, 150, 100, 18, P(0xF0F0F3))
    for j, (x, w, col) in enumerate([(52, 60, BLUE), (118, 60, INK), (52, 40, 0xC9CACF)]):
        e = expo((k * 1.4 - j * .2))
        rr(c, x, 70 + 26 * (j // 2) + (j == 1) * 0, w * e, 18, 9, P(col))
    rr(c, 52, 122, 126 * expo(k), 18, 9, P(BLUE_L))
    x = 52 + 126 * soft(k); c.drawLine(x, 60, x, 148, P(0xE0263A, 255, stroke=3))

def icon_chart(c, k):
    for j, hgt in enumerate([40, 64, 52, 96]):
        e = expo(k * 1.6 - j * .18); rr(c, 48 + j * 36, 150 - hgt * e, 24, hgt * e, 7, P(BLUE if j == 3 else INK))
    pth = skia.Path(); pth.moveTo(50, 110); pth.lineTo(98, 86); pth.lineTo(134, 98); pth.lineTo(186, 46)
    m = skia.PathMeasure(pth, False); seg = skia.Path(); m.getSegment(0, m.getLength() * soft(k), seg, True)
    c.drawPath(seg, P(BLUE, 255, stroke=5))

def wC(c, t, idx):
    t0 = [7.36, 8.36, 9.28][idx]; name = ["Dizayner", "Montajchi", "Marketolog"][idx]
    k = cl((t - t0 + .1) / .9)
    if t > t0 - .1:
        c.save(); [icon_pen, icon_clips, icon_chart][idx](c, k); c.restore()
    f = font('Bold', 56); kin(c, name, 40, 248, f, t, t0, INK, maxw=285, stagger=.02, sc0=1.3)
    # bir xil vosita: hammasida bir xil chip
    s, a = pop(t, 10.44 + .07 * idx)
    if a > 0:
        c.save(); c.translate(105, 302); c.scale(s, s); c.translate(-105, -302)
        glow = .5 + .5 * math.sin((t - 11.0) * 6) if t > 11.0 else 0
        if t > 11.0: rr(c, 36, 274, 150, 56, 28, P(BLUE_L, 120 * glow * a, blur=10))
        chip(c, 36, 274, 150, 56, BLUE, 255 * a); sparkle(c, 70, 302, 14, WHITE, 255 * a)
        text(c, "AI", 92, 315, font('Bold', 34), WHITE, 255 * a)
        c.restore()

def wD(c, t):
    word_in(c, "Farq", 70, 200, font('Light', 128), t, 11.90, 0xC9CCD3, rise=40)
    kin(c, "bitta", 70 + font('Light', 128).measureText("Farq ") , 200, fi('Black', 150), t, 12.22, BLUE_L, stagger=.03, sc0=1.6)
    word_in(c, "kim ularni", 72, 318, font('Regular', 60), t, 13.14, 0xA3A6AF, rise=26)
    kin(c, "chuqurroq", 64, 470, fi('Black', 156), t, 13.82, WHITE, maxw=780, stagger=.03, sc0=1.6, rise=80)
    word_in(c, "biladi", 72, 530, font('Light', 0) if False else font('Light', 56), t, 14.38, 0xA3A6AF, rise=20)
    # chuqurlik o'lchagich: 6 qatlam
    a = expo((t - 12.4) / .5)
    if a > .01:
        rr(c, 900, 70, 196, 430, 36, P(0x2A2C33, 255 * a))
        for j in range(6):
            kk = expo((t - 13.84 - j * .11) / .35)
            y = 96 + j * 66
            rr(c, 922, y, 152, 48, 14, P(0x3A3D45, 255 * a))
            if kk > 0: rr(c, 922, y, 152 * kk, 48, 14, P(BLUE if j < 5 else BLUE_L, 255 * a))
        if t > 14.5: text(c, "100%", 998, 548, font('Bold', 40), WHITE, 255 * expo((t - 14.5) / .4), 'c')

DOW = ["Du", "Se", "Ch", "Pa", "Ju", "Sh", "Ya"]
def wE(c, t):
    word_in(c, "Dekabr", 56, 112, font('Bold', 66), t, 15.12, INK, rise=24)
    word_in(c, "2026", 56 + font('Bold', 66).measureText("Dekabr "), 112, font('Light', 66), t, 15.25, GREY, rise=24)
    a = expo((t - 15.2) / .5)
    for j, d in enumerate(DOW):
        text(c, d, 92 + j * 96, 200, font('Medium', 28), GREY, 255 * a, 'c')
    # 1-dekabr 2026 seshanba -> ustun 1
    for day in range(1, 32):
        pos = day + 0; col_ = pos % 7; row = pos // 7
        x = 92 + col_ * 96; y = 262 + row * 92
        e = expo((t - 15.3 - day * .022) / .4)
        if e <= .01: continue
        if day < 18:
            dk = expo((t - 15.72 - day * .03) / .3)
            c.drawCircle(x, y, 34 * e, P(0xE6E7EB, 255 * e))
            if dk > 0: c.drawCircle(x, y, 34 * dk, P(0xD4D5DA, 255 * e))
            text(c, str(day), x, y + 11, font('Medium', 30), 0x5A5D66, 255 * e, 'c')
        elif day == 18:
            s, a2 = pop(t, 15.92)
            if a2 > 0:
                c.drawCircle(x, y, 42 * s, P(BLUE, 255 * a2)); pulse_ring(c, x, y, 42, t, 16.0, BLUE); pulse_ring(c, x, y, 42, t, 16.45, BLUE)
                text(c, "18", x, y + 12, font('Bold', 34), WHITE, 255 * a2, 'c')
            else:
                text(c, "18", x, y + 11, font('Medium', 30), INK, 255 * e, 'c')
        else:
            text(c, str(day), x, y + 11, font('Medium', 30), INK, 255 * e, 'c')

def wT(c, t):
    kin(c, "18", 180, 230, font('Black', 210), t, 16.40, WHITE, al='c', stagger=.05, sc0=1.5)
    word_in(c, "dekabr", 180 - font('Medium', 48).measureText("dekabr") / 2, 300, font('Medium', 48), t, 16.55, BLUE_L, rise=20)

def wK(c, t):
    cx, cy, R = 180, 180, 140
    c.drawCircle(cx, cy, R, P(0xF4F4F6)); c.drawCircle(cx, cy, R, P(0xDCDDE1, 255, stroke=3))
    for j in range(12):
        an = j * math.pi / 6; r0 = 116 if j % 3 else 104
        c.drawLine(cx + r0 * math.sin(an), cy - r0 * math.cos(an), cx + 128 * math.sin(an), cy - 128 * math.cos(an), P(INK, 255, stroke=4 if j % 3 == 0 else 2))
    hm = 10 + t / 60 * 2; mm = 8 + t * .9; ss = t * 6
    for ang, L, wdt, col in [(hm / 12 * 360, 64, 9, INK), (mm / 60 * 360, 100, 6, INK), (ss * 6, 112, 2.5, 0xE0263A)]:
        an = math.radians(ang); c.drawLine(cx, cy, cx + L * math.sin(an), cy - L * math.cos(an), P(col, 255, stroke=wdt))
    c.drawCircle(cx, cy, 8, P(0xE0263A))

def wF(c, t):
    kin(c, "AI Prime", 60, 140, font('Bold', 92), t, 17.10, WHITE, stagger=.03)
    word_in(c, "Club", 60 + font('Bold', 92).measureText("AI Prime "), 140, font('Serif', 100), t, 17.80, BLUE_L, rise=30)
    # chip
    a = expo((t - 16.9) / .5)
    if a > .01:
        rr(c, 820, 62, 272, 74, 37, P(0x2A2C33, 255 * a))
        c.drawCircle(860, 99, 10, P(BLUE if t < 18.9 else 0x34C759, 255 * a))
        text(c, "18-dekabr" if t < 18.9 else "Ochiq", 884, 112, font('SemiBold', 36), WHITE, 255 * a)
    k = einout((t - 17.9) / 1.05)
    if t > 17.6:
        n = int(round(100 * k)); fa = expo((t - 17.6) / .3)
        f = font('Black', 120); w = text(c, str(n), 60, 296, f, WHITE, 255 * fa)
        text(c, "%", 66 + w, 296, font('Light', 60), 0xA3A6AF, 255 * fa)
        text(c, "a'zolik ochilmoqda" if k < 1 else "a'zolik ochildi", 1092, 296, font('Medium', 36), 0xA3A6AF, 255 * fa, 'r')
    rr(c, 60, 326, 1032, 26, 13, P(0x2A2C33, 255 * a))
    if t > 17.9:
        rr(c, 60, 326, max(26, 1032 * k), 26, 13, P(BLUE))
        if k < 1: rr(c, 60 + 1032 * k - 60, 322, 60, 34, 17, P(BLUE_L, 140, blur=10))

def wG(c, t):
    a0 = expo((t - 19.05) / .45)
    if a0 > .01:
        c.drawCircle(96, 96, 36, P(INK, 255 * a0)); sparkle(c, 96, 96, 18, BLUE_L, 255 * a0)
        text(c, "Izoh qoldiring", 152, 110, font('SemiBold', 44), INK, 255 * a0)
    word_in(c, "qiziq bo'lsa", 1092 - font('Medium', 36).measureText("qiziq bo'lsa"), 108, font('Medium', 36), t, 19.15, GREY, rise=14)
    # input
    if a0 > .01:
        foc = expo((t - 19.75) / .35)
        rr(c, 52, 168, 1048, 144, 72, P(0xEEEFF2, 255 * a0))
        rr(c, 52, 168, 1048, 144, 72, P(BLUE, 255 * a0 * foc, stroke=4))
        if t < 20.2: text(c, "Izoh yozing...", 110, 256, font('Regular', 44), 0xA3A6AF, 255 * a0 * (1 - expo((t - 20.0) / .2)))
    s = "KLUB"; x = 110
    for j, ch in enumerate(s):
        tj = 20.24 + j * .07
        if t < tj: break
        sc, al = pop(t, tj); f = font('Black', 84); w = f.measureText(ch)
        c.save(); c.translate(x + w / 2, 272); c.scale(sc, sc); c.drawString(ch, -w / 2, 0, f, P(INK, 255 * al)); c.restore(); x += w
    if 20.0 < t < 21.0 and int(t * 4) % 2 == 0:
        rr(c, x + 8, 206, 6, 82, 3, P(BLUE))
    # send button
    if a0 > .01:
        pr = 1 - .14 * math.sin(math.pi * cl((t - 20.62) / .22))
        act = expo((t - 20.3) / .3)
        c.save(); c.translate(1028, 240); c.scale(pr, pr)
        c.drawCircle(0, 0, 50, P(lerp_col(0xC9CACF, BLUE, act), 255 * a0))
        ar = skia.Path(); ar.moveTo(-14, -20); ar.lineTo(18, 0); ar.lineTo(-14, 20); ar.lineTo(-6, 0); ar.close()
        c.drawPath(ar, P(WHITE, 255 * a0)); c.restore()
    # yuborildi -> javob
    if t > 21.25:
        e = expo((t - 21.25) / .5)
        c.save(); c.translate(0, 26 * (1 - e))
        c.drawCircle(84, 392, 22, P(BLUE, 255 * e))
        pt = skia.Path(); pt.moveTo(74, 393); pt.lineTo(82, 401); pt.lineTo(95, 384); c.drawPath(pt, P(WHITE, 255 * e, stroke=5))
        c.restore()
        line_tokens(c, [("hammasini", font('SemiBold', 44), INK, 21.32), ("tushuntirib", font('SemiBold', 44), INK, 21.76),
                        ("beraman", font('SemiBold', 44), BLUE, 22.16)], 124, 408, t, maxw=950)

def lerp_col(a, b, k):
    return (int(lerp(a >> 16 & 255, b >> 16 & 255, k)) << 16) | (int(lerp(a >> 8 & 255, b >> 8 & 255, k)) << 8) | int(lerp(a & 255, b & 255, k))

CONTENT = {'A': wA, 'B': wB, 'C1': lambda c, t: wC(c, t, 0), 'C2': lambda c, t: wC(c, t, 1), 'C3': lambda c, t: wC(c, t, 2),
           'D': wD, 'E': wE, 'T': wT, 'K': wK, 'F': wF, 'G': wG}

# ---------------------------------------------------------------- frame
def draw(t):
    s = skia.Surface(W, H); c = s.getCanvas(); c.drawImage(BG_IMG, 0, 0)
    cx, cy, z, rot = cam(t)
    c.save(); c.translate(SX0, SY0); c.rotate(rot); c.scale(z, z); c.translate(-cx, -cy)
    inv_l, inv_t = cx - (SX0 + 200) / z, cy - (SY0 + 300) / z
    inv_r, inv_b = cx + (W - SX0 + 200) / z, cy + (H - SY0 + 300) / z
    for k in ORDER:
        x, y, w, h, dark = WG[k]
        if x > inv_r or x + w < inv_l or y > inv_b or y + h < inv_t: continue
        sc, a = pop(t, T_IN[k])
        if a <= 0: continue
        c.save(); c.translate(x + w / 2, y + h / 2); c.scale(sc, sc); c.translate(-w / 2, -h / 2)
        body(c, 0, 0, w, h, dark, a)
        c.save(); c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeWH(w, h), 58, 58), True)
        CONTENT[k](c, t)
        c.restore(); c.restore()
    c.restore()
    return snap(s)

def render(i):
    t = i / FPS
    fr = draw(t)
    # kamera tezligiga qarab motion blur
    a, b = cam(max(0, t - 1 / FPS)), cam(t)
    vx = (b[0] - a[0]) * b[2]; vy = (b[1] - a[1]) * b[2]; vz = abs(math.log(b[2] / a[2])) * 900
    sp = math.hypot(vx, vy) + vz
    if sp > 6:
        L = int(min(70, sp * .55)) | 1
        if vz > math.hypot(vx, vy):
            fr = cv2.addWeighted(fr, .6, cv2.GaussianBlur(fr, (0, 0), L / 6), .4, 0)
        else:
            k = np.zeros((L, L), np.float32); ang = math.atan2(vy, vx)
            cv2.line(k, (int(L / 2 - math.cos(ang) * L / 2), int(L / 2 - math.sin(ang) * L / 2)),
                     (int(L / 2 + math.cos(ang) * L / 2), int(L / 2 + math.sin(ang) * L / 2)), 1, 1)
            k /= k.sum(); fr = cv2.filter2D(fr, -1, k)
    return grain(fr, i, 3.0)

if __name__ == '__main__':
    import sys
    mode = sys.argv[1]
    if mode == 'prev':
        ts = [float(x) for x in sys.argv[2].split(',')]
        preview(render, ts, os.path.join(HERE, sys.argv[3]), cols=6)
    elif mode == 'part':
        a, b = int(sys.argv[2]), int(sys.argv[3])
        render_range(render, a, b, os.path.join(HERE, 'parts', f'p{a:04d}.mp4'))
