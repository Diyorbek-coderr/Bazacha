"""umumiy: dashboard dunyosi + kamera + render"""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from v1r import *
from logos import logo, appicon, CLAUDE, GPT   # engine + body/pop/kin/fi/fit/sparkle/pulse_ring/lerp_col/BG_IMG
RED = 0xE5484D
IMG = '/tmp/claude-0/s/252544754133/scratchpad/work/img/'
_IM = {}
def img(name, w, h):
    k = (name, w, h)
    if k not in _IM:
        a = cv2.cvtColor(cv2.imread(IMG + name + '.png'), cv2.COLOR_BGR2RGB)
        ih, iw = a.shape[:2]; s = max(w / iw, h / ih); a = cv2.resize(a, (int(iw * s) + 1, int(ih * s) + 1), interpolation=cv2.INTER_AREA)
        y0 = (a.shape[0] - h) // 2; x0 = (a.shape[1] - w) // 2; _IM[k] = to_img(np.ascontiguousarray(a[y0:y0 + h, x0:x0 + w]))
    return _IM[k]
def draw_img(c, name, x, y, w, h, r=24, a=1.0):
    c.save(); c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, w, h), r, r), True)
    p = skia.Paint(); p.setAlphaf(a); c.drawImage(img(name, int(w), int(h)), x, y, skia.SamplingOptions(skia.FilterMode.kLinear), p); c.restore()

def check(c, x, y, r, a, col=BLUE):
    c.drawCircle(x, y, r, P(col, 255 * a))
    pt = skia.Path(); pt.moveTo(x - r * .45, y + r * .02); pt.lineTo(x - r * .1, y + r * .38); pt.lineTo(x + r * .5, y - r * .38)
    c.drawPath(pt, P(WHITE, 255 * a, stroke=r * .22))
def cross(c, x, y, r, a):
    c.drawCircle(x, y, r, P(RED, 255 * a)); k = r * .38
    c.drawLine(x - k, y - k, x + k, y + k, P(WHITE, 255 * a, stroke=r * .2)); c.drawLine(x + k, y - k, x - k, y + k, P(WHITE, 255 * a, stroke=r * .2))

def comment(c, t, kw, t_head, t_type, t_send, t_reply, reply_toks, hint):
    a0 = expo((t - t_head) / .45)
    if a0 > .01:
        c.drawCircle(96, 96, 36, P(INK, 255 * a0)); sparkle(c, 96, 96, 18, BLUE_L, 255 * a0)
        text(c, "Izoh qoldiring", 152, 110, font('SemiBold', 44), INK, 255 * a0)
        foc = expo((t - t_head - .3) / .35)
        rr(c, 52, 168, 1048, 144, 72, P(0xEEEFF2, 255 * a0)); rr(c, 52, 168, 1048, 144, 72, P(BLUE, 255 * a0 * foc, stroke=4))
        if t < t_type: text(c, "Izoh yozing...", 110, 256, font('Regular', 44), 0xA3A6AF, 255 * a0 * (1 - expo((t - t_type + .2) / .2)))
    f36 = font('Medium', 36); word_in(c, hint, 1092 - f36.measureText(hint), 108, f36, t, t_head, GREY, rise=14)
    x = 110
    for j, ch in enumerate(kw):
        tj = t_type + j * .055
        if t < tj: break
        sc, al = pop(t, tj); f = font('Black', 84); w = f.measureText(ch)
        c.save(); c.translate(x + w / 2, 272); c.scale(sc, sc); c.drawString(ch, -w / 2, 0, f, P(INK, 255 * al)); c.restore(); x += w
    if t_type - .2 < t < t_send + .1 and int(t * 4) % 2 == 0: rr(c, x + 8, 206, 6, 82, 3, P(BLUE))
    if a0 > .01:
        pr = 1 - .14 * math.sin(math.pi * cl((t - t_send) / .22)); act = expo((t - t_type - .1) / .3)
        c.save(); c.translate(1028, 240); c.scale(pr, pr)
        c.drawCircle(0, 0, 50, P(lerp_col(0xC9CACF, BLUE, act), 255 * a0))
        ar = skia.Path(); ar.moveTo(-14, -20); ar.lineTo(18, 0); ar.lineTo(-14, 20); ar.lineTo(-6, 0); ar.close()
        c.drawPath(ar, P(WHITE, 255 * a0)); c.restore()
    if t > t_reply:
        e = expo((t - t_reply) / .5); check(c, 84, 392, 22, e)
        line_tokens(c, [(s, font('SemiBold', 44), col, tt) for s, col, tt in reply_toks], 124, 408, t, maxw=950)

