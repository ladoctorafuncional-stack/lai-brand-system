import sys, os
ASSETS = '/home/user/lai-brand-system/plugins/lai-suite/skills/lai-design-system/assets'
sys.path.insert(0, ASSETS)
import brand as B
from brand import F, texto, rgb, ancho_texto, draw
from PIL import Image, ImageFilter, ImageDraw, ImageChops

# formato carrusel 3:4 (1080x1440) — regla vigente de IG; el motor trae 1350 (pauta)
B.LIENZOS['c1440'] = (1080, 1440)
B.SOCIAL = B.SOCIAL + ('c1440',)

W, H = 1080, 1440
M = 108                 # margen de marca (10 % del lado corto)
TOP, BOT = 180, 1260    # zona segura vertical (cuadrícula del perfil recorta 180 arriba/abajo)
FOTOS = '/root/.claude/plugins/synced/d59b7fb3-87ca-4bdc-804b-1f33a38211ca_25d78cb2-7fe1-4243-bbc4-e095148a53fb/lci-fotos/skills/lci-banco-fotos/fotos'
OUT = os.path.dirname(os.path.abspath(__file__))
os.makedirs(OUT, exist_ok=True)
CW = W - 2 * M          # 864


# ───────────────────────── utilidades ─────────────────────────
def lat(peso, tam): return F('lato', peso, tam)
def hel(peso, tam): return F('helv', peso, tam)

def baseline_metrics(fnt):
    cap = -fnt.getbbox('H', anchor='ls')[1]
    desc = fnt.getbbox('pq', anchor='ls')[3]
    return cap, desc

def barra(im, x, base, txt, fnt, fondo, padx=16, aire=17, radio=10, **_):
    """Resaltado que abraza la palabra gancho: el texto va al CENTRO de la franja, con el mismo aire arriba y abajo.
    Arriba: borde de las letras más altas. Abajo: línea de base (si el texto tiene descendentes, el borde de los descendentes)."""
    bb = fnt.getbbox(txt, anchor='ls')
    top = base + bb[1]
    bot = base + max(0, bb[3]) if bb[3] > 3 else base
    w = ancho_texto(txt, fnt)
    caja = (round(x - padx), round(top - aire), round(x + w + padx), round(bot + aire))
    B.caja(im, caja, radio, relleno=fondo)
    return caja

def titulo(im, x, y0, lineas, tam, color, lh=1.10, peso='bold'):
    """lineas = [[(txt, 'n'|'g'|'b', estilo)...], ...].  Un solo bloque, interlineado uniforme.
    'g' = gancho (con resaltado o color según `estilo`); devuelve y del final del bloque."""
    fnt = lat(peso, tam)
    cap, desc = baseline_metrics(fnt)
    paso = round(tam * lh)
    base = y0 + cap
    for ln in lineas:
        cx = x
        for seg in ln:
            txt, kind = seg[0], seg[1]
            est = seg[2] if len(seg) > 2 else {}
            col = color
            if kind == 'g':
                if est.get('barra'):
                    barra(im, cx, base, txt.rstrip(), fnt, est['barra'])
                    col = est.get('texto', 'navy')
                else:
                    col = est.get('texto', color)
            texto(im, (cx, base), txt, fnt, col, anclaje='ls')
            cx += ancho_texto(txt, fnt)
        base += paso
    return base - paso + desc + 4

def vidrio(im, y0, tinte='indigo_hondo', alfa=178, blur=26, filo='periwinkle'):
    """Panel de vidrio opaco (desenfoque + tinte + filo) de y0 al borde inferior; baja hasta el borde."""
    reg = im.crop((0, y0, W, H)).convert('RGB').filter(ImageFilter.GaussianBlur(blur))
    tin = Image.new('RGB', reg.size, rgb(tinte))
    reg = Image.blend(reg, tin, alfa / 255)
    im.paste(reg, (0, y0))
    d = draw(im)
    d.line([(0, y0), (W, y0)], fill=rgb(filo, 150), width=2)

def logo_tl(im, nombre='horizontal-blanco', y=TOP):
    return B.poner_logo(im, nombre, M, y, ancho=round(.34 * W), anclaje='lt')

