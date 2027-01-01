"""LAI · arreglos del Encargo 4 (28-dic). Foto a sangre con COLOR (no casi B/N), sin bloque liso arriba, sin [n] ni palabra sola en el último renglón,
aire entre titular, párrafo y referencia, texto sobre zona limpia. Textos sin cambios. NO publicar ni programar."""
import sys, os, glob
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE + '/../academia-30-dic-metformina'); sys.path.insert(0, HERE + '/../academia-08-10-ene'); sys.path.insert(0, HERE + '/../compendio-con-fichas')
import numpy as np
from build_metformina_v3 import *          # B, L, W, H, M, CW, hel, lat, texto, Image, R1, R3, R4, v_dn, v_up, cu, rf, FB
from build_compendio import ancho_texto
from PIL import ImageFilter
P = open('/tmp/claude-0/s/972431650956/scratchpad/allp.txt').read().split('\n')
def src(i): return P[i]
SC = '/tmp/claude-0/s/972431650956/scratchpad/dr/'
OUTM = HERE + '/../academia-30-dic-metformina/out'; OUTA = HERE + '/../academia-08-10-ene/out'
def pic2(path, centro=(.5, .5), crop=None, viv=.62, flip=False, tri=False, escala=None, acad=False):
    """foto a sangre 1080x1440 con su color (mezcla con el tinte índigo de LAI); tri=True para fuentes en B/N (tritono índigo-azul-lila)"""
    img = Image.open(path).convert('RGB')
    if crop: w, h = img.size; img = img.crop((int(crop[0]*w), int(crop[1]*h), int(crop[2]*w), int(crop[3]*h)))
    r = escala or max(W / img.width, H / img.height); n = img.resize((round(img.width*r), round(img.height*r)), Image.LANCZOS)
    cx = max(0, min(n.width - W, round(centro[0]*n.width - W/2))); cy = max(0, min(n.height - H, round(centro[1]*n.height - H/2)))
    c = n.crop((cx, cy, cx + W, cy + H))
    if flip: c = c.transpose(Image.FLIP_LEFT_RIGHT)
    if acad: return B.tinte_academia(c)
    if tri: return B.tritono(c, sombra='#1B1464', medio='#6E78F0', luz='#F2F2FF')
    tint = B.tritono(c, sombra='#1B1464', medio='#3640D7', luz='#FFFFFF')
    return Image.blend(tint, c, viv)
def tit(im, x, y0, lineas, color, gap=16, extra=8):
    y = y0
    for li, ln in enumerate(lineas):
        mx = max(s[1] for s in ln); fm = lat('bold', mx); cap, desc = L.baseline_metrics(fm); base = y + cap; cx = x
        for txt, tam, kind, est in ln:
            f = lat('bold', tam); col = color
            if kind == 'g':
                if est.get('barra'): L.barra(im, cx, base, txt.rstrip(), f, est['barra'], padx=est.get('padx', 18), radio=est.get('radio', 10)); col = est.get('texto', 'navy')
                else: col = est.get('texto', color)
            texto(im, (cx, base), txt, f, col, anclaje='ls'); cx += ancho_texto(txt, f)
        nxt = lineas[li+1] if li+1 < len(lineas) else []
        y = base + desc + gap + (extra if any(sg[2] == 'g' for sg in nxt) else 0)
    return y
def par(im, y, txt, color, tam=40, aw=900, awmin=520, il=1.34, bold=False):
    """párrafo con el ancho que evita [n] o una palabra sola en el último renglón"""
    f = hel('bold' if bold else 'regular', tam); best = aw
    for a in range(aw, awmin, -10):
        ls = B._cortar(txt, f, a)
        if len(ls) >= 2 and len(ls[-1].split()) >= 2 and not ls[-1].strip().startswith('['): best = a; break
    return B.parrafo(im, (M, y), txt, f, color, ancho_max=best, interlinea=il)
def ref(im, y, txt, color, aw=CW): return B.parrafo(im, (M, y), txt, hel('regular', 27), color, ancho_max=aw, interlinea=1.28)
def vd(im, y0, y1, a=205, col='indigo_hondo'):       # degradado hacia abajo bajo el texto (nunca bloque sólido arriba)
    B.velo(im, (0, y0, W, y1), col, desde=0, hasta=a)
    if y1 < H: B.velo(im, (0, y1, W, H), col, desde=a, hasta=a)
