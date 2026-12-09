"""3-video KLUB: bitta kun"""
from dash import *
TOTAL = 30.4
WG = {
    'A': (0, 0, 756, 756, 1), 'B': (792, 0, 360, 756, 0),
    'E1': (0, 792, 558, 380, 0), 'E2': (594, 792, 558, 380, 1),
    'E3': (0, 1208, 558, 380, 1), 'E4': (594, 1208, 558, 380, 0),
    'J': (0, 1624, 1152, 440, 1), 'K': (0, 2100, 1152, 480, 0), 'G': (0, 2616, 1152, 470, 0),
}
ORDER = ['A', 'B', 'E1', 'E2', 'E3', 'E4', 'J', 'K', 'G']
CAM = [
    (0.00, 560, 700, .46), (0.95, 378, 378, 1.12), (2.95, 378, 378, 1.16), (3.55, 576, 378, .80), (5.40, 576, 378, .83),
    (5.95, 279, 982, 1.45), (9.15, 279, 982, 1.52),
    (9.60, 873, 982, 1.45), (11.55, 873, 982, 1.50),
    (12.05, 279, 1398, 1.45), (13.85, 279, 1398, 1.50),
    (14.30, 873, 1398, 1.45), (16.55, 873, 1398, 1.52),
    (17.05, 576, 1844, .79), (22.95, 576, 1844, .84),
    (23.50, 576, 2340, .79), (27.00, 576, 2340, .83),
    (27.45, 576, 2851, .78), (29.00, 576, 2851, .84),
    (30.10, 489, 1343, .40), (TOTAL, 489, 1343, .39),
]

def wA(c, t):
    word_in(c, "Bitta kunda", 60, 140, font('Light', 64), t, 0.10, 0xA3A6AF, rise=28)
    kin(c, "sun'iy intellekt bilan", 60, 250, font('Bold', 70), t, 1.90, WHITE, maxw=640, stagger=.02)
    kin(c, "qancha ish", 56, 400, fi('Black', 132), t, 3.13, BLUE_L, maxw=650, stagger=.03, sc0=1.6, rise=80)
    word_in(c, "qilsa bo'ladi?", 62, 480, font('Regular', 58), t, 3.71, 0xC9CCD3, rise=24)
    # kun chizig'i: quyosh -> oy
    a = expo((t - .4) / .5)
    if a > .01:
        rr(c, 60, 580, 636, 110, 55, P(0x2A2C33, 255 * a))
        k = cl(t / 5.4); rr(c, 60, 580, 110 + 526 * soft(k), 110, 55, P(BLUE, 255 * a))
        c.drawCircle(115, 635, 26, P(0xFFD25A, 255 * a))
        c.drawCircle(640, 635, 24, P(0xE8EAF0, 255 * a)); c.drawCircle(652, 626, 20, P(0x2A2C33 if k < .97 else BLUE, 255 * a))
        text(c, f"{int(6 + 16 * soft(k)):02d}:00", 380, 650, font('Bold', 44), WHITE, 255 * a, 'c')

def wB(c, t):
    cx, cy, R = 180, 300, 140
    c.drawCircle(cx, cy, R, P(0xF4F4F6)); c.drawCircle(cx, cy, R, P(0xDCDDE1, 255, stroke=3))
    for j in range(12):
        an = j * math.pi / 6; r0 = 116 if j % 3 else 104
        c.drawLine(cx + r0 * math.sin(an), cy - r0 * math.cos(an), cx + 128 * math.sin(an), cy - 128 * math.cos(an), P(INK, 255, stroke=4 if j % 3 == 0 else 2))
    hrs = 6 + 16 * soft(cl(t / 5.4)) + max(0, t - 5.4) * .05
    for ang, L, wdt, col in [(hrs / 12 * 360, 66, 9, INK), (hrs * 360, 104, 6, BLUE)]:
        an = math.radians(ang); c.drawLine(cx, cy, cx + L * math.sin(an), cy - L * math.cos(an), P(col, 255, stroke=wdt))
    c.drawCircle(cx, cy, 9, P(BLUE))
    word_in(c, "24 soat", 40, 560, font('Black', 64), t, 2.6, INK, rise=20)
    word_in(c, "bitta kun", 42, 620, font('Medium', 36), t, 2.9, GREY, rise=16)
    if t > 3.2: check(c, 300, 662, 24, expo((t - 3.2) / .4))