def foto_cubrir(path, tam, mono=True, centro=(0.5, 0.5), escala=None):
    img = Image.open(path).convert('RGB')
    w, h = tam
    r = escala or max(w / img.width, h / img.height)
    n = img.resize((round(img.width * r), round(img.height * r)), Image.LANCZOS)
    cx = round(centro[0] * n.width - w / 2); cy = round(centro[1] * n.height - h / 2)
    cx = max(0, min(n.width - w, cx)); cy = max(0, min(n.height - h, cy))
    out = n.crop((cx, cy, cx + w, cy + h))
    return B.mono_azul(out) if mono else out

def aire_grano(im, f=4): B.grano(im, f); return im


# ───────────────────────── 1 · PORTADA (foto de ella: pendiente) ─────────────────────────
def velo_suave(im, y0, y1, amax, g):
    """velo que nace de 0 en y0 y sube con curva suave (sin borde visible)"""
    import numpy as np
    n = y1 - y0; t = np.linspace(0, 1, n) ** g; a = (t * amax).astype('uint8')
    capa = Image.new('RGBA', (W, n)); col = B.rgb('indigo_hondo', 255)[:3]
    arr = np.zeros((n, W, 4), 'uint8'); arr[..., :3] = col; arr[..., 3] = a[:, None]
    im.paste(Image.alpha_composite(im.convert('RGBA').crop((0, y0, W, y1)), Image.fromarray(arr, 'RGBA')).convert('RGB'), (0, y0))

def lamina1(foto='/home/user/lci-brand-system/feed-2026/perfil-CR/fotos/dra-caminando-pasillo-bata.jpg'):
    """Portada: ella a color (sin retoque de cara, piel ni pelo) sobre fondo en azules LAI con caída de luz; recorte local (rembg) con borde limpio."""
    import numpy as np
    from PIL import ImageFilter
    corte = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'assets', 'dra-caminando-recorte.png')
    im = B.lienzo('c1440', 'indigo_hondo')
    im.paste(B.degradado((W, H), 'malla_profunda'), (0, 0))
    # caída de luz natural: halo suave azul claro detrás de la cabeza, que se apaga hacia abajo
    glow = Image.new('L', (W, H), 0); ImageDraw.Draw(glow).ellipse([W * .02, -260, W * 1.02, 900], fill=150)
    glow = glow.filter(ImageFilter.GaussianBlur(190))
    luz = Image.new('RGB', (W, H), (54, 64, 215)); im.paste(luz, (0, 0), glow)
    ph = Image.open(corte).convert('RGBA'); r = W / ph.width
    ph = ph.resize((W, round(ph.height * r)), Image.LANCZOS).crop((0, 0, W, H))
    al = ph.getchannel('A').filter(ImageFilter.MinFilter(5)).filter(ImageFilter.GaussianBlur(1.6))   # come el flequillo beige del borde sin recortar el pelo
    ph.putalpha(al)
    # descontaminar borde: donde el alfa es parcial, el color hereda el azul del fondo
    a = np.asarray(ph).astype(float); k = ((255 - a[..., 3]) / 255)[..., None] * (a[..., 3:4] > 0)
    bgc = np.asarray(im.convert('RGB')).astype(float); a[..., :3] = a[..., :3] * (1 - .85 * k) + bgc * .85 * k
    ph = Image.fromarray(a.astype('uint8'), 'RGBA')
    sh = Image.new('RGBA', (W, H), (0, 0, 0, 0)); sh.alpha_composite(ph)
    im.paste(sh, (0, 0), sh)
    velo_suave(im, 430, H, 255, 0.85)
    aire_grano(im, 3)
    B.poner_logo(im, 'horizontal-blanco', W - M, TOP, ancho=round(.34 * W), anclaje='rt')
    B.pill(im, (M, 744), 'LA FUNDADORA', hel('bold', 26), relleno='lila', color='azul', padx=30, pady=14, espaciado=3)
    y = titulo(im, M, 830, [[('Enseño lo que', 'n')], [('practico.', 'g', {'texto': 'cian'})]], 112, 'blanco', lh=1.04)
    B.regla(im, M, y + 26, M + 120, 'periwinkle', 4)
    texto(im, (M, y + 50), 'Dra. Carolina Rodríguez Morales.', lat('bold', 38), 'blanco')
    texto(im, (M, y + 50 + 50), 'Fundadora de Longevity Academic Institute.', lat('light', 34), 'lila')
    return im


