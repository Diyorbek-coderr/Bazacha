import math
"""7-video REELS, A stil: dashboard vidjetlar"""
from dash import *
TOTAL = 37.2
WG = {
    'A': (0, 0, 756, 756, 1), 'B': (792, 0, 360, 756, 0),
    'S1': (0, 792, 558, 380, 0), 'S2': (594, 792, 558, 380, 1),
    'S3': (0, 1208, 558, 380, 1), 'S4': (594, 1208, 558, 380, 0),
    'S5': (0, 1624, 558, 380, 0), 'S6': (594, 1624, 558, 380, 1),
    'R': (0, 2040, 1152, 420, 1), 'G': (0, 2496, 1152, 470, 0),
}
ORDER = ['A', 'B', 'S1', 'S2', 'S3', 'S4', 'S5', 'S6', 'R', 'G']
def sc_(k): x, y, w, h, _ = WG[k]; return x + w / 2, y + h / 2
CAM = [(0.00, 560, 600, .48), (0.85, 378, 378, 1.12), (5.55, 378, 378, 1.17),
       (5.95, 972, 378, 1.62), (7.85, 972, 378, 1.70)]
for k, t0, t1 in [('S1', 8.15, 12.0), ('S2', 12.4, 14.8), ('S3', 15.15, 18.65), ('S4', 19.0, 23.6), ('S5', 23.95, 26.1), ('S6', 26.4, 29.5)]:
    x, y = sc_(k); CAM += [(t0, x, y, 1.42), (t1, x, y, 1.48)]
CAM += [(29.85, 576, 2250, .8), (32.5, 576, 2250, .84), (32.9, 576, 2731, .78), (35.6, 576, 2731, .82),
        (36.0, 489, 1450, .37), (TOTAL, 489, 1450, .36)]

def head(c, n, title, t, tn, tt, dark):
    s, a = pop(t, tn)
    if a > 0:
        c.save(); c.translate(70, 76); c.scale(s, s); c.drawCircle(0, 0, 36, P(BLUE, 255 * a))
        text(c, str(n), 0, 15, font('Black', 42), WHITE, 255 * a, 'c'); c.restore()
    kin(c, title, 124, 96, font('Black', 54), t, tt, WHITE if dark else INK, maxw=400, stagger=.025, sc0=1.4)

def phone(c, x, y, w, h, a, k=0):
    rr(c, x, y, w, h, 22, P(0x2A2C33, 255 * a)); rr(c, x + 8, y + 8, w - 16, h - 16, 16, P(lerp_col(0x3A3D45, BLUE, k), 255 * a))
    pt = skia.Path(); cx, cy = x + w / 2, y + h / 2; pt.moveTo(cx - 12, cy - 18); pt.lineTo(cx + 18, cy); pt.lineTo(cx - 12, cy + 18); pt.close(); c.drawPath(pt, P(WHITE, 255 * a))

def wA(c, t):
    word_in(c, "Hamma", 60, 130, font('Light', 58), t, 0.08, 0xA3A6AF, rise=26)
    word_in(c, "sun'iy intellekt bilan", 60, 200, font('Regular', 46), t, 0.40, 0xC9CCD3, rise=22)
    kin(c, "animatsion", 56, 330, fi('Black', 112), t, 1.48, BLUE_L, maxw=640, stagger=.028, sc0=1.6, rise=70)
    kin(c, "reels", 56, 450, fi('Black', 112), t, 2.18, WHITE, maxw=640, stagger=.03, sc0=1.6, rise=70)
    for j in range(4):
        s, a = pop(t, 2.5 + j * .12)
        if a <= 0: continue
        x = 60 + j * 162; c.save(); c.translate(x + 66, 600); c.scale(s, s); c.translate(-(x + 66), -600)
        phone(c, x, 500, 132, 210, a, .3 + .7 * (j == 1)); c.restore()

