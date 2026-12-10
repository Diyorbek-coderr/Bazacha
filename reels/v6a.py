"""6-video SOZLAMA, A stil: dashboard vidjetlar"""
from dash import *
TOTAL = 33.9
WG = {
    'A': (0, 0, 756, 756, 1), 'B': (792, 0, 360, 756, 0),
    'C': (0, 792, 1152, 460, 0), 'D': (0, 1288, 1152, 460, 1),
    'E': (0, 1784, 1152, 460, 0), 'G': (0, 2280, 1152, 470, 0),
}
ORDER = ['A', 'B', 'C', 'D', 'E', 'G']
CAM = [
    (0.00, 560, 600, .48), (0.90, 378, 378, 1.12), (4.30, 378, 378, 1.17),
    (4.75, 972, 378, 1.62), (8.40, 972, 378, 1.70),
    (8.75, 576, 1022, .79), (15.20, 576, 1022, .83),
    (15.55, 576, 1518, .79), (22.30, 576, 1518, .83),
    (22.60, 576, 2014, .79), (28.90, 576, 2014, .83),
    (29.20, 576, 2515, .78), (32.00, 576, 2515, .82),
    (32.40, 489, 1175, .43), (TOTAL, 489, 1175, .42),
]

def toggle(c, x, y, on, a, w=96, h=54):
    col = lerp_col(0xC9CACF, BLUE, on)
    rr(c, x, y, w, h, h / 2, P(col, 255 * a))
    c.drawCircle(x + h / 2 + (w - h) * on, y + h / 2, h / 2 - 6, P(WHITE, 255 * a))

def badge(c, n, x, y, t, t0, dark=False):
    s, a = pop(t, t0)
    if a <= 0: return
    c.save(); c.translate(x, y); c.scale(s, s)
    c.drawCircle(0, 0, 44, P(BLUE, 255 * a)); text(c, str(n), 0, 18, font('Black', 50), WHITE, 255 * a, 'c'); c.restore()

def wA(c, t):
    word_in(c, "Ko'pchilik hozir", 60, 130, font('Light', 58), t, 0.12, 0xA3A6AF, rise=26)
    # ikki ilova
    for j, (x, nm, col, t0) in enumerate([(190, "ChatGPT", 0x3A3D45, 1.5), (566, "Claude", BLUE, 3.4)]):
        s, a = pop(t, t0)
        if a <= 0: continue
        c.save(); c.translate(x, 330); c.scale(s, s)
        c.drawCircle(0, 0, 92, P(col, 255 * a))
        if j == 1: sparkle(c, 0, 0, 46, WHITE, 255 * a)
        else:
            for k in range(6):
                an = k * math.pi / 3; c.drawCircle(38 * math.cos(an), 38 * math.sin(an), 14, P(0x8A8D96, 255 * a, stroke=5))
        c.restore()
        text(c, nm, x, 480, font('SemiBold', 40), WHITE if j else 0xA3A6AF, 255 * a, 'c')
    # odamlar oqimi
    if t > 2.0:
        for k in range(14):
            p = ((t - 2.0) * .55 + k / 14) % 1
            if t < 2.0 + k * .12: continue
            x = lerp(270, 486, p); y = 330 - 90 * math.sin(math.pi * p)
            al = math.sin(math.pi * p) * expo((t - 2.0) / .5)
            c.drawCircle(x, y, 9, P(BLUE_L, 255 * al))
    kin(c, "o'tyapti", 60, 640, fi('Black', 130), t, 4.14, BLUE_L, maxw=640, stagger=.03, sc0=1.6, rise=80)

def wB(c, t):
    word_in(c, "Lekin", 36, 90, font('Light', 46), t, 4.88, GREY, rise=20)
    word_in(c, "o'tganlarning ko'pi", 36, 140, font('Medium', 30), t, 5.25, INK, rise=16, sx=fit("o'tganlarning ko'pi", font('Medium', 30), 290))
    kin(c, "3 ta", 30, 320, font('Black', 150), t, 6.28, BLUE, maxw=300, stagger=.04, sc0=1.6)
    word_in(c, "muhim sozlama", 36, 380, font('SemiBold', 34), t, 6.65, INK, rise=16, sx=fit("muhim sozlama", font('SemiBold', 34), 290))
    for j, nm in enumerate(["Xotira", "Ko'rsatma", "Loyiha"]):
        y = 440 + j * 92; a = expo((t - 7.0 - j * .12) / .4)
        if a <= .01: continue
        rr(c, 30, y, 300, 74, 22, P(0xF0F1F4, 255 * a))
        text(c, nm, 52, y + 48, font('SemiBold', 30), INK, 255 * a)
        toggle(c, 236, y + 17, 0, a, 74, 40)
        k = expo((t - 8.04 - j * .1) / .3)
        if k > 0: cross(c, 316, y + 4, 16, k)
    word_in(c, "yoqilmagan", 36, 740, font('Bold', 34), t, 8.10, RED, rise=14)

