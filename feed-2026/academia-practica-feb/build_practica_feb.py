# -*- coding: utf-8 -*-
"""LAI · Anuncio de la Práctica Clínica Intensiva (27-28 feb 2027, Medellín). Carrusel 1080×1440 (5 láminas) + 4 historias 1080×1920.
Textos exactos del encargo (no se reescribe nada). NO publicar ni programar. Un solo resaltado: lámina 1 del carrusel.
Foto a sangre con el tratamiento de marca (tinte_academia, solo color), texto directo sobre un velo índigo bajo el bloque, sin recuadros.
Espaciado (CORRECCIONES §16): renglones del título 17 px de tinta · último renglón → párrafo 36 · entre renglones de párrafo ≈14 · línea → barra 17.
Uso:  FEB_SRC=<carpeta con c1_raw.jpg … h4_raw.jpg> python3 build_practica_feb.py c1   (una pieza por proceso: el registro del auditor es por proceso)."""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE + '/../compendio-con-fichas')
from build_compendio import B, L, texto, ancho_texto, lat, hel, Image
SRC = os.environ.get('FEB_SRC', '/tmp/claude-0/s/972431650956/scratchpad/feb')
OUT = os.environ.get('FEB_OUT', HERE + '/out'); os.makedirs(OUT, exist_ok=True)
M = 108; CW = 864
VEIL, TOP = 165, 140   # fotos nuevas, más claras: velo solo donde lo pide la lectura
REF = '[1] Wheeler DW, et al. J R Soc Med. 2004;97(8):380-3. doi:10.1177/014107680409700805'

def cubrir(path, size, centro=(.5, .5), escala=None):
    img = Image.open(path).convert('RGB'); w, h = size; r = escala or max(w / img.width, h / img.height)
    n = img.resize((round(img.width * r), round(img.height * r)), Image.LANCZOS)
    cx = max(0, min(n.width - w, round(centro[0] * n.width - w / 2))); cy = max(0, min(n.height - h, round(centro[1] * n.height - h / 2)))
    return n.crop((cx, cy, cx + w, cy + h))

def fit(txt, peso, maxw, smax, smin=40):
    s = smax
    while s > smin and ancho_texto(txt, lat(peso, s)) > maxw: s -= 2
    return s

def wrap_runs(runs, fnt_for, maxw):
    """runs=[(texto, peso, color)] → líneas [[(palabra, peso, color)…]] con ajuste por palabra"""
    words = [(w, p, c) for t, p, c in runs for w in t.split(' ') if w]; lines = [[]]; x = 0
    for w, p, c in words:
        f = fnt_for(p); ww = ancho_texto(w, f); sp = ancho_texto(' ', f)
        if lines[-1] and x + sp + ww > maxw: lines.append([]); x = 0
        x += (sp if lines[-1] else 0) + ww; lines[-1].append((w, p, c))
    return lines

def parrafo_runs(runs, fnt_for, maxw, min_w=480):
    """busca el ancho que evita palabra sola o «[n]» en el último renglón"""
    best = None
    for a in range(int(maxw), min_w, -8):
        ls = wrap_runs(runs, fnt_for, a)
        last = ' '.join(w for w, _, _ in ls[-1])
        if len(ls) == 1 or (len(ls[-1]) >= 2 and not last.startswith('[') and len(last) >= 14): best = (ls, a); break
    return best or (wrap_runs(runs, fnt_for, maxw), maxw)

