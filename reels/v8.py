"""KUNIGA 2 SOAT — cinematic, qorong'i, odamsiz. Soat / kalendar / bildirishnomalar / AI shar"""
import sys, os, math, re
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, '/tmp/claude-0/s/252544754133/scratchpad/work')
from engine import *

# ---------------------------------------------------------------- vaqt: pauzalarni cho'zamiz (nafas)
SHIFT = [(10.2, .5), (16.8, .3), (22.8, .9), (26.8, .7), (34.0, .6)]
def F(t): return t + sum(d for a, d in SHIFT if t >= a)
TOTAL = 41.5
LINES = [(0.00, 3.31, "Aytaylik, siz ishdan soat yettida qaytasiz"),
         (3.88, 5.44, "Farzandingiz to'qqizda uxlaydi"),
         (6.11, 9.40, "Demak, u bilan kuniga atigi ikki soatingiz bor"),
         (10.45, 11.16, "Endi o'ylab ko'ring"),
         (11.76, 16.47, "shu ikki soatning yarmi telefonga, ishdan qolgan hisobot va xabarlarga ketadi"),
         (17.14, 18.03, "Kuniga bir soat"),
         (18.54, 19.78, "Haftasiga yetti soat"),
         (20.24, 21.01, "Yiliga esa"),
         (21.28, 22.43, "o'n besh kundan ko'proq"),
         (23.09, 26.49, "Bu kunlarni farzandingiz sizga hech qachon qaytarib bermaydi"),
         (27.03, 29.74, "Sun'iy intellektning eng katta foydasi menimcha shu"),
         (30.16, 33.74, "takroriy ishni unga berasiz, vaqtingizni esa yaqinlaringizga"),
         (34.20, 35.78, "Yaqinlaringizning qadriga yeting")]
LINES = [(F(a), F(b), s) for a, b, s in LINES]
WORDS = []
for li, (s, e, txt) in enumerate(LINES):
    ws = txt.split(); sy = [max(1, len(re.findall(r"[aeiouAEIOU]", w))) + .6 for w in ws]; tot = sum(sy); t = s
    for w, k in zip(ws, sy):
        d = (e - s) * k / tot; WORDS.append((t, t + d, w.strip(',.:'), li)); t += d
CH, cur = [], []
for i, w in enumerate(WORDS):
    cur.append(i); nx = WORDS[i + 1] if i + 1 < len(WORDS) else None
    if len(cur) >= 4 or len(" ".join(WORDS[j][2] for j in cur)) > 24 or nx is None or nx[3] != w[3]: CH.append(cur); cur = []

BK = 0x05070B; WH = 0xF3F1EC; MUT = 0x8A8F99; WARM = 0xFFB27A; WARM2 = 0xFFD7B0; COLD = 0x56617A; AC = 0x4C8DFF; AC2 = 0x9CC0FF

# ---------------------------------------------------------------- umumiy
rng = np.random.default_rng(7)
DUST = [(rng.random(), rng.random(), rng.uniform(.6, 3.2), rng.uniform(.004, .02), rng.uniform(0, 6.28), rng.random()) for _ in range(70)]
def dust(c, t, warm=0.0, a=1.0):
    for x, y, r, sp, ph, z in DUST:
        yy = (y - t * sp) % 1.0; xx = (x + .015 * math.sin(t * .4 + ph)) % 1.0
        col = lerp_col(0xBFD3FF, WARM2, warm)
        bl = 0 if z < .7 else 4 + 10 * (z - .7) / .3; rad = r * (1 + 3 * (z > .85))
        al = (40 + 70 * (.5 + .5 * math.sin(t * 1.3 + ph * 3))) * a * (.5 if z > .85 else 1)
        c.drawCircle(xx * W, yy * H, rad, P(col, al, blur=bl))
def lerp_col(a, b, k):
    k = cl(k); return sum(int(lerp((a >> s) & 255, (b >> s) & 255, k)) << s for s in (16, 8, 0))
def beam(c, t, a=1.0, col=0xA9C4FF, x0=-120, ang=24):
    """derazadan tushgan yorug'lik nuri"""
    if a <= .01: return
    c.save(); c.translate(x0 + 40 * math.sin(t * .2), -200); c.rotate(-ang)
    sh = skia.GradientShader.MakeLinear([skia.Point(0, 0), skia.Point(0, 2600)], [C(col, 70 * a), C(col, 0)])
    p = skia.Paint(AntiAlias=True); p.setShader(sh); p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 70))
    pt = skia.Path(); pt.moveTo(120, 0); pt.lineTo(380, 0); pt.lineTo(900, 2600); pt.lineTo(-250, 2600); pt.close()
    c.drawPath(pt, p); c.restore()
