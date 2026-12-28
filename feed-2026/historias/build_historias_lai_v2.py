"""Historias LAI 28-31 dic v2 (correcciones 28-dic): foto a sangre, logo en esquina, renglones juntos. Solo diseño; NO publicar."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_historias_lai as A
import build_historias_lai_30_31 as C
from build_historias_lai import *
from build_compendio import texto
FOT = '/home/user/lci-brand-system/plugins/lci-fotos/skills/lci-banco-fotos/fotos/'
GAP = 14
C.ref = lambda im, y, txt, dark=False: B.parrafo(im, (M, y), txt, hel('regular', 27), 'blanco' if dark else 'navy', ancho_max=CW, interlinea=1.3)
def titulo_t(im, x, y0, lineas, color, lh=1.08):
    y = y0
    for li, ln in enumerate(lineas):
        mx = max(s[1] for s in ln); fm = lat('bold', mx); cap, desc = L.baseline_metrics(fm)
        base = y + cap; cx = x
        for txt, tam, kind, est in ln:
            f = lat('bold', tam); col = color
            if kind == 'g':
                if est.get('barra'): L.barra(im, cx, base, txt.rstrip(), f, est['barra'], padx=est.get('padx', 18), radio=est.get('radio', 10)); col = est.get('texto', 'navy')
                else: col = est.get('texto', color)
            texto(im, (cx, base), txt, f, col, anclaje='ls'); cx += ancho_texto(txt, f)
        nxt = lineas[li + 1] if li + 1 < len(lineas) else []
        y = base + desc + GAP + (22 if any(sg[2] == 'g' and sg[3].get('barra') for sg in nxt) else 0)
    return y
A.titulo2 = titulo_t; C.titulo2 = titulo_t
sys.modules['build_historias_lai'].titulo2 = titulo_t
def foto(path, centro, flip=False, mono=False, escala=None):
    im = L.foto_cubrir(path, (W, H), centro=centro, escala=escala)
    if flip: im = im.transpose(Image.FLIP_LEFT_RIGHT)
    return B.mono_azul(im) if mono else im
def pie(im, y0, y1, a=248):
    B.velo(im, (0, y0, W, y1), 'indigo_hondo', desde=0, hasta=a); B.velo(im, (0, y1, W, H), 'indigo_hondo', desde=a, hasta=a)
# 28-1 · su foto a sangre
def s28_1():
    im = foto(FOT + 'dra-carolina/dra-de-pie-fondo.jpg', (0.0, 0.35), mono=True)
    pie(im, 820, 1130); L.aire_grano(im, 3); L.logo_tl(im, 'horizontal-blanco', 250)
    A.texto_hist(im, 1130, ['Enseño lo que'], ['practico.'], 'Nuevo en el feed: por qué fundé una escuela donde un médico puede preguntar «¿esto tiene ensayos en humanos?». Dra. Carolina Rodríguez.', True, 'cian', hpx=150); return im
def s28_2():
    im = A.clar(); A.texto_hist(im, 420, ['Te preguntan por un péptido.'], ['¿Qué buscas', 'primero?'], '¿La dosis o el ensayo? Respóndenos por mensaje.', False, '#2830B0', cpx=64, hpx=120); return im
def s28_3():
    im = A.osc(5); A.texto_hist(im, 420, ['Tu inscripción,'], ['hasta el 7', 'de enero.'], 'Formación en medicina peptídica. $1.620.000 virtual. $3.060.000 con práctica en Medellín. Solo para médicos titulados.', True, 'cian', hpx=130); return im
# 29-1 · la que le gusta; texto fuera de la hélice
def s29_1():
    im = foto(A.BK + 'k6bwnck6bwnck6bw.jpg', (1.0, 0.5), escala=1.3)
    B.velo(im, (0, 380, W, 560), 'indigo_hondo', desde=0, hasta=175); B.velo(im, (0, 560, W, 1060), 'indigo_hondo', desde=175, hasta=175); B.velo(im, (0, 1060, W, 1450), 'indigo_hondo', desde=175, hasta=0); L.aire_grano(im, 4); L.logo_tl(im, 'horizontal-blanco', 250)
    A.texto_hist(im, 520, ['Un mecanismo'], ['no es', 'un ensayo.'], 'Que una molécula tenga sentido biológico no prueba que funcione en tu paciente.', True, 'cian', hpx=130); return im
def s29_2():
    im = B.lienzo('story', 'blanco'); L.aire_grano(im, 2); L.logo_tl(im, 'horizontal-navy', 250)
    A.texto_hist(im, 470, ['¿Células, ratas'], ['o humanos?'], 'Es lo primero que se busca en el resumen, antes de leer la conclusión.', False, '#2830B0', hpx=130); return im
def s29_3():
    im = A.clar(); A.texto_hist(im, 470, ['12 libros'], ['y sus fichas', 'clínicas.'], 'Cómo actúa, qué se demostró y qué está aprobado, molécula por molécula. $184.000 COP o US$ 53, hasta el 7 de enero.', False, '#2830B0', hpx=130); return im
def s31_1():
    im = A.clar(); y = A.texto_hist(im, 520, ['Tres preguntas para'], ['leer un estudio.'], None, False, '#2830B0', barra='cian', hpx=130) if False else None
    y = titulo_t(im, M, 520, [[('Tres preguntas para', 84, 'n', {})], [('leer un estudio.', fit('leer un estudio.', 130, CW - 68), 'g', {'barra': 'cian', 'texto': 'indigo_hondo', 'radio': 60, 'padx': 34})]], 'navy')
    d = C.ImageDraw.Draw(im); y += 60
    for k, q in enumerate(['¿A quién estudiaron?', '¿Contra qué lo compararon?', '¿Qué midieron?']):
        yy = y + k * 190; d.rounded_rectangle((M, yy, M + CW, yy + 150), 75, fill=(255, 255, 255), outline=(54, 64, 215), width=3)
        d.ellipse((M + 22, yy + 22, M + 128, yy + 128), fill=(27, 20, 100)); f = lat('bold', 64); w = ancho_texto(str(k + 1), f)
        texto(im, (M + 75 - w / 2, yy + 75 + 22), str(k + 1), f, 'blanco', anclaje='ls')
        B.parrafo(im, (M + 160, yy + 44), q, hel('regular', 44), 'navy', ancho_max=CW - 190, interlinea=1.2)
    return im
ST = [('28-1', s28_1), ('28-2-PENDIENTE-foto', s28_2), ('28-3-PENDIENTE-foto', s28_3), ('29-1', s29_1), ('29-2-PENDIENTE-foto', s29_2), ('29-3-PENDIENTE-foto', s29_3),
      ('30-1-PENDIENTE-foto', C.s30_1), ('30-2', C.s30_2), ('30-3', C.s30_3), ('31-1', s31_1), ('31-2-PENDIENTE-foto', C.s31_2), ('31-3-PENDIENTE-foto', C.s31_3)]
if __name__ == '__main__':
    sel = sys.argv[1:]
    for n, f in ST:
        if sel and not any(n.startswith(s) for s in sel): continue
        B.guardar(f(), f'{A.OUT}/{n}-v2.png')