class Bloque:
    """Compone el texto de una pieza como una lista de renglones con su y; mide, ancla el bloque por abajo y dibuja."""
    def __init__(s): s.items = []
    def titulo(s, txt, tam, color, gancho=False, barra=None, gap=17, antes=None, alto=False, gb=12):
        s.items.append(dict(k='t', txt=txt, tam=tam, color=color, barra=barra, gap=gap, antes=antes, alto=alto, gb=gb)); return s
    def par(s, runs, tam, color='blanco', maxw=CW, antes=36, lead=1.33, peso='regular'):
        if isinstance(runs, str): runs = [(runs, peso, color)]
        s.items.append(dict(k='p', runs=runs, tam=tam, maxw=maxw, antes=antes, lead=lead)); return s
    def layout(s):
        """posiciona por TINTA real de cada renglón (getbbox del texto), no por métricas de la fuente"""
        prev_bot = None; prev = None
        for it in s.items:
            if it['k'] == 't':
                f = lat('bold', it['tam']); bb = f.getbbox(it['txt'], anchor='ls'); top, bot = (min(bb[1], f.getbbox('Hl', anchor='ls')[1]) if it.get('alto') else bb[1]), max(bb[3], 0); aire = 17 if it['barra'] else 0   # el aire se mide hasta la altura de una letra ALTA (no de la «o»)
                if prev is None: base = -top + aire
                else:
                    pb = prev['bot_x']                       # borde inferior (tinta o barra) del elemento anterior
                    if prev['k'] == 't': gap = it['gap'] if not (prev['aire'] and aire) else it.get('gb', 12)
                    else: gap = it['antes']
                    base = pb + gap + aire - top
                it.update(base=base, aire=aire, bot_x=base + bot + aire); prev = it
            else:
                fnt = lambda p, t=it['tam']: hel('bold' if p == 'bold' else 'regular', t)
                ls, a = parrafo_runs(it['runs'], fnt, it['maxw']); lead = round(it['tam'] * it['lead']); f = hel('regular', it['tam'])
                first = ' '.join(w for w, _, _ in ls[0]); bbf = f.getbbox(first, anchor='ls'); last = ' '.join(w for w, _, _ in ls[-1]); bbl = f.getbbox(last, anchor='ls')
                b0 = (prev['bot_x'] + it['antes'] - bbf[1]) if prev is not None else -bbf[1]
                bases = [b0 + i * lead for i in range(len(ls))]
                it.update(lines=ls, bases=bases, aire=0, maxw_ok=a, bot_x=bases[-1] + max(bbl[3], 0)); prev = it
        s.h = round(prev['bot_x']); return s.h
    def dibujar(s, im, x, y0):
        for it in s.items:
            if it['k'] == 't':
                f = lat('bold', it['tam']); base = y0 + it['base']; col = it['color']
                if it['barra']: L.barra(im, x, base, it['txt'], f, it['barra'], padx=18, aire=17, radio=10); col = it['color']
                texto(im, (x, base), it['txt'], f, col, anclaje='ls')
            else:
                for ln, b in zip(it['lines'], it['bases']):
                    cx = x
                    for w, p, c in ln:
                        f = hel('bold' if p == 'bold' else 'regular', it['tam']); texto(im, (cx, y0 + b), w, f, c, anclaje='ls'); cx += ancho_texto(w + ' ', f)
        return im

def veil(im, y0, y1, a=220, col='indigo_hondo'):
    W, H = im.size; B.velo(im, (0, max(0, y0), W, y1), col, desde=0, hasta=a)
    if y1 < H: B.velo(im, (0, y1, W, H), col, desde=a, hasta=a)

def aclarar(img, g=1.75):
    """salida = 1 - (1 - entrada)^g  (0–1): solo luz, sin retocar caras"""
    import numpy as np
    a = np.asarray(img.convert('RGB')).astype(float) / 255
    return Image.fromarray((np.clip(1 - (1 - a) ** g, 0, 1) * 255 + .5).astype(np.uint8))

def velo_suave(im, sv):
    """velo índigo largo y suave: opacidad 0,68 arriba → 0,22 entre y0 e y1 y de ahí se apaga sin corte; opcional aligerado en x (x0→x1 hasta fx)"""
    import numpy as np
    W, H = im.size; y0, y1 = sv['y']; a_top, a_bot = sv['alfa']
    y = np.arange(H, dtype=float)
    t = np.clip((y - y0) / (y1 - y0), 0, 1); al = a_top + (a_bot - a_top) * (t * t * (3 - 2 * t))
    L2 = (y1 - y0) * 1.1; u = np.clip((y - y1) / L2, 0, 1); al = np.where(y > y1, a_bot * (1 - u * u * (3 - 2 * u)), al)
    A = np.repeat(al[:, None], W, 1)
    if sv.get('x'):
        x0, x1, fx = sv['x']; xs = np.arange(W, dtype=float); tx = np.clip((xs - x0) / (x1 - x0), 0, 1); mult = 1 - (1 - fx) * (tx * tx * (3 - 2 * tx)); A = A * mult[None, :]
    base = np.asarray(im.convert('RGB')).astype(float); col = np.array(B.rgb('indigo_hondo')[:3], float)
    out = base * (1 - A[..., None]) + col * A[..., None]
    im.paste(Image.fromarray(out.clip(0, 255).astype(np.uint8)), (0, 0))