def head(c, t, t0, label, hhmm, dark):
    sub = 0xA3A6AF if dark else GREY; pill = 0x2A2C33 if dark else 0xEBECEF
    act = expo((t - t0) / .4)
    rr(c, 36, 36, 128, 56, 28, P(lerp_col(pill, BLUE, act))); text(c, hhmm, 100, 76, font('Bold', 30), lerp_col(sub, WHITE, act), 255, 'c')
    word_in(c, label, 186, 76, font('Medium', 34), t, t0, sub, rise=14)

def wE1(c, t):
    head(c, t, 6.06, "Ertalab", "08:00", 0)
    kin(c, "Kontent reja", 36, 186, fi('Black', 84), t, 6.90, BLUE, maxw=480, stagger=.03, sc0=1.5)
    word_in(c, "bir oylik", 38, 240, font('Medium', 34), t, 7.19, GREY, rise=14)
    for d in range(30):
        x = 36 + (d % 10) * 49; y = 266 + (d // 10) * 32
        e = expo((t - 7.4 - d * .035) / .3)
        rr(c, x, y, 40, 24, 7, P(0xE6E7EB)); rr(c, x, y, 40, 24, 7, P(BLUE if d % 6 == 0 else INK, 255 * e))
    if t > 8.8: check(c, 492, 64, 26, expo((t - 8.8) / .4))

def wE2(c, t):
    head(c, t, 9.40, "Tushgacha", "12:00", 1)
    k = einout((t - 9.93) / 1.0); n = int(round(30 * k))
    if t > 9.7:
        a = expo((t - 9.7) / .3); w = text(c, str(n), 36, 210, font('Black', 120), WHITE, 255 * a)
        w2 = text(c, "ta post", 52 + w, 210, font('Light', 50), BLUE_L, 255 * a)
        if t > 10.87: text(c, "matni", 66 + w + w2, 210, font('Light', 50), 0xA3A6AF, 255 * expo((t - 10.87) / .4))
    for j in range(5):
        e = expo((t - 10.6 - j * .07) / .4)
        if e <= .01: continue
        x = 36 + j * 98; y = 262 + 20 * (1 - e)
        rr(c, x, y, 86, 86, 16, P(0x2A2C33, 255 * e))
        rr(c, x + 12, y + 14, 62, 10, 5, P(0x5A5D66, 255 * e)); rr(c, x + 12, y + 32, 46, 10, 5, P(0x4A4D56, 255 * e))
        rr(c, x + 12, y + 54, 30, 18, 6, P(BLUE, 255 * e))

def wE3(c, t):
    head(c, t, 12.10, "Kunduzi", "15:00", 1)
    kin(c, "Reklama rasmlari", 36, 176, fi('Black', 66), t, 12.58, WHITE, maxw=480, stagger=.025, sc0=1.5)
    for j, nm in enumerate(['watch', 'lens', 'pawn']):
        s, a = pop(t, 13.0 + j * .14)
        if a <= 0: continue
        x = 36 + j * 164
        c.save(); c.translate(x + 75, 280); c.scale(s, s); c.translate(-(x + 75), -280)
        draw_img(c, nm, x, 206, 150, 150, 22, a); c.restore()

def wE4(c, t):
    head(c, t, 14.22, "Kechqurun", "20:00", 0)
    kin(c, "Tayyor video", 36, 186, fi('Black', 84), t, 15.81, INK, maxw=480, stagger=.03, sc0=1.5)
    a = expo((t - 14.5) / .4)
    if a > .01:
        rr(c, 36, 214, 486, 136, 26, P(INK, 255 * a))
        c.drawCircle(102, 282, 34, P(BLUE, 255 * a))
        tri = skia.Path(); tri.moveTo(92, 264); tri.lineTo(120, 282); tri.lineTo(92, 300); tri.close(); c.drawPath(tri, P(WHITE, 255 * a))
        # ovoz to'lqini ("ovozi bilan")
        on = expo((t - 15.01) / .4)
        for j in range(22):
            hgt = 10 + (34 * on) * abs(math.sin(j * .7 + t * 9)) * (.5 + .5 * math.sin(j * .3))
            rr(c, 160 + j * 15, 282 - hgt / 2, 8, hgt, 4, P(BLUE_L if j < 22 * cl((t - 15) / 1.4) else 0x4A4D56, 255 * a))

def wJ(c, t):
    word_in(c, "Ilgari bunga", 64, 120, font('Light', 60), t, 17.02, 0xA3A6AF, rise=26)
    kin(c, "butun bir jamoa", 60, 236, fi('Black', 104), t, 18.10, WHITE, maxw=640, stagger=.025, sc0=1.5)
    word_in(c, "kerak edi", 64, 300, font('Regular', 48), t, 18.99, 0xA3A6AF, rise=20)
    # odamlar -> bitta odam
    m = einout((t - 20.1) / .7)
    for j in range(6):
        s, a = pop(t, 18.1 + j * .08)
        if a <= 0: continue
        gx = 760 + (j % 3) * 112; gy = 120 + (j // 3) * 130
        tx, ty = lerp(gx, 872, m), lerp(gy, 185, m); al = a * (1 - m) if j else a
        rad = 44 * s * (1 + .5 * m * (j == 0))
        col = lerp_col(0x4A4D56, BLUE, m) if j == 0 else 0x4A4D56
        c.drawCircle(tx, ty, rad, P(col, 255 * al))
        c.drawCircle(tx, ty - rad * .22, rad * .3, P(0xE8EAF0, 255 * al)); c.drawCircle(tx, ty + rad * .5, rad * .48, P(0xE8EAF0, 255 * al))
    if t > 20.1:
        pulse_ring(c, 872, 185, 66, t, 20.6, BLUE_L)
        word_in(c, "Hozir bitta odam", 720, 330, font('Bold', 44), t, 20.2, WHITE, rise=16, sx=fit("Hozir bitta odam", font('Bold', 44), 400))
    # to'g'ri vositalar chiplari
    for j, (s_, tt) in enumerate([("Matn", 21.46), ("Rasm", 21.62), ("Video", 21.78), ("Ovoz", 21.94)]):
        sc, a = pop(t, tt)
        if a <= 0: continue
        x = 64 + j * 150
        c.save(); c.translate(x + 66, 372); c.scale(sc, sc); c.translate(-(x + 66), -372)
        rr(c, x, 344, 132, 56, 28, P(BLUE, 255 * a)); text(c, s_, x + 66, 383, font('SemiBold', 30), WHITE, 255 * a, 'c'); c.restore()

STEPS = ["Reja", "Matn", "Rasm", "Video"]
def wK(c, t):
    word_in(c, "Buni qanday qilishni", 56, 110, font('Light', 58), t, 23.54, GREY, rise=24)
    kin(c, "klubda", 56, 230, fi('Black', 120), t, 24.75, BLUE, stagger=.035, sc0=1.6)
    word_in(c, "qadam-baqadam", 56 + fi('Black', 120).measureText("klubda") + 30, 230, font('Regular', 56), t, 25.54, INK, rise=22)
    a = expo((t - 24.0) / .4)
    if a > .01:
        rr(c, 840, 60, 256, 70, 35, P(INK, 255 * a)); sparkle(c, 878, 95, 14, BLUE_L, 255 * a)
        text(c, "AI Prime", 904, 108, font('SemiBold', 32), WHITE, 255 * a)
    for j, s in enumerate(STEPS):
        x = 56 + j * 262; tj = 25.6 + j * .35
        on = expo((t - tj) / .3)
        if a > .01:
            rr(c, x, 300, 240, 120, 28, P(lerp_col(0xF0F1F4, INK, on), 255 * a))
            c.drawCircle(x + 52, 360, 26, P(lerp_col(0xD7D8DD, BLUE, on), 255 * a))
            text(c, str(j + 1), x + 52, 371, font('Bold', 30), WHITE, 255 * a, 'c')
            text(c, s, x + 94, 374, font('SemiBold', 40), lerp_col(INK, WHITE, on), 255 * a)
            if j < 3: rr(c, x + 240, 356, 22, 8, 4, P(lerp_col(0xD7D8DD, BLUE, expo((t - tj - .2) / .3)), 255 * a))

def wG(c, t):
    comment(c, t, "KLUB", 27.0, 27.74, 28.2, 28.7, [("batafsil", INK, 28.75), ("yuboraman", BLUE, 28.95)], "qiziq bo'lsa")

CONTENT = {'A': wA, 'B': wB, 'E1': wE1, 'E2': wE2, 'E3': wE3, 'E4': wE4, 'J': wJ, 'K': wK, 'G': wG}
render = make(WG, ORDER, CAM, CONTENT)
if __name__ == '__main__': main(render, '3')
