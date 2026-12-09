"""PROMPT — refined motion dashboard #2"""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from v1r import *   # engine + body/pop/kin/fi/fit/sparkle/pulse_ring/lerp_col/BG_IMG/colors

TOTAL = 28.2
RED = 0xE5484D
WG = {
    'A': (0, 0, 756, 756, 1), 'B': (792, 0, 360, 756, 0),
    'H': (0, 792, 1152, 420, 1),
    'W1': (0, 1248, 558, 380, 0), 'W2': (594, 1248, 558, 380, 1),
    'W3': (0, 1664, 558, 380, 1), 'W4': (594, 1664, 558, 380, 0),
    'P': (0, 2080, 1152, 600, 0), 'G': (0, 2716, 1152, 470, 0),
}
ORDER = ['A', 'B', 'H', 'W1', 'W2', 'W3', 'W4', 'P', 'G']
T_IN = {k: 0.04 + 0.06 * i for i, k in enumerate(ORDER)}
CAM = [
    (0.00, 560, 700, .46), (0.95, 378, 378, 1.12), (3.60, 378, 378, 1.17),
    (4.20, 972, 378, 1.62), (6.00, 972, 378, 1.70),
    (6.50, 576, 1002, .79), (8.05, 576, 1002, .83),
    (8.50, 279, 1438, 1.45), (11.10, 279, 1438, 1.52),
    (11.55, 873, 1438, 1.45), (14.50, 873, 1438, 1.52),
    (14.95, 279, 1854, 1.45), (18.10, 279, 1854, 1.52),
    (18.55, 873, 1854, 1.45), (21.90, 873, 1854, 1.52),
    (22.45, 576, 2380, .79), (23.70, 576, 2380, .82),
    (24.15, 576, 2951, .78), (25.95, 576, 2951, .84),
    (27.60, 489, 1393, .40), (TOTAL, 489, 1393, .39),
]
def cam(t):
    v = keyframes(t, [(a, (b, c, d)) for a, b, c, d in CAM])
    return v[0], v[1], v[2], 1.1 * math.sin(t * .42) - .4

def check(c, x, y, r, a, col=BLUE):
    c.drawCircle(x, y, r, P(col, 255 * a))
    pt = skia.Path(); pt.moveTo(x - r * .45, y + r * .02); pt.lineTo(x - r * .1, y + r * .38); pt.lineTo(x + r * .5, y - r * .38)
    c.drawPath(pt, P(WHITE, 255 * a, stroke=r * .22))

# ---------------------------------------------------------------- A: quruq javob
def wA(c, t):
    word_in(c, "Sun'iy intellekt sizga ham", 56, 100, font('Light', 46), t, 0.0, 0xA3A6AF, rise=24,
            sx=fit("Sun'iy intellekt sizga ham", font('Light', 46), 640))
    s, a = pop(t, 0.35)
    if a > 0:
        f = font('SemiBold', 38); w = f.measureText("Post yozib ber") + 64
        c.save(); c.translate(700 - w / 2, 175); c.scale(s, s); c.translate(-(700 - w / 2), -175)
        rr(c, 700 - w, 138, w, 76, 38, P(BLUE, 255 * a)); text(c, "Post yozib ber", 700 - w + 32, 189, f, WHITE, 255 * a)
        c.restore()
    s, a = pop(t, 0.75)
    if a > 0:
        rr(c, 56, 240, 520, 190, 34, P(0x2A2C33, 255 * a))
        if t < 1.25:
            for j in range(3): c.drawCircle(110 + j * 34, 335, 10, P(0x6B6E78, 255 * a * (.5 + .5 * math.sin(t * 12 - j))))
        else:
            for j, L in enumerate([440, 380, 260]):
                k = expo((t - 1.25 - j * .1) / .4); rr(c, 92, 280 + j * 46, L * k, 22, 11, P(0x4A4D56, 255 * a))
    # "quruq" — javob kartasi xiralashadi
    if t > 1.6:
        tilt = expo((t - 1.6) / .5)
        rr(c, 56, 240, 520, 190, 34, P(0x0E0F12, 90 * tilt))
    kin(c, "quruq,", 56, 560, fi('Black', 132), t, 1.60, WHITE, maxw=640, stagger=.03, sc0=1.6, rise=80)
    word_in(c, "oddiy javob", 56, 650, font('Regular', 54), t, 2.28, 0xC9CCD3, rise=24)
    word_in(c, "beryaptimi?", 56 + font('Regular', 54).measureText("oddiy javob "), 650, font('Bold', 54), t, 2.92, BLUE_L, rise=24)

