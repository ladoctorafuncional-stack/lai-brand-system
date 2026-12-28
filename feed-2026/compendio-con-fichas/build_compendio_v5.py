"""Compendio con fichas · correcciones v5 (28-dic): renglones juntos, título lejos del logo, «no» dentro de la frase. L4 y L6 no se tocan. NO publicar."""
import sys; sys.argv = sys.argv[:1] + ['99']   # evita que el __main__ del original reconstruya todo
import build_compendio as C
from build_compendio import *
GAP = 14
def tt(im, x, y0, lineas, color):
    y = y0
    for li, ln in enumerate(lineas):
        mx = max(s[1] for s in ln); fm = lat('bold', mx); cap, desc = L.baseline_metrics(fm)
        base = y + cap; cx = x
        for txt, tam, kind, est in ln:
            f = lat('bold', tam); col = color
            if kind == 'g':
                if est.get('barra'): cx += est.get('padx', 18); L.barra(im, cx, base, txt.rstrip(), f, est['barra'], padx=est.get('padx', 18), radio=est.get('radio', 10), aire=est.get('aire', 17)); col = est.get('texto', 'navy')
                else: col = est.get('texto', color)
            texto(im, (cx, base), txt, f, col, anclaje='ls'); cx += ancho_texto(txt, f) + (est.get('padx', 0) if est.get('barra') else 0)
        y = base + desc + GAP
    return y
def l1():
    im = B.lienzo('c1440', 'indigo_hondo'); im.paste(foto_mono(HERE + '/assets/medico-pensando.jpg', (0.47, 0.5)), (0, 0))
    B.velo(im, (0, 0, W, 520), 'indigo_hondo', desde=235, hasta=0); B.velo(im, (0, 440, W, H), 'indigo_hondo', desde=0, hasta=255)
    L.aire_grano(im); L.logo_tl(im); capsula(im, M, 770, 'PARA MÉDICOS')
    y = tt(im, M, 880, [[('¿Eso se probó', 84, 'n', {})], [('en humanos?', 128, 'g', {'texto': 'cian'})]], 'blanco')
    y = B.parrafo(im, (M, y + 32), 'Tu paciente te lo va a preguntar.', hel('regular', 34), 'blanco', ancho_max=CW)
    texto(im, (M, y + 2), 'Responde con la cita.', hel('bold', 38), 'menta'); return im
def l2():
    im = B.lienzo('c1440', 'gris_fondo'); im.paste(B.degradado((W, H), 'malla_clara'), (0, 0)); L.aire_grano(im, 3); L.logo_tl(im, 'horizontal-navy')
    y = tt(im, M, 500, [[('Una dosis no es', 84, 'n', {})], [('una respuesta.', 124, 'g', {'texto': '#2830B0'})]], 'navy')
    esc = B.elemento('escudo-linea', 'navy', alto=700); esc.putalpha(esc.getchannel('A').point(lambda v: int(v * .07)))
    cap = Image.new('RGBA', im.size, (0, 0, 0, 0)); cap.alpha_composite(esc, (W - esc.width + 120, 700)); im.paste(Image.alpha_composite(im.convert('RGBA'), cap).convert('RGB'), (0, 0))
    f, fb = hel('regular', 44), hel('bold', 44)
    B.diamante(im, M + 14, y + 66, 14, 'azul_electrico')
    tr = [('Para decidir necesitas saber ', f, 'navy'), ('qué hace,', fb, 'azul'), (' ', f, 'navy'), ('qué se demostró', fb, 'azul'), (' y ', f, 'navy'), ('qué está aprobado.', fb, 'azul')]
    B.rico(im, (M + 56, y + 36), tr, ancho_max=CW - 56, interlinea=1.42); return im
def l3():
    im = B.lienzo('c1440', 'indigo_hondo'); im.paste(B.degradado((W, H), 'malla_profunda'), (0, 0))
    B.patron_lai(im, 'blanco', 14, semilla=4); B.velo(im, (0, 0, W, 560), 'indigo_hondo', desde=120, hasta=0)
    B.velo(im, (0, 560, W, H), 'indigo_hondo', desde=0, hasta=215); L.aire_grano(im, 4); L.logo_tl(im)
    y = tt(im, M, 450, [[('Tres preguntas', 88, 'n', {})], [('por molécula.', 112, 'g', {'texto': 'blanco'})]], 'blanco')
    items = [('Mecanismo:', 'cómo actúa.'), ('Evidencia:', 'en humanos, en animales o solo en células.'), ('Regulación:', 'qué dicen FDA, EMA e INVIMA.')]
    yy = y + 70; px = M + 18; P = 200; d = B.draw(im)
    d.line([(px, yy + 30), (px, yy + 2 * P + 30)], fill=B.rgb('cian', 200), width=3)
    for i, (a, b) in enumerate(items):
        cy = yy + i * P; B.circulo_numero(im, px, cy + 30, 30, i + 1, relleno='azul', color='blanco')
        texto(im, (px + 64, cy), a, lat('bold', 56), 'menta'); B.parrafo(im, (px + 64, cy + 76), b, hel('regular', 40), 'blanco', ancho_max=W - M - (px + 64), interlinea=1.3)
    print('l3 fin', yy + 2 * P + 76 + 90); return im
def l5():
    im = B.lienzo('c1440', 'gris_fondo'); im.paste(B.degradado((W, H), 'editorial_claro'), (0, 0)); L.aire_grano(im, 3); L.logo_tl(im, 'horizontal-navy')
    y = tt(im, M, 400, [[('Lo que ', 88, 'n', {}), ('no', 88, 'g', {'barra': 'lila', 'texto': 'navy', 'radio': 60, 'padx': 26, 'aire': 18})], [('incluye.', 88, 'n', {})]], 'navy')
    B.diamante(im, M + 14, y + 60, 14, 'azul_electrico')
    y2 = B.parrafo(im, (M + 56, y + 28), 'Clases, práctica ni certificado: eso es la Formación.', hel('bold', 46), 'navy', ancho_max=CW - 56, interlinea=1.35)
    cy0 = y2 + 70; txt = 'Si te inscribes hasta el 30 de enero, lo que pagaste se te abona.'
    f = hel('regular', 40); n = len(B._cortar(txt, f, CW - 112)); ch = n * round(40 * 1.35) + 112
    B.caja(im, (M, cy0, W - M, cy0 + ch), 22, relleno='blanco', borde='lila', grosor=2, sombra=12)
    B.parrafo(im, (M + 56, cy0 + 56), txt, f, 'navy', ancho_max=CW - 112, interlinea=1.35); return im
if __name__ == '__main__':
    for i, f in [(1, l1), (2, l2), (3, l3), (5, l5)]: B.guardar(f(), f'{OUT}/{i:02d}-v5.png')