def wC(c, t):
    badge(c, 1, 100, 110, t, 8.76)
    kin(c, "Xotira", 170, 140, fi('Black', 96), t, 9.58, INK, stagger=.035, sc0=1.5)
    word_in(c, "suhbatlaringizni eslab qoladi", 60, 230, font('Medium', 40), t, 13.33, GREY, rise=18, sx=fit("suhbatlaringizni eslab qoladi", font('Medium', 40), 500))
    a = expo((t - 10.4) / .45)
    if a > .01:
        rr(c, 600, 50, 500, 200, 32, P(0xF0F1F4, 255 * a))
        text(c, "Sozlamalar", 636, 104, font('Medium', 28), GREY, 255 * a)
        text(c, "Xotira", 636, 160, font('Bold', 42), INK, 255 * a)
        text(c, "suhbat tarixidan", 636, 206, font('Regular', 28), GREY, 255 * a)
        on = expo((t - 11.76) / .35); toggle(c, 960, 130, on, a, 110, 62)
        if on > 0: pulse_ring(c, 1015, 161, 50, t, 11.76, BLUE_L)
    for j, (s, tt) in enumerate([("Ismingiz", 13.6), ("Kasbingiz", 14.0), ("Loyihalaringiz", 14.4)]):
        sc, aa = pop(t, tt)
        if aa <= 0: continue
        f = font('SemiBold', 36); w = f.measureText(s) + 110; x = 60 + [0, 300, 620][j]
        c.save(); c.translate(x + w / 2, 340); c.scale(sc, sc); c.translate(-(x + w / 2), -340)
        rr(c, x, 302, w, 76, 38, P(INK, 255 * aa)); check(c, x + 40, 340, 18, aa)
        text(c, s, x + 70, 352, f, WHITE, 255 * aa); c.restore()

def wD(c, t):
    badge(c, 2, 100, 110, t, 15.6)
    word_in(c, "Shaxsiy", 170, 134, font('Light', 64), t, 16.4, 0xC9CCD3, rise=24)
    kin(c, "ko'rsatma", 170 + font('Light', 64).measureText("Shaxsiy "), 138, fi('Black', 84), t, 16.84, BLUE_L, maxw=640, stagger=.03, sc0=1.5)
    a = expo((t - 17.6) / .45)
    if a > .01:
        rr(c, 60, 190, 1032, 230, 32, P(0x2A2C33, 255 * a))
        text(c, "Profil  ·  Ko'rsatmalar", 96, 240, font('Medium', 28), 0xA3A6AF, 255 * a)
        L1 = "Men SMM mutaxassisiman."; L2 = "Javoblar qisqa, o'zbek tilida bo'lsin"
        n = int(max(0, t - 17.95) * 26); f = font('Regular', 38)
        if n > 0: text(c, L1[:n], 96, 302, f, WHITE, 255 * a)
        if n > len(L1): text(c, L2[:n - len(L1)], 96, 356, f, WHITE, 255 * a)
        cur = L1[:n] if n <= len(L1) else L2[:n - len(L1)]; yy = 302 if n <= len(L1) else 356
        if t < 21.6 and int(t * 4) % 2 == 0: rr(c, 100 + f.measureText(cur), yy - 32, 4, 40, 2, P(BLUE_L))
        pr = 1 - .12 * math.sin(math.pi * cl((t - 21.75) / .25)); sv = expo((t - 21.75) / .3)
        c.save(); c.translate(980, 252); c.scale(pr, pr)
        rr(c, -82, -32, 164, 64, 32, P(lerp_col(0x4A4D55, BLUE, sv), 255 * a))
        text(c, "Saqlash", 0, 11, font('SemiBold', 30), WHITE, 255 * a, 'c'); c.restore()
    sc, aa = pop(t, 20.89)
    if aa > 0:
        c.save(); c.translate(960, 120); c.scale(sc, sc)
        rr(c, -120, -30, 240, 60, 30, P(BLUE, 255 * aa)); text(c, "bir marta", 0, 12, font('Bold', 32), WHITE, 255 * aa, 'c'); c.restore()

def folder(c, x, y, w, h, col, a):
    rr(c, x, y, w * .42, h * .3, 14, P(col, 255 * a)); rr(c, x, y + h * .14, w, h * .86, 18, P(col, 255 * a))
def wE(c, t):
    badge(c, 3, 100, 110, t, 22.64)
    kin(c, "Loyihalar", 170, 140, fi('Black', 96), t, 23.31, INK, stagger=.035, sc0=1.5)
    word_in(c, "har bir ish uchun alohida", 60, 230, font('Medium', 40), t, 24.38, GREY, rise=18)
    for j, (nm, tt) in enumerate([("Reklama", 25.23), ("Kurs", 25.50), ("Kontent", 25.77)]):
        sc, a = pop(t, tt)
        if a <= 0: continue
        x = 60 + j * 352; c.save(); c.translate(x + 160, 350); c.scale(sc, sc); c.translate(-(x + 160), -350)
        folder(c, x, 270, 320, 160, [BLUE, INK, BLUE_L][j], a)
        text(c, nm, x + 30, 400, font('Bold', 36), WHITE, 255 * a)
        for k in range(3):
            q = expo((t - 26.9 - j * .25 - k * .12) / .35)
            if q <= 0: continue
            fx = x + 196 + k * 34; fy = 300 - 60 * (1 - q)
            rr(c, fx, fy, 30, 40, 6, P(WHITE, 255 * a * q)); c.drawLine(fx + 7, fy + 14, fx + 23, fy + 14, P(GREY, 255 * q, stroke=3)); c.drawLine(fx + 7, fy + 24, fx + 20, fy + 24, P(GREY, 255 * q, stroke=3))
        c.restore()
    sc, aa = pop(t, 28.02)
    if aa > 0:
        c.save(); c.translate(940, 200); c.scale(sc, sc)
        rr(c, -130, -32, 260, 64, 32, P(BLUE, 255 * aa)); text(c, "bir joyda", 0, 12, font('Bold', 34), WHITE, 255 * aa, 'c'); c.restore()

def wG(c, t):
    comment(c, t, "SOZLAMA", 29.16, 30.85, 31.45, 31.75, [("yo'riqnomani", INK, 31.8), ("yuboraman", BLUE, 31.95)], "to'liq yo'riqnoma")

CONTENT = {'A': wA, 'B': wB, 'C': wC, 'D': wD, 'E': wE, 'G': wG}
render = make(WG, ORDER, CAM, CONTENT)
if __name__ == '__main__': main(render, '6a')
