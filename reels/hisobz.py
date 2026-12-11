"""Hisobz motion reel: 'Qadimda qanday hisoblashgan' — 4 fakt.
python3 hisobz.py info | cues | prev <t,t,..> <out.jpg> | part A B"""
import sys, os, json, math
import numpy as np, cv2, skia
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, 'engine'))
from engine import *

BRAND, ACC, RED, GRN, WH = 0xE8622A, 0xFF9A52, 0xFF6A4D, 0x4ADE80, 0xFFFFFF
def O(w, s): return font(f'Onest{w}', s)

WORDS = json.load(open(os.path.join(HERE, 'aud_hisobz', 'words.json')))
LEAD = .4
def T(w, after=0.0, end=False):
    for x in WORDS:
        if x[1] >= after - 1e-6 and x[0].lower().startswith(w.lower()): return (x[2] if end else x[1]) + LEAD
    raise KeyError(w)
VEND = WORDS[-1][2] + LEAD
OUT0 = VEND + .15
TOTAL = OUT0 + 3.0
NF = int(TOTAL * FPS)

def fmt(v): return f"{int(round(v)):,}".replace(',', ' ')
def fit(s, f, maxw): return min(1.0, maxw / max(1, f.measureText(s)))
def ein(t, t0, d=.5): return expo((t - t0) / d)

# ---------------------------------------------------------------- background
_DOTS = None
def background(c, t):
    global _DOTS
    c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeRadial(skia.Point(540, 820), 1500, [C(0x1E130C), C(0x0D0907)])))
    for k, (bx, by, r0, col, al) in enumerate([(240, 520, 520, 0xE8622A, .30), (860, 1300, 560, 0xFF9A52, .18), (700, 300, 380, 0xE8622A, .16)]):
        x = bx + 90 * math.sin(t * .23 + k * 2.1); y = by + 70 * math.cos(t * .19 + k * 1.3)
        r = r0 * (1 + .08 * math.sin(t * .6 + k))
        c.drawCircle(x, y, r, skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeRadial(
            skia.Point(x, y), r, [C(col, 255 * al), C(col, 0)])))
    # rays
    c.save(); c.translate(-120, -260); c.rotate(14 + 4 * math.sin(t * .12))
    for k in range(5):
        a0 = k * 9 + 3 * math.sin(t * .2 + k)
        p = skia.Path(); p.moveTo(0, 0)
        p.lineTo(2600 * math.cos(math.radians(a0)), 2600 * math.sin(math.radians(a0)))
        p.lineTo(2600 * math.cos(math.radians(a0 + 2.6)), 2600 * math.sin(math.radians(a0 + 2.6))); p.close()
        c.drawPath(p, skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeRadial(skia.Point(0, 0), 2200,
                   [C(0xFFD2A8, 16), C(0xFFD2A8, 0)])))
    c.restore()
    # dot grid parallax
    ox = (t * 7) % 46; oy = (t * 11) % 46
    pts = [skia.Point(x + ox, y - oy) for x in range(-46, W + 46, 46) for y in range(0, H + 92, 46)]
    p = skia.Paint(AntiAlias=True, Color=C(WH, 18)); p.setStrokeWidth(3.2); p.setStrokeCap(skia.Paint.kRound_Cap)
    c.drawPoints(skia.Canvas.kPoints_PointMode, pts, p)
    # vignette
    c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeRadial(skia.Point(540, 900), 1250,
                [C(0, 0), C(0, 0), C(0, 170)], [0, .55, 1])))

# ---------------------------------------------------------------- kit
def glass(c, x, y, w, h, a=1.0, r=40):
    if a <= .01: return
    rr(c, x, y + 22, w, h, r, P(0, 110 * a, blur=34))
    rr(c, x, y, w, h, r, P(WH, 19 * a))
    sh = skia.GradientShader.MakeLinear([skia.Point(0, y), skia.Point(0, y + h * .5)], [C(WH, 22 * a), C(WH, 0)])
    rr(c, x, y, w, h, r, skia.Paint(AntiAlias=True, Shader=sh))
    rr(c, x, y, w, h, r, P(WH, 41 * a, stroke=1.5))

def track(c, s, x, y, f, col, a=255, em=.22, al='l'):
    sp = f.getSize() * em; ws = [f.measureText(ch) for ch in s]; tot = sum(ws) + sp * (len(s) - 1)
    xx = x - (tot / 2 if al == 'c' else 0)
    for ch, w in zip(s, ws): c.drawString(ch, xx, y, f, P(col, a)); xx += w + sp
    return tot

def pill(c, s, cx, cy, f, a=1.0, fill=None, col=WH, dot=None, sc=1.0, h=76):
    if a <= .01: return
    w = f.measureText(s) + 64 + (30 if dot else 0)
    c.save(); c.translate(cx, cy); c.scale(sc, sc)
    if fill is None: glass(c, -w / 2, -h / 2, w, h, a, h / 2)
    else:
        rr(c, -w / 2, -h / 2 + 14, w, h, h / 2, P(fill, 120 * a, blur=26)); rr(c, -w / 2, -h / 2, w, h, h / 2, P(fill, 255 * a))
    x0 = -w / 2 + 32
    if dot: c.drawCircle(x0 + 8, 0, 9, P(dot, 255 * a)); x0 += 30
    c.drawString(s, x0, f.getSize() * .36, f, P(col, 255 * a)); c.restore()

def pop_pill(c, s, cx, cy, t, t0, f=None, **kw):
    if t < t0: return
    q = (t - t0) / .45; pill(c, s, cx, cy, f or O(600, 38), min(1, q * 3), sc=.7 + .3 * backout(q), **kw)

