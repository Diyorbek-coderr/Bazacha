"""7-video REELS, C stil: qorong'i UI + ko'k glow"""
from dark import *
TOTAL = 37.2
def phone(c, x, y, w, h, a, col):
    rr(c, x - 6, y - 6, w + 12, h + 12, 36, P(col, 70 * a, blur=24)); rr(c, x, y, w, h, 30, P(0x15171D, 255 * a)); rr(c, x, y, w, h, 30, P(0xFFFFFF, 40 * a, stroke=2))
    rr(c, x + 10, y + 10, w - 20, h - 20, 22, P(col, 200 * a))
    pt = skia.Path(); cx, cy = x + w / 2, y + h / 2; pt.moveTo(cx - 18, cy - 26); pt.lineTo(cx + 26, cy); pt.lineTo(cx - 18, cy + 26); pt.close(); c.drawPath(pt, P(WHITE, 255 * a))
def s1(c, t):
    label(c, "// hamma", 120, 520, t, 0.08)
    gkin(c, "Animatsion", 116, 690, font('Black', 140), t, 1.48, TX, stagger=.028, sc0=1.5)
    gkin(c, "reels", 116, 850, font('Serif', 190), t, 2.18, AC, glow=True, stagger=.03, sc0=1.5)
    for j in range(3):
        a = expo((t - 2.4 - j * .12) / .45)
        if a > .01:
            c.save(); c.translate(0, 50 * (1 - a)); phone(c, 120 + j * 310, 960, 220, 380, a, [AC, 0x6D5CFF, 0x2BB3A3][j]); c.restore()
def s2(c, t):
    label(c, "// lekin", 120, 560, t, 3.12)
    gkin(c, "hech kim", 116, 740, font('Black', 160), t, 3.48, TX, stagger=.03, sc0=1.6)
    gkin(c, "ko'rsatmayapti", 116, 880, font('Serif', 140), t, 4.6, AC, glow=True, stagger=.025, sc0=1.4)
    a = expo((t - 4.0) / .45); glass(c, 640, 1040, 320, 320, a, r=160)
    if a > .01: text(c, "?", 800, 1265, font('Black', 220), AC2, 255 * a, 'c', blur=0)
def s3(c, t):
    label(c, "// men ko'rsataman", 120, 560, t, 5.92)
    gkin(c, "6", 90, 1060, font('Black', 520), t, 6.94, AC, glow=True, stagger=0, sc0=1.8)
    gkin(c, "qadam", 460, 880, font('Serif', 170), t, 7.33, TX, stagger=.03, sc0=1.5)
    for j in range(6):
        a = expo((t - 7.5 - j * .06) / .3)
        if a > .01: c.drawCircle(480 + j * 70, 960, 20, P(AC if j == 0 else 0x2E323B, 255 * a))
def step(c, t, n, tn, title, tt, sub=None, ts=0):
    label(c, f"0{n} / qadam", 120, 500, t, tn)
    gkin(c, title, 116, 680, font('Serif', 180), t, tt, TX, glow=True, stagger=.03, sc0=1.6)
    if sub: gtext(c, sub, 120, 790, font('Bold', 66), t, ts, AC)
def s4(c, t):
    step(c, t, 1, 8.06, "Ilova", 8.9, "kompyuterga", 9.38)
    a = expo((t - 9.8) / .45); window(c, 120, 880, 500, 380, a, "ilova")
    if a > .01: logo(c, 'claude', 370, 1080 + 8 * math.sin(t * 1.3), 150, CLAUDE, a, 4 * math.sin(t), glow=24)
    dcheck(c, 600, 880, 32, expo((t - 10.47) / .3), GRN)
    a = expo((t - 10.9) / .4); window(c, 660, 1000, 300, 260, a, "")
    if a > .01:
        k = expo((t - 11.62) / .3)
        if k > 0: cross(c, 940, 1000, 34, k)
    cursor(c, t, [(9.9, 700, 1400), (10.4, 380, 1100), (11.2, 380, 1100)], [10.47])
def s5(c, t):
    step(c, t, 2, 12.38, "Papka", 13.16, "oching", 14.36)
    a = expo((t - 13.7) / .45)
    if a > .01:
        c.save(); c.translate(0, 40 * (1 - a))
        rr(c, 200, 900, 300, 90, 24, P(AC, 255 * a)); rr(c, 200, 950, 680, 330, 34, P(AC, 255 * a)); rr(c, 200, 950, 680, 330, 34, P(0x000000, 60 * a))
        glass(c, 280, 1130, 520, 100, a, r=24); nm = "AI Video"; n = int(max(0, t - 14.1) * 18)
        text(c, nm[:n], 540, 1198, font('Bold', 56), TX, 255 * a, 'c'); c.restore()
