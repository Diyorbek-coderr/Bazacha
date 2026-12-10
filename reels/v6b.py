"""6-video SOZLAMA, B stil: oq-firuza poster"""
from post import *
from logos import logo, appicon, CLAUDE, GPT
import math
TOTAL = 33.9
def s1(c, t):
    word_in(c, "Ko'pchilik hozir", 120, 560, font('Light', 80), t, 0.12, INKt, rise=24)
    kin(c, "ChatGPT", 116, 720, font('Black', 140), t, 1.45, 0xB9BCC3, maxw=850, stagger=.03, sc0=1.5)
    k = expo((t - 3.0) / .4)
    if k > 0: c.drawLine(110, 672, 110 + 650 * k, 672, P(INKt, 255, stroke=12))
    k = einout((t - 3.1) / .5)
    if k > 0:
        c.drawLine(140, 790, 140, 790 + 150 * k, P(TL, 255, stroke=10))
        if k > .9:
            ar = skia.Path(); ar.moveTo(112, 930); ar.lineTo(140, 975); ar.lineTo(168, 930); ar.close(); c.drawPath(ar, P(TL))
    appicon(c, 'gpt', 860, 668 + 8 * math.sin(t * 1.3), 150, expo((t - 1.6) / .45) * (1 - .55 * expo((t - 3.0) / .4)), 4 * math.sin(t))
    appicon(c, 'claude', 860, 1078 + 8 * math.sin(t * 1.2 + 2), 170, expo((t - 3.5) / .45), 4 * math.sin(t + 1))
    kin(c, "Claude", 116, 1130, font('Black', 170), t, 3.40, TL, maxw=850, stagger=.035, sc0=1.6)
    plashka(c, "o'tyapti", 120, 1290, font('Black', 84), t, 4.14)
def s2(c, t):
    word_in(c, "Lekin o'tganlarning ko'pi", 120, 520, font('Light', 66), t, 4.88, INKt, rise=24)
    kin(c, "3", 100, 980, font('Black', 480), t, 6.28, TL, stagger=0, sc0=1.7)
    kin(c, "muhim", 420, 800, font('Black', 112), t, 6.65, INKt, stagger=.03, sc0=1.5)
    kin(c, "sozlama", 420, 920, font('Black', 112), t, 7.02, INKt, maxw=560, stagger=.03, sc0=1.5)
    for j, nm in enumerate(["Xotira", "Ko'rsatma", "Loyiha"]):
        y = 1060 + j * 110; a = expo((t - 7.2 - j * .1) / .4)
        if a <= .01: continue
        card(c, 120, y, 840, 96, a, r=28); text(c, nm, 160, y + 64, font('SemiBold', 50), INKt, 255 * a)
        ttoggle(c, 820, y + 16, 0, a, 104, 58)
    sticker(c, "yoqilmagan", 700, 1450, t, 8.04, rot=-6)
def s3(c, t):
    pill(c, "1-sozlama", 120, 520, t, 8.76)
    kin(c, "Xotira", 116, 720, font('Black', 190), t, 9.58, INKt, maxw=850, stagger=.035, sc0=1.6)
    a = expo((t - 10.5) / .45); card(c, 120, 800, 840, 200, a)
    if a > .01:
        text(c, "Sozlamalar  ›  Xotira", 160, 870, font('Medium', 40), GREY, 255 * a)
        text(c, "Suhbatlardan eslab qolish", 160, 950, font('SemiBold', 50), INKt, 255 * a, sx=fit("Suhbatlardan eslab qolish", font('SemiBold', 50), 600))
        on = expo((t - 11.76) / .35); ttoggle(c, 800, 868, on, a)
        if on > 0: pulse_ring(c, 860, 901, 56, t, 11.76, TL)
    for j, (s, tt) in enumerate([("Ismingiz", 13.4), ("Kasbingiz", 13.8), ("Loyihalaringiz", 14.2)]):
        a = expo((t - tt) / .4)
        if a <= .01: continue
        y = 1090 + j * 96; tcheck(c, 150, y, 22, a); word_in(c, s, 196, y + 17, font('SemiBold', 54), t, tt, INKt, rise=14)
    plashka(c, "eslab qoladi", 120, 1420, font('Black', 70), t, 14.19)
def s4(c, t):
    pill(c, "2-sozlama", 120, 520, t, 15.6)
    kin(c, "Shaxsiy", 116, 700, font('Black', 150), t, 16.4, INKt, maxw=850, stagger=.03, sc0=1.5)
    plashka(c, "ko'rsatma", 120, 850, font('Black', 100), t, 16.84)
    a = expo((t - 17.6) / .45); card(c, 120, 930, 840, 330, a)
    if a > .01:
        text(c, "Profil  ›  Ko'rsatmalar", 160, 996, font('Medium', 40), GREY, 255 * a)
        L = ["Men SMM mutaxassisiman.", "Javoblar qisqa,", "o'zbek tilida bo'lsin"]; n = int(max(0, t - 17.95) * 26); f = font('Regular', 52); tot = 0
        for j, s in enumerate(L):
            m = max(0, min(len(s), n - tot)); tot += len(s)
            if m: text(c, s[:m], 160, 1076 + j * 64, f, INKt, 255 * a)
    obox(c, "bir marta", 500, 1380, font('Black', 76), t, 20.89)
    sticker(c, "saqlandi", 280, 1370, t, 21.75, rot=6, fs=50)
def folder(c, x, y, w, h, col, a):
    rr(c, x, y, w * .42, h * .3, 14, P(col, 255 * a)); rr(c, x, y + h * .14, w, h * .86, 20, P(col, 255 * a))
def s5(c, t):
    pill(c, "3-sozlama", 120, 520, t, 22.64)
    kin(c, "Loyihalar", 116, 720, font('Black', 170), t, 23.31, INKt, maxw=850, stagger=.03, sc0=1.6)
    word_in(c, "har bir ish uchun alohida", 120, 820, font('Light', 62), t, 24.38, INKt, rise=20)
    for j, (nm, tt) in enumerate([("Reklama", 25.23), ("Kurs", 25.5), ("Kontent", 25.77)]):
        y = 900 + j * 180; a = popin(c, t, tt, 540, y + 75)
        if a > 0:
            folder(c, 120, y, 840, 150, [TL, INKt, TLD][j], a); text(c, nm, 170, y + 110, font('Black', 56), WHITE, 255 * a)
            for k in range(3):
                q = expo((t - 26.9 - j * .2 - k * .12) / .35)
                if q <= 0: continue
                fx = 700 + k * 74; fy = y + 50 - 70 * (1 - q)
                rr(c, fx, fy, 56, 74, 10, P(WHITE, 255 * a * q)); c.drawLine(fx + 12, fy + 26, fx + 44, fy + 26, P(GREY, 255 * q, stroke=4)); c.drawLine(fx + 12, fy + 44, fx + 38, fy + 44, P(GREY, 255 * q, stroke=4))
        c.restore()
    sticker(c, "bir joyda", 760, 1480, t, 28.02, rot=-6)
def s6(c, t):
    cta(c, t, "SOZLAMA", 29.16, 30.85, 31.6, "To'liq yo'riqnoma uchun", "izohga yozing")

SC = [(0.0, s1, "", "", 'l'), (4.7, s2, "3", "", 'u'), (8.62, s3, "01", "XOTIRA", 'r'),
      (15.45, s4, "02", "PROFIL", 'z'), (22.5, s5, "03", "LOYIHA", 'l'), (29.0, s6, "", "IZOH", 'd')]
render = make_poster(SC, TOTAL)
if __name__ == '__main__': main_p(render, '6b')
