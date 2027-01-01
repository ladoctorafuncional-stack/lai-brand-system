# -*- coding: utf-8 -*-
"""LAI · portadas de historias destacadas (1080×1920): anillo fino 664 px + icono de línea 350×350 plano, todo centrado en (540,960). Sin texto ni logo.
Iconos: redibujados desde cero con geometría en iconos_svg.py (trazo único de 10 px, caja 350). NO subir a Instagram: la doctora aprueba cada una."""
import os, sys, numpy as np
from PIL import Image, ImageDraw, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from iconos_svg import render_todos
MASCARAS = None
IND, NAVY, AZUL, CIAN, MENTA, LILA, BLANCO = '#09052C', '#1B1464', '#3640D7', '#00F6E3', '#B7FFF8', '#D2D2FC', '#FFFFFF'
W, H = 1080, 1920
def rgb(h): h = h.lstrip('#'); return np.array([int(h[i:i + 2], 16) for i in (0, 2, 4)], float)
def vgrad(a, b):
    t = np.linspace(0, 1, H)[:, None, None]; return np.broadcast_to(rgb(a) * (1 - t) + rgb(b) * t, (H, W, 3)).copy()
def glow(base, col, cx, cy, r, alpha):
    y, x = np.mgrid[0:H, 0:W]; d = np.sqrt((x - cx) ** 2 + (y - cy) ** 2) / r; a = (np.clip(1 - d, 0, 1) ** 2 * alpha)[..., None]
    return base * (1 - a) + rgb(col) * a
def fondo(k):
    if k == 'programa': return glow(vgrad(IND, NAVY), AZUL, W, H, 1500, .95)
    if k == 'mitos': return glow(vgrad(IND, NAVY), AZUL, 1000, 140, 900, .55)
    if k == 'inscribete': return glow(vgrad(NAVY, IND), AZUL, 80, 140, 900, .55)
    if k == 'eventos': return vgrad('#F3FFFE', MENTA)
    if k == 'docentes': return glow(vgrad(NAVY, '#120D4A'), CIAN, 0, H, 1100, .30)
    if k == 'herramientas': return vgrad(LILA, '#F4F4FF')
def pieza(k, icono, oscuro):
    im = Image.fromarray(fondo(k).clip(0, 255).astype(np.uint8)).convert('RGBA')
    col = (255, 255, 255) if oscuro else tuple(int(v) for v in rgb(NAVY))
    ss = 4; ring = Image.new('RGBA', (W * ss, H * ss), (0, 0, 0, 0)); d = ImageDraw.Draw(ring); r = 332 * ss
    d.ellipse((540 * ss - r, 960 * ss - r, 540 * ss + r, 960 * ss + r), outline=col + (int(255 * (.42 if oscuro else .30)),), width=3 * ss)
    im.alpha_composite(ring.resize((W, H), Image.LANCZOS))
    global MASCARAS
    if MASCARAS is None: MASCARAS = render_todos(350)
    m = MASCARAS[icono]; ic = Image.new('RGBA', m.size, col + (255,)); ic.putalpha(m)
    im.alpha_composite(ic, (540 - m.width // 2, 960 - m.height // 2)); return im.convert('RGB')
PIEZAS = [('eventos', 'live', False, '1-eventos'), ('docentes', 'docente', True, '2-docentes'), ('herramientas', 'calculadora', False, '3-herramientas'),
          ('programa', 'libros', True, '4-programa'), ('mitos', 'enlace-roto', True, '5-mitos'), ('inscribete', 'certificado', True, '6-inscribete')]
if __name__ == '__main__':
    out = []
    for k, ic, osc, nom in PIEZAS:
        im = pieza(k, ic, osc); im.save(f'{HERE}/out/destacada-{nom}.png'); out.append(im)
    P = Image.new('RGB', (6 * 240, 260), (20, 20, 30))
    for i, im in enumerate(out):
        c = im.crop((0, 420, 1080, 1500)).resize((220, 220), Image.LANCZOS); mk = Image.new('L', (220, 220), 0); ImageDraw.Draw(mk).ellipse((0, 0, 219, 219), fill=255)
        P.paste(c, (i * 240 + 10, 20), mk)
    P.save(f'{HERE}/out/vista-previa-circulos.png')
