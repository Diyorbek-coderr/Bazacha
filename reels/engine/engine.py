"""Motion engine: Skia + NumPy + OpenCV + FFmpeg. Har kadr kod bilan chiziladi."""
import os, math, subprocess, wave
import numpy as np, cv2, skia

W, H, FPS = 1080, 1920, 30
WORK = os.path.dirname(os.path.abspath(__file__))
FD = os.path.join(WORK, "fonts")

# ---------------- fonts
_TF, _FC = {}, {}
def font(name, size):
    k = (name, round(size, 1))
    if k not in _FC:
        if name not in _TF:
            p = os.path.join(FD, f"Inter-{name}.ttf")
            if not os.path.exists(p): p = os.path.join(FD, f"{name}.ttf")
            _TF[name] = skia.Typeface.MakeFromFile(p)
        f = skia.Font(_TF[name], size); f.setEdging(skia.Font.Edging.kAntiAlias); f.setSubpixel(True); _FC[k] = f
    return _FC[k]

# ---------------- easing
def cl(x, a=0.0, b=1.0): return max(a, min(b, x))
def lerp(a, b, k): return a + (b - a) * k
def expo(t): t = cl(t); return 1.0 if t >= 1 else 1 - 2 ** (-10 * t)
def eout(t): t = cl(t); return 1 - (1 - t) ** 3
def einout(t): t = cl(t); return 4 * t ** 3 if t < .5 else 1 - (-2 * t + 2) ** 3 / 2
def soft(t): t = cl(t); return t * t * (3 - 2 * t)
def backout(t, s=1.6):
    t = cl(t) - 1; return 1 + (s + 1) * t ** 3 + s * t ** 2
def spring(t, k=7.5, z=0.55):
    if t <= 0: return 0.0
    wd = k * math.sqrt(1 - z * z)
    return 1 - math.exp(-z * k * t) * (math.cos(wd * t) + z * k / wd * math.sin(wd * t))

# ---------------- skia helpers
def C(h, a=255): return skia.Color((h >> 16) & 255, (h >> 8) & 255, h & 255, int(cl(a, 0, 255)))
def P(col, a=255, blur=0, stroke=0, shader=None):
    p = skia.Paint(AntiAlias=True, Color=C(col, a))
    if blur > 0.3: p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur))
    if stroke: p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(stroke); p.setStrokeCap(skia.Paint.kRound_Cap)
    if shader is not None: p.setShader(shader); p.setAlphaf(cl(a / 255))
    return p
def rr(c, x, y, w, h, r, p): c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, w, h), r, r), p)
def to_img(arr):
    if arr.shape[2] == 3: arr = np.dstack([arr, np.full(arr.shape[:2] + (1,), 255, np.uint8)])
    return skia.Image.fromarray(np.ascontiguousarray(arr), colorType=skia.kRGBA_8888_ColorType)
def new_surface(bg=None):
    s = skia.Surface(W, H); c = s.getCanvas()
    if bg is None: c.clear(skia.ColorTRANSPARENT)
    elif isinstance(bg, np.ndarray): c.drawImage(to_img(bg), 0, 0)
    else: c.clear(C(bg))
    return s, c
def snap(surf): return surf.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)[:, :, :3].copy()
def tw(s, f): return f.measureText(s)

def text(c, s, x, y, f, col=0xFFFFFF, a=255, al='l', blur=0, sx=1.0, shadow=0):
    w = f.measureText(s) * sx; xx = x - (w / 2 if al == 'c' else w if al == 'r' else 0)
    c.save(); c.translate(xx, y); c.scale(sx, 1)
    if shadow: c.drawString(s, 0, 6, f, P(0, shadow * a / 255, blur=16))
    c.drawString(s, 0, 0, f, P(col, a, blur=blur)); c.restore(); return w