# ───────────────────────── 2 · médica escuchando a un paciente ─────────────────────────
def lamina2():
    im = B.lienzo('c1440', 'indigo_hondo')
    im.paste(B.degradado((W, H), 'boveda'), (0, 0))
    ph = foto_cubrir(FOTOS + '/dra-carolina/atendiendo/consulta-ejecutivo-escucha.jpg', (W, 896), centro=(0.58, 0.5), escala=1.0).convert('RGBA')
    # la foto nace del fondo: rampa de alfa arriba (caída de luz natural, sin borde duro)
    rampa = Image.new('L', ph.size, 255); dr = ImageDraw.Draw(rampa)
    for yy in range(0, 330): dr.line([(0, yy), (W, yy)], fill=int(255 * (yy / 330) ** 1.4))
    ph.putalpha(rampa)
    cap = Image.new('RGBA', im.size, (0, 0, 0, 0)); cap.alpha_composite(ph, (0, 60))
    im.paste(Image.alpha_composite(im.convert('RGBA'), cap).convert('RGB'), (0, 0))
    PY = 636
    vidrio(im, PY, alfa=186)
    aire_grano(im, 3)
    logo_tl(im)
    y = PY + 58
    y = titulo(im, M, y, [[('Tu paciente ya', 'n')], [('preguntó por', 'n')],
                          [('péptidos.', 'g', {'texto': 'cian'})]], 92, 'blanco', lh=1.12)
    y = B.parrafo(im, (M, y + 26),
                  'Los vio en un video. Llega a tu consulta con el nombre, la dosis y la duda. '
                  'Una lista de protocolos no alcanza para responderle. Necesitas criterio.',
                  hel('regular', 32), 'blanco', ancho_max=CW, interlinea=1.38)
    texto(im, (M, y + 20), 'Por eso abrí esta academia en enero de 2026.', hel('bold', 38), 'menta')
    return im


# ───────────────────────── cuadrícula de 3 y 4 ─────────────────────────
GRID_Y = 580            # misma cuadrícula en 3 y 4
GAP = 14
COL_N = 68              # diámetro del círculo numerado
X_CARD = M + COL_N + 22

def fila(im, i, y, h, oscuro):
    cx = M + COL_N // 2
    B.circulo_numero(im, cx, y + h // 2, COL_N // 2, i + 1,
                     relleno=('azul' if oscuro else 'lila'), color=('blanco' if oscuro else 'azul'))
    box = (X_CARD, y, W - M, y + h)
    if oscuro:
        B.caja(im, box, 18, relleno='#1B1464', borde='azul', grosor=2)
    else:
        B.caja(im, box, 18, relleno='blanco', borde='lila', grosor=2, sombra=10)
    return box


def titulo2(im, x, y0, lineas, color, lh=1.08):
    """lineas = [[(txt, tam, kind, est)...]]; gancho ('g') = el más grande; apoyo cerca del gancho."""
    y = y0
    for ln in lineas:
        mx = max(sg[1] for sg in ln); fm = lat('bold', mx); cap, desc = baseline_metrics(fm)
        base = y + cap; cx = x
        for txt, tam, kind, est in ln:
            f = lat('bold', tam); col = est.get('texto', color) if kind == 'g' else color
            texto(im, (cx, base), txt, f, col, anclaje='ls'); cx += ancho_texto(txt, f)
        y = base + desc + 16
    return y