# ---------------------------------------------------------------- B: gap savolda
def wB(c, t):
    word_in(c, "Muammo qayerda?", 36, 82, font('Medium', 34), t, 3.84, GREY, rise=18, sx=fit("Muammo qayerda?", font('Medium', 34), 290))
    s, a = pop(t, 3.95)
    if a > 0:
        dim = 1 - .55 * expo((t - 4.6) / .4)
        c.save(); c.translate(180, 220); c.scale(s, s); c.translate(-180, -220)
        rr(c, 30, 120, 300, 200, 34, P(0xE9EAEE, 255 * a))
        c.drawCircle(92, 182, 34, P(0xC9CACF, 255 * a * dim)); sparkle(c, 92, 182, 18, WHITE, 255 * a * dim)
        text(c, "Javob", 52, 284, font('Bold', 52), INK, 255 * a * dim)
        k = expo((t - 4.52) / .35)
        if k > 0: c.drawLine(46, 268, 46 + 200 * k, 268, P(RED, 255, stroke=7))
        if t > 4.6: rr(c, 222, 158, 84, 48, 24, P(RED, 255 * expo((t - 4.6) / .3))); text(c, "emas", 264, 192, font('Bold', 26), WHITE, 255 * expo((t - 4.6) / .3), 'c')
        c.restore()
    s, a = pop(t, 4.96)
    if a > 0:
        c.save(); c.translate(180, 450); c.scale(s, s); c.translate(-180, -450)
        rr(c, 30, 350, 300, 200, 34, P(INK, 255 * a))
        text(c, "?", 92, 470, font('Black', 120), BLUE_L, 255 * a, 'c')
        text(c, "Savol", 150, 470, font('Bold', 52), WHITE, 255 * a)
        pulse_ring(c, 92, 430, 50, t, 5.35, BLUE_L)
        c.restore()
    word_in(c, "gap", 36, 640, font('Light', 52), t, 4.96, GREY, rise=20)
    kin(c, "savolda", 36, 716, fi('Black', 78), t, 5.32, BLUE, maxw=290, stagger=.03, sc0=1.5)

# ---------------------------------------------------------------- H: yaxshi prompt = 4 qism
def wH(c, t):
    word_in(c, "Yaxshi", 64, 140, font('Light', 72), t, 6.18, 0xC9CCD3, rise=30)
    kin(c, "prompt", 60, 286, fi('Black', 150), t, 6.54, WHITE, maxw=700, stagger=.03, sc0=1.6, rise=80)
    word_in(c, "to'rt qismdan iborat", 66, 368, font('Regular', 50), t, 7.04, 0xA3A6AF, rise=22)
    s, a = pop(t, 7.04)
    if a > 0:
        c.save(); c.translate(950, 230); c.scale(s, s)
        c.drawCircle(0, 0, 150, P(BLUE, 255 * a)); pulse_ring(c, 0, 0, 150, t, 7.3, BLUE_L)
        text(c, "4", 0, 92, font('Black', 260), WHITE, 255 * a, 'c')
        c.restore()