def word_in(c, s, x, y, f, t, t0, col, dur=.55, rise=26, exit_t=None, shadow=0, sx=1.0, alpha=255):
    """so'z blur'dan, pastdan chiqadi"""
    e = expo((t - t0) / dur)
    if exit_t is not None: e *= 1 - expo((t - exit_t) / .35)
    if e <= .01: return
    text(c, s, x, y + rise * (1 - e), f, col, alpha * e, 'l', 10 * (1 - e), sx, shadow)

def kinetic(c, s, x, y, f, t, t0, col=0xFFFFFF, al='l', stagger=0.03, dur=0.6, rise=60, sc0=1.4, blur0=14,
            exit_t=None, alpha=255, sx=1.0):
    if t < t0: return
    total = f.measureText(s) * sx; x0 = x - (total / 2 if al == 'c' else total if al == 'r' else 0)
    for i, ch in enumerate(s):
        cx = x0 + f.measureText(s[:i]) * sx; w = f.measureText(ch) * sx
        p = (t - t0 - i * stagger) / dur
        if p <= 0: continue
        e = expo(p); a = e; bl = blur0 * (1 - e); dy = rise * (1 - e); sc = sc0 + (1 - sc0) * e
        if exit_t is not None and t > exit_t:
            q = eout((t - exit_t - i * stagger * .4) / .35); a *= 1 - q; bl += 18 * q; dy -= 60 * q
        if a <= .01: continue
        c.save(); c.translate(cx + w / 2, y + dy); c.scale(sc * sx, sc)
        c.drawString(ch, -f.measureText(ch) / 2, 0, f, P(col, alpha * a, blur=bl)); c.restore()

def type_on(c, s, x, y, f, t, t0, cps=22, col=0xFFFFFF, cursor=0x2F6BFF, maxw=None):
    n = int(max(0, t - t0) * cps)
    if t < t0: return
    sub = s[:n]; c.drawString(sub, x, y, f, P(col))
    if cursor is not None and (n < len(s) or int(t * 2.5) % 2 == 0):
        rr(c, x + f.measureText(sub) + 6, y - f.getSize() * .8, 4, f.getSize() * .95, 2, P(cursor))

def line_tokens(c, toks, x, y, t, al='l', gap=None, exit_t=None, maxw=900):
    """toks: [(text, font, color, t0)] bir qatorda; har so'z o'z vaqtida chiqadi"""
    sp = gap if gap is not None else toks[0][1].getSize() * .26
    ws = [tw(s, f) for s, f, _, _ in toks]; tot = sum(ws) + sp * (len(toks) - 1)
    sx = min(1.0, maxw / tot); tot *= sx
    xx = x - (tot / 2 if al == 'c' else tot if al == 'r' else 0)
    for (s, f, col, t0), w in zip(toks, ws):
        word_in(c, s, xx, y, f, t, t0, col, exit_t=exit_t, sx=sx); xx += (w + sp) * sx

