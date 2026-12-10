"""B stil: oq-firuza motion-poster (odamsiz). Sahnalar + whip o'tishlar"""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dash import *
import math
HERE = os.path.dirname(os.path.abspath(__file__))
BGc, TL, TLD, INKt, YEL, RING, GH = 0xFBFBFB, 0x12A594, 0x0C7D70, 0x121316, 0xFFE14D, 0xF0F1F3, 0xEEF0F2
RED = 0xE5484D
SAFE = .88
OFFY = 160

def plashka(c, s, x, y, f, t, t0, col=TL, tcol=WHITE, padx=34, pady=22):
    k = expo((t - t0) / .5)
    if k <= .01: return 0
    w = f.measureText(s) + 2 * padx; h = f.getSize() + 2 * pady
    rr(c, x, y - h + pady + 4, w * k, h, 14, P(col))
    c.save(); c.clipRect(skia.Rect.MakeXYWH(x, y - h, w * k, h * 2))
    text(c, s, x + padx, y + f.getSize() * .0 - 2, f, tcol, 255 * expo((t - t0 - .12) / .4)); c.restore(); return w
def pill(c, s, x, y, t, t0, col=TL):
    sc, a = pop(t, t0)
    if a <= 0: return
    f = font('SemiBold', 40); w = f.measureText(s) + 64
    c.save(); c.translate(x + w / 2, y); c.scale(sc, sc)
    rr(c, -w / 2, -34, w, 68, 34, P(col, 255 * a, stroke=4)); text(c, s, 0, 14, f, col, 255 * a, 'c'); c.restore()
def obox(c, s, x, y, f, t, t0, col=INKt):
    word_in(c, s, x + 26, y, f, t, t0, col, rise=20)
    k = einout((t - t0 - .15) / .6)
    if k <= 0: return
    w = f.measureText(s) + 52; h = f.getSize() * 1.25; y0 = y - f.getSize() * .95
    pth = skia.Path(); pth.addRect(skia.Rect.MakeXYWH(x, y0, w, h))
    m = skia.PathMeasure(pth, False); seg = skia.Path(); m.getSegment(0, m.getLength() * k, seg, True)
    c.drawPath(seg, P(TL, 255, stroke=6))
def sticker(c, s, x, y, t, t0, rot=-7, fs=46):
    if t < t0: return
    k = spring(t - t0, 9, .5); f = font('Black', fs); w = f.measureText(s) + 56
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(k, k)
    rr(c, -w / 2 + 6, -40 + 8, w, 80, 12, P(0, 50, blur=8)); rr(c, -w / 2, -40, w, 80, 12, P(YEL))
    text(c, s, 0, 17, f, INKt, 255, 'c'); c.restore()
def card(c, x, y, w, h, a, col=WHITE, r=36):
    if a <= .01: return
    rr(c, x, y + 18, w, h, r, P(0x0A1A18, 40 * a, blur=26)); rr(c, x, y, w, h, r, P(col, 255 * a))
    rr(c, x, y, w, h, r, P(0xE3E5E8, 255 * a, stroke=2))
def tcheck(c, x, y, r, a, col=TL): check(c, x, y, r, a, col)
def ttoggle(c, x, y, on, a, w=120, h=66):
    rr(c, x, y, w, h, h / 2, P(lerp_col(0xD5D7DC, TL, on), 255 * a)); c.drawCircle(x + h / 2 + (w - h) * on, y + h / 2, h / 2 - 7, P(WHITE, 255 * a))
def popin(c, t, t0, cx, cy):
    """kontekst: pop masshtab bilan chizish; qaytaradi alpha"""
    s, a = pop(t, t0)
    c.save(); c.translate(cx, cy); c.scale(s, s); c.translate(-cx, -cy); return a

def decor(c, t, ghost, vword, k):
    c.clear(C(BGc))
    cx, cy = W * .88 + 60 * math.sin(t * .35), H * .80 + 50 * math.cos(t * .28); rot = t * 6
    for q, r in enumerate((230, 400, 570, 740)): c.drawCircle(cx, cy, r + 26 * math.sin(t * 1.1 - q * .7), P(RING, 255, stroke=34))
    for q in range(14):
        px = (q * 173.3 + 40 * math.sin(t * .6 + q)) % W; py = H - ((t * (28 + q * 5) + q * 263) % (H + 200)) + 100
        c.drawCircle(px, py, 5 + q % 4 * 3, P(TL, 40 + q % 3 * 18))
    if ghost:
        f = font('Black', 560); text(c, ghost, W + 60 + 50 * math.sin(t * .5), H - 120 + 30 * math.cos(t * .4), f, GH, 255, 'r', sx=fit(ghost, f, 1000))
    if vword:
        c.save(); c.translate(120, H - 260); c.rotate(-90); f = font('Black', 190)
        text(c, vword, 0, 0, f, 0xF2F3F5, 255, sx=fit(vword, f, 1500)); c.restore()