def pieza(tipo, foto, centro, bloque, y_fin, logo_y, veil_a=190, top_a=200, escala=None, claro=False, flat=None, suave=None):
    W, H = (1080, 1440) if tipo == 'c' else (1080, 1920)
    im = B.lienzo('c1440' if tipo == 'c' else 'story', 'indigo_hondo')
    ph = cubrir(foto, (W, H), centro, escala); ph = B.tinte_academia(ph)
    if suave: ph = aclarar(ph, suave['gamma'])
    im.paste(ph, (0, 0))
    h = bloque.layout(); y0 = y_fin - h
    veil(im, y0 - 300, y0 + 40, veil_a); velo_suave(im, suave) if suave else (B.velo(im, (0, 0, W, flat[0]), 'indigo_hondo', desde=flat[1], hasta=flat[1]), B.velo(im, (0, flat[0], W, flat[0] + 130), 'indigo_hondo', desde=flat[1], hasta=0)) if flat else (B.velo(im, (0, 0, W, logo_y + 150), 'indigo_hondo', desde=top_a, hasta=top_a), B.velo(im, (0, logo_y + 150, W, logo_y + 460), 'indigo_hondo', desde=top_a, hasta=0))   # flat = velo índigo parejo arriba (pantalla tapada)
    L.aire_grano(im, 2); L.logo_tl(im, 'horizontal-blanco', logo_y); bloque.dibujar(im, M, y0)
    return im, y0, h

def titulo_par(lead, hook, smax_h, smax_l, leadlines=None):
    """tamaños: el gancho es lo más grande; el renglón de apoyo ≈ 0.78 × gancho, ambos ajustados a 864 px sin partirse"""
    sh = min(fit(hook, 'bold', CW, smax_h) if isinstance(hook, str) else fit(max(hook, key=len), 'bold', CW, smax_h), smax_h)
    ls = min(min(fit(l, 'bold', CW, smax_l) for l in (leadlines or [lead])), round(sh * .8)); return sh, ls

# ───────── CARRUSEL 1080×1440 (logo desde y=180; texto dentro de 180–1260) ─────────
def carrusel(n):
    """v5 (1-ene-2027): febrero agotado, grupos de máximo 8. 1 NUEVA (SOLD OUT) · 2 = antigua 1 sin cápsula cian · 3 = antigua 2 · 4 y 5 NUEVAS."""
    FY = 1260; LY = 180; CY = 'cian'
    if n == 1:
        b = Bloque(); hs = fit('SOLD OUT.', 'bold', CW - 36, 230); ls = min(fit('Práctica de febrero:', 'bold', CW, 100), round(hs * .8))
        b.titulo('Práctica de febrero:', ls, 'blanco'); b.titulo('SOLD OUT.', hs, 'navy', barra='cian', antes=44, gap=17)
        b.par('Próximas fechas: 10 y 11 de abril. Medellín.', 40, 'blanco')
        return pieza('c', SRC + '/c3_raw.jpg', (0, 0), b, FY, LY, escala=1080 / 2481 * 1.3, veil_a=185, suave=dict(gamma=1.75, y=(180, 480), alfa=(.68, .22)))
    if n == 2:
        b = Bloque(); ls = fit('un volumen de atropina.', 'bold', CW, 72); hs = fit('1 de cada 3', 'bold', CW - 36, 150)
        b.titulo('2.974 médicos calcularon', ls, 'blanco'); b.titulo('un volumen de atropina.', ls, 'blanco')
        b.titulo('1 de cada 3', hs, CY, antes=44, gap=17); b.titulo('no acertó.', hs, CY, antes=44, gap=17)
        b.par([('Encuesta en línea, Reino Unido [1].', 'bold', 'menta')], 38, antes=36)
        b.par(REF, 27, 'blanco', antes=22, lead=1.28)
        return pieza('c', SRC + '/c1_raw.jpg', (.5, .55), b, FY, LY, veil_a=195)
    if n == 3:
        b = Bloque(); hs = fit('haberlo hecho.', 'bold', CW, 130); ls = min(fit('Saberlo no es', 'bold', CW, 100), round(hs * .8))
        b.titulo('Saberlo no es', ls, 'blanco'); b.titulo('haberlo hecho.', hs, CY)
        b.par('La fórmula se estudia. El cálculo, frente al paciente, se entrena.', 40, 'blanco')
        return pieza('c', SRC + '/c2_raw.jpg', (.52, .5), b, FY, LY, veil_a=190)
    if n == 4:
        b = Bloque(); hs = fit('por grupo.', 'bold', CW, 170); ls = min(fit('Máximo 8 médicos', 'bold', CW, 100), round(hs * .8))
        b.titulo('Máximo 8 médicos', ls, 'blanco'); b.titulo('por grupo.', hs, CY, alto=True)
        b.par('Dos días. 16 horas. El 70 % del tiempo trabajas tú.', 40, 'blanco', lead=1.22)
        return pieza('c', SRC + '/c4_raw.jpg', (.5, .55), b, FY, LY, veil_a=150, suave=dict(gamma=1.75, y=(200, 640), alfa=(.68, .22), x=(300, 1000, .4)))
    if n == 5:
        b = Bloque(); hs = fit('10 y 11 de abril.', 'bold', CW, 150); ls = min(fit('El próximo grupo:', 'bold', CW, 100), round(hs * .8))
        b.titulo('El próximo grupo:', ls, 'blanco'); b.titulo('10 y 11 de abril.', hs, CY, alto=True)
        b.par('Curso virtual con práctica: $3.060.000 hasta el 7 de enero. Desde el 8, $4.500.000. Enlace en el perfil.', 38, 'blanco')
        b.par('Solo para médicos titulados. No incluye tiquetes ni alojamiento.', 30, 'blanco', antes=32)
        return pieza('c', SRC + '/c5_raw.jpg', (.5, 1.0), b, FY, LY, escala=.75 * 1.18, veil_a=165, top_a=140)