def radial(c, cx, cy, r, col, a):
    if a <= .01: return
    sh = skia.GradientShader.MakeRadial(skia.Point(cx, cy), r, [C(col, a), C(col, 0)])
    p = skia.Paint(AntiAlias=True); p.setShader(sh); c.drawCircle(cx, cy, r, p)

def ctext(c, s, x, y, f, t, t0, col=WH, a=1.0, al='c', dur=1.0, track0=22, exit_t=None, exit_d=.6, maxw=940):
    """kino titr: harflar keng tracking'dan yig'iladi, blur'dan chiqadi"""
    e = expo((t - t0) / dur) if t >= t0 else 0
    if exit_t is not None: e *= 1 - soft((t - exit_t) / exit_d)
    if e <= .01: return
    tr = track0 * (1 - expo((t - t0) / (dur * 1.6)))
    ws = [f.measureText(ch) for ch in s]; tot = sum(ws) + tr * (len(s) - 1); sx = min(1, maxw / max(1, tot))
    xx = x - (tot * sx / 2 if al == 'c' else tot * sx if al == 'r' else 0)
    c.save(); c.translate(xx, y); c.scale(sx, sx); px = 0
    for ch, w in zip(s, ws):
        c.drawString(ch, px, 0, f, P(col, 255 * a * e, blur=12 * (1 - e))); px += w + tr
    c.restore()

def subs(c, t, hide=()):
    if any(a <= t < b for a, b in hide): return
    ch = None
    for k, cc in enumerate(CH):
        end = min(WORDS[cc[-1]][1] + .45, WORDS[CH[k + 1][0]][0] - .02 if k + 1 < len(CH) else 99)
        if WORDS[cc[0]][0] - .05 <= t < end: ch = cc; break
    if ch is None: return
    f = font('Regular', 40); ws = [WORDS[j][2] for j in ch]; sp = f.measureText(" ")
    wd = [f.measureText(w) for w in ws]; tot = sum(wd) + sp * (len(ws) - 1); x = W / 2 - tot / 2
    for j, w, d in zip(ch, ws, wd):
        e = expo((t - WORDS[j][0] + .05) / .5)
        if e > 0: c.drawString(w, x, 1585 + 8 * (1 - e), f, P(WH, 215 * e, blur=6 * (1 - e)))
        x += d + sp

# ---------------------------------------------------------------- soat
def clock(c, cx, cy, R, hours, a=1.0, arc=None, tilt=0.0, ring_a=1.0):
    """hours: soat strelkasi holati (masalan 19.0). arc: [(h0, h1, col, alpha), ...] doira bo'ylab yorug' yoy"""
    c.save(); c.translate(cx, cy)
    m = skia.Matrix.MakeAll(1, 0, 0, 0, 1, 0, 0, tilt, 1); c.concat(m)
    # siferblat
    radial(c, 0, 0, R * 1.25, 0x16202F, 160 * a)
    c.drawCircle(0, 0, R, P(0x0B0F16, 230 * a))
    c.drawCircle(0, 0, R, P(0x2A3242, 255 * a * ring_a, stroke=3))
    c.drawCircle(0, 0, R * .965, P(0x151B26, 255 * a * ring_a, stroke=1.5))
    for k in range(60):
        an = math.radians(k * 6 - 90); big = k % 5 == 0
        r0 = R * (.86 if big else .9); r1 = R * .94
        c.drawLine(r0 * math.cos(an), r0 * math.sin(an), r1 * math.cos(an), r1 * math.sin(an),
                   P(0xC9CED8 if big else 0x4A5263, 255 * a * ring_a, stroke=5 if big else 2))
    if arc:
        for h0, h1, col, al in arc:
            if al <= .01 or h1 <= h0: continue
            rect = skia.Rect.MakeLTRB(-R * 1.08, -R * 1.08, R * 1.08, R * 1.08)
            st = (h0 % 12) * 30 - 90; sw = (h1 - h0) * 30
            for bw, ba, bb in ((70, .25, 30), (30, .5, 10), (14, 1.0, 0)):
                p = P(col, 255 * al * a * ba, stroke=bw, blur=bb); p.setStrokeCap(skia.Paint.kButt_Cap)
                c.drawArc(rect, st, sw, False, p)
    # strelkalar
    hh = hours % 12; mm = (hours % 1) * 60
    for ang, ln, wd, col in ((hh * 30, R * .52, 12, WH), (mm * 6, R * .78, 6, 0xD8DCE4)):
        an = math.radians(ang - 90)
        c.drawLine(-R * .08 * math.cos(an), -R * .08 * math.sin(an), ln * math.cos(an), ln * math.sin(an), P(col, 255 * a, stroke=wd))
    c.drawCircle(0, 0, 14, P(WH, 255 * a)); c.drawCircle(0, 0, 6, P(0x0B0F16, 255 * a))
    c.restore()

