"""5-video OVOZ: hech kim ovoz bermagan"""
from dash import *
TOTAL = 21.0
VE = voice_env(os.path.join(HERE, 'aud/e5.mp3'))
def ve(t, d=0):
    i = int(INV(t - d) * FPS); return float(VE[i]) if 0 <= i < len(VE) else 0.0

WG = {
    'A': (0, 0, 756, 756, 1), 'B': (792, 0, 360, 756, 0),
    'C': (0, 792, 1152, 460, 0), 'D': (0, 1288, 1152, 460, 1),
    'E': (0, 1784, 1152, 460, 0), 'G': (0, 2280, 1152, 470, 0),
}
ORDER = ['A', 'B', 'C', 'D', 'E', 'G']
CAM = [
    (0.00, 560, 600, .48), (0.95, 378, 378, 1.12), (3.55, 378, 378, 1.17),
    (4.10, 972, 378, 1.62), (6.05, 972, 378, 1.70),
    (6.50, 576, 1022, .79), (10.30, 576, 1022, .83),
    (10.75, 576, 1518, .79), (14.00, 576, 1518, .83),
    (14.45, 576, 2014, .79), (18.10, 576, 2014, .83),
    (18.55, 576, 2515, .78), (19.70, 576, 2515, .82),
    (20.75, 489, 1175, .43), (TOTAL, 489, 1175, .42),
]

def mic(c, x, y, s, col, a):
    c.save(); c.translate(x, y); c.scale(s, s)
    rr(c, -26, -70, 52, 92, 26, P(col, 255 * a))
    pth = skia.Path(); pth.addArc(skia.Rect.MakeLTRB(-44, -40, 44, 44), 0, 180); c.drawPath(pth, P(col, 255 * a, stroke=8))
    c.drawLine(0, 44, 0, 70, P(col, 255 * a, stroke=8)); c.drawLine(-26, 72, 26, 72, P(col, 255 * a, stroke=8))
    c.restore()

def wA(c, t):
    word_in(c, "Bir narsani aytaymi?", 60, 130, font('Light', 58), t, 0.30, 0xA3A6AF, rise=26)
    word_in(c, "Bu videoda", 60, 236, font('Regular', 62), t, 1.58, 0xC9CCD3, rise=26)
    kin(c, "hech kim", 56, 390, fi('Black', 150), t, 2.33, BLUE_L, maxw=650, stagger=.035, sc0=1.6, rise=80)
    word_in(c, "ovoz bermagan", 62, 476, font('Bold', 62), t, 2.71, WHITE, rise=24)
    a = expo((t - .5) / .5)
    if a > .01:
        rr(c, 60, 548, 636, 150, 40, P(0x2A2C33, 255 * a))
        mic(c, 140, 628, .62, 0xC9CCD3, a)
        k = expo((t - 3.1) / .4)
        if k > 0: c.drawLine(104, 576, 104 + 76 * k, 576 + 100 * k, P(RED, 255, stroke=8))
        text(c, "Studiya: yo'q", 216, 642, font('SemiBold', 44), WHITE, 255 * a)

def wB(c, t):
    word_in(c, "Hozir eshitayotganingiz", 36, 82, font('Medium', 32), t, 4.14, GREY, rise=18, sx=fit("Hozir eshitayotganingiz", font('Medium', 32), 290))
    s, a = pop(t, 4.3)
    if a > 0:
        c.save(); c.translate(180, 250); c.scale(s, s)
        c.drawCircle(0, 0, 96, P(BLUE, 255 * a)); sparkle(c, 0, 0, 50, WHITE, 255 * a)
        e = ve(t)
        c.drawCircle(0, 0, 96 + 24 * e, P(BLUE_L, 140 * a * e, stroke=5)); c.restore()
    # jonli to'lqin (haqiqiy ovozdan)
    a = expo((t - 4.4) / .4)
    if a > .01:
        rr(c, 30, 400, 300, 150, 30, P(INK, 255 * a))
        for j in range(16):
            e = ve(t, j * .035); hgt = 8 + 100 * e * (.6 + .4 * math.sin(j * 1.3))
            rr(c, 52 + j * 16.5, 475 - hgt / 2, 9, hgt, 4.5, P(BLUE_L, 255 * a))
    kin(c, "sun'iy", 36, 640, fi('Black', 66), t, 5.26, INK, maxw=290, stagger=.03, sc0=1.5)
    kin(c, "intellekt", 36, 712, fi('Black', 66), t, 5.55, BLUE, maxw=290, stagger=.03, sc0=1.5)

