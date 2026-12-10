"""Editorial stil (krem qog'oz, serif, qizil aksent) — 11-dekabr reels.
python3 ed.py <key> prev 1,3,5 out.jpg | python3 ed.py <key> part A B"""
import sys, os, json, math, subprocess
import numpy as np, skia
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, 'engine'))
from engine import *

BG = 0xECE4DC; INK = 0x141414; RED = 0xE0462B; GREY = 0x8A847E; LINE = 0x1A1A1A
KEY = sys.argv[1]
WORDS = json.load(open(os.path.join(HERE, 'words11.json')))[KEY]
LEAD, GAP, TAIL = 0.9, 0.38, 1.8
ENDS = [e for w, s, e in WORDS if w.endswith(('.', ':'))]
def F(t):
    return LEAD + t + GAP * sum(1 for e in ENDS[:-1] if t > e + .01)
VEND = F(WORDS[-1][2]); TOTAL = VEND + TAIL; NF = int(TOTAL * FPS)
def wt(i): return F(WORDS[i][1])
def wfind(txt, after=0):
    for i, (w, s, e) in enumerate(WORDS):
        if s >= after and w.lower().strip('.,:').startswith(txt.lower()): return F(s)
    raise KeyError(txt)

SB = lambda s: font('SSBold', s); SI = lambda s: font('SSBoldIt', s)
IS = lambda s: font('Inter-SemiBold', s) if False else font('SemiBold', s)
IR = lambda s: font('Regular', s); IB = lambda s: font('Bold', s); IM = lambda s: font('Medium', s)

def ease_in(t, t0, d=.55): return expo((t - t0) / d)

def spaced(c, s, x, y, f, col, a, track=4.0, al='l'):
    w = sum(f.measureText(ch) + track for ch in s) - track
    xx = x - (w if al == 'r' else 0)
    for ch in s:
        c.drawString(ch, xx, y, f, P(col, a)); xx += f.measureText(ch) + track
    return w