def moon(c, x, y, r, a):
    if a <= .01: return
    radial(c, x, y, r * 3.2, 0xBFD3FF, 60 * a)
    c.saveLayer(); c.drawCircle(x, y, r, P(0xE8EEF8, 255 * a))
    p = P(0, 255); p.setBlendMode(skia.BlendMode.kDstOut); c.drawCircle(x + r * .45, y - r * .3, r * .9, p); c.restore()

def roll(c, s_old, s_new, x, y, f, k, col=WH, a=1.0):
    """raqam vertikal aylanadi"""
    k = einout(k); h = f.getSize() * .9
    c.save(); c.clipRect(skia.Rect.MakeLTRB(0, y - h * 1.05, W, y + h * .3))
    if k < 1: text(c, s_old, x, y - h * k, f, col, 255 * a * (1 - k), 'c', 10 * k)
    if k > 0: text(c, s_new, x, y + h * (1 - k), f, col, 255 * a * k, 'c', 10 * (1 - k))
    c.restore()

# ---------------------------------------------------------------- bildirishnoma kartalari
NOTES = [("Ish chati", "27 ta yangi xabar", 0x4C8DFF), ("Hisobot", "Bugun topshirilishi kerak", 0xE5484D),
         ("Email", "Shoshilinch: ertangi uchrashuv", 0xF2A93B), ("Jadval", "3 ta o'zgarish kiritildi", 0x3DD68C),
         ("Ish chati", "Fayllarni tekshirib bering", 0x4C8DFF)]
def note(c, x, y, k, a, sc=1.0, bl=0):
    nm, sub, col = NOTES[k]; w, h = 760, 132
    if a <= .01: return
    c.save(); c.translate(x, y); c.scale(sc, sc); c.translate(-w / 2, -h / 2)
    rr(c, 0, 18, w, h, 34, P(0, 120 * a, blur=26))
    rr(c, 0, 0, w, h, 34, P(0x1A2130, 215 * a, blur=bl))
    rr(c, 0, 0, w, h, 34, P(0xFFFFFF, 34 * a, stroke=1.5))
    rr(c, 26, 30, 72, 72, 20, P(col, 255 * a, blur=bl))
    text(c, nm, 122, 58, font('SemiBold', 34), WH, 255 * a, blur=bl)
    text(c, sub, 122, 102, font('Regular', 30), 0xA9AFBA, 255 * a, blur=bl, sx=min(1, 520 / font('Regular', 30).measureText(sub)))
    text(c, "hozir", w - 30, 58, font('Regular', 26), 0x7D828E, 255 * a, 'r', bl)
    c.restore()