def logo(c, cx, cy, s, a=1.0, glow=0.0):
    if a <= .01: return
    if glow > 0: c.drawCircle(cx, cy, s * 1.1, P(BRAND, 150 * glow * a, blur=s * .55))
    sh = skia.GradientShader.MakeLinear([skia.Point(cx - s / 2, cy - s / 2), skia.Point(cx + s / 2, cy + s / 2)], [C(0xF7A052), C(0xD9541C)])
    p = skia.Paint(AntiAlias=True, Shader=sh); p.setAlphaf(a)
    rr(c, cx - s / 2, cy - s / 2, s, s, s * .28, p)
    text(c, "H", cx, cy + s * .22, O(800, s * .62), WH, 255 * a, 'c')

def header(c, t, n, t0):
    e = ein(t, t0, .6)
    if e <= .01: return
    c.save(); c.translate(0, -30 * (1 - e))
    f = O(700, 30); s = f"{n}-FAKT"; w = f.measureText(s) + f.getSize() * .22 * (len(s) - 1) + 52
    rr(c, 110, 262, w, 58, 29, P(BRAND, 255 * e)); track(c, s, 136, 302, f, WH, 255 * e)
    x = 110 + w + 30
    for k in range(4):
        rr(c, x, 287, 84, 8, 4, P(WH, 40 * e))
        fill = 1.0 if k < n - 1 else (ein(t, t0 + .25, .8) if k == n - 1 else 0)
        if fill > 0: rr(c, x, 287, 84 * fill, 8, 4, P(ACC, 255 * e))
        x += 96
    text(c, f"0{n} / 04", 970, 302, O(600, 32), WH, 150 * e, 'r')
    c.restore()
    text(c, f"0{n}", 1010, 1560, O(800, 560), WH, 9 * e, 'r')

def big_in(c, s, x, y, f, t, t0, col=WH, al='l', maxw=860, exit_t=None):
    kinetic(c, s, x, y, f, t, t0, col, al, stagger=.028, dur=.6, rise=50, sc0=1.3, blur0=14, exit_t=exit_t, sx=fit(s, f, maxw))

def sub_in(c, toks, x, y, f, t, col=WH, a=220, exit_t=None, maxw=860):
    line_tokens(c, [(s, f, col, t0) for s, t0 in toks], x, y, t, exit_t=exit_t, maxw=maxw)

def strike(c, x0, x1, y, k, col=RED, sw=9):
    if k > 0: c.drawLine(x0, y, x0 + (x1 - x0) * k, y, P(col, 255, stroke=sw))

def card_in(c, t, t0, x, y, w, h):
    e = ein(t, t0, .7)
    c.save(); c.translate(0, 80 * (1 - e)); glass(c, x, y, w, h, e); return e

# ---------------------------------------------------------------- illustrations
def bone(c, cx, cy, L, th, rot, a=1.0):
    c.save(); c.translate(cx, cy); c.rotate(rot)
    c.drawOval(skia.Rect.MakeXYWH(-L / 2, th * .55, L, th * .5), P(0, 120 * a, blur=22))
    sh = skia.GradientShader.MakeLinear([skia.Point(0, -th * .7), skia.Point(0, th * .7)], [C(0xF4EAD6), C(0xD9C6A3), C(0xA88E68)], [0, .55, 1])
    p = skia.Paint(AntiAlias=True, Shader=sh); p.setAlphaf(a)
    path = skia.Path()
    path.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-L / 2 + th * .4, -th * .36, L / 2 - th * .4, th * .36), th * .3, th * .3))
    for sx in (-1, 1):
        ex = sx * (L / 2 - th * .45)
        path.addCircle(ex, -th * .26, th * .42); path.addCircle(ex, th * .26, th * .42)
    path.setFillType(skia.PathFillType.kWinding)
    c.drawPath(path, p)
    for k in range(6):
        y = -th * .2 + k * th * .08
        c.drawLine(-L / 2 + th, y, L / 2 - th, y + 3, P(0x8A6E4B, 18 * a, stroke=1.5))
    c.restore()

NOTCH_G = [5, 5, 5, 5, 4]
def notch_pos(L):
    xs = []; x = -L / 2 + 120
    for g in NOTCH_G:
        for k in range(g): xs.append(x); x += 20
        x += 26
    sc = (L - 240) / (x - 26 - (-L / 2 + 120))
    return [(-L / 2 + 120) + (v - (-L / 2 + 120)) * sc for v in xs]

def tablet(c, cx, cy, w, h, rot, a=1.0):
    c.save(); c.translate(cx, cy); c.rotate(rot)
    rr(c, -w / 2, -h / 2 + 30, w, h, 46, P(0, 140 * a, blur=30))
    sh = skia.GradientShader.MakeLinear([skia.Point(-w / 2, -h / 2), skia.Point(w / 2, h / 2)], [C(0xCF9C70), C(0xA8744B), C(0x8A5A37)], [0, .6, 1])
    p = skia.Paint(AntiAlias=True, Shader=sh); p.setAlphaf(a); rr(c, -w / 2, -h / 2, w, h, 46, p)
    rr(c, -w / 2 + 6, -h / 2 + 6, w - 12, h - 12, 40, P(0xE7B98E, 60 * a, stroke=3))
    rng = np.random.default_rng(7)
    for _ in range(140):
        x, y = rng.uniform(-w / 2 + 20, w / 2 - 20), rng.uniform(-h / 2 + 20, h / 2 - 20)
        c.drawCircle(float(x), float(y), float(rng.uniform(1, 3)), P(0x5E3A22 if rng.random() < .6 else 0xF0C9A0, 50 * a))
    c.restore()

def wedge(c, x, y, ang, s, a, col=0x4A2C17):
    if a <= .01: return
    c.save(); c.translate(x, y); c.rotate(ang)
    p = skia.Path(); p.moveTo(0, -s * .5); p.lineTo(s * .95, 0); p.lineTo(0, s * .5); p.close()
    c.drawPath(p, P(col, 230 * a)); c.drawLine(s * .7, 0, s * 2.3, 0, P(col, 210 * a, stroke=s * .2))
    c.drawLine(0, -s * .5, s * .95, 0, P(0xF3CFA6, 70 * a, stroke=2))
    c.restore()