# ---------------- paper texture
rng = np.random.default_rng(7)
_n = rng.normal(0, 1, (H // 2, W // 2)).astype(np.float32)
_n = cv2.resize(cv2.GaussianBlur(_n, (0, 0), 1.2), (W, H))
_n2 = cv2.resize(cv2.GaussianBlur(rng.normal(0, 1, (H // 24, W // 24)).astype(np.float32), (0, 0), 2), (W, H))
bgc = np.array([(BG >> 16) & 255, (BG >> 8) & 255, BG & 255], np.float32)
PAPER = np.clip(bgc[None, None, :] + _n[..., None] * 3.2 + _n2[..., None] * 2.2, 0, 255).astype(np.uint8)

# ---------------- components (har biri: c, t, a=alpha, dy)
def comp_hook(c, t, a, dy, sc):
    k = sc['kicker']; ka = a * ease_in(t, sc['t0'] - .3, .6)
    spaced(c, k, 92, 262 + dy, IB(26), RED, 255 * ka, 3.2)
    y = sc.get('y', 560)
    for line in sc['lines']:
        x = 90
        for tok in line:
            s, t0 = tok[0], tok[1]; it = len(tok) > 2 and tok[2]
            f = SI(sc.get('fs', 98)) if it else SB(sc.get('fs', 98))
            p = ease_in(t, t0, .5)
            if p > 0:
                text(c, s, x, y + dy + 30 * (1 - p), f, RED if it else INK, 255 * a * p, blur=8 * (1 - p))
            x += f.measureText(s + ' ')
        y += sc.get('lh', 112)
    if 'sub' in sc:
        s, t0, col = sc['sub']; p = ease_in(t, t0, .5)
        text(c, s, 92, y + 10 + dy + 20 * (1 - p), IS(50), col, 255 * a * p, blur=6 * (1 - p))
    if sc.get('wave'):
        wave_bars(c, t, a, 92, y + 140 + dy)

ENV = None
def wave_bars(c, t, a, x, y):
    global ENV
    if ENV is None: ENV = voice_env()
    n = 34
    for i in range(n):
        tt = t - (n - i) * .035; k = int(tt * 100)
        v = ENV[k] if 0 <= k < len(ENV) else 0
        h = 8 + 150 * v
        rr(c, x + i * 26, y - h / 2, 12, h, 6, P(INK if i < n - 6 else RED, 255 * a * .9))

def voice_env():
    x = load_mono(os.path.join(HERE, 'aud11', KEY + '.mp3'))
    out = np.zeros(int(TOTAL * 100) + 10, np.float32)
    seg = 160
    env = np.array([np.sqrt(np.mean(x[i:i + seg] ** 2)) for i in range(0, len(x) - seg, seg)])
    env = np.clip(env / (env.max() + 1e-9) * 1.3, 0, 1)
    for j, v in enumerate(env):
        tt = F(j * .01); k = int(tt * 100)
        if k < len(out): out[k] = max(out[k], v)
    return out

def load_mono(p):
    r = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', '1', '-ar', '16000', '-f', 'f32le', '-'], capture_output=True)
    return np.frombuffer(r.stdout, np.float32)

def roll_num(c, t, a, x, y, vals, f):
    """vals: [(t, value)] — raqam aylanib almashadi"""
    cur = vals[0][1]; prev = None; p = 1
    for tt, v in vals:
        if t >= tt: prev, cur, p = cur, v, (t - tt)
    if prev is not None and p < .45:
        k = expo(p / .45)
        text(c, str(prev), x, y - 120 * k, f, INK, 255 * a * (1 - k), blur=10 * k)
        text(c, str(cur), x, y + 120 * (1 - k), f, INK, 255 * a * k, blur=10 * (1 - k))
    else:
        text(c, str(cur), x, y, f, INK, 255 * a)

def count_num(c, t, a, x, y, t0, d, v0, v1, f, suf=''):
    k = expo((t - t0) / d); v = int(round(lerp(v0, v1, k)))
    w = text(c, str(v), x, y, f, INK, 255 * a, blur=4 * (1 - k) if k < 1 else 0)
    if suf: text(c, suf, x + w + 8, y, SI(f.getSize() * .42), RED, 255 * a)

def comp_num(c, t, a, dy, sc):
    if 'roll' in sc: roll_num(c, t, a * ease_in(t, sc['t0'], .5), 86, 700 + dy, sc['roll'], SB(330))
    else: count_num(c, t, a * ease_in(t, sc['t0'], .4), 86, 700 + dy, sc.get('ct0', sc['t0']), sc.get('cd', 1.2), sc['v0'], sc['v1'], SB(330))
    l1, l2 = sc['unit']
    p1 = ease_in(t, l1[1]); text(c, l1[0], 92, 830 + dy + 20 * (1 - p1), IS(54), INK, 255 * a * p1, blur=5 * (1 - p1))
    p2 = ease_in(t, l2[1]); text(c, l2[0], 92, 896 + dy + 20 * (1 - p2), IS(54), RED, 255 * a * p2, blur=5 * (1 - p2))
    if 'boxes' in sc:
        labs, t0, step, fill = sc['boxes']
        for i, lb in enumerate(labs):
            p = ease_in(t, t0 + i * step, .4)
            if p <= 0: continue
            x = 92 + i * 128; y = 960 + dy + 14 * (1 - p)
            filled = fill is not None and t >= fill + i * .08
            if filled: rr(c, x, y, 110, 116, 2, P(INK, 255 * a * p))
            rr(c, x, y, 110, 116, 2, P(INK, 255 * a * p * .9, stroke=2.5))
            col = BG if filled else INK
            text(c, lb[0], x + 55, y + 40, IM(24), col if filled else GREY, 255 * a * p, al='c')
            text(c, lb[1], x + 55, y + 88, IS(38), col, 255 * a * p, al='c')

def check(c, x, y, p, a, col=RED, s=1.0):
    if p <= 0: return
    pts = [(x - 22 * s, y), (x - 6 * s, y + 16 * s), (x + 24 * s, y - 18 * s)]
    L1 = math.dist(pts[0], pts[1]); L2 = math.dist(pts[1], pts[2]); d = p * (L1 + L2)
    path = skia.Path(); path.moveTo(*pts[0])
    if d <= L1: path.lineTo(lerp(pts[0][0], pts[1][0], d / L1), lerp(pts[0][1], pts[1][1], d / L1))
    else:
        path.lineTo(*pts[1]); k = (d - L1) / L2; path.lineTo(lerp(pts[1][0], pts[2][0], k), lerp(pts[1][1], pts[2][1], k))
    pa = P(col, 255 * a, stroke=7 * s); pa.setStrokeJoin(skia.Paint.kRound_Join); c.drawPath(path, pa)

def cross(c, x, y, p, a, s=1.0):
    for k, (u, v) in enumerate([((-18, -18), (18, 18)), ((18, -18), (-18, 18))]):
        q = cl(p * 2 - k)
        if q > 0: c.drawLine(x + u[0] * s, y + u[1] * s, x + lerp(u[0], v[0], q) * s, y + lerp(u[1], v[1], q) * s, P(RED, 255 * a, stroke=7 * s))

def comp_list(c, t, a, dy, sc):
    rh = sc.get('rh', 172); y0 = sc.get('y0', 410); fs = sc.get('fs', 86)
    for i, it in enumerate(sc['items']):
        word, ton, tck = it[0], it[1], it[2]; side = it[3] if len(it) > 3 else None
        mark = it[4] if len(it) > 4 else 'v'
        p = ease_in(t, sc['t0'] + i * .07, .5)
        if p <= 0: continue
        y = y0 + i * rh + dy + 24 * (1 - p)
        on = cl((t - ton) / .35)
        ink_a = lerp(.28, 1.0, on)
        text(c, f'0{i+1}', 92, y + rh * .5 + 12, IR(32), GREY, 255 * a * p * ink_a)
        text(c, word, 170, y + rh * .5 + fs * .34, SB(fs), INK, 255 * a * p * ink_a, blur=3 * (1 - p))
        if side: text(c, side, 900 if tck is not None else 988, y + rh * .5 + 12, IR(30), GREY, 255 * a * p * ink_a, al='r')
        c.drawLine(92, y + rh, 988, y + rh, P(INK, 40 * a * p, stroke=1.6))
        if tck is not None:
            q = cl((t - tck) / .32)
            if mark == 'v': check(c, 958, y + rh * .5, soft(q), a * p)
            else: cross(c, 958, y + rh * .5, soft(q), a * p)
        if len(it) > 5 and it[5] is not None:   # chizib tashlash
            q = soft(cl((t - it[5]) / .35))
            if q > 0:
                ww = SB(fs).measureText(word)
                c.drawLine(166, y + rh * .5 + 6, 166 + (ww + 8) * q, y + rh * .5 + 6, P(RED, 255 * a, stroke=8))
    if 'note' in sc:
        notes = sc['note']; yb = y0 + len(sc['items']) * rh + 70 + dy
        cur = None
        for tn, s in notes:
            if t >= tn: cur = (tn, s)
        if cur:
            tn, s = cur; pb = ease_in(t, notes[0][0], .5)
            rr(c, 92, yb, 896, 150, 4, P(INK, 255 * a * pb, stroke=2.2))
            spaced(c, sc.get('note_label', 'MISOL'), 120, yb + 40, IB(20), RED, 255 * a * pb, 3)
            n = int(cl((t - tn) / max(.4, len(s) / 34)) * len(s))
            fnt = font('Serif', 46); tx = s[:n]
            text(c, tx, 120, yb + 108, fnt, INK, 255 * a * pb)
            if (t * 2) % 1 < .6: c.drawRect(skia.Rect.MakeXYWH(124 + fnt.measureText(tx), yb + 72, 3, 46), P(INK, 255 * a * pb))
    if 'foot' in sc:
        s, tf, red = sc['foot']; p = ease_in(t, tf)
        yb = y0 + len(sc['items']) * rh + 90 + dy
        x = text(c, s, 92, yb + 20 * (1 - p), IS(50), INK, 255 * a * p, blur=5 * (1 - p))
        if red: text(c, red, 92 + x + 14, yb + 20 * (1 - p), SI(56), RED, 255 * a * p, blur=5 * (1 - p))

def comp_big(c, t, a, dy, sc):
    y = sc.get('y', 600)
    for s, t0, it in sc['lines']:
        p = ease_in(t, t0, .55); f = SI(sc.get('fs', 176)) if it else SB(sc.get('fs', 176))
        if p > 0: text(c, s, 84, y + dy + 40 * (1 - p), f, RED if it else INK, 255 * a * p, blur=10 * (1 - p))
        y += sc.get('lh', 172)
    for s, t0, hl in sc.get('subs', []):
        p = ease_in(t, t0, .5)
        if p <= 0: continue
        yy = y + 30 + dy + 16 * (1 - p)
        w = text(c, s, 92, yy, IS(48), INK, 255 * a * p)
        if hl:
            f = IS(48); ww = f.measureText(hl); x = 92 + w + 14
            c.drawRect(skia.Rect.MakeXYWH(x - 8, yy - 40, (ww + 16) * expo((t - t0 - .2) / .4), 54), P(INK, 255 * a * p))
            if t > t0 + .35: text(c, hl, x, yy, f, BG, 255 * a * p)
        y += 80
    if 'cta' in sc:
        word, t0 = sc['cta']; p = ease_in(t, t0, .5)
        if p > 0:
            yy = y + 60 + dy + 16 * (1 - p)
            w = text(c, 'Izohga yozing  →', 92, yy, IS(48), INK, 255 * a * p)
            f = SB(46); ww = f.measureText(word); x = 92 + w + 26
            rr(c, x - 18, yy - 46, ww + 36, 66, 2, P(INK, 255 * a * p, stroke=2.6))
            text(c, word, x, yy + 2, f, INK, 255 * a * p)
            if 'arrow_pulse' not in sc and t > t0 + .6:
                k = (t - t0 - .6) % 1.4
                if k < .5: rr(c, x - 18 - 10 * k, yy - 46 - 10 * k, ww + 36 + 20 * k, 66 + 20 * k, 4, P(RED, 255 * a * (1 - k / .5) * .7, stroke=2))

def comp_doc(c, t, a, dy, sc):
    comp_big(c, t, a, dy, sc)
    t0 = sc['doc']; y = 1000 + dy; p = ease_in(t, t0, .5)
    if p <= 0: return
    rr(c, 92, y + 20 * (1 - p), 896, 250, 4, P(INK, 255 * a * p, stroke=2.2))
    labs = ['ROL', 'VAZIFA', 'KONTEKST', 'FORMAT']
    for i, lb in enumerate(labs):
        q = expo((t - t0 - .25 - i * .22) / .5)
        yy = y + 54 + i * 52 + 20 * (1 - p)
        spaced(c, lb, 120, yy + 8, IB(20), RED, 255 * a * q, 3)
        rr(c, 300, yy - 8, (560 - i * 70) * q, 16, 8, P(INK, 70 * a * q))

COMP = {'hook': comp_hook, 'num': comp_num, 'list': comp_list, 'big': comp_big, 'doc': comp_doc}

# ---------------- ssenariylar (vaqt — ovozdagi so'z orqali)
def T(w, after=0): return wfind(w, after / 1.0)
def build():
    if KEY == 'besh':
        return 'AI / KONTENT', [
            dict(k='hook', label=None, t0=LEAD - .2, kicker="QO'LDA MONTAJ — YO'Q", lines=[
                [('Men', T('Men')), ('har', T('har')), ('kuni', T('kuni'))],
                [('beshta', T('beshta')), ('video', T('video'))],
                [('joylayman', T('joylayman'), 1)]]),
            dict(k='num', label='01 — HOLAT', t0=T('Lekin') - .1, roll=[(0, 5), (T('qo\'lda'), 0)],
                 unit=(('ta video', T('Lekin')), ("qo'lda montaj qilinadi", T('montaj'))),
                 boxes=([('Du', '1'), ('Se', '2'), ('Ch', '3'), ('Pa', '4'), ('Ju', '5')], T('birortasini'), .1, T('qilmayman') + .2)),
            dict(k='list', label='02 — JARAYON', t0=T('Ssenariyni') - .1, items=[
                ('Ssenariy', T('Ssenariyni'), T('yozadi') + .2, 'AI'),
                ('Ovoz', T('Ovozni'), T('beradi') + .2, 'AI'),
                ('Montaj', T('Montaj', 8), T('joylash') - .1, 'avto'),
                ('Joylash', T('joylash'), T('avtomatik') + .3, 'avto')]),
            dict(k='num', label='03 — NATIJA', t0=T('Menga'), v0=0, v1=1, cd=.5,
                 unit=(('ta ish menga qoladi:', T('qoladigan')), ("g'oya topish", T("g'oya")))),
            dict(k='big', label='04 — TAKLIF', t0=T('Buni'), y=560, lines=[('AI', T('Buni'), 0), ('Prime', T('Buni') + .12, 0), ('Klub', T('klubida'), 1)],
                 subs=[('Tez kunda. Birinchilarga', T('ko\'rsataman'), 'chegirma')], cta=('KLUB', T('Izohga')))]
    if KEY == 'prompt':
        return 'AI / PROMPT', [
            dict(k='hook', label=None, t0=LEAD - .2, kicker="PROMPT — O'ZIM YOZMAYMAN", lines=[
                [('Men', T('Men')), ('promptni', T('promptni'))],
                [("o'zim", T("o'zim")), ('yozmayman', T('yozmayman'), 1)]],
                 sub=("Uni sun'iy intellekt yozadi", T('Uni'), INK)),
            dict(k='list', label='01 — USUL', t0=T('Avval') - .1, rh=160, items=[
                ('Maqsad', T('Avval'), T('aytaman') + .1, 'bitta gap'),
                ('"Savol ber"', T('Keyin'), T('deyman') + .1, ''),
                ('Javoblar', T('so\'raydi'), T('beraman') + .1, '')],
                 note=[(T('nima'), "Kofe do'koni uchun post kerak"), (T('menga'), 'Menga savollar ber'),
                       (T('so\'raydi'), 'Auditoriya: yoshlar. Ohang: samimiy')], note_label='CHAT'),
            dict(k='doc', label='02 — NATIJA', t0=T('Oxirida'), y=560, lines=[('Tayyor', T('Oxirida'), 0), ('prompt', T('tayyor'), 1)],
                 doc=T('promptni', 12) - .1),
            dict(k='big', label='03 — TAKLIF', t0=T('Shablonni'), y=560, lines=[('Prompt', T('Shablonni'), 0), ('shablon', T('Shablonni') + .25, 1)],
                 subs=[('Direktga yuboraman,', T('olish'), 'bepul')], cta=('PROMPT', T('izohga')))]
    if KEY == 'montaj':
        return 'AI / MONTAJ', [
            dict(k='hook', label=None, t0=LEAD - .2, kicker="MONTAJ DASTURI — YO'Q", fs=92, lh=106, lines=[
                [('Bu', T('Bu')), ('videoni', T('videoni'))],
                [('montaj', T('montaj')), ('dasturisiz', T('dasturisiz'))],
                [('qildim', T('qildim'), 1)]]),
            dict(k='list', label='01 — JARAYON', t0=T('Matnni') - .1, rh=150, items=[
                ('Matn', T('Matnni'), T('yozdim') + .2, 'men'),
                ('Ovoz', T('ovozni'), T('berdi') + .1, 'AI'),
                ('Harakat', T('harakat'), T('harakat') + .5, 'kod'),
                ('Harflar', T('harf'), T('harf') + .45, 'kod')],
                 foot=('Hammasi', T('kod'), 'kod bilan chizildi')),
            dict(k='num', label='02 — NATIJA', t0=T('Men', 9), v0=0, v1=0, cd=.1,
                 unit=(('ta montaj dasturi ochildi', T('Men', 9)), ('men faqat aytdim', T('faqat')))),
            dict(k='big', label='03 — TAKLIF', t0=T('Qanday', 11), y=560, lines=[('Montaj', T('Qanday', 11), 0), ('AI bilan', T('qilinishini'), 1)],
                 subs=[("O'rganmoqchimisiz?", T("o'rganmoqchi"), None)], cta=('MONTAJ', T('izohga')))]
    if KEY == 'ovoz':
        return 'AI / OVOZ', [
            dict(k='hook', label=None, t0=LEAD - .2, kicker='OVOZ — MENIKI EMAS', fs=88, lh=102, lines=[
                [('Hozir', T('Hozir'))], [('eshitayotganingiz', T('eshitayotganingiz'))],
                [('mening', T('mening')), ('ovozim', T('ovozim'))], [('emas', T('emas'), 1)]], wave=True),
            dict(k='list', label='01 — JARAYON', t0=T('Men', 2.5) - .1, items=[
                ("O'qimadim", T('Men', 2.5), T('ham') + .1, 'men', 'x'),
                ('Yozdim', T('Shunchaki'), T('yozdim') + .2, 'men'),
                ("O'qidi", T('sun\'iy'), T('berdi') + .1, "AI, o'zbekcha")]),
            dict(k='list', label='02 — KERAK EMAS', t0=T('Studiya') - .1, fs=110, rh=200, items=[
                ('Studiya', T('Studiya'), None, None, 'v', T('emas', 9) - .2),
                ('Mikrofon', T('mikrofon'), None, None, 'v', T('ham', 10) - .1)]),
            dict(k='big', label='03 — TAKLIF', t0=T('Qaysi'), y=560, lines=[('Qaysi', T('Qaysi'), 0), ('vosita?', T('vosita'), 1)],
                 subs=[('Nomini direktga yozaman', T('bilmoqchi'), None)], cta=('OVOZ', T('izohga')))]
    if KEY == 'oyda':
        return "AI / O'RGANISH", [
            dict(k='num', label='01 — HOLAT', t0=LEAD - .2, ct0=T("o'ttiz") - 1.1, v0=0, v1=30, cd=1.3,
                 unit=(('daqiqa kuniga', T('kuniga')), ('yetadi', T('yetadi')))),
            dict(k='list', label='02 — REJA', t0=T('Birinchi') - .1, items=[
                ('Savol', T('Birinchi'), T("o'rganasiz") + .2, '1-hafta'),
                ('Matn', T('Ikkinchi'), T('yozdirishni') + .2, '2-hafta'),
                ('Rasm', T('Uchinchi'), T('rasm') + .3, '3-hafta'),
                ('Video', T("To'rtinchi"), T('video') + .3, '4-hafta')]),
            dict(k='big', label='03 — TAKLIF', t0=T('Bu'), y=560, lines=[('AI', T('Bu'), 0), ('Prime', T('Bu') + .12, 0), ('Klub', T('klubida'), 1)],
                 subs=[('Tez kunda. Birinchilarga', T('birga'), 'chegirma')], cta=('KLUB', T('Izohga')))]

TOPIC, SCENES = build()
for i, sc in enumerate(SCENES):
    sc['t1'] = SCENES[i + 1]['t0'] if i + 1 < len(SCENES) else TOTAL + 1
N = len(SCENES)

# ---------------- subtitrlar: 3 so'zli bo'laklar
CH = []; cur = []
for i, (w, s, e) in enumerate(WORDS):
    cur.append(i)
    if w.endswith(('.', ',', ':', '?')) or len(cur) == 3: CH.append(cur); cur = []
if cur: CH.append(cur)
def subs(c, t):
    for ch in CH:
        a0 = wt(ch[0]) - .05; a1 = F(WORDS[ch[-1]][2]) + .25
        nxt = [wt(x[0]) - .05 for x in CH if wt(x[0]) - .05 > a0 + .01]
        if nxt: a1 = min(a1, nxt[0])
        if not (a0 <= t < a1): continue
        x = 94
        for j in ch:
            w = WORDS[j][0].strip('.,:?'); p = ease_in(t, wt(j) - .03, .28)
            f = IS(46)
            if p > 0: text(c, w, x, 1336 + 10 * (1 - p), f, INK, 255 * p, blur=5 * (1 - p))
            x += f.measureText(w + '  ')

def frame(i):
    t = i / FPS
    s, c = new_surface(PAPER)
    # header
    spaced(c, TOPIC, 90, 128, IB(24), INK, 255, 3.6)
    idx = max([k for k, sc in enumerate(SCENES) if t >= sc['t0'] - .2] + [0])
    spaced(c, f'0{idx+1} / 0{N}', 990, 128, IR(24), GREY, 255, 3.6, al='r')
    c.drawLine(90, 160, 990, 160, P(INK, 200, stroke=1.6))
    for k, sc in enumerate(SCENES):
        tin, tout = sc['t0'], sc['t1']
        if t < tin - .45 or t > tout + .5: continue
        pin = expo((t - tin + .25) / .55)
        pout = expo((t - tout + .15) / .45) if t > tout - .15 else 0
        a = pin * (1 - pout); dy = -60 * pout
        if a <= .003: continue
        lab = sc.get('label')
        if lab:
            spaced(c, lab, 92, 338 + dy, IR(28), GREY, 255 * a, 3.4)
            c.drawLine(90, 372 + dy, 90 + 900 * expo((t - tin + .2) / .7), 372 + dy, P(INK, 255 * a, stroke=2.6))
        COMP[sc['k']](c, t, a, dy, sc)
    subs(c, t)
    fr = snap(s)
    fade = cl(t / .25) * cl((TOTAL - t) / .5)
    if fade < 1: fr = (fr.astype(np.float32) * fade + bgc * (1 - fade)).astype(np.uint8)
    return fr

if __name__ == '__main__':
    mode = sys.argv[2]
    if mode == 'cues':
        ev = {'scene': [sc['t0'] for sc in SCENES[1:]], 'check': [], 'num': []}
        for sc in SCENES:
            if sc['k'] == 'list': ev['check'] += [it[2] + .1 for it in sc['items'] if it[2] is not None] + [it[5] + .05 for it in sc['items'] if len(it) > 5 and it[5] is not None]
            if sc['k'] == 'num': ev['num'] += [sc.get('ct0', sc['t0'])] + [v[0] for v in sc.get('roll', [])[1:]]
        print(json.dumps(dict(total=TOTAL, lead=LEAD, gap=GAP, ends=ENDS, ev=ev))); sys.exit()
    if mode == 'info': print(KEY, round(TOTAL, 2), NF, [round(s['t0'], 2) for s in SCENES]); sys.exit()
    if mode == 'prev':
        ts = [float(x) for x in sys.argv[3].split(',')]
        ims = [cv2.resize(frame(int(tt * FPS)), (360, 640)) for tt in ts]
        cols = 6; rows = (len(ims) + cols - 1) // cols
        sheet = np.full((rows * 640, cols * 360, 3), 255, np.uint8)
        for j, im in enumerate(ims): sheet[(j // cols) * 640:(j // cols + 1) * 640, (j % cols) * 360:(j % cols + 1) * 360] = im
        cv2.imwrite(sys.argv[4], cv2.cvtColor(sheet, cv2.COLOR_RGB2BGR)); sys.exit()
    if mode == 'part':
        a, b = int(sys.argv[3]), min(int(sys.argv[4]), NF)
        od = os.path.join(HERE, 'out11', 'parts_' + KEY); os.makedirs(od, exist_ok=True)
        p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                              '-c:v', 'libx264', '-preset', 'medium', '-crf', '16', '-pix_fmt', 'yuv420p', os.path.join(od, f'p{a:05d}.mp4')], stdin=subprocess.PIPE)
        for i in range(a, b): p.stdin.write(frame(i).tobytes())
        p.stdin.close(); p.wait(); print('ok', a, b)