def vu(im, y1, a=160, col='indigo_hondo'): B.velo(im, (0, 0, W, y1), col, desde=a, hasta=0)
def base(im, dark): L.aire_grano(im, 2); L.logo_tl(im, 'horizontal-blanco' if dark else 'horizontal-navy'); return im
# ───────── METFORMINA ─────────
def m2():     # claro: glóbulos rojos, columna de texto sobre el blanco de la foto
    im = pic2(src(137), (.5, .5), viv=.85); base(im, False)
    y = tit(im, M, 430, [[('78.241', 132, 'g', {'texto': '#2830B0'})]], 'navy')
    y = par(im, y - 14, 'personas con diabetes tipo 2. Con metformina sobrevivieron más que controles sin diabetes [1].', 'navy', 34, 380, 330, 1.3)
    ref(im, y + 28, R1, 'navy', 380); return im
def m3():     # oscuro: pastillas sobre pizarra (sin personas); columna de texto sobre la pizarra limpia
    im = pic2(src(128), (.5, .5), viv=.75); B.velo(im, (0, 0, W, H), 'indigo_hondo', desde=70, hasta=70); base(im, True)
    y = tit(im, M, 400, [[('1,32', 170, 'g', {'texto': 'cian'})]], 'blanco')
    y = par(im, y + 7, 'En Dinamarca pasó lo contrario: más mortalidad que sin diabetes (IRR ajustada; IC 95 %: 1,16 a 1,50) [3].', 'blanco', 34, 400, 330, 1.3)
    y = B.parrafo(im, (M, y + 12), 'Los dos son observacionales.', hel('bold', 34), 'menta', ancho_max=400, interlinea=1.3)
    ref(im, y + 26, R3, 'blanco', 400); return im
def m4():
    im = pic2(src(79), (.9, .0), viv=.75, flip=True, escala=max(W/Image.open(src(79)).width, H/Image.open(src(79)).height)*1.3); vu(im, 360, 125); vd(im, 760, 1000, 205); base(im, True)
    y = tit(im, M, 910, [[('12 semanas', 136, 'g', {'texto': 'cian'})]], 'blanco')
    y = par(im, y - 8, 'En mayores atenuó la mejoría del VO2 máx con ejercicio. Ensayo aleatorizado, 53 participantes [4].', 'blanco', 36, 880)
    ref(im, y + 22, R4, 'blanco'); return im
def m5():
    im = pic2(src(119), (.5, .5), viv=.9); vd(im, 860, 1060, 190); base(im, True)
    y = tit(im, M, 980, [[('Una hipótesis,', 92, 'n', {})], [('no una indicación.', 96, 'g', {'texto': 'cian'})]], 'blanco')
    par(im, y + 22, 'Falta un ensayo con desenlaces duros.', 'menta', 38, 900); return im
def m6():
    im = pic2(FB + 'nuevas-2026-10-25/Gemini_Generated_Image_uqi65euqi65euqi6.jpg', (.5, .5), viv=.8); vd(im, 560, 900, 205); base(im, False)
    y = tit(im, M, 790, [[('Así se lee,', 88, 'n', {})], [('molécula por molécula.', 80, 'g', {'texto': 'lila'})]], 'blanco', gap=10, extra=4)
    y = par(im, y + 24, 'Temario en el enlace del perfil.', 'menta', 36)
    y += 30
    for t in (R1, R3, R4): y = B.parrafo(im, (M, y), t, hel('regular', 27), 'blanco', ancho_max=CW, interlinea=1.25) + 14
    return im
def e7():
    im = pic2(src(97), (.5, .35), viv=.9); vd(im, 660, 900, 195); base(im, True)
    y = tit(im, M, 800, [[('Hoy es', 80, 'n', {})], [('el último día.', 124, 'g', {'barra': 'cian', 'texto': 'indigo_hondo'})]], 'blanco')
    y += 8
    for t in ('Curso virtual: $1.620.000', 'Con práctica en Medellín: $3.060.000', 'Compendio con fichas: $184.000'): y = B.parrafo(im, (M, y + 10), t, hel('regular', 36), 'blanco', ancho_max=CW, interlinea=1.3)
    par(im, y + 34, 'Pesos colombianos. Hasta las 11:59 p. m. Cursos solo para médicos titulados.', 'blanco', 27, CW, 560, 1.28); return im
# ───────── 8, 9, 10 ENE ─────────
def a1():
    im = pic2('/home/user/lai-brand-system/feed-2026/compendio-con-fichas/assets/medico-pensando.jpg', (.6, .5), viv=.7, acad=True); vd(im, 760, 1010, 205); base(im, True)
    tit(im, M, 960, [[('Mejoró el examen.', 84, 'n', {})], [('¿Y el paciente?', 124, 'g', {'texto': 'cian'})]], 'blanco'); return im