def sticks(c, x, y, L, rot, a=1.0, burn=0.0):
    c.save(); c.translate(x, y); c.rotate(rot)
    col = 0xA8784C if burn < .5 else 0x5A3A22
    rr(c, -L / 2, -14, L, 28, 12, P(col, 255 * a))
    rr(c, -L / 2, -14, L, 9, 6, P(0xD6A574, 90 * a))
    for k in range(7): c.drawLine(-L / 2 + 26 + k * 26, -14, -L / 2 + 26 + k * 26, 4, P(0x3E2614, 220 * a, stroke=4))
    if burn > 0: rr(c, -L / 2, -14, L, 28, 12, P(0xFF7A2A, 160 * burn * a, blur=6))
    c.restore()

def flame(c, x, y, h, w, t, k, a=1.0):
    fl = 1 + .18 * math.sin(t * 9 + k * 1.7) + .1 * math.sin(t * 15.3 + k)
    hh = h * fl; sway = 10 * math.sin(t * 5 + k)
    p = skia.Path(); p.moveTo(x - w / 2, y)
    p.cubicTo(x - w * .6, y - hh * .5, x + sway - w * .1, y - hh * .7, x + sway, y - hh)
    p.cubicTo(x + sway + w * .1, y - hh * .7, x + w * .6, y - hh * .5, x + w / 2, y); p.close()
    sh = skia.GradientShader.MakeLinear([skia.Point(0, y), skia.Point(0, y - hh)], [C(0xFFE2A0, 255 * a), C(0xFF8A2A, 230 * a), C(0xE8442A, 0)], [0, .45, 1])
    c.drawPath(p, skia.Paint(AntiAlias=True, Shader=sh))

def building(c, x0, base, w, a=1.0, glow=0.0):
    col = 0x120B07
    body = skia.Path(); top = base - 170
    body.addRect(skia.Rect.MakeLTRB(x0, top, x0 + w, base))
    body.moveTo(x0 + w * .3, top); body.lineTo(x0 + w * .5, top - 120); body.lineTo(x0 + w * .7, top); body.close()
    for k, px in enumerate([.06, .3, .7, .94]):
        X = x0 + w * px; hh = 250 if k in (0, 3) else 190
        body.addRect(skia.Rect.MakeLTRB(X - 26, base - hh, X + 26, base))
        body.moveTo(X - 26, base - hh); body.lineTo(X, base - hh - 90); body.lineTo(X + 26, base - hh); body.close()
    c.drawPath(body, P(col, 255 * a))
    for k in range(11):
        X = x0 + 40 + k * (w - 80) / 10
        if abs(X - (x0 + w * .3)) < 34 or abs(X - (x0 + w * .7)) < 34: continue
        rr(c, X - 10, top + 40, 20, 56, 10, P(0xFF9A52, (35 + 200 * glow * (.7 + .3 * math.sin(k * 3.1))) * a))
        rr(c, X - 10, top + 112, 20, 40, 10, P(0xFF9A52, (25 + 170 * glow) * a))

def mini(c, kind, cx, cy, s, a):
    if kind == 0: bone(c, cx, cy, s * 1.2, s * .28, -12, a)
    elif kind == 1:
        tablet(c, cx, cy, s * .72, s * .82, -4, a)
        for r in range(3):
            for q in range(3): wedge(c, cx - s * .22 + q * s * .17, cy - s * .22 + r * s * .2, 0, s * .07, a)
    elif kind == 2:
        c.drawLine(cx - s * .45, cy - s * .3, cx + s * .45, cy - s * .3, P(0xE9D9B8, 255 * a, stroke=6))
        for q in range(4):
            X = cx - s * .32 + q * s * .21; c.drawLine(X, cy - s * .3, X, cy + s * .4, P([0xE9D9B8, ACC, 0xC98B5A, 0xF2E8D5][q], 255 * a, stroke=4))
            c.drawOval(skia.Rect.MakeXYWH(X - 9, cy + s * (.02 * q - .05) - 6, 18, 13), P(0x7A4E2C, 255 * a))
    else:
        sticks(c, cx, cy - 10, s * .9, -14, a); sticks(c, cx, cy + 24, s * .8, 10, a)

def check(c, cx, cy, s, col, a, k=1.0):
    p = skia.Path(); p.moveTo(cx - s * .45, cy); p.lineTo(cx - s * .12, cy + s * .32); p.lineTo(cx + s * .48, cy - s * .34)
    m = skia.PathMeasure(p, False); seg = skia.Path(); m.getSegment(0, m.getLength() * cl(k), seg, True)
    c.drawPath(seg, P(col, 255 * a, stroke=s * .16))

# ---------------------------------------------------------------- scenes
def s_hook(c, t, lt):
    f = O(800, 128)
    track(c, "TARIX · HISOB-KITOB", 110, 560, O(700, 30), ACC, 255 * ein(t, -.5, .6))
    big_in(c, "Hisob-kitob", 110, 720, f, t, -.45)
    big_in(c, "yozuvdan ham", 110, 860, f, t, -.3)
    big_in(c, "qadimiy", 110, 1000, f, t, -.15, ACC)
    k = soft((t - T('qadimiy')) / .5)
    if k > 0: rr(c, 110, 1028, f.measureText("qadimiy") * k, 12, 6, P(BRAND))
    text(c, "?", 1020, 1180, O(800, 700), WH, 12, 'r')
    sub_in(c, [("Buni", T('Buni')), ("bilarmidingiz?", T('bilarmidingiz'))], 110, 1150, O(600, 56), t)
    pop_pill(c, "20 000 yil", 110 + 150, 1270, t, T('bilarmidingiz') + .2, dot=ACC)
    pop_pill(c, "4 ta fakt", 110 + 150 + 300, 1270, t, T('bilarmidingiz') + .45, dot=ACC)

