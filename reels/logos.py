"""ChatGPT (OpenAI) va Claude belgilari — SVG'dan, istalgan rang bilan"""
import os, skia
HERE = os.path.dirname(os.path.abspath(__file__))
CLAUDE, GPT = 0xD97757, 0x10A37F
_IM = {}
def _img(name):
    if name not in _IM:
        s = skia.Surface(600, 600); c = s.getCanvas(); c.clear(skia.ColorTRANSPARENT)
        d = skia.SVGDOM.MakeFromStream(skia.Stream.MakeFromFile(os.path.join(HERE, f'logo_{name}.svg')))
        d.setContainerSize(skia.Size(600, 600)); d.render(c); _IM[name] = s.makeImageSnapshot()
    return _IM[name]
def logo(c, name, cx, cy, size, col, a=1.0, rot=0, glow=0):
    if a <= .01: return
    im = _img(name); col = col & 0xFFFFFF
    def paint(alpha, blur=0):
        p = skia.Paint(AntiAlias=True); p.setColorFilter(skia.ColorFilters.Blend(skia.Color((col >> 16) & 255, (col >> 8) & 255, col & 255), skia.BlendMode.kSrcIn))
        p.setAlphaf(max(0, min(1, alpha)))
        if blur: p.setImageFilter(skia.ImageFilters.Blur(blur, blur))
        return p
    c.save(); c.translate(cx, cy); c.rotate(rot); r = skia.Rect.MakeXYWH(-size / 2, -size / 2, size, size)
    so = skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)
    if glow: c.drawImageRect(im, r, so, paint(a * .55, glow))
    c.drawImageRect(im, r, so, paint(a)); c.restore()
def appicon(c, name, cx, cy, size, a=1.0, rot=0, dark=False):
    """yumaloq app-ikonka: rangli fon + oq belgi"""
    if a <= .01: return
    col = CLAUDE if name == 'claude' else (0x0D0D0D if not dark else 0xFFFFFF)
    fg = 0xFFFFFF if name == 'claude' or not dark else 0x0D0D0D
    p = skia.Paint(AntiAlias=True, Color=skia.Color(0, 0, 0, int(60 * a))); p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, size * .08))
    c.save(); c.translate(cx, cy); c.rotate(rot)
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-size / 2, -size / 2 + size * .06, size, size), size * .26, size * .26), p)
    q = skia.Paint(AntiAlias=True, Color=skia.Color((col >> 16) & 255, (col >> 8) & 255, col & 255, int(255 * a)))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-size / 2, -size / 2, size, size), size * .26, size * .26), q); c.restore()
    logo(c, name, cx, cy, size * .6, fg, a, rot)