# ---------------------------------------------------------------- 4 qism vidjetlari
PARTS = [
    dict(n="01", t0=8.35, title="Rol", tt=9.12, desc="unga kim bo'lishini ayting", td=9.84, ex="Siz tajribali kopiraytersiz", te=10.25),
    dict(n="02", t0=11.36, title="Vazifa", tt=12.08, desc="aniq nima kerakligini yozing", td=12.96, ex="Instagram uchun 5 ta post", te=13.45),
    dict(n="03", t0=14.76, title="Kontekst", tt=15.56, desc="kim uchun, qanday vaziyatda", td=16.44, ex="Kofexona, yosh mijozlar", te=16.95),
    dict(n="04", t0=18.36, title="Format", tt=19.12, desc=None, td=0, ex=None, te=0),
]
def wPart(c, t, j, dark):
    d = PARTS[j]; fg = WHITE if dark else INK; sub = 0xA3A6AF if dark else GREY; pill = 0x2A2C33 if dark else 0xEBECEF
    act = expo((t - d['t0']) / .4)
    rr(c, 36, 36, 104, 56, 28, P(lerp_col(pill, BLUE, act)))
    text(c, d['n'], 88, 76, font('Bold', 32), lerp_col(sub, WHITE, act), 255, 'c')
    word_in(c, ["Birinchisi", "Ikkinchisi", "Uchinchisi", "To'rtinchisi"][j], 160, 76, font('Medium', 32), t, d['t0'], sub, rise=14)
    kin(c, d['title'], 36, 196, fi('Black', 104), t, d['tt'], BLUE if not dark else BLUE_L, maxw=480, stagger=.035, sc0=1.6, rise=70)
    if d['desc']:
        word_in(c, d['desc'], 38, 256, font('Medium', 34), t, d['td'], fg, rise=16, sx=fit(d['desc'], font('Medium', 34), 480))
        a = expo((t - d['te'] + .2) / .4)
        if a > .01:
            rr(c, 36, 286, 486, 64, 32, P(pill, 255 * a))
            sparkle(c, 70, 318, 12, BLUE_L if dark else BLUE, 255 * a)
            f = font('Regular', 30); s = d['ex']; n = int(max(0, t - d['te']) * 24); sub_s = s[:n]
            c.save(); sx = fit(s, f, 400); c.translate(94, 329); c.scale(sx, 1)
            c.drawString(sub_s, 0, 0, f, P(fg, 255 * a))
            if n < len(s) or int(t * 2.5) % 2 == 0: rr(c, f.measureText(sub_s) + 5, -25, 3, 32, 1.5, P(BLUE_L if dark else BLUE, 255 * a))
            c.restore()
    else:
        opts = [("Ro'yxat", 19.88), ("Jadval", 20.64), ("Qisqa matn", 21.39)]
        x = 36; f = font('SemiBold', 28)
        for k, (s, tk) in enumerate(opts):
            w = f.measureText(s) + 38; sc, a = pop(t, tk)
            nxt = opts[k + 1][1] if k + 1 < len(opts) else 99
            on = expo((t - tk) / .25) * (1 - .75 * expo((t - nxt) / .25))
            if a > 0:
                c.save(); c.translate(x + w / 2, 300); c.scale(sc, sc); c.translate(-(x + w / 2), -300)
                rr(c, x, 268, w, 64, 32, P(lerp_col(0xEBECEF, BLUE, on), 255 * a))
                text(c, s, x + w / 2, 312, f, lerp_col(INK, WHITE, on), 255 * a, 'c'); c.restore()
            x += w + 9
        word_in(c, "qanday ko'rinishda", 38, 256, font('Medium', 34), t, 19.3, fg, rise=16)

# ---------------------------------------------------------------- P: tayyor shablon
def wP(c, t):
    word_in(c, "Tayyor", 56, 120, font('Light', 72), t, 22.50, GREY, rise=26)
    kin(c, "shablon", 56 + font('Light', 72).measureText("Tayyor "), 120, fi('Black', 88), t, 22.82, INK, stagger=.03, sc0=1.5)
    a = expo((t - 23.2) / .4)
    if a > .01:
        rr(c, 880, 62, 216, 70, 35, P(BLUE, 255 * a)); check(c, 922, 97, 18, a, WHITE)
        c.drawPath(skia.Path(), P(BLUE)); text(c, "Tayyor", 950, 110, font('SemiBold', 34), WHITE, 255 * a)
    rows = [("Rol", 0.55), ("Vazifa", 0.8), ("Kontekst", 0.65), ("Format", 0.45)]
    for j, (lab, L) in enumerate(rows):
        e = expo((t - 22.55 - j * .09) / .5)
        if e <= .01: continue
        y = 172 + j * 100 + 40 * (1 - e)
        rr(c, 56, y, 1040, 80, 24, P(0xF0F1F4, 255 * e))
        rr(c, 76, y + 16, 170, 48, 24, P(BLUE if j % 2 == 0 else INK, 255 * e))
        text(c, lab, 161, y + 51, font('SemiBold', 30), WHITE, 255 * e, 'c')
        k = expo((t - 22.9 - j * .1) / .6)
        rr(c, 272, y + 30, 780 * L * k, 20, 10, P(0xD7D8DD, 255 * e))