def s6(c, t):
    step(c, t, 3, 15.06, "Lokal", 16.52, "papkani ulang", 17.72)
    a = expo((t - 15.9) / .4); window(c, 120, 880, 840, 420, a, "Yangi chat")
    if a > .01:
        for j, nm in enumerate(["Bulut", "Lokal"]):
            btn(c, nm, 170 + j * 300, 1000, 270, 90, a, expo((t - 16.52) / .3) if j == 1 else 0, font('Bold', 46))
        k = expo((t - 17.72) / .4)
        if k > 0:
            rr(c, 170, 1160, 44, 34, 6, P(AC, 255 * k)); text(c, "AI Video", 236, 1192, font('Medium', 44), TX, 255 * k)
            dcheck(c, 890, 1176, 24, expo((t - 18.21) / .3), GRN)
    cursor(c, t, [(16.0, 800, 1450), (16.4, 610, 1045), (17.4, 610, 1045)], [16.52])
def s7(c, t):
    step(c, t, 4, 18.92, "Tekshir", 20.65)
    a = expo((t - 20.0) / .4); window(c, 120, 760, 840, 480, a, "terminal")
    if a > .01:
        for j, (nm, tt) in enumerate([("node.js", 21.9), ("ffmpeg", 22.4), ("ovoz kaliti", 22.9)]):
            y = 900 + j * 90; k = expo((t - tt) / .3)
            text(c, "$ " + nm, 220, y + 16, font('Mono', 44), TX, 255 * a)
            if k > 0: dcheck(c, 180, y, 22, k, GRN)
            else: c.drawCircle(180, y, 20, P(0x5A5D66, 255 * a, stroke=4))
        pr = cl((t - 21.6) / 1.7)
        rr(c, 170, 1170, 740, 14, 7, P(0x2E323B, 255 * a)); rr(c, 170, 1170, 740 * pr, 14, 7, P(AC, 255 * a))
        if pr > 0: rr(c, 170, 1164, 740 * pr, 26, 13, P(AC, 80 * a, blur=12))
        text(c, f"{int(pr * 100)}%", 910, 1145, font('Mono', 38), AC2, 255 * a, 'r')
    gtext(c, "o'zi o'rnatadi", 120, 1380, font('Serif', 110), t, 22.81, AC, glow=True)
def s8(c, t):
    step(c, t, 5, 23.9, "Mavzu", 25.04)
    a = expo((t - 24.6) / .4); glass(c, 120, 860, 840, 150, a, r=75)
    if a > .01:
        s = "Samolyot ovqati nega bemaza?"; n = int(max(0, t - 24.9) * 24); f = font('Medium', 46)
        text(c, s[:n], 180, 952, f, TX, 255 * a, sx=fit(s, f, 620))
        btn(c, "", 834, 889, 92, 92, a, expo((t - 26.1) / .3))
        ar = skia.Path(); ar.moveTo(866, 914); ar.lineTo(900, 935); ar.lineTo(866, 956); ar.close(); c.drawPath(ar, P(WHITE, 255 * a))
    gtext(c, "3–6 ta so'z yetadi", 120, 1130, font('Bold', 64), t, 25.58, MUT)
def s9(c, t):
    step(c, t, 6, 26.32, "Fikr", 27.6)
    a = expo((t - 27.4) / .4)
    if a > .01:
        rr(c, 380, 800, 580, 120, 40, P(AC, 255 * a)); text(c, "matn kattaroq bo'lsin", 410, 878, font('SemiBold', 48), WHITE, 255 * a, sx=fit("matn kattaroq bo'lsin", font('SemiBold', 48), 520))
    a = expo((t - 28.9) / .4); glass(c, 120, 970, 520, 120, a, r=40)
    if a > .01: dcheck(c, 190, 1030, 28, a, GRN); text(c, "tuzatildi", 250, 1048, font('Bold', 54), TX, 255 * a)
def s10(c, t):
    label(c, "// aytgancha", 120, 560, t, 29.72)
    gkin(c, "bu videoning", 116, 720, font('Black', 120), t, 30.68, TX, stagger=.028, sc0=1.5)
    gkin(c, "o'zi ham", 116, 850, font('Black', 120), t, 31.34, TX, stagger=.028, sc0=1.5)
    gkin(c, "shunday qilingan", 116, 1000, font('Serif', 130), t, 31.78, AC, glow=True, stagger=.025, sc0=1.4)
    a = expo((t - 32.1) / .35); glass(c, 120, 1080, 330, 90, a, r=45)
    if a > .01: text(c, "</> kod bilan", 285, 1140, font('Mono', 38), AC2, 255 * a, 'c')
def s11(c, t):
    dcta(c, t, "REELS", 32.84, 34.17, 34.9)

SC = [(0.0, s1), (3.0, s2), (5.8, s3), (8.0, s4), (12.25, s5), (15.0, s6), (18.85, s7), (23.85, s8), (26.25, s9), (29.65, s10), (32.75, s11)]
render = make_dark(SC, TOTAL)
if __name__ == '__main__': main_d(render, '7c')
