"""7-video REELS, B stil: oq-firuza poster"""
from post import *
from logos import logo, appicon, CLAUDE, GPT
import math
TOTAL = 37.2
def phone(c, x, y, w, h, a, col):
    rr(c, x, y + 14, w, h, 30, P(0x0A1A18, 40 * a, blur=20)); rr(c, x, y, w, h, 30, P(INKt, 255 * a)); rr(c, x + 10, y + 10, w - 20, h - 20, 22, P(col, 255 * a))
    pt = skia.Path(); cx, cy = x + w / 2, y + h / 2; pt.moveTo(cx - 18, cy - 26); pt.lineTo(cx + 26, cy); pt.lineTo(cx - 18, cy + 26); pt.close(); c.drawPath(pt, P(WHITE, 255 * a))
def s1(c, t):
    word_in(c, "Hamma", 120, 520, font('Light', 80), t, 0.08, INKt, rise=24)
    kin(c, "animatsion", 116, 680, font('Black', 150), t, 1.48, INKt, maxw=850, stagger=.028, sc0=1.5)
    plashka(c, "reels", 120, 830, font('Black', 110), t, 2.18)
    for j in range(3):
        a = popin(c, t, 2.4 + j * .12, 230 + j * 310, 1150)
        if a > 0: phone(c, 120 + j * 310, 960, 220, 380, a, [TL, 0x2A2C33, TLD][j])
        c.restore()
def s2(c, t):
    word_in(c, "lekin", 120, 560, font('Light', 80), t, 3.12, INKt, rise=24)
    kin(c, "hech kim", 116, 740, font('Black', 170), t, 3.48, INKt, maxw=850, stagger=.03, sc0=1.6)
    obox(c, "ko'rsatmayapti", 120, 900, font('Black', 84), t, 4.6)
    sc, a = pop(t, 4.0)
    if a > 0:
        c.save(); c.translate(780, 1200); c.scale(sc, sc); c.drawCircle(0, 0, 150, P(YEL, 255 * a))
        text(c, "?", 0, 72, font('Black', 220), INKt, 255 * a, 'c'); c.restore()
def s3(c, t):
    word_in(c, "Men ko'rsataman", 120, 560, font('Light', 80), t, 5.92, INKt, rise=24)
    kin(c, "6", 90, 1060, font('Black', 520), t, 6.94, TL, stagger=0, sc0=1.8)
    kin(c, "qadam", 460, 880, font('Black', 130), t, 7.33, INKt, stagger=.03, sc0=1.5)
    for j in range(6):
        a = expo((t - 7.5 - j * .06) / .3)
        if a > .01: c.drawCircle(480 + j * 70, 960, 22, P(TL if j == 0 else 0xD5D7DC, 255 * a))
def step(c, t, n, tn, title, tt, sub=None, ts=0):
    pill(c, f"{n}-qadam", 120, 500, t, tn)
    kin(c, title, 116, 690, font('Black', 140), t, tt, INKt, maxw=850, stagger=.03, sc0=1.6)
    if sub: plashka(c, sub, 120, 840, font('Black', 76), t, ts)
def s4(c, t):
    step(c, t, 1, 8.06, "Ilova", 8.9, "kompyuterga", 9.38)
    a = popin(c, t, 9.8, 360, 1130)
    if a > 0:
        card(c, 120, 960, 480, 330, a, INKt); appicon(c, 'claude', 360, 1110 + 8 * math.sin(t * 1.3), 170, a, 3 * math.sin(t))
        rr(c, 90, 1290, 540, 24, 12, P(0x5A5D66, 255 * a)); text(c, "ilova", 360, 1240, font('SemiBold', 44), WHITE, 255 * a, 'c')
    c.restore(); tcheck(c, 600, 960, 34, expo((t - 10.47) / .3))
    a = expo((t - 10.9) / .4); card(c, 660, 1040, 300, 220, a)
    if a > .01:
        rr(c, 660, 1040, 300, 50, 36, P(0xE6E7EB, 255 * a))
        for k in range(3): c.drawCircle(694 + k * 26, 1065, 8, P(GREY, 255 * a))
        text(c, "brauzer", 810, 1190, font('SemiBold', 44), GREY, 255 * a, 'c')
        k = expo((t - 11.62) / .3)
        if k > 0: cross(c, 950, 1040, 36, k)
def s5(c, t):
    step(c, t, 2, 12.38, "Papka", 13.16, "oching", 14.36)
    a = popin(c, t, 13.7, 540, 1150)
    if a > 0:
        rr(c, 200, 960, 300, 90, 24, P(TL, 255 * a)); rr(c, 200, 1010, 680, 330, 34, P(TL, 255 * a))
        nm = "AI Video"; n = int(max(0, t - 14.1) * 18); card(c, 300, 1200, 480, 96, a, r=20)
        text(c, nm[:n], 540, 1266, font('Bold', 56), INKt, 255 * a, 'c')
    c.restore()
