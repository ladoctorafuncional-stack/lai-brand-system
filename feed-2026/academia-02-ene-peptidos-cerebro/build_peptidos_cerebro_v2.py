"""Carrusel LAI «¿Péptidos para el cerebro?» — láminas 2-6, v2: foto a sangre en cada lámina (banco LCI / Gemini aprobada), caja original DENTRO de la foto,
texto directo encima en zona limpia. Láminas 1 y 7 no cambian. Textos, cifras y referencias = 1e514ae. Espaciado medido en el PNG (regla 16: 17/36/14). NO publicar."""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import build_peptidos_cerebro as P0
from build_peptidos_cerebro import B, L, W, H, M, CW, hel, lat, texto, Image, capsula, PROD, R1, R2
from escena_muestra import caja3d
from fondos_v2 import clara, oscura, BK, NEU
from PIL import ImageFilter, ImageDraw
OUT = P0.OUT
R3 = '3. Shirmanova EV, Cherdak MA, Banko VV, Saverskaya EN, Vozniuk OP, Vaitkus KV. Zh Nevrol Psikhiatr Im S S Korsakova. 2026;126(11):104-11. doi:10.17116/jnevro2026126111104'
R4 = '4. Alsulaimani RA, Quinn TJ. Cereb Circ Cogn Behav. 2021;2:100012. doi:10.1016/j.cccb.2021.100012'
R5 = '5. Dolotov OV, Karpenko EA, Inozemtseva LS, Seredenina TS, Levitskaya NG, Rozyczka J, et al. Brain Res. 2006;1117(1):54-60. doi:10.1016/j.brainres.2006.07.108'
R6 = '6. Gusev EI, Martynov MYu, Kostenko EV, Petrova LV, Bobyreva SN. Zh Nevrol Psikhiatr Im S S Korsakova. 2018;118(3 Pt 2):61-8. doi:10.17116/jnevro20181183261-68'
R7 = '7. Medvedev VE, Tereshchenko ON, Israelian AIu, Chobanu IK, Kost NV, Sokolov OIu, et al. Zh Nevrol Psikhiatr Im S S Korsakova. 2014;114(7):17-22. PMID: 25176261'
# ── medición de tinta sobre el propio PNG (diferencia antes/después de dibujar) ──
def _ink(a, b): return (np.abs(np.asarray(a).astype(int) - np.asarray(b).astype(int)).sum(2) > 60)
def bandas(m):
    f = m.any(1); r = []; i = 0
    while i < len(f):
        if f[i]:
            j = i
            while j < len(f) and f[j]: j += 1
            r.append((i, j - 1)); i = j
        else: i += 1
    return r
def dibujar(im, fn, y):
    """Dibuja fn(im, y) y devuelve (tope, fondo, bandas) de la tinta nueva, en coordenadas del lienzo."""
    a = im.copy(); fn(im, y); m = _ink(a, im); bs = bandas(m); return (bs[0][0], bs[-1][1], bs) if bs else (y, y, [])
def colocar(im, fn, y0, tope):
    """Coloca fn para que el tope de su tinta caiga en `tope` (px de tinta)."""
    t = im.copy(); t0, _, _ = dibujar(t, fn, y0); y1 = y0 + (tope - t0); return dibujar(im, fn, y1) + (y1,)
def envolver(txt, fnt, ancho):
    """Ancho de envoltura que deja la última línea con ≥2 palabras y que no sea solo «[n]»; baja el ancho de 8 en 8 px."""
    w = ancho
    while w > ancho * 0.55:
        ls = B._cortar(txt, fnt, w); u = ls[-1].split()
        if len(u) >= 2 and not (len(u) == 2 and u[0].startswith('[')): return w
        w -= 8
    return ancho
def prewrap(txt, fnt, ancho):
    """Envuelve cada bloque (separado por \n) con el mayor ancho ≤ `ancho` cuya última línea no queda sola; devuelve el texto ya cortado."""
    out = []
    for bl in txt.split('\n'):
        w = envolver(bl, fnt, ancho); out += B._cortar(bl, fnt, w)
    return '\n'.join(out)
def parr(im, x, tope, txt, fnt, color, ancho, gap=14):
    """Párrafo cuyo tope de tinta cae en `tope` y con ~gap px de tinta entre renglones (interlínea ajustada midiendo)."""
    t2 = prewrap(txt, fnt, ancho); f = 1.25
    mk = lambda f: (lambda i, y: B.parrafo(i, (x, y), t2, fnt, color, ancho_max=ancho + 400, interlinea=f))
    for _ in range(4):
        t = im.copy(); _, _, bs = dibujar(t, mk(f), 400)
        gs = [bs[k + 1][0] - bs[k][1] - 1 for k in range(len(bs) - 1)]
        if not gs: break
        f += (gap - float(np.median(gs))) / fnt.size
    top, bot, bs, y1 = colocar(im, mk(f), 400, tope)
    return bot, [bs[k + 1][0] - bs[k][1] - 1 for k in range(len(bs) - 1)]