def s_f1(c, t, lt):
    t0 = SC[1][0]; header(c, t, 1, t0)
    a = T('Yigirma'); e = ein(t, a - .1, .5)
    if e > .01:
        v = 20000 * einout((t - a) / (T('yil') + .1 - a))
        text(c, fmt(v) + " yil", 110, 480 + 30 * (1 - e), O(800, 140), ACC, 255 * e, blur=10 * (1 - e))
    sub_in(c, [("avval", T('avval')), ("suyakka", T('suyakka')), ("chiziq", T('chiziq')), ("o'yib", T("o'yib")), ("sanashgan", T('sanashgan'))], 110, 570, O(600, 48), t)
    ce = card_in(c, t, t0 + .15, 110, 650, 860, 600)
    L, th, rot = 680, 92, -7
    bone(c, 540, 930, L, th, rot, ce)
    xs = notch_pos(L); n = len(xs); s0, s1 = T('chiziq') - .1, T('ataladi') - .3
    done = 0
    c.save(); c.translate(540, 930); c.rotate(rot)
    for k, x in enumerate(xs):
        tk = s0 + (s1 - s0) * k / (n - 1); q = cl((t - tk) / .12)
        if q <= 0: continue
        done += 1
        c.drawLine(x - 4, -th * .32, x - 4 + 8 * q, -th * .32 + th * .64 * q, P(0x4A3320, 240, stroke=6))
        if t - tk < .4:
            for j in range(4):
                g = (t - tk) / .4; ang = j * 1.6 + k
                c.drawCircle(x + 30 * g * math.cos(ang), -th * .4 - 40 * g * abs(math.sin(ang)) + 30 * g * g, 3, P(0xF4EAD6, 200 * (1 - g)))
    c.restore()
    if done:
        text(c, "chiziqlar", 160, 1190, O(500, 34), WH, 150 * ce)
        text(c, str(done), 160 + O(500, 34).measureText("chiziqlar") + 16, 1190, O(800, 44), ACC, 255 * ce)
    c.restore()
    pop_pill(c, "Ishango suyagi · Afrika", 540, 1340, t, T('Ishango'), dot=ACC, f=O(600, 40))

def s_f2(c, t, lt):
    t0 = SC[2][0]; header(c, t, 2, t0)
    sub_in(c, [("Eng", T('eng')), ("qadimgi", T('qadimgi')), ("yozuvlarning", T('yozuvlarning')), ("ko'pi", T("ko'pi"))], 110, 420, O(600, 50), t)
    f = O(800, 130); x = 110
    big_in(c, "she'r", x, 560, f, t, T("she'r") - .05)
    w1 = f.measureText("she'r")
    strike(c, x - 6, x + w1 + 6, 520, soft((t - T('emas')) / .3))
    e = ein(t, T('emas') + .1, .4)
    if e > .01:
        ax = x + w1 + 34; c.drawLine(ax, 515, ax + 70 * e, 515, P(WH, 170 * e, stroke=8))
        ap = skia.Path(); ap.moveTo(ax + 70 * e - 22, 493); ap.lineTo(ax + 70 * e, 515); ap.lineTo(ax + 70 * e - 22, 537)
        c.drawPath(ap, P(WH, 170 * e, stroke=8))
    big_in(c, "hisob", x + w1 + 140, 560, f, t, T('hisob', 14) - .05, ACC)
    ce = card_in(c, t, T('Mesopotamiyada') - .3, 110, 640, 860, 660)
    if ce > .01:
        track(c, "MESOPOTAMIYA · LOY TAXTACHA", 160, 708, O(700, 26), ACC, 255 * ce)
        cx, cy, w, h, rot = 540, 1000, 500, 480, -3
        tablet(c, cx, cy, w, h, rot, ce)
        c.save(); c.translate(cx, cy); c.rotate(rot)
        rows = [(T('loy'), 4, 3), (T('taxtachalarga'), 5, 2), (T('arpa'), 3, 4), (T("qo'y"), 6, 2), (T('borligini'), 4, 3)]
        for r, (tr, nv, nh) in enumerate(rows):
            y = -h / 2 + 70 + r * 84
            c.drawLine(-w / 2 + 30, y + 40, w / 2 - 30, y + 40, P(0x5E3A22, 90 * ce, stroke=2))
            for q in range(nv + nh):
                tq = tr + q * .05; k = (t - tq) / .18
                if k <= 0: continue
                sc = 1.6 - .6 * expo(k)
                if q < nv: wedge(c, -w / 2 + 50 + q * 30, y - 6, 90, 18 * sc, min(1, k * 3) * ce)
                else: wedge(c, -w / 2 + 50 + nv * 30 + 30 + (q - nv) * 66, y + 8, 0, 18 * sc, min(1, k * 3) * ce)
        c.restore()
    c.restore()
    pop_pill(c, "Arpa", 380, 1385, t, T('arpa'), dot=ACC, f=O(600, 40))
    pop_pill(c, "Qo'y", 700, 1385, t, T("qo'y"), dot=ACC, f=O(600, 40))