def s6(c, t):
    step(c, t, 3, 15.06, "Lokal", 16.52, "papkani ulang", 17.72)
    a = expo((t - 15.9) / .4); card(c, 120, 940, 840, 330, a)
    if a > .01:
        text(c, "Yangi chat", 170, 1020, font('SemiBold', 48), INKt, 255 * a)
        for j, nm in enumerate(["Bulut", "Lokal"]):
            on = expo((t - 16.52) / .3) if j == 1 else 0; x = 170 + j * 300
            rr(c, x, 1060, 270, 90, 45, P(lerp_col(0xE6E7EB, TL, on), 255 * a))
            text(c, nm, x + 135, 1120, font('Bold', 46), lerp_col(INKt, WHITE, on), 255 * a, 'c')
        k = expo((t - 17.72) / .4)
        if k > 0:
            rr(c, 170, 1180, 44, 34, 6, P(TL, 255 * k)); text(c, "AI Video", 236, 1212, font('Medium', 44), INKt, 255 * k)
            tcheck(c, 900, 1196, 26, expo((t - 18.21) / .3))
def s7(c, t):
    step(c, t, 4, 18.92, "Tekshir", 20.65)
    a = expo((t - 20.0) / .4); card(c, 120, 780, 840, 420, a, INKt)
    if a > .01:
        for j, (nm, tt) in enumerate([("Node.js", 21.9), ("ffmpeg", 22.4), ("Ovoz kaliti", 22.9)]):
            y = 870 + j * 96; k = expo((t - tt) / .3)
            text(c, nm, 230, y + 18, font('Medium', 52), WHITE, 255 * a)
            if k > 0: tcheck(c, 180, y, 28, k, 0x34D6C0)
            else: c.drawCircle(180, y, 24, P(0x5A5D66, 255 * a, stroke=4))
        pr = cl((t - 21.6) / 1.7)
        rr(c, 170, 1150, 740, 16, 8, P(0x3A3D45, 255 * a)); rr(c, 170, 1150, 740 * pr, 16, 8, P(0x34D6C0, 255 * a))
        text(c, f"{int(pr * 100)}%", 910, 1120, font('Bold', 44), 0x34D6C0, 255 * a, 'r')
    plashka(c, "o'zi o'rnatadi", 120, 1340, font('Black', 76), t, 22.81)
def s8(c, t):
    step(c, t, 5, 23.9, "Mavzu", 25.04)
    a = expo((t - 24.6) / .4); card(c, 120, 860, 840, 150, a, r=75)
    if a > .01:
        rr(c, 120, 860, 840, 150, 75, P(TL, 255 * a, stroke=5))
        s = "Samolyot ovqati nega bemaza?"; n = int(max(0, t - 24.9) * 24); f = font('Medium', 48)
        text(c, s[:n], 180, 952, f, INKt, 255 * a, sx=fit(s, f, 620)); c.drawCircle(880, 935, 46, P(TL, 255 * a))
        ar = skia.Path(); ar.moveTo(866, 914); ar.lineTo(900, 935); ar.lineTo(866, 956); ar.close(); c.drawPath(ar, P(WHITE, 255 * a))
    sticker(c, "3-6 ta so'z yetadi", 600, 1160, t, 25.58, rot=-5, fs=44)
def s9(c, t):
    step(c, t, 6, 26.32, "Fikr", 27.6)
    a = expo((t - 27.4) / .4)
    if a > .01:
        rr(c, 340, 820, 620, 120, 40, P(TL, 255 * a)); text(c, "matn kattaroq bo'lsin", 380, 898, font('SemiBold', 50), WHITE, 255 * a, sx=fit("matn kattaroq bo'lsin", font('SemiBold', 50), 540))
    a = expo((t - 28.9) / .4); card(c, 120, 990, 520, 120, a, r=40)
    if a > .01: tcheck(c, 190, 1050, 32, a); text(c, "tuzatildi", 250, 1068, font('Bold', 54), INKt, 255 * a)
def s10(c, t):
    word_in(c, "Aytgancha,", 120, 560, font('Light', 80), t, 29.72, INKt, rise=24)
    kin(c, "bu videoning", 116, 720, font('Black', 120), t, 30.68, INKt, maxw=850, stagger=.028, sc0=1.5)
    kin(c, "o'zi ham", 116, 850, font('Black', 120), t, 31.34, INKt, maxw=850, stagger=.028, sc0=1.5)
    plashka(c, "shunday qilingan", 120, 1010, font('Black', 92), t, 31.78)
    sticker(c, "kod bilan", 760, 1180, t, 32.1, rot=-6)
def s11(c, t):
    cta(c, t, "REELS", 32.84, 34.17, 34.9, "To'liq yo'riqnoma uchun", "izohga yozing")

SC = [(0.0, s1, "", "REELS", 'l'), (3.0, s2, "?", "", 'u'), (5.8, s3, "6", "", 'z'),
      (8.0, s4, "01", "ILOVA", 'r'), (12.25, s5, "02", "PAPKA", 'l'), (15.0, s6, "03", "LOKAL", 'u'),
      (18.85, s7, "04", "SETUP", 'r'), (23.85, s8, "05", "MAVZU", 'd'), (26.25, s9, "06", "FIKR", 'l'),
      (29.65, s10, "", "KOD", 'z'), (32.75, s11, "", "IZOH", 'u')]
render = make_poster(SC, TOTAL)
if __name__ == '__main__': main_p(render, '7b')