# ---------------- image utils
def camera(arr, sc=1.0, ox=0.0, oy=0.0, cx=.5, cy=.5, rot=0.0):
    if abs(sc - 1) < 1e-3 and ox == 0 and oy == 0 and rot == 0: return arr
    M = cv2.getRotationMatrix2D((W * cx, H * cy), rot, sc); M[0, 2] += ox; M[1, 2] += oy
    return cv2.warpAffine(arr, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
def blur(arr, sig):
    if sig < .5: return arr
    sm = cv2.resize(arr, (W // 4, H // 4), interpolation=cv2.INTER_AREA)
    return cv2.resize(cv2.GaussianBlur(sm, (0, 0), sig / 4), (W, H), interpolation=cv2.INTER_LINEAR)
def keyframes(t, keys):
    if t <= keys[0][0]: return keys[0][1]
    for (a, va), (b, vb) in zip(keys, keys[1:]):
        if a <= t <= b:
            k = einout((t - a) / (b - a)); return tuple(lerp(x, y, k) for x, y in zip(va, vb))
    return keys[-1][1]
_GR = None
def grain(arr, i, amt=4.0):
    global _GR
    if _GR is None:
        r = np.random.default_rng(1); _GR = [cv2.resize(r.normal(0, 1, (H // 2, W // 2)).astype(np.float32), (W, H))[..., None] for _ in range(6)]
    return np.clip(arr.astype(np.float32) + _GR[i % 6] * amt, 0, 255).astype(np.uint8)
_yy, _xx = np.mgrid[0:H, 0:W]
VIG = (1 - .22 * np.clip(((_xx - W / 2) / (W * .8)) ** 2 + ((_yy - H * .5) / (H * .7)) ** 2, 0, 1) ** 1.3).astype(np.float32)[..., None]
def vignette(arr, k=1.0):
    return np.clip(arr.astype(np.float32) * (1 - (1 - VIG) * k), 0, 255).astype(np.uint8)

_PL = {}
def plate(path, fx=.5, fy=.5, scale=1.65, sharpen=.5):
    """gorizontal rasmdan 9:16 kadr: markaz (fx,fy) atrofida, tepa/past xira fon bilan birlashadi"""
    k = (path, fx, fy, scale)
    if k in _PL: return _PL[k]
    im = cv2.cvtColor(cv2.imread(path), cv2.COLOR_BGR2RGB); h0, w0 = im.shape[:2]
    big = cv2.resize(im, (int(w0 * H / h0), H), interpolation=cv2.INTER_CUBIC)
    bx = int(cl(fx * big.shape[1] - W / 2, 0, big.shape[1] - W)); bg = cv2.GaussianBlur(big[:, bx:bx + W], (0, 0), 22)
    th = int(h0 * scale); tw_ = int(w0 * scale)   # scale: asl rasmga nisbatan kattalashtirish
    mid = cv2.resize(im, (tw_, th), interpolation=cv2.INTER_LANCZOS4)
    if sharpen:
        bl_ = cv2.GaussianBlur(mid, (0, 0), 2); mid = cv2.addWeighted(mid, 1 + sharpen, bl_, -sharpen, 0)
    mx = int(cl(fx * tw_ - W / 2, 0, tw_ - W)); mid = mid[:, mx:mx + W]
    y0 = int(cl(fy * H - th * fy, 0, H - th))
    out = bg.astype(np.float32)
    a = np.ones((th, 1), np.float32); fe = int(th * .16)
    ramp = np.linspace(0, 1, fe, dtype=np.float32) ** 1.5
    if y0 > 0: a[:fe, 0] = ramp
    if y0 + th < H: a[-fe:, 0] = ramp[::-1]
    a = a[..., None]
    out[y0:y0 + th] = out[y0:y0 + th] * (1 - a) + mid.astype(np.float32) * a
    res = out.astype(np.uint8); _PL[k] = res; return res

# ---------------- transitions
def xfade_zoom(a, b, p):
    e = einout(p); o = camera(a, 1 + .08 * e).astype(np.float32); n = camera(b, 1.08 - .08 * e).astype(np.float32)
    mix = o * (1 - e) + n * e; k = math.sin(math.pi * p)
    if k > .05: mix = blur(mix.astype(np.uint8), 30 * k * 4).astype(np.float32) * k + mix * (1 - k)
    return np.clip(mix, 0, 255).astype(np.uint8)
def whip(a, b, p, d=1, vertical=False):
    e = einout(p)
    if vertical:
        o = np.roll(a, int(-d * H * e), 0) if e < .5 else np.roll(b, int(d * H * (1 - e)), 0)
        k = int(1 + 140 * math.sin(math.pi * p)); return cv2.blur(o, (1, k)) if k > 2 else o
    o = np.roll(a, int(-d * W * e), 1) if e < .5 else np.roll(b, int(d * W * (1 - e)), 1)
    k = int(1 + 160 * math.sin(math.pi * p)); return cv2.blur(o, (k, 1)) if k > 2 else o

# ---------------- audio
SR = 48000
_rng = np.random.default_rng(3)
def _T(d): return np.arange(int(SR * d)) / SR
def _norm(x): return x / (np.abs(x).max() + 1e-9)
def _filt(x, kind, f, o=2):
    from scipy.signal import butter, sosfilt
    return sosfilt(butter(o, f, kind, fs=SR, output='sos'), x)
def sfx_whoosh(d=.5):
    n = int(SR * d); t = np.linspace(0, 1, n)
    y = _filt(_rng.standard_normal(n), 'band', [300, 3000]) * np.sin(np.pi * t) ** 2.2
    return _norm(y)
def sfx_tick(f=1500): t = _T(.06); return _norm(np.sin(2 * np.pi * f * t) * np.exp(-t * 90))
def sfx_thud(): t = _T(.8); return _norm(np.sin(2 * np.pi * (48 * t + 20 * (1 - np.exp(-t * 12)) / 12)) * np.exp(-t * 5))
def pad(d, root=110.0):
    """yumshoq ambient fon (juda past)"""
    t = _T(d); y = np.zeros(len(t))
    for k, (m, a) in enumerate([(1, .5), (1.5, .3), (2, .25), (2.52, .18), (3, .12)]):
        y += a * np.sin(2 * np.pi * root * m * t + .3 * np.sin(2 * np.pi * .13 * (k + 1) * t))
    y = _filt(y, 'low', 1400) * (0.75 + .25 * np.sin(2 * np.pi * .07 * t))
    env = np.clip(t / 1.5, 0, 1) * np.clip((d - t) / 1.2, 0, 1)
    return _norm(y) * env

def load_audio(path):
    v = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ac", "1", "-ar", str(SR), "-f", "s16le", "-"], capture_output=True).stdout
    return np.frombuffer(v, np.int16).astype(np.float32) / 32768

def mix(voice_path, total, sfx, out_wav, pad_root=110.0, pad_db=-30):
    v = load_audio(voice_path); n = int(total * SR)
    o = np.zeros((n, 2), np.float32); L = min(n, len(v)); o[:L] += v[:L, None] * 1.0
    pd = pad(total, pad_root) * 10 ** (pad_db / 20); o[:, 0] += pd[:n]; o[:, 1] += pd[:n] * .97
    for t0, x, g in sfx:
        s = int(t0 * SR); e = min(n, s + len(x))
        if e > s: o[s:e] += x[:e - s, None] * g
    o *= .95 / max(1e-6, np.abs(o).max())
    with wave.open(out_wav, "w") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((o * 32767).astype(np.int16).tobytes())

def voice_env(voice_path, fps=FPS):
    v = load_audio(voice_path); hop = SR // fps
    n = len(v) // hop; e = np.array([np.sqrt(np.mean(v[i * hop:(i + 1) * hop] ** 2)) for i in range(n)])
    return e / (e.max() + 1e-9)

# ---------------- render
def render_range(render, a, b, out):
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                           "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    for i in range(a, b): ff.stdin.write(np.ascontiguousarray(render(i)).tobytes())
    ff.stdin.close(); ff.wait()
def finish(parts, audio, out):
    lst = out + ".txt"
    with open(lst, "w") as f: f.write("".join(f"file '{os.path.abspath(p)}'\n" for p in parts))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-i", audio, "-map", "0:v", "-map", "1:a",
                    "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p",
                    "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
                    "-shortest", "-movflags", "+faststart", out], check=True)
def preview(render, times, out_jpg, cols=6):
    ims = [cv2.resize(render(int(x * FPS)), (270, 480)) for x in times]
    while len(ims) % cols: ims.append(np.zeros_like(ims[0]))
    rows = [np.hstack(ims[k:k + cols]) for k in range(0, len(ims), cols)]
    cv2.imwrite(out_jpg, cv2.cvtColor(np.vstack(rows), cv2.COLOR_RGB2BGR), [cv2.IMWRITE_JPEG_QUALITY, 85])