def a2():
    _i29 = Image.open(src(29)); im = pic2(src(29), (1.0, .5), viv=.85, flip=True, acad=True, escala=max(W/_i29.width, H/_i29.height)*1.4); vd(im, 700, 960, 205); base(im, True)
    y = tit(im, M, 880, [[('La idea', 84, 'n', {})], [('sonaba bien.', 140, 'g', {'texto': 'cian'})]], 'blanco', gap=-2)
    par(im, y + 9, 'Después de un infarto, suprimir las extrasístoles debía evitar muertes súbitas. Encainida y flecainida las suprimían.', 'blanco', 38, 850); return im
def a3():
    im = pic2(FB + 'nuevas-2026-10-25/Gemini_Generated_Image_f80r88f80r88f80r.jpg', (.5, .5), viv=.85, acad=True); vu(im, 640, 205); base(im, True)
    f1, f2 = lat('bold', 190), lat('regular', 60); gap = 26; y0 = 534
    w1, w2 = ancho_texto('63', f1), ancho_texto('frente a', f2); x = M
    texto(im, (x, y0), '63', f1, 'cian', anclaje='ls'); x += w1 + gap; texto(im, (x, y0), 'frente a', f2, 'blanco', anclaje='ls'); x += w2 + gap; texto(im, (x, y0), '26', f1, 'cian', anclaje='ls')
    y = par(im, y0 + 32, 'Muertes con el fármaco y con placebo, entre 1.498 pacientes seguidos 10 meses en promedio [1].', 'blanco', 36, 880)
    ref(im, y + 24, 'Echt DS, et al. N Engl J Med. 1991;324(12):781-8. doi:10.1056/NEJM199103213241201'.join(['[1] ', '']), 'blanco', 430); return im
def a4():
    im = pic2(src(74), (.5, .5), viv=.8, flip=True, acad=True); vu(im, 440, 200); vd(im, 800, 1040, 205); base(im, True)
    y = tit(im, M, 960, [[('Un desenlace subrogado', 60, 'n', {})], [('no es el desenlace.', 96, 'g', {'barra': 'cian', 'texto': 'indigo_hondo'})]], 'blanco', gap=29)
    par(im, y + 3, 'Antes de formular, pregunta qué midió el estudio: un marcador o lo que le importa a tu paciente.', 'blanco', 36, 880); return im
def b1():
    im = pic2(SC + 'sala.jpg', (.78, .5), viv=.8); vu(im, 520, 130); vd(im, 780, 1030, 205); base(im, True)
    y = tit(im, M, 960, [[('27 y 28 de febrero.', 72, 'n', {})], [('Medellín.', 140, 'g', {'texto': 'cian'})]], 'blanco')
    par(im, y + 24, 'Práctica Clínica Intensiva.', 'menta', 42); return im
def b2():
    g = Image.open(SC + 'grupo.jpg'); r = max(W / g.width, H / g.height) * 1.55          # encuadre cerrado en las personas: la pantalla queda fuera
    im = pic2(SC + 'grupo.jpg', (.35, .80), viv=.8, escala=r); vu(im, 520, 215); vd(im, 780, 1030, 205); base(im, True)
    y = tit(im, M, 940, [[('Dos días.', 72, 'n', {})], [('Doce médicos.', 122, 'g', {'barra': 'cian', 'texto': 'indigo_hondo'})]], 'blanco')
    par(im, y + 26, '16 horas presenciales para quienes ya hicieron el programa.', 'blanco', 38, 880); return im
def b3():
    im = pic2(SC + 'manos.jpg', (.5, .5), viv=.8); vu(im, 900, 255); base(im, True)
    y = tit(im, M, 400, [[('Trae', 84, 'n', {})], [('tu caso difícil.', 124, 'g', {'texto': 'cian'})]], 'blanco')
    par(im, y + 24, 'Reserva en el enlace del perfil.', 'menta', 42); return im
def c1():
    im = pic2(src(127), (.5, 1.0), tri=True); vd(im, 800, 1050, 215); base(im, False)
    y = tit(im, M, 1000, [[('¿Qué molécula quieres que', 60, 'n', {})], [('leamos en enero?', 104, 'g', {'texto': 'cian'})]], 'blanco')
    par(im, y + 26, 'Escríbela en los comentarios.', 'menta', 42); return im
if __name__ == '__main__':
    sel = sys.argv[1:]
    for n, f, o in (('02-v4', m2, OUTM), ('03-v4', m3, OUTM), ('04-v4', m4, OUTM), ('05-v4', m5, OUTM), ('06-v4', m6, OUTM), ('07ene-v4', e7, OUTM),
                    ('A8-1', a1, OUTA), ('A8-2', a2, OUTA), ('A8-3', a3, OUTA), ('A8-4', a4, OUTA), ('A9-1', b1, OUTA), ('A9-2', b2, OUTA), ('A9-3', b3, OUTA), ('A10-1', c1, OUTA)):
        if sel and not any(n.startswith(s) for s in sel): continue
        B.guardar(f(), f'{o}/{n}.png')
