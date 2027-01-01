"""Muestra lámina 2 v2: caja real (3/4, con volumen) apoyada en la mesa de laboratorio del banco. NO publicar."""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_peptidos_cerebro import *
import numpy as np
from PIL import ImageFilter, ImageDraw, ImageEnhance
LAB = '/home/user/lci-brand-system/plugins/lci-fotos/skills/lci-banco-fotos/fotos/cientificas/laboratorio-moderno.jpg'
def coefs(src, dst):
    A = []; b = []
    for (x, y), (u, v) in zip(dst, src):
        A += [[x, y, 1, 0, 0, 0, -u*x, -u*y], [0, 0, 0, x, y, 1, -v*x, -v*y]]; b += [u, v]
    return np.linalg.solve(np.array(A, float), np.array(b, float))
def caja3d(im, nombre, nx, by, A, theta=30, k=0.2, prof=0.21, tint=(0.95, 0.975, 1.02), rmax=None):
    """Caja de producto en 3/4: frente = foto real (deformada en perspectiva), canto derecho y tapa lisos del color del cartón.
    (nx, by) = esquina frontal inferior (la más cercana a cámara)."""
    p = Image.open(PROD + nombre).convert('RGB'); pw, ph = p.size
    a = np.asarray(p).astype(float) * np.array(tint); a *= np.linspace(1.02, 0.9, ph)[:, None, None]   # luz cenital: la base cae un poco
    p = Image.fromarray(np.clip(a, 0, 255).astype('uint8'))
    Hh = A * ph / pw; D = A * prof; th = math.radians(theta); c, s = math.cos(th), math.sin(th)
    fw = A * c; dyf = A * s * k            # el borde izquierdo está más lejos: más arriba en pantalla
    sw = D * s; dys = D * c * k             # canto derecho: se aleja hacia atrás-derecha
    BR = (nx, by); BL = (nx - fw, by - dyf); TR = (nx, by - Hh); TL = (nx - fw, by - dyf - Hh)
    BRb = (nx + sw, by - dys); TRb = (nx + sw, by - dys - Hh); TLb = (TL[0] + sw, TL[1] - dys)
    pad = 160; ox, oy = int(nx - fw) - pad, int(by - Hh - dyf - dys) - pad
    cw, ch = int(fw + sw) + 2 * pad, int(Hh + dyf + dys) + 2 * pad + 200
    P = lambda q: (q[0] - ox, q[1] - oy)
    can = Image.new('RGBA', (cw, ch), (0, 0, 0, 0))
    base = [P(BL), P(BR), P(BRb), (P(BL)[0] + sw, P(BL)[1] - dys)]
    # sombra ambiental amplia + sombra de contacto (nace de la base, cae hacia atrás-derecha: luz alta a la izquierda)
    amb = Image.new('RGBA', (cw, ch), (0, 0, 0, 0)); d = ImageDraw.Draw(amb)
    d.polygon([(x + 26, y + 6) for x, y in base], fill=(30, 45, 75, 105)); amb = amb.filter(ImageFilter.GaussianBlur(26)); can = Image.alpha_composite(can, amb)
    ct = Image.new('RGBA', (cw, ch), (0, 0, 0, 0)); d = ImageDraw.Draw(ct)
    d.polygon([(x + 4, y + 3) for x, y in base], fill=(8, 14, 34, 215)); ct = ct.filter(ImageFilter.GaussianBlur(5)); can = Image.alpha_composite(can, ct)
    # color del cartón (muestreado del propio borde de la foto)
    edge = np.asarray(p.crop((8, 6, pw - 8, 30))).reshape(-1, 3).mean(0)
    top_c = tuple(int(v) for v in np.clip(edge * 1.0, 0, 255)); side_c = tuple(int(v) for v in np.clip(edge * 0.72, 0, 255))
    d = ImageDraw.Draw(can)
    d.polygon([P(TR), P(TRb), P(BRb), P(BR)], fill=side_c + (255,))                      # canto derecho
    d.polygon([P(TL), P(TR), P(TRb), P(TLb)], fill=top_c + (255,))                       # tapa
    # degradado en el canto (más oscuro lejos) y filo de luz en la arista superior
    sd = Image.new('RGBA', (cw, ch), (0, 0, 0, 0)); ds = ImageDraw.Draw(sd)
    ds.polygon([P(TR), P(TRb), P(BRb), P(BR)], fill=(20, 30, 60, 45)); can = Image.alpha_composite(can, sd)
    d = ImageDraw.Draw(can); d.line([P(TL), P(TR)], fill=(255, 255, 255, 235), width=2); d.line([P(TR), P(TRb)], fill=(250, 252, 255, 200), width=2)
    d.line([P(TR), P(BR)], fill=(255, 255, 255, 120), width=1)
    # frente: foto real en perspectiva
    cf = coefs([(0, 0), (pw, 0), (pw, ph), (0, ph)], [P(TL), P(TR), P(BR), P(BL)])
    fr = p.convert('RGBA').transform((cw, ch), Image.PERSPECTIVE, cf, Image.BICUBIC)
    mk = Image.new('L', (cw, ch), 0); ImageDraw.Draw(mk).polygon([P(TL), P(TR), P(BR), P(BL)], fill=255)
    can.paste(fr, (0, 0), mk)
    # reflejo tenue en la mesa brillante
    rf = can.crop((0, int(P(BR)[1] - Hh - dyf - 4), cw, int(P(BR)[1] + 2))).transpose(Image.FLIP_TOP_BOTTOM)
    rf = rf.crop((0, 0, cw, int(Hh * 0.5) if rmax is None else int(rmax)))
    ra = np.asarray(rf).astype(float); ra[..., 3] *= np.linspace(0.20, 0, rf.height)[:, None]
    rf = Image.fromarray(ra.astype('uint8')).filter(ImageFilter.GaussianBlur(2.2))
    out = Image.new('RGBA', (cw, ch), (0, 0, 0, 0)); out.alpha_composite(rf, (0, int(P(BR)[1]) + 1)); out = Image.alpha_composite(out, can)
    # mismo enfoque/grano que la escena
    out = out.filter(ImageFilter.GaussianBlur(0.55))
    bg = im.convert('RGBA'); bg.alpha_composite(out, (ox, oy)); im.paste(bg.convert('RGB'))
    print('  [medida] borde derecho producto', round(max(BRb[0], TRb[0]), 1), 'izq', round(BL[0], 1), 'y sombra/reflejo hasta', int(by + 1 + (int(Hh * 0.5) if rmax is None else rmax)))
    return (ox, oy, ox + cw, oy + ch), (BL, BR, TL, TR, TRb)