AZ = '#2830B0'
def lamina3():
    im = B.lienzo('c1440', 'gris_fondo')
    im.paste(B.degradado((W, H), 'malla_clara'), (0, 0))
    aire_grano(im, 3)
    logo_tl(im, 'horizontal-navy')
    y = titulo2(im, M, 332, [[('Lo que el video', 88, 'n', {})], [('no cuenta.', 120, 'g', {'texto': AZ})]], 'navy')
    qs = ['¿Qué hace en el receptor?', '¿Qué se ha visto en humanos?', '¿En qué paciente no la usarías?', '¿Cuándo la suspendes?']
    hrow, yy = 100, 640
    for i, q in enumerate(qs):
        fila(im, i, yy, hrow, False)
        texto(im, (X_CARD + 30, yy + hrow // 2), q, lat('bold', 40), 'navy', anclaje='lm')
        yy += hrow + GAP + 8
    texto(im, (M, yy + 34), 'Ahí empieza la medicina.', hel('bold', 44), AZ)
    return im


def lamina4():
    im = B.lienzo('c1440', 'indigo_hondo')
    im.paste(B.degradado((W, H), 'malla_profunda'), (0, 0))
    B.patron_lai(im, 'blanco', 14, semilla=2)
    B.velo(im, (0, 0, W, 560), 'indigo_hondo', desde=120, hasta=0)
    aire_grano(im, 4)
    logo_tl(im)
    y = titulo2(im, M, 332, [[('Y ahí empieza', 88, 'n', {})], [('la clase.', 120, 'g', {'texto': 'cian'})]], 'blanco')
    items = ['Mecanismo y evidencia, módulo por módulo.', 'Un módulo dedicado a seguridad y calidad.', 'Certificado con folio y código QR.']
    hrow, yy = 96, 620
    for i, t in enumerate(items):
        box = fila(im, i, yy, hrow, True)
        texto(im, (X_CARD + 26, yy + hrow // 2), t, hel('regular', 33), 'blanco', anclaje='lm')
        yy += hrow + GAP
    yy += 22
    f, fb = hel('regular', 34), hel('bold', 34)
    yy = tramos_rica(im, M, yy, [('Virtual, hasta el módulo 12: ', 'n', None), ('$1.620.000', 'b', 'cian')], CW, 34, 'blanco', 1.3) + 8
    yy = tramos_rica(im, M, yy, [('Programa completo con práctica, 45 horas: ', 'n', None), ('$3.060.000', 'b', 'cian')], CW, 34, 'blanco', 1.3) + 8
    texto(im, (M, yy), 'Hasta el 7 de enero', hel('bold', 34), 'menta')
    texto(im, (M, 1232), 'Precios en pesos colombianos. Solo para médicos titulados.', hel('regular', 24), 'lila')
    return im


def tramos_rica(im, x, y, tramos, ancho, tam, color_base, interl=1.3):
    """Línea(s) con tramos (txt, estilo) estilo: 'b' negrita/cifra, 'n' normal."""
    fb, fr = hel('bold', tam), hel('regular', tam)
    return B.rico(im, (x, y), [(t, fb if k == 'b' else fr, (c if c else color_base)) for t, k, c in tramos],
                  ancho_max=ancho, interlinea=interl)


# ───────────────────────── 5 · quién te enseña ─────────────────────────
def lamina5():
    im = B.lienzo('c1440', 'indigo_hondo')
    im.paste(B.degradado((W, H), 'malla_profunda'), (0, 0))
    esc = B.elemento('escudo-linea', 'blanco', alto=760)
    esc.putalpha(esc.getchannel('A').point(lambda v: int(v * .07)))
    cap = Image.new('RGBA', im.size, (0, 0, 0, 0)); cap.alpha_composite(esc, (W - esc.width + 140, 560))
    im.paste(Image.alpha_composite(im.convert('RGBA'), cap).convert('RGB'), (0, 0))
    aire_grano(im, 3)
    logo_tl(im)
    y = titulo2(im, M, 332, [[('Quién te ', 84, 'n', {}), ('enseña.', 120, 'g', {'texto': 'cian'})]], 'blanco')
    items = ['Médica y cirujana desde 2015.', 'Docente universitaria.', 'Máster en Inmunología Funcional.', 'AFMC, Kharrazian Institute y NUHS.',
             'Conferencista nacional e internacional.', 'Docente del programa y de la práctica en Medellín.']
    yy = y + 50
    for k, t in enumerate(items):
        B.diamante(im, M + 16, yy + 22, 13, 'cian')
        y2 = B.parrafo(im, (M + 56, yy), t, hel('bold' if k == 0 else 'regular', 36), 'blanco', ancho_max=CW - 56, interlinea=1.3)
        yy = y2 + 22
    # credenciales directo sobre el fondo: sellos en círculo (mismo tamaño) + logo Kharrazian blanco
    CRED = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'brand', 'credenciales')
    def sello(ruta, d):
        im0 = Image.open(os.path.join(CRED, ruta)).convert('RGBA')
        bg = Image.new('RGBA', im0.size, (255, 255, 255, 255)); bg.alpha_composite(im0)
        g = bg.convert('L').point(lambda v: 255 if v < 110 else 0); x0, y0, x1, y1 = g.getbbox()
        cx, cy, r = (x0 + x1) // 2, (y0 + y1) // 2, max(x1 - x0, y1 - y0) // 2 + 3
        c = bg.crop((cx - r, cy - r, cx + r, cy + r)).resize((d, d), Image.LANCZOS).convert('RGBA')
        m = Image.new('L', (d * 4, d * 4), 0); ImageDraw.Draw(m).ellipse([0, 0, d * 4 - 1, d * 4 - 1], fill=255)
        c.putalpha(m.resize((d, d), Image.LANCZOS)); return c
    D = 160
    af = sello('afmc/sello-afmc-advanced-functional-medicine-clinician-trim.png', D)
    cf = sello('cfmc/sello-cfmc-certified-functional-medicine-clinician-trim.png', D)
    kh = Image.open(os.path.join(CRED, 'kharrazian-institute/logo-horizontal-blanco-trim.png')).convert('RGBA')
    kh = kh.resize((300, round(kh.height * 300 / kh.width)), Image.LANCZOS)
    gap = 44; tw = D + gap + D + gap + kh.width; x0 = M + (CW - tw) // 2; cy0 = 1090
    im.paste(af, (x0, cy0), af); im.paste(cf, (x0 + D + gap, cy0), cf); im.paste(kh, (x0 + 2 * (D + gap), cy0 + (D - kh.height) // 2), kh)
    return im


# ───────────────────────── 6 · foto real de la práctica ─────────────────────────
def lamina6():
    im = B.lienzo('c1440', 'indigo_hondo'); im.paste(B.degradado((W, H), 'boveda'), (0, 0))
    ph = foto_cubrir('/home/user/lci-brand-system/plugins/lci-fotos/skills/lci-banco-fotos/fotos/nuevas-2026-10-25/Gemini_Generated_Image_lfd176lfd176lfd1.jpg', (W, H), mono=False, centro=(0.5, 0.0))
    tri = B.tritono(ph, sombra='#09052C', medio='#3640D7', luz='#FFFFFF')
    ph = Image.blend(B.mono_azul(ph).convert('RGB'), tri, 0.55).convert('RGBA')
    ramp = Image.new('L', ph.size, 255); dr = ImageDraw.Draw(ramp)
    for yy in range(0, 240): dr.line([(0, yy), (W, yy)], fill=int(255 * (yy / 240) ** 1.3))
    ph.putalpha(ramp); cap = Image.new('RGBA', im.size, (0, 0, 0, 0)); cap.alpha_composite(ph, (0, 55))   # foto bajada: el rostro queda completo sobre el vidrio
    im.paste(Image.alpha_composite(im.convert('RGBA'), cap).convert('RGB'), (0, 0))
    PY = 960
    vidrio(im, PY, alfa=190)
    aire_grano(im, 3)
    logo_tl(im)
    y = PY + 44
    y = titulo(im, M, y, [[('Un protocolo se copia.', 'n')],
                          [('El criterio se forma.', 'g', {'barra': 'cian', 'texto': 'indigo_hondo'})]], 76, 'blanco', lh=1.2)
    y = B.parrafo(im, (M, y + 26), 'Mira el temario completo en el enlace del perfil.',
                  hel('regular', 31), 'blanco', ancho_max=CW, interlinea=1.38)
    return im


if __name__ == '__main__':
    fs = [lamina1, lamina2, lamina3, lamina4, lamina5, lamina6]
    for i, f in enumerate(fs, 1):
        im = f()
        B.guardar(im, f'{OUT}/{i:02d}.png')
    # contact sheet
    ims = [Image.open(f'{OUT}/{i:02d}.png').resize((540, 720)) for i in range(1, 7)]
    Mx = Image.new('RGB', (3 * 544, 2 * 724), (30, 30, 30))
    for k, i in enumerate(ims): Mx.paste(i, ((k % 3) * 544, (k // 3) * 724))
    Mx.save(f'{OUT}/hoja.jpg', quality=88)