def lineas_tit(im, x, tope, lins, gap=17):
    y = tope; gaps = []; ultimo = None
    for txt, tam, col in lins:
        fn = lambda i, yy, txt=txt, tam=tam, col=col: texto(i, (x, yy), txt, lat('bold', tam), col, anclaje='ls')
        t, b, _, _ = colocar(im, fn, 600, y if ultimo is None else ultimo + gap + 1)
        if ultimo is not None: gaps.append(t - ultimo - 1)
        ultimo = b; y = b
    return ultimo, gaps
# ── objetos dentro de la foto ──
def plano(im, nombre, x, y, w, rot=0.0, luz=(5, 9)):
    """Caja vista desde arriba, apoyada plana en la mesa de la foto: grosor, sombra de contacto y sombra ambiental hacia donde cae la luz de la foto."""
    p = Image.open(PROD + nombre).convert('RGBA'); p = p.resize((w, round(p.height * w / p.width)), Image.LANCZOS)
    pad = 80; can = Image.new('RGBA', (p.width + 2 * pad, p.height + 2 * pad), (0, 0, 0, 0)); a = p.split()[3]
    edge = tuple(int(v * .72) for v in np.asarray(p.convert('RGB').crop((2, 2, p.width - 2, 8))).reshape(-1, 3).mean(0))
    gr = Image.new('RGBA', can.size, (0, 0, 0, 0)); gr.paste(Image.new('RGBA', p.size, edge + (255,)), (pad + 3, pad + 4), a)
    amb = Image.new('RGBA', can.size, (0, 0, 0, 0)); amb.paste(Image.new('RGBA', p.size, (40, 50, 85, 120)), (pad + luz[0] * 3, pad + luz[1] * 3), a)
    can = Image.alpha_composite(can, amb.filter(ImageFilter.GaussianBlur(20)))
    ct = Image.new('RGBA', can.size, (0, 0, 0, 0)); ct.paste(Image.new('RGBA', p.size, (20, 26, 55, 200)), (pad + luz[0], pad + luz[1]), a)
    can = Image.alpha_composite(can, ct.filter(ImageFilter.GaussianBlur(4))); can = Image.alpha_composite(can, gr); can.alpha_composite(p, (pad, pad))
    cw0, ch0 = can.size; cxc, cyc = cw0 / 2, ch0 / 2; th = math.radians(rot)
    if rot: can = can.rotate(rot, expand=True, resample=Image.BICUBIC)
    ox0, oy0 = x - can.width // 2 + w // 2, y - can.height // 2 + p.height // 2
    cs = [(pad, pad), (pad + w, pad), (pad + w, pad + p.height), (pad, pad + p.height)]
    rc = [(can.width / 2 + (u - cxc) * math.cos(th) + (v - cyc) * math.sin(th) + ox0, can.height / 2 - (u - cxc) * math.sin(th) + (v - cyc) * math.cos(th) + oy0) for u, v in cs]
    print('  [medida] borde derecho producto', round(max(q[0] for q in rc), 1), 'izq', round(min(q[0] for q in rc), 1), 'y', round(min(q[1] for q in rc)), round(max(q[1] for q in rc)))
    base = im.convert('RGBA'); base.alpha_composite(can, (ox0, oy0)); im.paste(base.convert('RGB'))
    return (x, y, x + w, y + p.height)
