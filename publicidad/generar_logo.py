import os, sys, numpy as np, cv2, potrace
from PIL import Image
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
# uso: python3 publicidad/generar_logo.py CARPETA  (CARPETA/fonts con @fontsource/cinzel de npm) -> CARPETA/logo.svg y logo-claro.svg
S = sys.argv[1]; F = f"{S}/fonts"
LOGO = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "logo-original.png")
K = 4

# ---------- tallo y hojas: del original, con el núcleo de color (sin el halo) y bien suavizados
i = np.array(Image.open(LOGO).convert("RGBA")).astype(np.float32)
a = i[..., 3] / 255; hsv = cv2.cvtColor(i[..., :3].astype(np.uint8), cv2.COLOR_RGB2HSV).astype(np.float32)
Sat, V = hsv[..., 1] / 255, hsv[..., 2] / 255
core = (a > 0.5) & ~((Sat < 0.22) & (V > 0.5))
Vs = cv2.GaussianBlur(np.where(core, V, 0).astype(np.float32), (0, 0), 3) / np.maximum(cv2.GaussianBlur(core.astype(np.float32), (0, 0), 3), 1e-3)
leaf = core & (Vs > 0.40)
dark = core & ~leaf
H, W = core.shape
yy, xx = np.mgrid[0:H, 0:W]
stem_zone = ((yy < 232) & (xx < 480)) | ((yy >= 232) & (yy < 300) & (xx > 236) & (xx < 372)) | ((yy >= 300) & (yy < 505) & (xx > 236) & (xx < 345))
stem = dark & stem_zone
leaf = leaf & (yy < 340) & (xx < 500)

def smooth(m, grow=1.2, sig=1.6):
    n, lab, st, _ = cv2.connectedComponentsWithStats(m.astype(np.uint8), 8)
    keep = np.zeros_like(m)
    for k in range(1, n):
        if st[k, cv2.CC_STAT_AREA] >= 60: keep |= lab == k
    keep = cv2.morphologyEx(keep.astype(np.uint8), cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7)))
    big = cv2.resize(keep.astype(np.float32), None, fx=K, fy=K, interpolation=cv2.INTER_LINEAR)
    big = cv2.GaussianBlur(big, (0, 0), K * sig)
    return big > 0.5 - 0.1 * grow

def trace(mask):
    p = potrace.Bitmap(~mask).trace(turdsize=200, alphamax=1.1, opticurve=True, opttolerance=0.4)
    f = lambda pt: f"{pt.x / K:.1f},{pt.y / K:.1f}"
    out = []
    for c in p:
        out.append("M" + f(c.start_point))
        for s in c.segments:
            out.append(("L" + f(s.c) + "L" + f(s.end_point)) if s.is_corner else ("C" + f(s.c1) + " " + f(s.c2) + " " + f(s.end_point)))
        out.append("Z")
    return "".join(out)

stem_d, leaf_d = trace(smooth(stem)), trace(smooth(leaf))

# ---------- letras con tipografía (cada letra en la posición que tenía en el logo original)
def glyph(font, ch, cap_px, sx=1.0, left=None, right=None, base=0):
    f = TTFont(font); gs = f.getGlyphSet(); g = f.getBestCmap()[ord(ch)]
    k = cap_px / (f["OS/2"].sCapHeight or 700)
    bp = BoundsPen(gs); gs[g].draw(bp); x0, _, x1, _ = bp.bounds
    tx = left - x0 * k * sx if left is not None else right - x1 * k * sx
    pen = SVGPathPen(gs); gs[g].draw(TransformPen(pen, (k * sx, 0, 0, -k, tx, base)))
    return pen.getCommands()

def line(font, text, cap_px, x0, x1, base):
    f = TTFont(font); gs = f.getGlyphSet(); cmap = f.getBestCmap()
    k = cap_px / (f["OS/2"].sCapHeight or 700)
    adv = [f["hmtx"][cmap[ord(c)]][0] * k for c in text]
    track = (x1 - x0 - sum(adv[:-1]) - adv[-1] * 0.85) / (len(text) - 1)
    out, cx = [], x0
    for c, w in zip(text, adv):
        if c != " ":
            pen = SVGPathPen(gs); gs[cmap[ord(c)]].draw(TransformPen(pen, (k, 0, 0, -k, cx, base))); out.append(pen.getCommands())
        cx += w + track
    return out

CIN = f"{F}/fontsource-cinzel-5.3.1/files/cinzel-latin-700-normal.woff2"
MAR = f"{F}/fontsource-marcellus-sc-5.3.1/files/marcellus-sc-latin-400-normal.woff2"
CAP, BASE, SX = 266, 489, 0.82
letters = [glyph(CIN, "B", CAP, SX, left=23, base=BASE), glyph(CIN, "G", CAP, SX, left=350, base=BASE),
           glyph(CIN, "’", CAP, SX, left=603, base=BASE), glyph(CIN, "S", CAP, SX, right=825, base=BASE)]
letters += line(CIN, "LAWN SERVICE LLC", 48, 30, 828, 588)
letters.append(stem_d)

def svg(txt, l1, l2):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="12 12 826 590" role="img" aria-label="BIG\'S Lawn Service LLC">'
            f'<defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{l1}"/><stop offset="1" stop-color="{l2}"/></linearGradient></defs>'
            f'<g fill="{txt}">' + "".join(f'<path d="{d}"/>' for d in letters) + f'</g><path fill="url(#g)" d="{leaf_d}"/></svg>\n')
open(f"{S}/logo.svg", "w").write(svg("#1b4a2c", "#8cbf3f", "#5b8f2a"))
open(f"{S}/logo-claro.svg", "w").write(svg("#f5f2e8", "#b5dc62", "#86bd3f"))