def wC(c, t):
    # Matn -> Ovoz
    a = expo((t - 6.2) / .4)
    if a > .01:
        rr(c, 56, 60, 420, 250, 30, P(0xF0F1F4, 255 * a))
        text(c, "Matn", 88, 116, font('Bold', 40), INK, 255 * a)
        s = "Bir narsani aytaymi? Bu videoda hech kim..."
        n = int(max(0, t - 6.5) * 30); f = font('Regular', 30); words = s[:n]
        lines = ["Bir narsani aytaymi?", "Bu videoda hech", "kim ovoz bermagan"]; tot = 0
        for j, L in enumerate(lines):
            k = max(0, min(len(L), n - tot)); tot += len(L)
            if k: text(c, L[:k], 88, 172 + j * 42, f, 0x5A5D66, 255 * a)
        word_in(c, "men yozdim", 88, 290, font('SemiBold', 28), t, 6.78, BLUE, rise=10)
    # strelka
    k = einout((t - 7.35) / .5)
    if k > 0:
        c.drawLine(500, 185, 500 + 120 * k, 185, P(BLUE, 255, stroke=8))
        if k > .9:
            ar = skia.Path(); ar.moveTo(616, 166); ar.lineTo(646, 185); ar.lineTo(616, 204); ar.close(); c.drawPath(ar, P(BLUE))
    s2, a2 = pop(t, 7.86)
    if a2 > 0:
        c.save(); c.translate(870, 185); c.scale(s2, s2); c.translate(-870, -185)
        rr(c, 668, 60, 428, 250, 30, P(INK, 255 * a2))
        text(c, "Ovoz", 700, 116, font('Bold', 40), WHITE, 255 * a2); sparkle(c, 1050, 102, 16, BLUE_L, 255 * a2)
        for j in range(20):
            e = ve(t, j * .03); hgt = 10 + 80 * e * (.6 + .4 * math.sin(j * 1.1))
            rr(c, 700 + j * 19, 210 - hgt / 2, 10, hgt, 5, P(BLUE_L, 255 * a2))
        word_in(c, "u qildi", 700, 290, font('SemiBold', 28), t, 7.86, BLUE_L, rise=10)
        c.restore()
    for j, (s, tt) in enumerate([("o'zbek tilida", 8.32), ("tabiiy ohangda", 9.30)]):
        sc, a = pop(t, tt)
        if a <= 0: continue
        f = font('SemiBold', 40); w = f.measureText(s) + 70; x = 56 + j * 400
        c.save(); c.translate(x + w / 2, 380); c.scale(sc, sc); c.translate(-(x + w / 2), -380)
        rr(c, x, 346, w, 68, 34, P(BLUE, 255 * a)); text(c, s, x + w / 2, 394, f, WHITE, 255 * a, 'c'); c.restore()
        check(c, x + w + 34, 380, 22, a)

def wD(c, t):
    word_in(c, "Endi", 64, 110, font('Light', 60), t, 10.74, 0xA3A6AF, rise=24)
    for j, (s, tt) in enumerate([("Reklama", 11.04), ("Kurs", 11.62), ("YouTube", 11.99)]):
        sc, a = pop(t, tt)
        if a <= 0: continue
        f = font('Bold', 44); w = f.measureText(s) + 70; x = 64 + [0, 250, 430][j]
        c.save(); c.translate(x + w / 2, 180); c.scale(sc, sc); c.translate(-(x + w / 2), -180)
        rr(c, x, 144, w, 74, 37, P(0x2A2C33, 255 * a)); text(c, s, x + w / 2, 196, f, WHITE, 255 * a, 'c'); c.restore()
    word_in(c, "uchun studiyaga borish", 64, 300, font('Regular', 54), t, 12.40, 0xC9CCD3, rise=22)
    kin(c, "shart emas", 60, 410, fi('Black', 100), t, 13.27, BLUE_L, maxw=700, stagger=.03, sc0=1.5)
    a = expo((t - 11.0) / .5)
    if a > .01:
        draw_img(c, 'mic', 800, 60, 300, 340, 30, a)
        k = expo((t - 13.3) / .4)
        if k > 0:
            rr(c, 800, 60, 300, 340, 30, P(0x000000, 110 * k))
            c.drawLine(840, 100, 840 + 220 * k, 100 + 260 * k, P(RED, 255, stroke=12))

SL = [("Barqarorlik", .42), ("O'xshashlik", .78), ("Ohang", .63)]
def wE(c, t):
    word_in(c, "Qaysi", 56, 110, font('Light', 58), t, 14.36, GREY, rise=24)
    kin(c, "vosita", 56 + font('Light', 58).measureText("Qaysi "), 112, fi('Black', 84), t, 14.70, BLUE, stagger=.03, sc0=1.5)
    word_in(c, "va qanday", 56, 190, font('Light', 50), t, 15.19, GREY, rise=20)
    kin(c, "sozlamalar", 56 + font('Light', 50).measureText("va qanday "), 192, fi('Black', 72), t, 15.73, INK, stagger=.03, sc0=1.5)
    # yopiq vosita nomi
    a = expo((t - 14.6) / .4)
    if a > .01:
        rr(c, 760, 60, 336, 160, 30, P(INK, 255 * a))
        text(c, "Vosita", 792, 110, font('Medium', 30), 0xA3A6AF, 255 * a)
        for j in range(6): c.drawCircle(806 + j * 34, 168, 11, P(WHITE, 255 * a))
        c.drawCircle(1050, 130, 24, P(BLUE, 255 * a)); text(c, "?", 1050, 142, font('Black', 34), WHITE, 255 * a, 'c')
    for j, (s, v) in enumerate(SL):
        y = 280 + j * 56; aa = expo((t - 15.5 - j * .1) / .4)
        if aa <= .01: continue
        text(c, s, 56, y + 12, font('Medium', 32), INK, 255 * aa)
        rr(c, 330, y - 6, 766, 14, 7, P(0xE6E7EB, 255 * aa))
        k = einout((t - 15.8 - j * .2) / .8) * v
        rr(c, 330, y - 6, 766 * k, 14, 7, P(BLUE, 255 * aa)); c.drawCircle(330 + 766 * k, y + 1, 18, P(WHITE, 255 * aa)); c.drawCircle(330 + 766 * k, y + 1, 18, P(BLUE, 255 * aa, stroke=4))

def wG(c, t):
    comment(c, t, "OVOZ", 18.20, 18.73, 19.10, 19.40, [("sozlamalarni", INK, 19.45), ("yuboraman", BLUE, 19.6)], "bilmoqchimisiz?")

CONTENT = {'A': wA, 'B': wB, 'C': wC, 'D': wD, 'E': wE, 'G': wG}
render = make(WG, ORDER, CAM, CONTENT)
if __name__ == '__main__': main(render, '5')