# ---------------------------------------------------------------- G: izoh CTA
def wG(c, t):
    a0 = expo((t - 23.85) / .45)
    if a0 > .01:
        c.drawCircle(96, 96, 36, P(INK, 255 * a0)); sparkle(c, 96, 96, 18, BLUE_L, 255 * a0)
        text(c, "Izoh qoldiring", 152, 110, font('SemiBold', 44), INK, 255 * a0)
        foc = expo((t - 24.0) / .35)
        rr(c, 52, 168, 1048, 144, 72, P(0xEEEFF2, 255 * a0)); rr(c, 52, 168, 1048, 144, 72, P(BLUE, 255 * a0 * foc, stroke=4))
        if t < 24.4: text(c, "Izoh yozing...", 110, 256, font('Regular', 44), 0xA3A6AF, 255 * a0 * (1 - expo((t - 24.2) / .2)))
    word_in(c, "shablon kerakmi?", 1092 - font('Medium', 36).measureText("shablon kerakmi?"), 108, font('Medium', 36), t, 23.2, GREY, rise=14)
    x = 110
    for j, ch in enumerate("PROMPT"):
        tj = 24.40 + j * .055
        if t < tj: break
        sc, al = pop(t, tj); f = font('Black', 84); w = f.measureText(ch)
        c.save(); c.translate(x + w / 2, 272); c.scale(sc, sc); c.drawString(ch, -w / 2, 0, f, P(INK, 255 * al)); c.restore(); x += w
    if 24.2 < t < 25.0 and int(t * 4) % 2 == 0: rr(c, x + 8, 206, 6, 82, 3, P(BLUE))
    if a0 > .01:
        pr = 1 - .14 * math.sin(math.pi * cl((t - 24.85) / .22)); act = expo((t - 24.5) / .3)
        c.save(); c.translate(1028, 240); c.scale(pr, pr)
        c.drawCircle(0, 0, 50, P(lerp_col(0xC9CACF, BLUE, act), 255 * a0))
        ar = skia.Path(); ar.moveTo(-14, -20); ar.lineTo(18, 0); ar.lineTo(-14, 20); ar.lineTo(-6, 0); ar.close()
        c.drawPath(ar, P(WHITE, 255 * a0)); c.restore()
    if t > 25.3:
        e = expo((t - 25.3) / .5); check(c, 84, 392 - 20 * (1 - e) + 26 * (1 - e) * 0, 22, e)
        line_tokens(c, [("shablonni", font('SemiBold', 44), INK, 25.35), ("yuboraman", font('SemiBold', 44), BLUE, 25.49)], 124, 408, t, maxw=950)

CONTENT = {'A': wA, 'B': wB, 'H': wH, 'P': wP, 'G': wG,
           'W1': lambda c, t: wPart(c, t, 0, 0), 'W2': lambda c, t: wPart(c, t, 1, 1),
           'W3': lambda c, t: wPart(c, t, 2, 1), 'W4': lambda c, t: wPart(c, t, 3, 0)}

def draw(t):
    s = skia.Surface(W, H); c = s.getCanvas(); c.drawImage(BG_IMG, 0, 0)
    cx, cy, z, rot = cam(t)
    c.save(); c.translate(SX0, SY0); c.rotate(rot); c.scale(z, z); c.translate(-cx, -cy)
    L, T = cx - (SX0 + 200) / z, cy - (SY0 + 300) / z; R, B = cx + (W - SX0 + 200) / z, cy + (H - SY0 + 300) / z
    for k in ORDER:
        x, y, w, h, dark = WG[k]
        if x > R or x + w < L or y > B or y + h < T: continue
        sc, a = pop(t, T_IN[k])
        if a <= 0: continue
        c.save(); c.translate(x + w / 2, y + h / 2); c.scale(sc, sc); c.translate(-w / 2, -h / 2)
        body(c, 0, 0, w, h, dark, a)
        c.save(); c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeWH(w, h), 58, 58), True); CONTENT[k](c, t); c.restore()
        c.restore()
    c.restore(); return snap(s)

def render(i):
    t = i / FPS; fr = draw(t)
    a, b = cam(max(0, t - 1 / FPS)), cam(t)
    vx = (b[0] - a[0]) * b[2]; vy = (b[1] - a[1]) * b[2]; vz = abs(math.log(b[2] / a[2])) * 900
    sp = math.hypot(vx, vy) + vz
    if sp > 6:
        Lk = int(min(70, sp * .55)) | 1
        if vz > math.hypot(vx, vy): fr = cv2.addWeighted(fr, .6, cv2.GaussianBlur(fr, (0, 0), Lk / 6), .4, 0)
        else:
            k = np.zeros((Lk, Lk), np.float32); ang = math.atan2(vy, vx)
            cv2.line(k, (int(Lk / 2 - math.cos(ang) * Lk / 2), int(Lk / 2 - math.sin(ang) * Lk / 2)),
                     (int(Lk / 2 + math.cos(ang) * Lk / 2), int(Lk / 2 + math.sin(ang) * Lk / 2)), 1, 1)
            k /= k.sum(); fr = cv2.filter2D(fr, -1, k)
    return grain(fr, i, 3.0)

if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'prev':
        preview(render, [float(x) for x in sys.argv[2].split(',')], os.path.join(HERE, sys.argv[3]), cols=6)
    elif mode == 'part':
        a, b = int(sys.argv[2]), int(sys.argv[3])
        render_range(render, a, b, os.path.join(HERE, 'parts2', f'p{a:04d}.mp4'))