# ───────── HISTORIAS 1080×1920 (logo desde y=250; bloque anclado a y=1500; franja 1530–1670 libre para el sticker) ─────────
def historia(n):
    FY = 1500; LY = 250; CY = 'cian'
    if n == 1:
        b = Bloque(); hs = fit('¿calculas sin dudar?', 'bold', CW, 150); ls = min(fit('Con el vial en la mano,', 'bold', CW, 110), round(hs * .8))
        b.titulo('Con el vial en la mano,', ls, 'blanco'); b.titulo('¿calculas sin dudar?', hs, CY)
        b.par('De 2.974 médicos, uno de cada tres no acertó un volumen de atropina [1].', 38, 'blanco', lead=1.3)
        b.par(REF, 27, 'blanco', antes=30, lead=1.28)
        return pieza('h', SRC + '/h1_raw.jpg', (.5, .55), b, FY, LY, veil_a=150, top_a=120)
    if n == 2:
        b = Bloque(); hs = fit('SOLD OUT.', 'bold', CW - 36, 230); ls = min(fit('Práctica de febrero:', 'bold', CW, 110), round(hs * .8))
        b.titulo('Práctica de febrero:', ls, 'blanco'); b.titulo('SOLD OUT.', hs, 'navy', barra='cian', antes=44, gap=17)
        b.par('Próximas fechas: 10 y 11 de abril. Medellín.', 44, 'blanco')
        return pieza('h', SRC + '/h2_raw.jpg', (.5, 0.0), b, FY, LY, escala=1080 / 1140 * 1.2, veil_a=VEIL, top_a=TOP)
    if n == 3:
        b = Bloque(); hs = fit('por grupo.', 'bold', CW, 190); ls = min(fit('Máximo 8 médicos', 'bold', CW, 110), round(hs * .8))
        b.titulo('Máximo 8 médicos', ls, 'blanco'); b.titulo('por grupo.', hs, CY, alto=True)
        b.par('El 70 % del tiempo trabajas tú.', 44, 'blanco')
        return pieza('h', SRC + '/h3_raw.jpg', (.5, .6), b, FY, LY, veil_a=150, suave=dict(gamma=1.75, y=(260, 760), alfa=(.68, .22)))
    if n == 4:
        b = Bloque(); hs = fit('$3.060.000.', 'bold', CW, 170); ls = min(fit('Hasta mañana,', 'bold', CW, 110), round(hs * .8))
        b.titulo('Hasta mañana,', ls, 'blanco'); b.titulo('$3.060.000.', hs, CY)
        b.par('Curso virtual con práctica en Medellín, 10 y 11 de abril. Desde el 8 de enero, $4.500.000. ¿Ya hiciste el programa? Solo la práctica: US$ 650.', 38, 'blanco', lead=1.3)
        return pieza('h', SRC + '/h4_raw.jpg', (.5, .6), b, FY, LY, veil_a=205, top_a=175)

if __name__ == '__main__':
    for a in sys.argv[1:]:
        im, y0, h = (carrusel(int(a[1:])) if a[0] == 'c' else historia(int(a[1:])))
        f = B.auditar(im); nom = 'v5-' + (('carrusel-%s' % a[1:]) if a[0] == 'c' else ('historia-%s' % a[1:]))
        print(nom, 'bloque y=%d–%d' % (y0, y0 + h), 'AUDITOR:', 'OK' if not f else f)
        B.guardar(im, f'{OUT}/{nom}.png', auditoria=False)