QCOL = [0xE9D9B8, ACC, 0xC98B5A, 0xF2E8D5, BRAND, 0xE9D9B8, 0xC98B5A, ACC, 0xF2E8D5]
QKN = [2, 4, 1, 3, 2, 4, 3, 1, 2]
def s_f3(c, t, lt):
    t0 = SC[3][0]; header(c, t, 3, t0)
    sub_in(c, [("Inklarda", T('Inklarda')), ("yozuv", T('yozuv', 21)), ("bo'lmagan", T("bo'lmagan"))], 110, 420, O(600, 50), t)
    f = O(800, 130)
    big_in(c, "iplarda", 110, 560, f, t, T('iplarga') - .05)
    big_in(c, "tugun", 110 + f.measureText("iplarda ") + 10, 560, f, t, T('tugun') - .05, ACC)
    ce = card_in(c, t, t0 + .15, 110, 640, 860, 660)
    y0 = 740; kc = soft((t - T('Inklarda') - .1) / .6)
    if kc > 0:
        p = skia.Path(); p.moveTo(180, y0); p.quadTo(540, y0 + 40, 900, y0)
        m = skia.PathMeasure(p, False); seg = skia.Path(); m.getSegment(0, m.getLength() * kc, seg, True)
        c.drawPath(seg, P(0, 120 * ce, stroke=14, blur=6)); c.drawPath(seg, P(0xE9D9B8, 255 * ce, stroke=11))
    kn_i = 0; ks, ke = T('tugun') - .15, T("bog'lashgan", end=True) - .1; nk = sum(QKN)
    for i in range(9):
        x = 215 + i * 81; ytop = y0 + 40 * (1 - ((x - 540) / 360) ** 2) - 2
        L = [430, 470, 400, 450, 480, 420, 460, 390, 440][i]
        g = expo((t - (T('yozuv', 21) + i * .07)) / .7)
        if g <= 0: kn_i += QKN[i]; continue
        sw = 8 * math.sin(t * 1.5 + i * .9); Ld = L * g
        p = skia.Path(); p.moveTo(x, ytop); p.quadTo(x + sw * .5, ytop + Ld * .5, x + sw, ytop + Ld)
        c.drawPath(p, P(QCOL[i], 255 * ce, stroke=7))
        for j in range(QKN[i]):
            tk = ks + (ke - ks) * kn_i / (nk - 1); kn_i += 1; q = (t - tk) / .35
            if q <= 0: continue
            fy = .25 + j * .17; yy = ytop + L * fy; xx = x + sw * fy * fy
            s = .4 + .6 * backout(q)
            c.drawOval(skia.Rect.MakeXYWH(xx - 15 * s, yy - 11 * s + 4, 30 * s, 22 * s), P(0, 120 * ce, blur=4))
            c.drawOval(skia.Rect.MakeXYWH(xx - 15 * s, yy - 11 * s, 30 * s, 22 * s), P(0x6E4426, 255 * ce * min(1, q * 3)))
            c.drawOval(skia.Rect.MakeXYWH(xx - 8 * s, yy - 8 * s, 12 * s, 7 * s), P(0xF2C08F, 150 * ce * min(1, q * 3)))
    c.restore()
    pop_pill(c, "Kipu — tugunli hisob", 540, 1385, t, T("bog'lashgan") + .1, dot=ACC, f=O(600, 40))

EMB = np.random.default_rng(3).uniform(0, 1, (40, 3))
def s_f4(c, t, lt):
    t0 = SC[4][0]; header(c, t, 4, t0)
    a = T('Ming', 26); b = T("to'rtinchi", 27) + .15; e = ein(t, a - .1, .5)
    if e > .01:
        v = 1000 + 834 * einout((t - a) / (b - a))
        f = O(800, 170); s = str(int(v))
        text(c, s, 110, 500 + 30 * (1 - e), f, ACC, 255 * e, blur=10 * (1 - e))
        text(c, "-yil", 110 + f.measureText("1834") + 14, 500 + 30 * (1 - e), O(700, 64), WH, 200 * e)
    ex = T('Sababi') - .15
    sub_in(c, [("London", T('London')), ("parlamenti", T('parlamenti')), ("yonib", T('yonib')), ("ketdi", T('ketdi'))], 110, 590, O(600, 50), t, exit_t=ex)
    sub_in(c, [("Sababi:", T('Sababi')), ("eski", T('eski')), ("hisob", T('hisob', 32)), ("cho'plari", T("cho'plari"))], 110, 590, O(600, 50), t, col=ACC)
    ce = card_in(c, t, t0 + .15, 110, 670, 860, 650)
    fire = soft((t - T('yonib') + .1) / 1.0)
    c.save(); rect = skia.Rect.MakeXYWH(110, 670, 860, 650); c.clipRRect(skia.RRect.MakeRectXY(rect, 40, 40), True)
    if fire > 0:
        c.drawCircle(540, 1160, 420, skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeRadial(
            skia.Point(540, 1160), 440, [C(0xFF7A2A, 200 * fire * ce), C(0xE8442A, 70 * fire * ce), C(0xE8442A, 0)], [0, .5, 1])))
        for k in range(9):
            flame(c, 180 + k * 90, 1060 - (60 if k in (3, 4, 5) else 0), (150 + 60 * (k % 3)) * fire, 90, t, k, ce * fire)
    building(c, 170, 1200, 740, ce, fire)
    rr(c, 110, 1200, 860, 120, 0, P(0x0E0806, 255 * ce))
    if fire > 0:
        for k in range(9):
            flame(c, 210 + k * 85, 1212, (70 + 30 * (k % 2)) * fire, 70, t, k + 20, ce * fire * .9)
        for k, (u, v, w) in enumerate(EMB):
            ph = (t * (.25 + .2 * w) + v) % 1
            c.drawCircle(160 + u * 760 + 30 * math.sin(t * 2 + k), 1180 - ph * 520, 2 + 3 * w, P(0xFFB36B, 230 * (1 - ph) * fire * ce))
    for k in range(4):
        tk = T('eski') - .3 + k * .22; q = (t - tk) / .75
        if q <= 0: continue
        yy = 700 + 520 * min(1, q) ** 2; burn = cl((q - .9) / .5)
        sticks(c, 330 + k * 140, yy, 200, -30 + 60 * k / 3 + 140 * q, ce * (1 - cl((q - 1.1) / .4)), burn)
    c.restore(); c.restore()