def wB(c, t):
    word_in(c, "lekin", 36, 90, font('Light', 46), t, 3.12, GREY, rise=20)
    kin(c, "hech kim", 32, 180, fi('Black', 64), t, 3.48, INK, maxw=300, stagger=.03, sc0=1.5)
    word_in(c, "ko'rsatmayapti", 36, 236, font('Medium', 36), t, 4.77, GREY, rise=16, sx=fit("ko'rsatmayapti", font('Medium', 36), 290))
    s, a = pop(t, 4.0)
    if a > 0:
        c.save(); c.translate(180, 340); c.scale(s, s); c.drawCircle(0, 0, 52, P(0xF0F1F4, 255 * a))
        text(c, "?", 0, 24, font('Black', 70), GREY, 255 * a, 'c'); c.restore()
    word_in(c, "Men ko'rsataman", 36, 470, font('SemiBold', 36), t, 5.92, BLUE, rise=16, sx=fit("Men ko'rsataman", font('SemiBold', 36), 290))
    kin(c, "6", 30, 650, font('Black', 200), t, 6.94, INK, stagger=0, sc0=1.8)
    word_in(c, "qadam", 170, 650, font('Bold', 56), t, 7.33, BLUE, rise=20)
    for j in range(6):
        a = expo((t - 7.4 - j * .06) / .3)
        if a > .01: c.drawCircle(52 + j * 46, 710, 14, P(BLUE if j == 0 else 0xD5D7DC, 255 * a))

def s1(c, t):
    head(c, 1, "Kompyuter ilovasi", t, 8.06, 8.9, False)
    s, a = pop(t, 9.4)
    if a > 0:  # noutbuk
        c.save(); c.translate(180, 225); c.scale(s, s)
        rr(c, -130, -86, 260, 160, 14, P(INK, 255 * a)); rr(c, -116, -72, 232, 132, 8, P(0x2A2C33, 255 * a))
        appicon(c, 'claude', 0, -6, 92, a); rr(c, -160, 76, 320, 16, 8, P(0x5A5D66, 255 * a)); c.restore()
        check(c, 300, 145, 26, expo((t - 10.47) / .3))
        word_in(c, "yuklab oling", 70, 360, font('SemiBold', 36), t, 10.47, BLUE, rise=14)
    a = expo((t - 10.9) / .4)
    if a > .01:  # brauzer
        rr(c, 350, 190, 170, 120, 14, P(0xF0F1F4, 255 * a)); rr(c, 350, 190, 170, 26, 14, P(0xD5D7DC, 255 * a))
        for k in range(3): c.drawCircle(368 + k * 16, 203, 5, P(GREY, 255 * a))
        text(c, "brauzer", 435, 272, font('Medium', 26), GREY, 255 * a, 'c')
        k = expo((t - 11.62) / .3)
        if k > 0: cross(c, 510, 196, 22, k)

def s2(c, t):
    head(c, 2, "Papka oching", t, 12.38, 13.16, True)
    s, a = pop(t, 13.7)
    if a > 0:
        c.save(); c.translate(279, 250); c.scale(s, s)
        rr(c, -150, -92, 120, 46, 14, P(BLUE, 255 * a)); rr(c, -150, -70, 300, 170, 20, P(BLUE, 255 * a))
        nm = "AI Video"; n = int(max(0, t - 14.1) * 18)
        rr(c, -110, 30, 220, 48, 12, P(WHITE, 255 * a)); text(c, nm[:n], 0, 64, font('SemiBold', 30), INK, 255 * a, 'c')
        c.restore()

def s3(c, t):
    head(c, 3, "Lokal + papka", t, 15.06, 15.82, True)
    a = expo((t - 15.9) / .4)
    if a > .01:
        rr(c, 40, 140, 478, 210, 24, P(0x2A2C33, 255 * a))
        text(c, "Yangi chat", 70, 186, font('SemiBold', 30), WHITE, 255 * a)
        for j, nm in enumerate(["Bulut", "Lokal"]):
            on = expo((t - 16.52) / .3) if j == 1 else 0
            x = 70 + j * 200; rr(c, x, 210, 180, 60, 30, P(lerp_col(0x3A3D45, BLUE, on), 255 * a))
            text(c, nm, x + 90, 251, font('SemiBold', 30), WHITE, 255 * a, 'c')
        k = expo((t - 17.72) / .4)
        if k > 0:
            rr(c, 70, 290, 300, 44, 12, P(BLUE_L, 60 * k)); rr(c, 84, 300, 30, 24, 5, P(BLUE_L, 255 * k))
            text(c, "AI Video", 126, 322, font('Medium', 28), WHITE, 255 * k)
            check(c, 400, 312, 18, expo((t - 18.21) / .3))

