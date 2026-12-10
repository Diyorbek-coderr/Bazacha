"""6-video SOZLAMA, C stil: qorong'i UI + ko'k glow"""
from dark import *
TOTAL = 33.9
def s1(c, t):
    label(c, "// ko'pchilik hozir", 120, 520, t, 0.12)
    gkin(c, "ChatGPT", 116, 720, font('Black', 140), t, 1.45, 0x5A5F6B, stagger=.03, sc0=1.5)
    k = expo((t - 3.0) / .4)
    if k > 0: c.drawLine(110, 672, 110 + 650 * k, 672, P(0xFF4D4F, 255, stroke=10))
    gtext(c, "→", 120, 900, font('Bold', 120), t, 3.1, AC2)
    logo(c, 'gpt', 860, 680 + 8 * math.sin(t * 1.3), 130, 0x8A8F9B, expo((t - 1.6) / .45) * (1 - .5 * expo((t - 3.0) / .4)), 4 * math.sin(t))
    logo(c, 'claude', 860, 1060 + 8 * math.sin(t * 1.2 + 2), 170, CLAUDE, expo((t - 3.5) / .45), 6 * math.sin(t + 1), glow=26)
    gkin(c, "Claude", 116, 1120, font('Serif', 230), t, 3.40, AC, glow=True, stagger=.035, sc0=1.6)
    a = expo((t - 4.14) / .4); glass(c, 120, 1200, 420, 110, a, r=55)
    if a > .01: text(c, "o'tyapti", 330, 1275, font('SemiBold', 56), TX, 255 * a, 'c')
def s2(c, t):
    gtext(c, "Lekin o'tganlarning ko'pi", 120, 520, font('Light', 66), t, 4.88)
    window(c, 120, 600, 840, 900, expo((t - 5.4) / .5), "Sozlamalar")
    gkin(c, "3", 170, 900, font('Black', 220), t, 6.28, AC, glow=True, stagger=0, sc0=1.7)
    gkin(c, "muhim sozlama", 330, 860, font('Bold', 74), t, 6.65, TX, maxw=580, stagger=.03, sc0=1.4)
    for j, nm in enumerate(["Xotira", "Ko'rsatma", "Loyiha"]):
        y = 990 + j * 140; a = expo((t - 7.2 - j * .12) / .4)
        if a <= .01: continue
        rr(c, 170, y, 740, 110, 26, P(0xFFFFFF, 14 * a)); text(c, nm, 210, y + 72, font('SemiBold', 50), TX, 255 * a)
        dtoggle(c, 770, y + 25, 0, a)
    a = expo((t - 8.04) / .35)
    if a > .01: rr(c, 560, 1410, 340, 80, 40, P(0xFF4D4F, 220 * a)); text(c, "yoqilmagan", 730, 1464, font('Bold', 42), WHITE, 255 * a, 'c')
def s3(c, t):
    label(c, "01 / sozlama", 120, 520, t, 8.76)
    gkin(c, "Xotira", 116, 700, font('Serif', 210), t, 9.58, TX, glow=True, stagger=.035, sc0=1.6)
    a = expo((t - 10.5) / .45); window(c, 120, 770, 840, 300, a, "Sozlamalar  ›  Xotira")
    if a > .01:
        text(c, "Suhbatlardan eslab qolish", 170, 960, font('SemiBold', 46), TX, 255 * a, sx=fit("Suhbatlardan eslab qolish", font('SemiBold', 46), 560))
        dtoggle(c, 790, 912, expo((t - 11.76) / .35), a)
    cursor(c, t, [(10.9, 700, 1250), (11.6, 845, 950), (12.6, 845, 950)], [11.76])
    for j, (s, tt) in enumerate([("Ismingiz", 13.4), ("Kasbingiz", 13.8), ("Loyihalaringiz", 14.2)]):
        y = 1160 + j * 96; dcheck(c, 150, y, 22, expo((t - tt) / .4)); gtext(c, s, 196, y + 17, font('SemiBold', 52), t, tt, rise=14)
    gtext(c, "eslab qoladi", 120, 1500, font('Serif', 96), t, 14.19, AC, glow=True)
def s4(c, t):
    label(c, "02 / sozlama", 120, 520, t, 15.6)
    gkin(c, "Shaxsiy", 116, 680, font('Black', 140), t, 16.4, TX, stagger=.03, sc0=1.5)
    gkin(c, "ko'rsatma", 116, 820, font('Serif', 150), t, 16.84, AC, glow=True, stagger=.03, sc0=1.5)
    a = expo((t - 17.6) / .45); window(c, 120, 880, 840, 400, a, "Profil  ›  Ko'rsatmalar")
    if a > .01:
        L = ["Men SMM mutaxassisiman.", "Javoblar qisqa,", "o'zbek tilida bo'lsin"]; n = int(max(0, t - 17.95) * 26); f = font('Mono', 42); tot = 0
        for j, s in enumerate(L):
            m = max(0, min(len(s), n - tot)); tot += len(s)
            if m: text(c, s[:m], 170, 1020 + j * 64, f, TX, 255 * a)
        on = expo((t - 21.75) / .3); btn(c, "Saqlash", 650, 1180, 260, 76, a, on, font('SemiBold', 36))
    cursor(c, t, [(20.6, 500, 1400), (21.5, 780, 1218), (22.4, 780, 1218)], [21.75])
    gtext(c, "bir marta yozasiz", 120, 1420, font('Bold', 72), t, 20.89, TX)
def folder(c, x, y, w, h, col, a):
    rr(c, x, y, w * .4, h * .3, 14, P(col, 255 * a)); rr(c, x, y + h * .14, w, h * .86, 20, P(col, 255 * a))
def s5(c, t):
    label(c, "03 / sozlama", 120, 520, t, 22.64)
    gkin(c, "Loyihalar", 116, 700, font('Serif', 190), t, 23.31, TX, glow=True, stagger=.03, sc0=1.6)
    gtext(c, "har bir ish uchun alohida", 120, 800, font('Light', 60), t, 24.38, MUT)
    for j, (nm, tt) in enumerate([("Reklama", 25.23), ("Kurs", 25.5), ("Kontent", 25.77)]):
        y = 880 + j * 190; a = expo((t - tt) / .45)
        if a <= .01: continue
        c.save(); c.translate(0, 40 * (1 - a))
        glass(c, 120, y, 840, 160, a, r=30)
        folder(c, 160, y + 40, 110, 84, [AC, 0x6D5CFF, 0x2BB3A3][j], a); text(c, nm, 300, y + 100, font('Bold', 54), TX, 255 * a)
        for k in range(3):
            q = expo((t - 26.9 - j * .2 - k * .12) / .35)
            if q <= 0: continue
            fx = 700 + k * 74; fy = y + 44 - 60 * (1 - q)
            rr(c, fx, fy, 56, 74, 10, P(0x2A2E37, 255 * q)); c.drawLine(fx + 12, fy + 26, fx + 44, fy + 26, P(MUT, 255 * q, stroke=4)); c.drawLine(fx + 12, fy + 44, fx + 38, fy + 44, P(MUT, 255 * q, stroke=4))
        c.restore()
    gtext(c, "hammasi bir joyda", 120, 1520, font('Serif', 92), t, 28.02, AC, glow=True)
def s6(c, t):
    dcta(c, t, "SOZLAMA", 29.16, 30.85, 31.6)

SC = [(0.0, s1), (4.7, s2), (8.62, s3), (15.45, s4), (22.5, s5), (29.0, s6)]
render = make_dark(SC, TOTAL)
if __name__ == '__main__': main_d(render, '6c')
