"""C stil: qorong'i UI + ko'k glow, zoom-through o'tishlar, kursor bilan interfeys"""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dash import *
from logos import logo, appicon, CLAUDE, GPT
HERE = os.path.dirname(os.path.abspath(__file__))
BK, AC, AC2, TX, MUT = 0x07080B, 0x4C8DFF, 0x8FB6FF, 0xF2F4F8, 0x7D828E
GRN = 0x3DD68C

_yy, _xx = np.mgrid[0:H // 4, 0:W // 4].astype(np.float32)
def dbg(t):
    out = np.zeros((H // 4, W // 4, 3), np.float32) + np.array([7, 8, 11], np.float32)
    for cx, cy, r, col, sp in [(.2, .25, 220, (30, 70, 190), .23), (.85, .7, 260, (20, 50, 140), .17), (.5, 1.0, 300, (40, 30, 110), .11)]:
        x = (cx + .18 * math.sin(t * sp * 4)) * W / 4; y = (cy + .12 * math.cos(t * sp * 5)) * H / 4
        g = np.exp(-((_xx - x) ** 2 + (_yy - y) ** 2) / (2 * (r / 4) ** 2))[..., None]
        out += g * np.array(col, np.float32) * .55
    return cv2.resize(np.clip(out, 0, 255).astype(np.uint8), (W, H), interpolation=cv2.INTER_LINEAR)

def gtext(c, s, x, y, f, t, t0, col=TX, glow=False, al='l', dur=.6, rise=28, sx=1.0):
    e = expo((t - t0) / dur)
    if e <= .01: return
    w = f.measureText(s) * sx; xx = x - (w / 2 if al == 'c' else w if al == 'r' else 0)
    if glow: text(c, s, xx, y + rise * (1 - e), f, col, 150 * e, 'l', 22, sx)
    text(c, s, xx, y + rise * (1 - e), f, col, 255 * e, 'l', 10 * (1 - e), sx)
def gkin(c, s, x, y, f, t, t0, col=TX, glow=False, maxw=900, **kw):
    sx = fit(s, f, maxw)
    if glow and t > t0 + .2: text(c, s, x, y, f, col, 120 * expo((t - t0 - .2) / .6), 'l', 26, sx)
    kin(c, s, x, y, f, t, t0, col, maxw=maxw, **kw)
def glass(c, x, y, w, h, a, r=34, tint=0xFFFFFF, ta=16):
    if a <= .01: return
    rr(c, x, y + 30, w, h, r, P(0, 120 * a, blur=40))
    rr(c, x, y, w, h, r, P(0x12141A, 235 * a)); rr(c, x, y, w, h, r, P(tint, ta * a))
    rr(c, x, y, w, h, r, P(0xFFFFFF, 34 * a, stroke=2))
    sh = skia.GradientShader.MakeLinear([skia.Point(x, y), skia.Point(x, y + 120)], [C(0xFFFFFF, int(22 * a)), C(0xFFFFFF, 0)])
    rr(c, x + 2, y + 2, w - 4, 120, r, P(0, 255, shader=sh))
def window(c, x, y, w, h, a, title=""):
    glass(c, x, y, w, h, a)
    if a <= .01: return
    for k, col in enumerate([0xFF5F57, 0xFEBC2E, 0x28C840]): c.drawCircle(x + 40 + k * 30, y + 40, 9, P(col, 230 * a))
    if title: text(c, title, x + w / 2, y + 50, font('Medium', 30), MUT, 255 * a, 'c')
    c.drawLine(x, y + 80, x + w, y + 80, P(0xFFFFFF, 20 * a, stroke=2))
def dtoggle(c, x, y, on, a, w=110, h=60):
    if on > .05: rr(c, x - 6, y - 6, w + 12, h + 12, h, P(AC, 110 * on * a, blur=16))
    rr(c, x, y, w, h, h / 2, P(lerp_col(0x2E323B, AC, on), 255 * a)); c.drawCircle(x + h / 2 + (w - h) * on, y + h / 2, h / 2 - 7, P(WHITE, 255 * a))
def dcheck(c, x, y, r, a, col=AC):
    if a <= .01: return
    c.drawCircle(x, y, r + 6, P(col, 90 * a, blur=10)); check(c, x, y, r, a, col)
def btn(c, s, x, y, w, h, a, on=0, f=None):
    f = f or font('SemiBold', 34)
    if on > .05: rr(c, x - 6, y - 6, w + 12, h + 12, h / 2, P(AC, 120 * on * a, blur=18))
    rr(c, x, y, w, h, h / 2, P(lerp_col(0x2A2E37, AC, on), 255 * a)); text(c, s, x + w / 2, y + h / 2 + f.getSize() * .36, f, WHITE, 255 * a, 'c')
def label(c, s, x, y, t, t0):
    gtext(c, s, x, y, font('Mono', 42), t, t0, AC2, rise=12)

def cursor(c, t, keys, clicks=()):
    if t < keys[0][0] - .3 or t > keys[-1][0] + 2.0: return
    x, y = keyframes(t, [(a, (b, d)) for a, b, d in keys]); a = expo((t - keys[0][0] + .3) / .3)
    for tc in clicks:
        q = (t - tc) / .5
        if 0 <= q <= 1: c.drawCircle(x, y, 20 + 50 * eout(q), P(AC2, 200 * (1 - q), stroke=4))
    pr = 1 - .15 * math.sin(math.pi * cl(min([abs(t - tc) for tc in clicks] or [9]) / .15 if False else 0))
    sc = 1.0
    for tc in clicks:
        if tc - .08 <= t <= tc + .12: sc = .85
    c.save(); c.translate(x, y); c.scale(sc * 1.4, sc * 1.4)
    pt = skia.Path(); pt.moveTo(0, 0); pt.lineTo(0, 34); pt.lineTo(9, 26); pt.lineTo(15, 39); pt.lineTo(21, 36); pt.lineTo(15, 24); pt.lineTo(26, 24); pt.close()
    c.drawPath(pt, P(0, 140 * a, blur=6)); c.drawPath(pt, P(WHITE, 255 * a)); c.drawPath(pt, P(0, 255 * a, stroke=2)); c.restore()

def dust(c, t):
    for q in range(22):
        px = (q * 137.7 + 30 * math.sin(t * .5 + q)) % W; py = H - ((t * (22 + q * 4) + q * 311) % (H + 200)) + 100
        c.drawCircle(px, py, 2 + q % 3 * 1.5, P(AC2, 50 + q % 4 * 25, blur=1.5))
def make_dark(SC, TOTAL):
    def frame(k, t):
        t0, fn = SC[k]; t1 = SC[k + 1][0] if k + 1 < len(SC) else TOTAL
        s = skia.Surface(W, H); c = s.getCanvas(); c.clear(skia.ColorTRANSPARENT)
        push = 1 + .035 * cl((t - t0) / max(.1, t1 - t0))
        dust(c, t)
        c.save(); c.translate(W / 2 + 7 * math.sin(t * .9), H / 2 + 130 + 10 * math.sin(t * 1.2)); c.rotate(.5 * math.sin(t * .7)); c.scale(.9 * push, .9 * push); c.translate(-W / 2, -H / 2); fn(c, t); c.restore()
        return s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)
    def comp(bg, lay, sc=1.0, al=1.0, bl=0.0):
        if sc != 1: lay = cv2.warpAffine(lay, cv2.getRotationMatrix2D((W / 2, H / 2 + 130), 0, sc), (W, H))
        if bl > .6: lay = cv2.GaussianBlur(lay, (0, 0), bl)
        a = lay[..., 3:4].astype(np.float32) / 255 * al
        return (bg.astype(np.float32) * (1 - a) + lay[..., :3].astype(np.float32) * a)
    def render(i):
        t = i / FPS; bg = dbg(t); k = max([j for j, s in enumerate(SC) if s[0] <= t + 1e-6] or [0]); D = .3
        if k + 1 < len(SC) and t > SC[k + 1][0] - D: kk, p = k, (t - (SC[k + 1][0] - D)) / (2 * D)
        elif k > 0 and t < SC[k][0] + D: kk, p = k - 1, (t - (SC[k][0] - D)) / (2 * D)
        else: kk, p = None, 0
        if kk is None: out = comp(bg, frame(k, t))
        else:
            e = einout(p); s_ = math.sin(math.pi * p)
            out = comp(bg, frame(kk, t), 1 + .5 * e, 1 - e, 14 * e)
            out = comp(out.astype(np.uint8), frame(kk + 1, t), .7 + .3 * e, e, 14 * (1 - e))
        return grain(np.clip(out, 0, 255).astype(np.uint8), i, 3.0)
    return render

def dcta(c, t, kw, t_head, t_type, t_send):
    gtext(c, "To'liq yo'riqnoma", 120, 600, font('Serif', 110), t, t_head, TX)
    gtext(c, "izohda", 120, 720, font('Serif', 110), t, t_head + .3, AC, glow=True)
    a = expo((t - t_head - .3) / .5); glass(c, 100, 820, 880, 190, a, r=95)
    if a > .01:
        n = int(max(0, t - t_type) / .07); f = font('Black', 96); s = kw[:n]
        text(c, s, 170, 950, f, WHITE, 255 * a, sx=fit(kw, f, 600))
        if t < t_send and int(t * 4) % 2 == 0: rr(c, 176 + f.measureText(s) * fit(kw, f, 600), 870, 6, 96, 3, P(AC))
        on = expo((t - t_type - .2) / .3); pr = 1 - .14 * math.sin(math.pi * cl((t - t_send) / .22))
        c.save(); c.translate(880, 915); c.scale(pr, pr)
        if on > .05: c.drawCircle(0, 0, 70, P(AC, 120 * on, blur=18))
        c.drawCircle(0, 0, 60, P(lerp_col(0x2E323B, AC, on), 255 * a))
        ar = skia.Path(); ar.moveTo(-16, -24); ar.lineTo(24, 0); ar.lineTo(-16, 24); ar.lineTo(-6, 0); ar.close(); c.drawPath(ar, P(WHITE, 255 * a)); c.restore()
    gtext(c, "deb yozing, yuboraman", 120, 1110, font('Medium', 50), t, t_send + .2, MUT)

def main_d(render, tag):
    mode = sys.argv[1]
    if mode == 'prev':
        preview(render, [float(x) for x in sys.argv[2].split(',')], os.path.join(HERE, sys.argv[3]), cols=6)
    elif mode == 'part':
        a, b = int(sys.argv[2]), int(sys.argv[3]); os.makedirs(os.path.join(HERE, 'parts' + tag), exist_ok=True)
        render_range(render, a, b, os.path.join(HERE, 'parts' + tag, f'p{a:04d}.mp4'))