def s_bridge(c, t, lt):
    t0 = SC[5][0]
    big_in(c, "Ming yillar o'tdi", 110, 470, O(800, 104), t, T('Ming', 33) - .05)
    k = soft((t - T('yillar', 33)) / .8)
    if k > 0: c.drawLine(190, 740, 190 + 700 * k, 740, P(WH, 70, stroke=3))
    labels = ["Suyak", "Loy", "Tugun", "Cho'p"]; ok = soft((t - T("yo'qolmasin")) / .5)
    for i in range(4):
        cx = 190 + i * 233; q = (t - (T('yillar', 33) + i * .16)) / .55
        if q <= 0: continue
        sc = .7 + .3 * backout(q); a = min(1, q * 2.5)
        c.save(); c.translate(cx, 740); c.scale(sc, sc)
        glass(c, -78, -78, 156, 156, a, 36)
        if ok > 0: rr(c, -78, -78, 156, 156, 36, P(ACC, 255 * a * ok, stroke=3))
        mini(c, i, 0, 0, 120, a); c.restore()
        text(c, labels[i], cx, 880, O(500, 32), WH, 170 * a, 'c')
    sub_in(c, [("Maqsad", T('maqsad')), ("esa", T('esa', 35)), ("o'sha:", T("o'sha"))], 110, 1020, O(600, 56), t)
    big_in(c, "hech narsa", 110, 1180, O(800, 124), t, T('hech') - .05)
    big_in(c, "yo'qolmasin", 110, 1330, O(800, 132), t, T("yo'qolmasin") - .05, ACC)

ITEMS = [("Suv 1.5L", 5000, 48), ("Non", 4000, 120), ("Sut 1L", 12000, 36), ("Choy 100g", 9000, 24)]
def phone(c, t, x, y, w, h, a):
    t_items = [T('Hisobz') + .1 + k * .3 for k in range(4)]; t_omb = T('ombor'); t_kas = T('kassa')
    rr(c, x, y + 40, w, h, 76, P(0, 160 * a, blur=40))
    rr(c, x, y, w, h, 76, P(0x0F0F10, 255 * a)); rr(c, x, y, w, h, 76, P(0x3A3A3C, 255 * a, stroke=4))
    sx, sy, sw, shh = x + 14, y + 14, w - 28, h - 28
    c.save(); c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(sx, sy, sw, shh), 62, 62), True)
    c.drawRect(skia.Rect.MakeXYWH(sx, sy, sw, shh), P(0xF6F3F0, 255 * a))
    hd = skia.GradientShader.MakeLinear([skia.Point(sx, sy), skia.Point(sx + sw, sy + 260)], [C(0xF7A052), C(0xD9541C)])
    pp = skia.Paint(AntiAlias=True, Shader=hd); pp.setAlphaf(a); c.drawRect(skia.Rect.MakeXYWH(sx, sy, sw, 270), pp)
    rr(c, x + w / 2 - 66, y + 30, 132, 38, 19, P(0, 255 * a))
    text(c, "Kassa · Bugun", sx + 34, sy + 130, O(600, 30), WH, 220 * a)
    tot = sum(it[1] * expo((t - tk) / .5) for it, tk in zip(ITEMS, t_items))
    text(c, fmt(tot) + " so'm", sx + 34, sy + 205, O(800, 62), WH, 255 * a)
    for k, ((nm, pr, st), tk) in enumerate(zip(ITEMS, t_items)):
        q = (t - tk) / .5
        if q <= 0: continue
        e = expo(q); ry = sy + 300 + k * 128; rx = sx + 22 + 300 * (1 - e)
        c.save(); c.translate(rx - (sx + 22), 0)
        rr(c, sx + 22, ry, sw - 44, 110, 26, P(WH, 255 * a * e)); rr(c, sx + 22, ry, sw - 44, 110, 26, P(0xE9E4DF, 255 * a * e, stroke=1.5))
        rr(c, sx + 40, ry + 19, 72, 72, 20, P(0xFFE6D6, 255 * a * e))
        text(c, nm[0], sx + 76, ry + 68, O(800, 36), BRAND, 255 * a * e, 'c')
        text(c, nm, sx + 132, ry + 50, O(600, 32), 0x1A1A1A, 255 * a * e)
        d = ein(t, t_omb + k * .12, .35); stn = st - (1 if d > .5 else 0)
        text(c, f"Qoldiq: {stn}", sx + 132, ry + 88, O(500, 24), 0xD9541C if d > 0 and d < 1 and t < t_omb + k * .12 + 1.2 else 0x8A847E, 255 * a * e)
        if 0 < t - (t_omb + k * .12) < 1.0:
            g = (t - (t_omb + k * .12)) / 1.0
            text(c, "-1", sx + 132 + O(500, 24).measureText(f"Qoldiq: {stn}") + 14, ry + 88 - 30 * g, O(700, 26), RED, 255 * a * e * (1 - g))
        text(c, fmt(pr), sx + sw - 44, ry + 66, O(700, 32), 0x1A1A1A, 255 * a * e, 'r')
        c.restore()
    kq = (t - t_kas) / .5
    if kq > 0:
        e = min(1, kq * 2); s = .8 + .2 * backout(kq); by = sy + shh - 130
        c.save(); c.translate(sx + sw / 2, by + 45); c.scale(s, s)
        rr(c, -(sw - 44) / 2, -45, sw - 44, 90, 45, P(0x22C55E, 255 * a * e))
        check(c, -(sw - 44) / 2 + 52, 0, 34, WH, a * e, cl(kq * 1.5))
        text(c, "Kassa: +" + fmt(sum(i[1] for i in ITEMS)), -(sw - 44) / 2 + 90, 12, O(700, 32), WH, 255 * a * e)
        c.restore()
    c.restore()

