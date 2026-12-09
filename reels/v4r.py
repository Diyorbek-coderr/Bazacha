"""4-video MONTAJ: did"""
from dash import *
TOTAL = 24.6
WG = {
    'A': (0, 0, 756, 756, 1), 'B': (792, 0, 360, 756, 0),
    'C': (0, 792, 1152, 460, 0), 'D': (0, 1288, 1152, 460, 1),
    'F': (0, 1784, 1152, 560, 0), 'G': (0, 2380, 1152, 470, 0),
}
ORDER = ['A', 'B', 'C', 'D', 'F', 'G']
CAM = [
    (0.00, 560, 600, .48), (0.95, 378, 378, 1.12), (3.45, 378, 378, 1.17),
    (4.05, 972, 378, 1.62), (7.00, 972, 378, 1.70),
    (7.45, 576, 1022, .79), (10.80, 576, 1022, .83),
    (11.25, 576, 1518, .79), (13.55, 576, 1518, .83), (14.05, 576, 1500, 1.02), (14.35, 576, 1500, 1.04),
    (14.85, 576, 2064, .79), (17.85, 576, 2064, .83),
    (18.30, 576, 2615, .78), (22.85, 576, 2615, .84),
    (24.20, 489, 1225, .42), (TOTAL, 489, 1225, .41),
]