# ---------------------------------------------------------------- kalendar
GC, GR = 14, 27; PITCH = 64; CELL = 48
rr_ = np.random.default_rng(11)
LOST = sorted(rr_.choice(365, 16, replace=False).tolist())
CELLS = [((k % GC - (GC - 1) / 2) * PITCH, (k // GC - (GR - 1) / 2) * PITCH) for k in range(365)]
PIECES = {k: [(rr_.uniform(-1, 1), rr_.uniform(.6, 1.4), rr_.uniform(0, 6.28), rr_.uniform(3, 8)) for _ in range(10)] for k in LOST}

def calendar(c, t, cx, cy, sc, appear_t, lost_t, dim=0.0, burn_t=None, warm_hi=None):
    c.save(); c.translate(cx, cy); c.scale(sc, sc)
    for k, (x, y) in enumerate(CELLS):
        d = math.hypot(x - CELLS[0][0], y - CELLS[0][1]) / 1500
        e = expo((t - appear_t - d * .9) / .5) if k else 1.0
        if e <= .01: continue
        isl = k in LOST; q = soft((t - lost_t - LOST.index(k) * .05) / .45) if isl else 0
        col = lerp_col(WARM, COLD, q); al = (1 - dim) * e
        if isl and burn_t is not None:
            b = (t - burn_t - LOST.index(k) * .06) / 2.6
            if b > 0:
                for dx, sp, ph, rad in PIECES[k]:
                    bb = cl(b); px = x + dx * 60 * bb + 14 * math.sin(ph + t * 2); py = y - sp * 700 * bb ** 1.3
                    c.drawCircle(px, py, rad * (1 - bb * .5) * .8 + 2, P(lerp_col(AC2, WARM2, bb), 255 * (1 - bb) * e, blur=1 + 5 * bb))
                al *= cl(1 - b * 3)
                if al <= .01: continue
        if isl and q > 0:
            rr(c, x - CELL / 2, y - CELL / 2, CELL, CELL, 10, P(col, 255 * al * (1 - q * .55)))
            rr(c, x - CELL / 2, y - CELL / 2, CELL, CELL, 10, P(AC2, 255 * al * q, stroke=3, blur=1))
            rr(c, x - CELL / 2, y - CELL / 2, CELL, CELL, 10, P(AC, 160 * al * q, stroke=8, blur=8))
        else:
            base = .5 if warm_hi is None else (.85 if k == warm_hi else .5)
            rr(c, x - CELL / 2, y - CELL / 2, CELL, CELL, 10, P(col, 255 * al * base))
    c.restore()

# ---------------------------------------------------------------- AI shar
def orb(c, cx, cy, R, t, a, pulse=0.0):
    if a <= .01: return
    radial(c, cx, cy, R * 4.2, AC, 70 * a)
    radial(c, cx, cy, R * 2.0, AC, 120 * a * (1 + pulse))
    for j in range(3):
        c.save(); c.translate(cx, cy); c.rotate(t * (20 + 14 * j) + j * 60); c.scale(1, .32 + .1 * j)
        c.drawCircle(0, 0, R * (1.55 + .28 * j), P(AC2, 120 * a, stroke=2)); c.restore()
    sh = skia.GradientShader.MakeRadial(skia.Point(cx - R * .3, cy - R * .35), R * 1.3, [C(0xFFFFFF, 255 * a), C(AC2, 255 * a), C(AC, 255 * a), C(0x1B3B8F, 255 * a)], [0, .25, .65, 1])
    p = skia.Paint(AntiAlias=True); p.setShader(sh); c.drawCircle(cx, cy, R * (1 + .04 * math.sin(t * 3) + .12 * pulse), p)

# ---------------------------------------------------------------- sahnalar (t = yakuniy vaqt)
CX, CY = W / 2, 860
def sc_clock(c, t):
    """0 – 11.9: soat 17:40 -> 19:00 -> 21:00, yoy, '2 soat'"""
    beam(c, t, 1.0 - .7 * soft((t - 10.7) / 1.0))
    # strelka
    if t < 2.4: hr = 17.6 + 1.4 * einout(t / 2.4)
    elif t < 3.9: hr = 19.0
    else: hr = 19.0 + 2.0 * einout((t - 3.95) / 1.3)
    # kamera: yaqindan, fokussiz -> orqaga
    pull = einout(t / 3.2); sc = lerp(1.9, 1.0, pull) + .05 * soft((t - 3.2) / 8)
    push = einout((t - 6.6) / 3.0); sc += .22 * push
    c.save(); c.translate(CX, CY - 150 * push); c.scale(sc, sc); c.translate(-CX, -CY)
    arc_k = einout((t - 6.4) / 1.8)
    dimk = soft((t - 10.7) / .9)
    clock(c, CX, CY, 330, hr, 1.0, [(7, 7 + 2 * arc_k, WARM, 1.0)], tilt=-.00012, ring_a=1 - .75 * dimk)
    c.restore()
    big = 1 - soft((t - 6.2) / .6)
    # 19:00 / 21:00
    f = font('Light', 150)
    if t < 3.95: ctext(c, "19:00", CX, 1390, f, t, 1.1, WH, big)
    else: roll(c, "19:00", "21:00", CX, 1390, f, (t - 3.95) / .8, WH, big)
    ctext(c, "ishdan qaytasiz", CX, 1470, font('Regular', 40), t, 1.6, MUT, big, exit_t=3.7, exit_d=.4)
    ctext(c, "farzandingiz uxlaydi", CX, 1470, font('Regular', 40), t, 4.3, MUT, big)
    moon(c, CX + 250, 1340, 26, big * expo((t - 4.5) / .8))
    # 2 soat
    e = 1 - soft((t - 10.6) / .8)
    ctext(c, "kuniga atigi", CX, 1290, font('Light', 52), t, 7.2, WH, .8 * e)
    ctext(c, "2 soat", CX, 1480, font('Serif', 210), t, 7.9, WARM, e, dur=1.2, track0=40)
    ctext(c, "Endi o'ylab ko'ring", CX, 1420, font('Serif', 96), t, 11.0, WH, 1, dur=1.0, exit_t=12.2, exit_d=.5)

def sc_phone(c, t):
    """11.9 – 17.8: yoyning yarmi ekranga ketadi, bildirishnomalar"""
    beam(c, t, .25, col=0x8FA7D6)
    k = einout((t - 13.2) / 3.2)
    sc = 1.22 + .06 * soft((t - 11.9) / 6)
    c.save(); c.translate(CX, CY); c.scale(sc, sc); c.translate(-CX, -CY + 30)
    clock(c, CX, CY, 330, 21.0, 1.0 - .35 * soft((t - 13) / 1), [(7, 9 - k, WARM, 1.0), (9 - k, 9, COLD, k)], tilt=-.00012, ring_a=.35)
    c.restore()
    # kartalar ekrandan pastdan chiqib, ustma-ust tizilib keladi
    for j in range(5):
        t0 = 13.0 + j * .55; e = expo((t - t0) / .8)
        if e <= .01: continue
        y = 1120 + j * 46 - (5 - j) * 0 ; yy = lerp(1900, 760 + j * 150, e) + 12 * math.sin(t * 1.1 + j)
        depth = (t - t0); sc2 = .86 + .14 * e - .02 * max(0, (4 - j)) * soft((t - 15.5) / 1)
        note(c, CX + 10 * math.sin(j * 2.1 + t * .6), yy, j, e * (1 - soft((t - 17.3) / .5)), sc2, bl=0)
    ctext(c, "1 soat — ekranga", CX, 1640 - 120, font('Light', 54), t, 15.0, AC2, 1 - soft((t - 17.3) / .5))

def sc_count(c, t):
    """17.8 – 20.9: 1 soat, 7 soat (hafta ustunlari)"""
    beam(c, t, .3)
    radial(c, CX, 820, 700, 0x1A2A4A, 120)
    e1 = 1 - soft((t - 19.1) / .4)
    ctext(c, "kuniga", CX, 640, font('Light', 54), t, 17.9, MUT, e1)
    ctext(c, "1 soat", CX, 900, font('Serif', 260), t, 18.0, WH, e1, dur=.9, track0=36)
    # hafta
    days = ["Du", "Se", "Ch", "Pa", "Ju", "Sh", "Ya"]
    e2 = expo((t - 19.2) / .6) * (1 - soft((t - 20.8) / .3))
    if e2 > .01:
        ctext(c, "haftasiga", CX, 560, font('Light', 54), t, 19.3, MUT, e2)
        for j, d in enumerate(days):
            q = expo((t - 19.45 - j * .1) / .45); x = CX + (j - 3) * 120
            hgt = 300 * q
            rr(c, x - 38, 1060 - 300, 76, 300, 22, P(0x1A2130, 255 * e2))
            rr(c, x - 38, 1060 - hgt, 76, hgt, 22, P(COLD, 255 * e2 * q))
            rr(c, x - 38, 1060 - hgt, 76, hgt, 22, P(AC2, 90 * e2 * q, stroke=2))
            text(c, d, x, 1130, font('Medium', 34), MUT, 255 * e2 * q, 'c')
        f = font('Serif', 200); n = min(7, int(1 + 6 * cl((t - 19.45) / .8)))
        text(c, f"{n} soat", CX, 1390, f, WH, 255 * e2, 'c')

def sc_year(c, t):
    """20.9 – 24.6: bitta kundan butun yilga zoom-out, 15+ kun yo'qoladi"""
    z = einout((t - 20.95) / 1.9)
    sc = math.exp(lerp(math.log(9.0), math.log(.8), z))
    cx = CX - CELLS[0][0] * sc * (1 - z); cy = 900 - CELLS[0][1] * sc * (1 - z)
    dim = .55 * soft((t - 22.6) / .6)
    calendar(c, t, cx, cy, sc, 21.0, 22.1, dim=dim, warm_hi=0)
    ctext(c, "yiliga", CX, 1440, font('Light', 58), t, 21.1, WH, 1 - soft((t - 22.0) / .4))
    a = 1 - soft((t - 24.3) / .4)
    if t > 22.4:
        radial(c, CX, 900, 560, BK, 220 * expo((t - 22.4) / .6) * a)
    ctext(c, "15+ kun", CX, 960, font('Serif', 230), t, 22.5, WH, a, dur=1.0, track0=40)
    ctext(c, "o'n besh kundan ko'proq", CX, 1070, font('Light', 46), t, 22.9, MUT, a)

def sc_never(c, t):
    """24.6 – 29.2: yo'qolgan kunlar zarraga aylanib uchib ketadi. 'hech qachon'"""
    calendar(c, t, CX, 900, .8, -99, -99, dim=.6 + .3 * soft((t - 25) / 2), burn_t=24.9)
    radial(c, CX, 880, 620, BK, 200)
    ctext(c, "Bu kunlarni farzandingiz sizga", CX, 760, font('Light', 46), t, 24.9, MUT, 1, dur=1.2, exit_t=28.7)
    ctext(c, "hech qachon", CX, 920, font('Serif', 170), t, 26.0, WH, 1, dur=1.6, track0=30, exit_t=28.7)
    ctext(c, "qaytarib bermaydi", CX, 1040, font('Light', 52), t, 27.0, WH, .85, dur=1.2, exit_t=28.7)

def sc_ai(c, t):
    """29.2 – 36.9: AI shar, ishlar unga ketadi, vaqt yaqinlarga qaytadi"""
    beam(c, t, .35, col=0x7EA6FF)
    ap = expo((t - 29.4) / 1.4)
    # absorb
    eat = [32.9 + j * .32 for j in range(5)]
    pulse = sum(math.exp(-max(0, t - (e + .55)) * 6) * (t > e + .55) for e in eat) * .5
    oy = lerp(1000, 800, ap)
    fade_orb = 1 - soft((t - 35.0) / 1.2)
    orb(c, CX, oy, 110 * (.6 + .4 * ap), t, ap * fade_orb, pulse)
    ctext(c, "sun'iy intellektning eng katta foydasi", CX, 450, font('Light', 46), t, 29.6, MUT, 1, exit_t=32.4, exit_d=.4)
    for j in range(5):
        t0 = 31.0 + j * .25; e = expo((t - t0) / .7)
        if e <= .01: continue
        sx_ = -1 if j % 2 else 1
        hx = CX; hy = 1130 + j * 85
        q = einout((t - eat[j]) / .6)
        x = lerp(hx, CX, q) + sx_ * 30 * math.sin(q * math.pi); y = lerp(hy, oy, q)
        note(c, x, y, j, e * (1 - q ** 2), lerp(.72, .1, q), bl=6 * q)
    ctext(c, "takroriy ish — AI ga", CX, 560, font('Medium', 52), t, 32.6, AC2, 1, exit_t=34.6, exit_d=.4)
    # vaqt yaqinlarga: soat yana iliq
    w = einout((t - 34.9) / 1.6)
    if w > 0:
        radial(c, CX, 860, 900, WARM, 70 * w)
        c.save(); c.translate(CX, 860); s_ = lerp(.6, 1.0, w); c.scale(s_, s_); c.translate(-CX, -860)
        clock(c, CX, 860, 330, 21.0 - 2 * (1 - w), w, [(7, 7 + 2 * einout((t - 35.4) / 1.2), WARM, 1.0)], tilt=-.00012, ring_a=.5)
        c.restore()
        ctext(c, "vaqtingiz — yaqinlaringizga", CX, 1420, font('Serif', 82), t, 35.2, WARM2, 1, exit_t=36.8, exit_d=.4)

def sc_end(c, t):
    """36.9 – 41.5: iliq yakun"""
    w = expo((t - 36.9) / 1.5)
    radial(c, CX, 980, 1100, WARM, 80 * w)
    beam(c, t, .8 * w, col=WARM2, x0=-60)
    dust(c, t, 1.0, .9)
    out = 1 - soft((t - 40.4) / 1.0)
    ctext(c, "Yaqinlaringizning", CX, 900, font('Serif', 120), t, 37.25, WARM2, out, dur=1.4, track0=24)
    ctext(c, "qadriga yeting", CX, 1040, font('Serif', 120), t, 37.75, WH, out, dur=1.4, track0=24)
    ctext(c, "@oripov_diyorbek", CX, 1250, font('Regular', 34), t, 38.9, MUT, out * .8)

SC = [(0, 12.45, sc_clock), (12.05, 17.95, sc_phone), (17.75, 21.0, sc_count), (20.85, 24.75, sc_year),
      (24.5, 29.4, sc_never), (29.1, 37.1, sc_ai), (36.8, TOTAL + 1, sc_end)]

# ---------------------------------------------------------------- post
_g = np.random.default_rng(5)
GRAIN = [cv2.resize(_g.normal(0, 1, (H // 2, W // 2)).astype(np.float32), (W, H))[..., None] for _ in range(8)]
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
VIGN = (1 - .62 * np.clip(((xx - W / 2) / (W * .78)) ** 2 + ((yy - H * .46) / (H * .62)) ** 2, 0, 1) ** 1.2)[..., None]
def layer(fn, t):
    s, c = new_surface(BK)
    radial(c, W / 2, 820, 1000, 0x0E1420, 255)
    dust(c, t, 0.0, .8)
    fn(c, t)
    return snap(s).astype(np.float32)
def post(fr, i, t):
    # bloom
    sm = cv2.resize(fr, (W // 4, H // 4), interpolation=cv2.INTER_AREA)
    br = np.clip(sm - 110, 0, None) * 1.4
    bl = cv2.GaussianBlur(br, (0, 0), 8) * .55 + cv2.GaussianBlur(br, (0, 0), 24) * .55
    fr = fr + cv2.resize(bl, (W, H), interpolation=cv2.INTER_LINEAR)
    # grade: sovuq soyalar, iliq yorug'lar
    lum = fr.mean(2, keepdims=True) / 255
    fr = fr + (1 - lum) * np.array([-2, 0, 5], np.float32) + lum * np.array([4, 1, -3], np.float32)
    fr = fr * VIGN
    # xromatik aberratsiya chetlarda
    fr[..., 0] = cv2.resize(fr[..., 0], None, fx=1.004, fy=1.004)[int(H * .002):int(H * .002) + H, int(W * .002):int(W * .002) + W]
    fr = fr + GRAIN[i % 8] * 6.5
    fl = 1 + .015 * math.sin(t * 17) * math.sin(t * 5.3)
    fo = soft(t / .8) * (1 - soft((t - (TOTAL - .5)) / .5))
    return np.clip(fr * fl * fo, 0, 255).astype(np.uint8)

def render(i):
    t = i / FPS
    act = [(a, b, fn) for a, b, fn in SC if a <= t < b]
    if len(act) == 1:
        fr = layer(act[0][2], t)
    else:
        (a0, b0, f0), (a1, b1, f1) = act[0], act[-1]
        p = cl((t - a1) / (b0 - a1)); e = einout(p)
        A = layer(f0, t); B = layer(f1, t)
        k = math.sin(math.pi * p)
        A = cv2.GaussianBlur(A, (0, 0), 1 + 22 * e); B = cv2.GaussianBlur(B, (0, 0), 1 + 22 * (1 - e)) if e < .98 else B
        A = camera(A, 1 + .08 * e); B = camera(B, 1.08 - .08 * e)
        fr = A * (1 - e) + B * e
    s, c = new_surface(None)
    subs(c, t, hide=[(36.9, 99)])
    o = snap(s).astype(np.float32); s2 = skia.Surface(W, H)
    # subtitrni ustiga (shaffof qatlam): to'g'ridan alfa bilan
    img = s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType).astype(np.float32)
    a = img[..., 3:4] / 255; fr = fr * (1 - a) + img[..., :3] * a
    # sekin "qo'l" kamera
    fr = camera(fr, 1.015 + .004 * math.sin(t * .7), 5 * math.sin(t * .53), 6 * math.sin(t * .41))
    return post(fr, i, t)

if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'prev':
        preview(render, [float(x) for x in sys.argv[2].split(',')], os.path.join(HERE, sys.argv[3]), cols=6)
    elif mode == 'part':
        a, b = int(sys.argv[2]), int(sys.argv[3]); os.makedirs(os.path.join(HERE, 'parts8'), exist_ok=True)
        render_range(render, a, b, os.path.join(HERE, 'parts8', f'p{a:04d}.mp4'))