def l2e():
    S = 2.66; x0, y0 = 700, 467
    src = Image.open(LAB).convert('RGB').crop((x0, y0, x0 + round(1080 / S), y0 + round(1440 / S)))
    im = src.resize((W, H), Image.LANCZOS)
    im = ImageEnhance.Color(im).enhance(1.5); im = ImageEnhance.Contrast(im).enhance(1.05)
    # grano fino para que el recorte ampliado y la caja compartan textura
    rng = np.random.default_rng(7); a = np.asarray(im).astype(float) + rng.normal(0, 2.2, (H, W, 1)); im = Image.fromarray(np.clip(a, 0, 255).astype('uint8'))
    # la franja oscura del mostrador trasero se aclara de forma tonal (sin bordes) detrás de la cápsula
    a = np.asarray(im).astype(float); yy = np.arange(H)[:, None, None].astype(float)
    m = np.clip((yy - 120) / 80, 0, 1) * np.clip((400 - yy) / 50, 0, 1) * 0.55
    a = a * (1 - m) + (255 - (255 - a) * 0.55) * m; im = Image.fromarray(a.astype('uint8'))
    L.logo_tl(im, 'horizontal-navy', 180)
    capsula(im, M, 410, 'CEREBROLYSIN · DEMENCIA VASCULAR', claro=False)
    y = titulo2(im, M, 503, [[('0,36', 150, 'g', {'texto': '#2830B0'})]], 'navy')
    y = B.parrafo(im, (M, y + 20), 'Mejoría cognitiva combinada (SMD; IC 95 %: 0,13 a 0,58) en 3 ensayos con 420 personas. Certeza muy baja [1].', hel('regular', 36), 'navy', ancho_max=CW, interlinea=1.34)
    y = B.parrafo(im, (M, y + 16), 'Hay señal.\nFalta un ensayo que la confirme.', hel('bold', 40), '#2830B0', ancho_max=CW, interlinea=1.3)
    print('fin texto', y)
    bb, pts = caja3d(im, 'cerebrolysin.png', 930, 1238, 400)
    print('caja', [tuple(round(v) for v in p) for p in pts])
    refs(im, 1274, ['1. ' + R1], 'navy')
    return im
if __name__ == '__main__':
    B.guardar(l2e(), OUT + '/02-escena-v2.png')