def de_pie(im, nombre, cx, by, w, osc=False, rot=0.0):
    """Producto recortado (frasco + caja) de pie sobre la superficie: sombra de contacto y reflejo tenue."""
    p = Image.open(PROD + nombre).convert('RGBA'); p = p.resize((w, round(p.height * w / p.width)), Image.LANCZOS)
    pad = 70; can = Image.new('RGBA', (p.width + 2 * pad, p.height * 2 + 2 * pad), (0, 0, 0, 0)); a = p.split()[3]
    rf = p.transpose(Image.FLIP_TOP_BOTTOM); ra = np.asarray(rf).astype(float); ra[..., 3] *= np.clip(1 - np.arange(rf.height) / 20.0, 0, 1)[:, None] * (.22 if osc else .12)
    can.alpha_composite(Image.fromarray(ra.astype('uint8')).filter(ImageFilter.GaussianBlur(1.5)), (pad, pad + p.height + 2))
    cs = Image.new('RGBA', can.size, (0, 0, 0, 0)); d = ImageDraw.Draw(cs); d.ellipse([pad + 4, pad + p.height - 9, pad + p.width - 4, pad + p.height + 9], fill=(0, 0, 8, 230 if osc else 150))
    can = Image.alpha_composite(can, cs.filter(ImageFilter.GaussianBlur(7))); can.alpha_composite(p, (pad, pad))
    if rot: can = can.rotate(rot, expand=True, resample=Image.BICUBIC)
    base = im.convert('RGBA'); base.alpha_composite(can, (cx - can.width // 2, by - pad - p.height)); im.paste(base.convert('RGB'))
    bb = a.getbbox(); print('  [medida] borde derecho producto', cx - w // 2 + bb[2], 'izq', cx - w // 2 + bb[0])
    return (cx - w // 2, by - p.height, cx + w // 2, by)
def piso_oscuro(a, y0, y1, col=(8, 9, 30)):
    """Funde la foto oscura hacia una mesa oscura lisa (continuación del fondo, sin franja): la caja se apoya ahí."""
    a = np.asarray(a).astype(float); yy = np.arange(a.shape[0])[:, None, None].astype(float)
    t = np.clip((yy - y0) / (y1 - y0), 0, 1); t = t * t * (3 - 2 * t); c = np.array(col, float)
    return Image.fromarray((a * (1 - t) + c * t).astype('uint8'))
def veil_2d(im, x0, x1, amax, col=(14, 12, 50), y_a=0.0, y_b=330):
    """Velo azul noche con caída suave en x (x0→x1) y subida suave en y (y_a→y_b): sin bordes ni franjas."""
    a = np.asarray(im).astype(float); xx = np.arange(W)[None, :]; yy = np.arange(H)[:, None]
    sx = np.clip((x1 - xx) / (x1 - x0), 0, 1); sx = sx * sx * (3 - 2 * sx); sy = np.clip(.5 + .5 * (yy / y_b), 0, 1); sy = sy * sy * (3 - 2 * sy) * (1 if y_a == 0 else 1)
    al = (amax * sx * sy)[..., None]; im.paste(Image.fromarray((a * (1 - al) + np.array(col, float) * al).astype('uint8')))
def veil_h(im, x0, x1, a0, a1, col='indigo_hondo', y0=0, y1=H):
    B.velo(im, (x0, y0, x1, y1), col, desde=a0, hasta=a1, vertical=False)
# ── láminas ──
def lamina(n, osc, bg, capt, tit, cuerpo, cierre, refs, colw, hcol, bsz=32, csz=36, objeto=None, veil=None, ccol=None):
    im = bg.copy()
    if veil: veil(im)
    if objeto and not os.environ.get('NOOBJ'): objeto(im)
    if not osc: L.logo_tl(im, 'horizontal-navy', 180)
    else: L.logo_tl(im)
    col = 'blanco' if osc else 'navy'; acc = 'menta' if osc else 'azul'
    cb = capsula(im, M, 410, capt, claro=not osc); ytop = cb[3] + 35
    fin, gts = lineas_tit(im, M, ytop, tit); med = {'tit': gts}
    fin, g1 = parr(im, M, fin + 36, cuerpo, hel('regular', bsz), col, colw); med['cuerpo'] = g1
    if cierre: fin, g2 = parr(im, M, fin + 30, cierre, hel('bold', csz), ccol or acc, colw); med['cierre'] = g2
    # referencias: abajo, ancho completo, 20 px
    y = 1440 - 108; f = hel('regular', 20); med['refs'] = []
    for r in reversed(refs):
        w = envolver(r, f, CW); fn = lambda i, yy, r=r, w=w: B.parrafo(i, (M, yy), r, f, col, ancho_max=w, interlinea=1.3)
        t = im.copy(); t0, b0, _ = dibujar(t, fn, 900); sh = y - b0; dibujar(im, fn, 900 + sh); y = t0 + sh - 12; med['refs'].append((t0 + sh, b0 + sh))
    med['fin_texto'] = fin; print(n, med); return im

IND = (18, 14, 80)
def slides(only=()):
    out = {}
    if not only or 2 in only:
        # 2 ·     demencia vascular — clara, vista cenital: caja plana sobre la misma mesa
        bg = clara('cerebro-anatomico-base.jpg', 600, (222, 276, 1118, 1064), 910, 760, 1)
        out[2] = lamina(2, False, bg, 'CEREBROLYSIN · DEMENCIA VASCULAR', [('0,36', 180, '#2830B0')],
            'Mejoría cognitiva combinada (SMD; IC 95 %: 0,13 a 0,58) en 3 ensayos con 420 personas. Certeza muy baja [1].', 'Hay señal.\nFalta un ensayo que la confirme.', ['1. ' + R1], 440, None,
            objeto=lambda im: plano(im, 'cerebrolysin.png', 488, 978, 480, -2, (3, 5)))

    if not only or 3 in only:
        # 3 ·     ictus — oscura: resonancia a la derecha, el lado izquierdo se funde con su propio azul noche; caja de pie sobre mesa oscura
        mri = Image.new('RGB', (W, H), (14, 12, 50)); src = Image.open(BK + 'resonancia-cerebral.jpg').convert('RGB')
        m = np.ones((src.height, src.width)); xr = np.arange(src.width); ra = np.clip((xr - 200) / 520, 0, 1); ra = ra * ra * (3 - 2 * ra); m = np.tile(ra, (src.height, 1))
        mri.paste(src, (190, 0), Image.fromarray((m * 255).astype('uint8'))); mri = piso_oscuro(mri, 1000, 1250)
        out[3] = lamina(3, True, mri, 'CEREBROLYSIN · ICTUS ISQUÉMICO AGUDO', [('2,39', 180, 'cian')],
            'Riesgo relativo de eventos adversos graves no fatales (IC 95 %: 1,10 a 5,23). El total de eventos graves no cambió: RR 1,16 (0,81 a 1,66). Sin beneficio en mortalidad: RR 0,96 (0,65 a 1,41) [2].', 'La misma molécula,\notra indicación, otra respuesta.', ['2. ' + R2], 500, None, bsz=31,
            veil=lambda im: veil_2d(im, 380, 800, .62), objeto=lambda im: caja3d(im, 'cerebrolysin.png', 925, 1215, 420, rmax=20))

    if not only or 4 in only:
        # 4 ·     Cortexin — clara, ojo de cámara: caja de pie en primer plano
        bg = clara('cerebro-anatomico-lateral.jpg', 570, (295, 367, 1491, 1424), 910, 745, 1)
        out[4] = lamina(4, False, bg, 'CORTEXIN · DETERIORO COGNITIVO VASCULAR', [('201', 180, '#2830B0')],
            'Pacientes en un ensayo de 2026, doble ciego y controlado con placebo. Con la dosis más alta mejoraron MoCA y MMSE a los 30 y 60 días [3]. En 2021, una revisión solo había encontrado un ensayo, con 80 personas [4].', 'La señal creció.\nFalta que otro equipo la confirme.', [R3, R4], 480, None, bsz=31, csz=34,
            objeto=lambda im: caja3d(im, 'cortexin.png', 934, 1165, 360, rmax=28))

    if not only or 5 in only:
        # 5 ·     Semax — oscura: neuronas a sangre, velo a la izquierda, frasco y caja de pie sobre mesa oscura
        neu = piso_oscuro(oscura(NEU, 1440 / 1024, 382, 512), 1000, 1250)
        out[5] = lamina(5, True, neu, 'SEMAX', [('Mucha biología,', 64, 'blanco'), ('pocos ensayos.', 88, 'cian')],
            'En hipocampo de rata aumentó la proteína BDNF hasta 1,4 veces [5]. En 110 pacientes en rehabilitación tras un ictus se asoció con más BDNF en plasma y mejor índice de Barthel [6].', None, [R5, R6], 520, None,
            veil=lambda im: veil_2d(im, 540, 1010, .86), objeto=lambda im: de_pie(im, 'semax.png', 815, 1185, 310, True))

    if not only or 6 in only:
        # 6 ·     Selank — clara, vista cenital: caja plana
        bg = clara('cerebro-anatomico-inferior-2.jpg', 470, (277, 182, 1075, 1149), 885, 760, 1)
        out[6] = lamina(6, False, bg, 'SELANK', [('60 pacientes', 68, 'navy'), ('no cierran', 104, '#2830B0'), ('la pregunta.', 68, 'navy')],
            'Un estudio lo comparó con fenazepam en trastornos fóbico-ansiosos y somatomorfos, y describió efecto ansiolítico [7]. Es pequeño y está publicado en ruso.', 'Interesante no es lo\nmismo que demostrado.', [R7], 500, None,
            objeto=lambda im: plano(im, 'selank.png', 559, 1088, 410, -2, (3, 5)))

    if not only or 7 in only:
        from portatil_v2 import render
        im = P0.l7(); r = render(Image.open('' + os.path.dirname(os.path.abspath(__file__)) + '/assets/aula-modulo04-alta.png'), yaw=-12, pitch=7, ancho_final=740)
        if r.height > 490: r = r.resize((round(r.width * 490 / r.height), 490), Image.LANCZOS)
        b = im.convert('RGBA'); b.alpha_composite(r, ((W - r.width) // 2, 315)); im.paste(b.convert('RGB')); out[7] = im
    return out
if __name__ == '__main__':
    only = [int(a) for a in sys.argv[1:]]
    for k, im in slides(only).items():
        B.guardar(im, f'{OUT}/' + ('x-' if os.environ.get('NOOBJ') else '') + f'v4-{k:02d}.png')