WK = os.environ.get('WARP')
if WK:
    from warp import maps as _maps
    FWD, INV, NTOT = _maps(WK)
else:
    FWD = INV = (lambda t: t); NTOT = None
def make(WG, ORDER, CAM, CONTENT, T_IN=None):
    if T_IN is None: T_IN = {k: 0.04 + 0.055 * i for i, k in enumerate(ORDER)}
    def cam(t):
        v = keyframes(t, [(a, (b, c, d)) for a, b, c, d in CAM]); return v[0], v[1], v[2], 1.1 * math.sin(t * .42) - .4
    def draw(t):
        s = skia.Surface(W, H); c = s.getCanvas(); cx, cy, z, rot = cam(t)
        c.save(); c.translate(W / 2, H / 2); c.scale(1.12, 1.12); c.translate(-W / 2 + 40 * math.sin(t * .37) - (cx % 2000) * .02, -H / 2 + 50 * math.cos(t * .29) - (cy % 2000) * .02)
        c.drawImage(BG_IMG, 0, 0); c.restore()
        for bx, by, br, bc, sp in ((.25, .3, 520, 0xFFFFFF, .5), (.8, .65, 600, 0xC8D8FF, .37), (.4, .95, 480, 0xFFFFFF, .43)):
            gx = W * (bx + .14 * math.sin(t * sp + bx * 9)); gy = H * (by + .08 * math.cos(t * sp * 1.3 + by * 7))
            c.drawCircle(gx, gy, br, P(bc, 70, blur=br * .45))
        gp = 96; ox = -(cx * .25) % gp; oy = -(cy * .25) % gp
        for gx in range(-1, W // gp + 2):
            for gy in range(-1, H // gp + 2): c.drawCircle(gx * gp + ox, gy * gp + oy, 2.4, P(0x9AA3B5, 60))
        c.save(); c.translate(SX0, SY0); c.rotate(rot); c.scale(z, z); c.translate(-cx, -cy)
        L, T = cx - (SX0 + 200) / z, cy - (SY0 + 300) / z; R, B = cx + (W - SX0 + 200) / z, cy + (H - SY0 + 300) / z
        for ki, k in enumerate(ORDER):
            x, y, w, h, dark = WG[k]; x += 5 * math.sin(t * .9 + ki * 2.1); y += 9 * math.sin(t * 1.15 + ki * 1.7)
            if x > R or x + w < L or y > B or y + h < T: continue
            sc, a = pop(t, T_IN[k])
            if a <= 0: continue
            c.save(); c.translate(x + w / 2, y + h / 2); c.scale(sc, sc); c.translate(-w / 2, -h / 2)
            body(c, 0, 0, w, h, dark, a)
            c.save(); c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeWH(w, h), 58, 58), True); CONTENT[k](c, t); c.restore()
            c.restore()
        c.restore(); return snap(s)
    def render(i):
        t = FWD(i / FPS); fr = draw(t)
        a, b = cam(FWD(max(0, (i - 1) / FPS))), cam(t)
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
    return render

def main(render, tag):
    mode = sys.argv[1]
    if mode == 'prev':
        preview(render, [float(x) for x in sys.argv[2].split(',')], os.path.join(HERE, sys.argv[3]), cols=6)
    elif mode == 'part':
        a, b = int(sys.argv[2]), int(sys.argv[3]); os.makedirs(os.path.join(HERE, 'parts' + tag), exist_ok=True)
        render_range(render, a, b, os.path.join(HERE, 'parts' + tag, f'p{a:04d}.mp4'))