def whip(a, b, p, d):
    e = einout(p); s, c = new_surface(BGc)
    if d == 'z':
        A = camera(a, 1 + .35 * e); B = camera(b, .75 + .25 * e)
        o = cv2.addWeighted(A, 1 - e, B, e, 0); k = math.sin(math.pi * p)
        return cv2.addWeighted(o, 1 - .6 * k, cv2.GaussianBlur(o, (0, 0), 1 + 18 * k), .6 * k, 0)
    dx, dy = {'l': (-1, 0), 'r': (1, 0), 'u': (0, -1), 'd': (0, 1)}[d]
    c.drawImage(to_img(a), dx * W * e, dy * H * e); c.drawImage(to_img(b), -dx * W * (1 - e), -dy * H * (1 - e))
    o = snap(s); k = int(1 + 140 * math.sin(math.pi * p))
    if k > 2: o = cv2.blur(o, (k, 1) if dx else (1, k))
    return o

def make_poster(SC, TOTAL):
    """SC: [(t0, fn(c,t), ghost, vword, dir_in)]"""
    def frame(k, t):
        t0, fn, ghost, vword, _ = SC[k]; t1 = SC[k + 1][0] if k + 1 < len(SC) else TOTAL
        s = skia.Surface(W, H); c = s.getCanvas(); decor(c, t, ghost, vword, k)
        push = 1 + .03 * cl((t - t0) / max(.1, t1 - t0))
        c.save(); c.translate(W / 2 + 7 * math.sin(t * .9), H / 2 + OFFY + 10 * math.sin(t * 1.2)); c.rotate(.6 * math.sin(t * .7)); c.scale(SAFE * push, SAFE * push); c.translate(-W / 2, -H / 2)
        fn(c, t); c.restore(); return snap(s)
    def render(i):
        t = i / FPS; k = max(j for j, s in enumerate(SC) if s[0] <= t + 1e-6) if t >= SC[0][0] else 0
        D = .24
        if k + 1 < len(SC) and t > SC[k + 1][0] - D:
            p = (t - (SC[k + 1][0] - D)) / (2 * D); fr = whip(frame(k, t), frame(k + 1, t), p, SC[k + 1][4])
        elif k > 0 and t < SC[k][0] + D:
            p = (t - (SC[k][0] - D)) / (2 * D); fr = whip(frame(k - 1, t), frame(k, t), p, SC[k][4])
        else: fr = frame(k, t)
        return grain(fr, i, 2.5)
    return render

def cta(c, t, kw, t_head, t_type, t_send, lead, lead2):
    word_in(c, lead, 120, 560, font('Light', 62), t, t_head, INKt, rise=24)
    kin(c, lead2, 116, 680, font('Black', 104), t, t_head + .5, INKt, maxw=860, stagger=.03, sc0=1.5)
    a = expo((t - t_head - .2) / .5)
    if a > .01:
        # chat pufagi
        x, y, w, h = 120, 800, 840, 300
        rr(c, x, y + 18, w, h, 60, P(0x0A1A18, 40 * a, blur=26)); rr(c, x, y, w, h, 60, P(TL, 255 * a))
        tri = skia.Path(); tri.moveTo(x + 120, y + h - 4); tri.lineTo(x + 90, y + h + 70); tri.lineTo(x + 220, y + h - 4); tri.close(); c.drawPath(tri, P(TL, 255 * a))
        n = int(max(0, t - t_type) / .07); s = kw[:n]; f = font('Black', 150)
        sx = fit(kw, f, 720); text(c, s, x + w / 2 - f.measureText(kw) * sx / 2, y + 205, f, WHITE, 255 * a, sx=sx)
        if t_type - .2 < t < t_send and int(t * 4) % 2 == 0: rr(c, x + w / 2 - f.measureText(kw) * sx / 2 + f.measureText(s) * sx + 10, y + 80, 8, 140, 4, P(WHITE, 255 * a))
    sticker(c, "yuboraman", 760, 1240, t, t_send + .2, rot=-6)

def main_p(render, tag):
    mode = sys.argv[1]
    if mode == 'prev':
        preview(render, [float(x) for x in sys.argv[2].split(',')], os.path.join(HERE, sys.argv[3]), cols=6)
    elif mode == 'part':
        a, b = int(sys.argv[2]), int(sys.argv[3]); os.makedirs(os.path.join(HERE, 'parts' + tag), exist_ok=True)
        render_range(render, a, b, os.path.join(HERE, 'parts' + tag, f'p{a:04d}.mp4'))