def s4(c, t):
    head(c, 4, "Sozlamani tekshir", t, 18.92, 19.64, False)
    a = expo((t - 20.0) / .4)
    if a > .01:
        rr(c, 40, 140, 478, 210, 24, P(INK, 255 * a))
        for j, (nm, tt) in enumerate([("Node.js", 21.9), ("ffmpeg", 22.4), ("Ovoz kaliti", 22.9)]):
            y = 192 + j * 58; k = expo((t - tt) / .3)
            text(c, nm, 120, y + 10, font('Medium', 32), WHITE, 255 * a)
            if k > 0: check(c, 86, y, 18, k)
            else: c.drawCircle(86, y, 16, P(0x5A5D66, 255 * a, stroke=3))
        pr = cl((t - 21.6) / 1.7)
        rr(c, 300, 180, 190, 12, 6, P(0x3A3D45, 255 * a)); rr(c, 300, 180, 190 * pr, 12, 6, P(BLUE_L, 255 * a))
        text(c, f"{int(pr * 100)}%", 490, 230, font('Bold', 32), BLUE_L, 255 * a, 'r')
        a2 = expo((t - 22.81) / .4)
        if a2 > .01: text(c, "o'zi o'rnatadi", 496, 318, font('SemiBold', 26), BLUE_L, 255 * a2, 'r')

def s5(c, t):
    head(c, 5, "Mavzuni yozing", t, 23.9, 24.74, False)
    a = expo((t - 24.6) / .4)
    if a > .01:
        rr(c, 40, 160, 478, 110, 55, P(0xF0F1F4, 255 * a)); rr(c, 40, 160, 478, 110, 55, P(BLUE, 255 * a, stroke=3))
        s = "Samolyot ovqati nega bemaza?"; n = int(max(0, t - 24.9) * 24); f = font('Medium', 30)
        sx = fit(s, f, 360); text(c, s[:n], 80, 226, f, INK, 255 * a, sx=sx)
        c.drawCircle(470, 215, 32, P(BLUE, 255 * a))
        ar = skia.Path(); ar.moveTo(460, 200); ar.lineTo(484, 215); ar.lineTo(460, 230); ar.close(); c.drawPath(ar, P(WHITE, 255 * a))
        word_in(c, "3-6 ta so'z yetadi", 60, 330, font('SemiBold', 30), t, 25.58, GREY, rise=12)

def s6(c, t):
    head(c, 6, "Fikr bildiring", t, 26.32, 27.1, True)
    a = expo((t - 27.3) / .4)
    if a > .01:
        rr(c, 140, 140, 378, 80, 26, P(BLUE, 255 * a)); text(c, "matn kattaroq bo'lsin", 168, 192, font('Medium', 30), WHITE, 255 * a, sx=fit("matn kattaroq bo'lsin", font('Medium', 30), 330))
    a = expo((t - 28.9) / .4)
    if a > .01:
        rr(c, 40, 240, 340, 80, 26, P(0x2A2C33, 255 * a)); check(c, 84, 280, 20, a)
        text(c, "tuzatildi", 120, 292, font('SemiBold', 32), WHITE, 255 * a)

def wR(c, t):
    word_in(c, "Aytgancha,", 60, 120, font('Light', 58), t, 29.72, 0xA3A6AF, rise=24)
    word_in(c, "bu videoning o'zi ham", 60, 210, font('Regular', 62), t, 30.68, 0xC9CCD3, rise=24)
    kin(c, "shunday qilingan", 56, 340, fi('Black', 104), t, 31.78, BLUE_L, maxw=900, stagger=.026, sc0=1.6, rise=70)
    a = expo((t - 30.0) / .4)
    if a > .01:
        rr(c, 880, 70, 214, 64, 32, P(0x2A2C33, 255 * a))
        if int(t * 2) % 2 == 0: c.drawCircle(914, 102, 11, P(RED, 255 * a))
        text(c, "kod bilan", 936, 114, font('SemiBold', 30), WHITE, 255 * a)

def wG(c, t):
    comment(c, t, "REELS", 32.84, 34.17, 34.85, 35.15, [("to'liq", INK, 35.2), ("yo'riqnomani", BLUE, 35.3), ("yuboraman", INK, 35.4)], "yo'riqnoma kerakmi?")

CONTENT = {'A': wA, 'B': wB, 'S1': s1, 'S2': s2, 'S3': s3, 'S4': s4, 'S5': s5, 'S6': s6, 'R': wR, 'G': wG}
render = make(WG, ORDER, CAM, CONTENT)
if __name__ == '__main__': main(render, '7a')