def s_hisobz(c, t, lt):
    t0 = SC[6][0]; tl = T('Hisobz')
    q = (t - tl + .1) / .55
    if q > 0:
        e = min(1, q * 2.5); s = .6 + .4 * backout(q)
        f = O(700, 64); gw = 84 + 22 + f.measureText("Hisobz"); x0 = 540 - gw / 2
        c.save(); c.translate(540, 300); c.scale(s, s); c.translate(-540, -300)
        logo(c, x0 + 42, 300, 84, e, glow=.6); text(c, "Hisobz", x0 + 84 + 22, 300 + 23, f, WH, 255 * e)
        c.restore()
    pe = expo((t - (t0 + .1)) / .8)
    if pe > .01:
        c.save(); c.translate(540, 870 + 700 * (1 - pe)); c.skew(0, -.08 * (1 - pe)); c.scale(.82 + .18 * pe, 1); c.translate(-540, -870)
        phone(c, t, 290, 400, 500, 940, min(1, pe * 1.5)); c.restore()
    labs = [("Savdo", T('Savdo')), ("Ombor", T('ombor')), ("Kassa", T('kassa'))]; f = O(700, 36)
    ws = [f.measureText(s) + 64 for s, _ in labs]; tot = sum(ws) + 2 * 22; x = 540 - tot / 2
    allk = ein(t, T('bitta'), .4)
    for (s, tk), w in zip(labs, ws):
        a = ein(t, t0 + .6, .5); on = ein(t, tk - .05, .3)
        if a > .01:
            sc = 1 + .12 * math.sin(math.pi * cl((t - tk + .05) / .4))
            if on > .01: pill(c, s, x + w / 2, 1430, f, a * on, fill=BRAND, sc=sc)
            if on < .99: pill(c, s, x + w / 2, 1430, f, a * (1 - on), sc=sc)
        x += w + 22
    if allk > 0: c.drawLine(540 - tot / 2 + 30, 1490, 540 - tot / 2 + 30 + (tot - 60) * allk, 1490, P(ACC, 200, stroke=4))

def s_cta(c, t, lt):
    t0 = SC[7][0]
    big_in(c, "Direct'ga", 110, 460, O(800, 120), t, t0 - .05)
    sub_in(c, [("«HISOB»", T('HISOB')), ("deb", T('deb', 43)), ("yozing", T('yozing'))], 110, 590, O(800, 84), t)
    ce = card_in(c, t, t0 + .05, 110, 680, 860, 640)
    logo(c, 190, 760, 64, ce); text(c, "hisobz", 240, 774, O(700, 40), WH, 255 * ce)
    c.drawCircle(240 + O(700, 40).measureText("hisobz") + 22, 762, 8, P(GRN, 255 * ce))
    c.drawLine(150, 830, 930, 830, P(WH, 30 * ce, stroke=1.5))
    rr(c, 150, 1180, 640, 92, 46, P(WH, 26 * ce)); rr(c, 150, 1180, 640, 92, 46, P(WH, 50 * ce, stroke=1.5))
    tt = T('HISOB'); sent = T('deb', 43) + .1
    n = int(cl((t - tt) / .45) * 5) if t < sent else 0
    if t < tt: text(c, "Xabar yozing...", 190, 1240, O(500, 36), WH, 90 * ce)
    elif t < sent:
        text(c, "HISOB"[:n], 190, 1242, O(700, 42), WH, 255 * ce)
        if int(t * 3) % 2 == 0 or n < 5: rr(c, 194 + O(700, 42).measureText("HISOB"[:n]), 1204, 4, 46, 2, P(ACC, 255 * ce))
    pr = 1 - .15 * math.sin(math.pi * cl((t - sent + .1) / .25))
    c.save(); c.translate(870, 1226); c.scale(pr, pr)
    c.drawCircle(0, 0, 46, P(BRAND, 255 * ce))
    ap = skia.Path(); ap.moveTo(-16, -2); ap.lineTo(0, -18); ap.lineTo(16, -2); ap.moveTo(0, -18); ap.lineTo(0, 18)
    c.drawPath(ap, P(WH, 255 * ce, stroke=6)); c.restore()
    q = (t - sent) / .5
    if q > 0:
        e = min(1, q * 3); s = .5 + .5 * backout(q); f = O(800, 56); bw = f.measureText("HISOB") + 90
        bx, by = 930 - bw, 1040 - 60 * expo(q)
        c.save(); c.translate(bx + bw, by + 50); c.scale(s, s); c.translate(-(bx + bw), -(by + 50))
        rr(c, bx, by + 14, bw, 100, 50, P(BRAND, 120 * e, blur=24))
        rr(c, bx, by, bw, 100, 50, P(BRAND, 255 * e)); text(c, "HISOB", bx + 45, by + 70, f, WH, 255 * e)
        c.restore()
        text(c, "Yuborildi", 930, by + 150, O(500, 28), WH, 130 * e * ce, 'r')
    c.restore()

def s_outro(c, t, lt):
    q = (t - OUT0) / .7
    logo(c, 540, 720, 200, min(1, q * 2), glow=.8 + .2 * math.sin(t * 3)) if q > 0 else None
    big_in(c, "Hisobz", 540, 950, O(700, 110), t, OUT0 + .15, al='c')
    e = ein(t, OUT0 + .5, .6)
    text(c, "Savdo, ombor va kassa — bitta tizimda", 540, 1040, O(500, 40), WH, 200 * e, 'c', blur=8 * (1 - e),
         sx=fit("Savdo, ombor va kassa — bitta tizimda", O(500, 40), 860))
    pop_pill(c, "hisobz.uz", 540, 1150, t, OUT0 + .75, f=O(700, 40))
    pop_pill(c, "Direct'ga «HISOB» deb yozing", 540, 1270, t, OUT0 + 1.0, f=O(700, 38), fill=BRAND)

# scene list: (start, end, fn, transition-in)
B = [0, T('Birinchi') - .05, T('Ikkinchi') - .05, T('Uchinchi') - .05, T("To'rtinchi") - .05,
     T('Ming', 33) - .05, T('Bugun') - .05, T('Direktga') - .05, OUT0, TOTAL]