def wA(c, t):
    word_in(c, "Oldin bitta video", 60, 130, font('Light', 58), t, 0.20, 0xA3A6AF, rise=26)
    word_in(c, "montaj qilishga", 60, 220, font('Bold', 64), t, 1.49, WHITE, rise=26)
    kin(c, "soatlab", 56, 380, fi('Black', 150), t, 2.31, BLUE_L, maxw=650, stagger=.035, sc0=1.6, rise=80)
    word_in(c, "vaqt ketardi", 62, 456, font('Regular', 54), t, 2.79, 0xC9CCD3, rise=22)
    # vaqt hisoblagich
    a = expo((t - .5) / .5)
    if a > .01:
        rr(c, 60, 540, 636, 150, 40, P(0x2A2C33, 255 * a))
        draw_img(c, 'watch', 76, 556, 118, 118, 26, a)
        sec = 3 * 3600 * soft(cl((t - .5) / 3.2)) + 600
        hh, mm, ss = int(sec // 3600), int(sec % 3600 // 60), int(sec % 60)
        text(c, f"{hh:02d}:{mm:02d}:{ss:02d}", 226, 640, font('Bold', 74), WHITE, 255 * a)

TASKS = [("Kadr tanlash", 4.26), ("Subtitr", 4.88), ("Ovozni tozalash", 5.44), ("Rang", 6.80)]
def wB(c, t):
    word_in(c, "Qo'lda qilinardi", 36, 82, font('Medium', 34), t, 4.0, GREY, rise=18, sx=fit("Qo'lda qilinardi", font('Medium', 34), 290))
    for j, (s, tj) in enumerate(TASKS):
        sc, a = pop(t, tj)
        if a <= 0: continue
        y = 120 + j * 150
        c.save(); c.translate(180, y + 64); c.scale(sc, sc); c.translate(-180, -(y + 64))
        rr(c, 30, y, 300, 128, 30, P(0xEDEEF1, 255 * a))
        rr(c, 52, y + 30, 68, 68, 18, P(INK if j % 2 == 0 else BLUE, 255 * a))
        text(c, str(j + 1), 86, y + 78, font('Bold', 36), WHITE, 255 * a, 'c')
        text(c, s, 138, y + 78, font('Bold', 36), INK, 255 * a, sx=fit(s, font('Bold', 36), 180))
        c.restore()

def wC(c, t):
    word_in(c, "Hozir buning ko'pini", 56, 110, font('Light', 58), t, 7.21, GREY, rise=24)
    word_in(c, "sun'iy intellekt", 56, 190, font('Bold', 62), t, 8.23, INK, rise=24)
    kin(c, "bir necha daqiqada", 56, 312, fi('Black', 96), t, 8.95, BLUE, maxw=700, stagger=.025, sc0=1.5)
    # avtomatik bajarilish: 4 qator + progress
    for j, (s, _) in enumerate(TASKS):
        y = 70 + j * 62; tj = 8.3 + j * .45
        a = expo((t - 7.4) / .4)
        if a <= .01: continue
        rr(c, 790, y, 316, 50, 25, P(0xF0F1F4, 255 * a))
        text(c, s, 816, y + 35, font('Medium', 26), INK, 255 * a, sx=fit(s, font('Medium', 26), 200))
        if t > tj: check(c, 1080, y + 25, 17, expo((t - tj) / .3))
    a = expo((t - 7.4) / .4)
    if a > .01:
        rr(c, 56, 372, 1040, 28, 14, P(0xE6E7EB, 255 * a))
        k = einout((t - 8.3) / 2.0); rr(c, 56, 372, max(28, 1040 * k), 28, 14, P(BLUE, 255 * a))
        txt = f"{int(100 * k)}%"; text(c, txt, 1096, 440, font('Bold', 34), INK, 255 * a, 'r')
        text(c, "tayyor" if k >= 1 else "ishlanmoqda", 56, 440, font('Medium', 30), GREY, 255 * a)

def wD(c, t):
    word_in(c, "Lekin bitta narsani", 64, 110, font('Light', 58), t, 11.20, 0xA3A6AF, rise=24)
    word_in(c, "u hech qachon", 64, 196, font('Bold', 60), t, 12.05, WHITE, rise=24)
    word_in(c, "qila olmaydi", 64 + font('Bold', 60).measureText("u hech qachon "), 196, font('Bold', 60), t, 12.60, RED, rise=24)
    word_in(c, "Bu", 64, 384, font('Light', 90), t, 13.84, 0xC9CCD3, rise=30)
    kin(c, "did", 64 + font('Light', 90).measureText("Bu "), 390, fi('Black', 200), t, 14.01, BLUE_L, stagger=.05, sc0=1.8, rise=90)
    if t > 14.2:
        k = expo((t - 14.2) / .5); x = 64 + font('Light', 90).measureText("Bu ") + fi('Black', 200).measureText("did") + 30
        sparkle(c, x + 30, 300, 34 * k, BLUE_L, 255 * k)

FR = ['film', 'hand', 'lens', 'watch', 'pawn']
def wF(c, t):
    word_in(c, "Qaysi kadr", 56, 110, font('Light', 58), t, 14.42, GREY, rise=24)
    kin(c, "kuchli", 56 + font('Light', 58).measureText("Qaysi kadr "), 112, fi('Black', 84), t, 14.95, BLUE, stagger=.03, sc0=1.5)
    word_in(c, "qayeri ortiqcha", 700, 110, font('Medium', 40), t, 15.28, RED, rise=16)
    for j, nm in enumerate(FR):
        s, a = pop(t, 14.5 + j * .08)
        if a <= 0: continue
        x = 56 + j * 212; y = 160
        dim = 1 - .6 * expo((t - 15.5) / .4) * (j in (1, 3))
        c.save(); c.translate(x + 96, y + 120); c.scale(s, s); c.translate(-(x + 96), -(y + 120))
        draw_img(c, nm, x, y, 192, 240, 22, a * dim)
        if j == 2 and t > 14.95:
            k = expo((t - 14.95) / .35); rr(c, x - 6, y - 6, 204, 252, 26, P(BLUE, 255 * k, stroke=7)); check(c, x + 168, y + 26, 22, k)
        if j in (1, 3) and t > 15.5: cross(c, x + 168, y + 26, 22, expo((t - 15.5) / .35))
        c.restore()
    word_in(c, "buni faqat", 56, 480, font('Regular', 54), t, 16.20, INK, rise=20)
    kin(c, "siz", 56 + font('Regular', 54).measureText("buni faqat "), 486, fi('Black', 96), t, 16.86, BLUE, stagger=.04, sc0=1.6)
    word_in(c, "hal qilasiz", 56 + font('Regular', 54).measureText("buni faqat ") + fi('Black', 96).measureText("siz "), 480, font('Regular', 54), t, 17.06, INK, rise=20)

def wG(c, t):
    line_tokens(c, [("Sun'iy intellekt bilan", font('SemiBold', 44), INK, 18.3), ("montajni", font('SemiBold', 44), BLUE, 19.34),
                    ("o'rganmoqchimisiz?", font('SemiBold', 44), INK, 19.84)], 72, 408, t, maxw=1000, exit_t=22.3)
    comment(c, t, "MONTAJ", 18.12, 21.95, 22.45, 22.75, [("darslar", INK, 22.8), ("shu yerda", BLUE, 22.95)], "o'rganmoqchimisiz?")

CONTENT = {'A': wA, 'B': wB, 'C': wC, 'D': wD, 'F': wF, 'G': wG}
render = make(WG, ORDER, CAM, CONTENT)
if __name__ == '__main__': main(render, '4')
