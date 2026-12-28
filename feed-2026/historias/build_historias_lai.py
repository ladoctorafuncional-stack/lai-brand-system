"""Historias LAI 1080x1920 · 28 dic a 3 ene. Solo diseño; NO publicar. Sin foto disponible → archivo *-PENDIENTE-foto.png."""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); R0 = HERE + '/../'
sys.path.insert(0, R0 + 'compendio-con-fichas'); sys.path.insert(0, R0 + 'academia-30-dic-metformina')
import build_metformina as MF
from build_compendio import titulo2, capsula, B, L, M, CW, hel, lat, texto, ancho_texto, Image
from PIL import ImageFilter
import numpy as np
W, H = 1080, 1920; OUT = HERE + '/2026-12-28_a_01-03'; os.makedirs(OUT, exist_ok=True)
BK = '/home/user/lci-brand-system/plugins/lci-fotos/skills/lci-banco-fotos/fotos/nuevas-2026-10-25/Gemini_Generated_Image_'
def clar():
    im = B.lienzo('story', 'gris_fondo'); im.paste(B.degradado((W, H), 'malla_clara'), (0, 0)); L.aire_grano(im, 3); L.logo_tl(im, 'horizontal-navy', 250); return im
def osc(sem=3):
    im = B.lienzo('story', 'indigo_hondo'); im.paste(B.degradado((W, H), 'malla_profunda'), (0, 0)); B.patron_lai(im, 'blanco', 12, semilla=sem); L.aire_grano(im, 4); L.logo_tl(im, 'horizontal-blanco', 250); return im
def fit(txt, cap, maxw=CW):
    s = cap
    while ancho_texto(txt, lat('bold', s)) > maxw and s > 40: s -= 2
    return s
def texto_hist(im, y0, conn, hook, body, dark, hcol, barra=None, cpx=84, hpx=130):
    col = 'blanco' if dark else 'navy'
    lines = [[(c, cpx, 'n', {})] for c in conn]
    hs = min(fit(h, hpx) for h in hook)
    for i, h in enumerate(hook):
        est = {'texto': hcol}
        if barra and i == len(hook) - 1: est = {'barra': barra, 'texto': 'indigo_hondo'}
        lines.append([(h, hs, 'g', est)])
    y = titulo2(im, M, y0, lines, col)
    if body: y = B.parrafo(im, (M, y + 22), body, hel('regular', 42), col, ancho_max=CW, interlinea=1.34)
    return y
def thumb(im, path, tw, cy, ang=-5):
    th = Image.open(path).convert('RGBA'); th = th.resize((tw, round(th.height*tw/th.width)), Image.LANCZOS)
    sh = Image.new('RGBA', (th.width+160, th.height+160), (0, 0, 0, 0)); sh.paste((20, 20, 70, 120), (80, 100, th.width+80, th.height+100)); sh = sh.filter(ImageFilter.GaussianBlur(34))
    sh.alpha_composite(th, (80, 80)); sh = sh.rotate(ang, expand=True, resample=Image.BICUBIC)
    base = im.convert('RGBA'); base.alpha_composite(sh, ((W-sh.width)//2, cy-sh.height//2)); im.paste(base.convert('RGB'))
def s28_1():
    im = clar(); texto_hist(im, 440, ['Enseño lo que'], ['practico.'], 'Nuevo en el feed: por qué fundé una escuela donde un médico puede preguntar «¿esto tiene ensayos en humanos?». Dra. Carolina Rodríguez.', False, '#2830B0', hpx=150)
    thumb(im, R0 + 'ensenio-lo-que-practico/01.png', 500, 1390); return im
def s28_2():
    im = clar(); texto_hist(im, 1000, ['Te preguntan por un péptido.'], ['¿Qué buscas', 'primero?'], '¿La dosis o el ensayo? Respóndenos por mensaje.', False, '#2830B0', cpx=64, hpx=120); return im
def s28_3():
    im = osc(5); texto_hist(im, 960, ['Tu inscripción,'], ['hasta el 7', 'de enero.'], 'Formación en medicina peptídica. $1.620.000 virtual. $3.060.000 con práctica en Medellín. Solo para médicos titulados.', True, 'cian', hpx=130); return im
def s29_1():
    im = B.lienzo('story', 'indigo_hondo'); im.paste(L.foto_cubrir(BK + 'k6bwnck6bwnck6bw.jpg', (W, H), centro=(0.5, 0.45)).transpose(Image.FLIP_LEFT_RIGHT), (0, 0))
    B.velo(im, (0, 0, W, 520), 'indigo_hondo', desde=200, hasta=0); B.velo(im, (0, 880, W, H), 'indigo_hondo', desde=0, hasta=248); L.aire_grano(im, 4); L.logo_tl(im, 'horizontal-blanco', 250)
    texto_hist(im, 1050, ['Un mecanismo'], ['no es', 'un ensayo.'], 'Que una molécula tenga sentido biológico no prueba que funcione en tu paciente.', True, 'cian', hpx=130); return im
def s29_2():
    im = B.lienzo('story', 'blanco'); L.aire_grano(im, 2); L.logo_tl(im, 'horizontal-navy', 250)
    texto_hist(im, 1000, ['¿Células, ratas'], ['o humanos?'], 'Es lo primero que se busca en el resumen, antes de leer la conclusión.', False, '#2830B0', hpx=130); return im
def s29_3():
    im = clar(); texto_hist(im, 390, ['12 libros'], ['y sus fichas', 'clínicas.'], 'Cómo actúa, qué se demostró y qué está aprobado, molécula por molécula. $184.000 COP o US$ 53, hasta el 7 de enero.', False, '#2830B0', hpx=130)
    thumb(im, R0 + 'compendio-con-fichas/assets/libro-modulo-1.jpg', 400, 1420, -4); return im
ST = [('28-1', s28_1), ('28-2-PENDIENTE-foto', s28_2), ('28-3-PENDIENTE-foto', s28_3), ('29-1', s29_1), ('29-2-PENDIENTE-foto', s29_2), ('29-3', s29_3)]
if __name__ == '__main__':
    for n, f in ST: B.guardar(f(), f'{OUT}/{n}.png')
    S = Image.new('RGB', (6 * 364, 648), (30, 30, 30))
    for k, (n, f) in enumerate(ST): S.paste(Image.open(f'{OUT}/{n}.png').resize((360, 640)), (k * 364, 0))
    S.save('/tmp/claude-0/s/972431650956/scratchpad/lai_h.jpg', quality=88)