FN = [s_hook, s_f1, s_f2, s_f3, s_f4, s_bridge, s_hisobz, s_cta, s_outro]
TR = [None, (1, 0), (0, 1), 'z', (-1, 0), (0, -1), 'z', (1, 0), 'z']
SC = [(B[k], B[k + 1], FN[k], TR[k]) for k in range(len(FN))]
TIN, TOUT = .5, .32

def scene_state(k, t):
    """(dx, dy, scale, alpha, blur_dir, blur_px) yoki None"""
    s, e, _, tr = SC[k]
    a0 = s - .1 if k > 0 else 0; a1 = e + TOUT - .1 if k < len(SC) - 1 else e
    if not (a0 <= t < a1): return None
    dx = dy = 0.0; sc = 1.0; al = 1.0; bd = None; bp = 0.0
    if k > 0 and t < s + .4:
        q = cl((t - (s - .1)) / TIN); r = 1 - expo(q)
        if tr == 'z': sc = 1.35 - .35 * expo(q); al = min(1, q * 3); bd = 'z'; bp = 30 * r
        else: dx, dy = tr[0] * 1150 * r, tr[1] * 1150 * r; bd = tr; bp = 90 * r
    if k < len(SC) - 1 and t > e - TOUT + .1 - .1:
        tr2 = SC[k + 1][3]; q = cl((t - (e - .22)) / TOUT); r = q * q
        if q > 0:
            if tr2 == 'z': sc *= 1 + .7 * r; al *= 1 - q; bd = 'z'; bp = 30 * q
            else: dx, dy = -tr2[0] * 1150 * r, -tr2[1] * 1150 * r; bd = tr2; bp = 90 * q
    return dx, dy, sc, al, bd, bp

def cam(c, k, t):
    s, e, _, _ = SC[k]; d = max(.5, e - s); p = cl((t - s) / d)
    z = 1 + .045 * soft(p); ox = 12 * math.sin(t * .55 + k); oy = 9 * math.cos(t * .43 + k)
    c.translate(W / 2 + ox, H / 2 + oy); c.scale(z, z); c.translate(-W / 2, -H / 2)

def render(i):
    t = i / FPS
    surf, c = new_surface(0x0D0907); background(c, t)
    layers = []
    for k in range(len(SC)):
        st = scene_state(k, t)
        if st is None: continue
        dx, dy, sc, al, bd, bp = st
        if bp < 1.5 and al > .99:
            c.save(); c.translate(dx, dy); cam(c, k, t); SC[k][2](c, t, t - SC[k][0]); c.restore()
        else: layers.append((k, st))
    if not layers: return snap(surf)
    acc = snap(surf).astype(np.float32)
    for k, (dx, dy, sc, al, bd, bp) in layers:
        ls, lc = new_surface(None)
        lc.save(); lc.translate(dx, dy); lc.translate(W / 2, H / 2); lc.scale(sc, sc); lc.translate(-W / 2, -H / 2)
        cam(lc, k, t); SC[k][2](lc, t, t - SC[k][0]); lc.restore()
        im = ls.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType).astype(np.float32)
        im[..., :3] *= im[..., 3:4] / 255
        if bp >= 1.5:
            if bd == 'z':
                sm = cv2.resize(im, (W // 4, H // 4), interpolation=cv2.INTER_AREA)
                im = cv2.resize(cv2.GaussianBlur(sm, (0, 0), bp / 4), (W, H))
            else:
                kx, ky = (int(bp), 1) if bd[0] else (1, int(bp))
                im = cv2.blur(im, (kx, ky))
        im *= al
        a = im[..., 3:4] / 255
        acc = acc * (1 - a) + im[..., :3]
    return np.clip(acc, 0, 255).astype(np.uint8)

def cues():
    ev = []
    for k in range(1, len(SC)): ev.append([SC[k][0] - .3, 'whoosh', .05])
    L = 680; n = len(notch_pos(L)); s0, s1 = T('chiziq') - .1, T('ataladi') - .3
    for k in range(n): ev.append([s0 + (s1 - s0) * k / (n - 1), 'tick', .018])
    for tr in [T('loy'), T('taxtachalarga'), T('arpa'), T("qo'y"), T('borligini')]: ev.append([tr, 'click', .03])
    ks, ke = T('tugun') - .15, T("bog'lashgan", end=True) - .1
    for j in range(0, 22, 3): ev.append([ks + (ke - ks) * j / 21, 'pop', .025])
    for tt in [T('bilarmidingiz') + .2, T('bilarmidingiz') + .45, T('Ishango'), T("bog'lashgan") + .1]: ev.append([tt, 'pop', .04])
    ev.append([T('Ming', 26), 'boom', .06]); ev.append([T('yonib'), 'fire', .035])
    for k in range(4): ev.append([T('Hisobz') + .1 + k * .3, 'pop', .03])
    ev.append([T('Hisobz') - .1, 'bell', .04]); ev.append([T('kassa'), 'cash', .05])
    for k in range(5): ev.append([T('HISOB') + k * .09, 'click', .03])
    ev.append([T('deb', 43) + .1, 'send', .05]); ev.append([OUT0 + .05, 'bell', .04])
    return {'total': TOTAL, 'lead': LEAD, 'ev': ev}

if __name__ == '__main__':
    m = sys.argv[1]
    if m == 'info': print('total', round(TOTAL, 2), NF, [round(x, 2) for x in B])
    elif m == 'cues': print(json.dumps(cues()))
    elif m == 'prev': preview(render, [float(x) for x in sys.argv[2].split(',')], sys.argv[3], cols=int(sys.argv[4]) if len(sys.argv) > 4 else 6)
    elif m == 'part':
        a, b = int(sys.argv[2]), int(sys.argv[3]); b = min(b, NF)
        os.makedirs(os.path.join(HERE, 'outhz', 'parts'), exist_ok=True)
        render_range(render, a, b, os.path.join(HERE, 'outhz', 'parts', f'p{a:05d}.mp4'))
