"""Carrusel LAI «Compendio con fichas» — 6 láminas, 1080x1440. BORRADOR: textos sin aprobar. No publicar ni programar."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'ensenio-lo-que-practico'))
import build_lai as L            # utilidades LAI (vidrio, foto_cubrir, logo_tl, barra…)
B, F_, texto, ancho_texto = L.B, L.F, L.texto, L.ancho_texto
from PIL import Image, ImageFilter, ImageDraw
W, H, M, TOP = 1080, 1440, 108, 180
CW = W - 2 * M
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = HERE + '/out'; os.makedirs(OUT, exist_ok=True)
FOTOS = L.FOTOS
lat, hel = L.lat, L.hel

def titulo2(im, x, y0, lineas, color, lh=1.08):
    """lineas = [[(txt, tam, kind, est)...]]. kind 'g' = gancho (barra o color). Baseline común por línea; aire de bloque uniforme."""
    y = y0
    for li, ln in enumerate(lineas):
        mx = max(s[1] for s in ln); fm = lat('bold', mx); cap, desc = L.baseline_metrics(fm)
        base = y + cap; cx = x
        for txt, tam, kind, est in ln:
            f = lat('bold', tam)
            col = color
            if kind == 'g':
                if est.get('barra'): L.barra(im, cx, base, txt.rstrip(), f, est['barra'], padx=est.get('padx', 18), radio=est.get('radio', 10)); col = est.get('texto', 'navy')
                else: col = est.get('texto', color)
            texto(im, (cx, base), txt, f, col, anclaje='ls'); cx += ancho_texto(txt, f)
        nxt = lineas[li + 1] if li + 1 < len(lineas) else []
        y = base + desc + 30 + (20 if any(sg[2] == 'g' for sg in nxt) else 0)
    return y

def capsula(im, x, y, txt, claro=False):
    return B.pill(im, (x, y), txt, hel('bold', 26), relleno=('lila' if not claro else 'azul'), color=('azul' if not claro else 'blanco'), padx=30, pady=14, espaciado=3)

def foto_mono(path, centro, escala=None):
    return L.foto_cubrir(path, (W, H), centro=centro, escala=escala)

# ── 1 · portada ──
def l1():
    im = B.lienzo('c1440', 'indigo_hondo')
    im.paste(foto_mono(HERE + '/assets/medico-pensando.jpg', (0.47, 0.5)), (0, 0))
    B.velo(im, (0, 0, W, 520), 'indigo_hondo', desde=235, hasta=0)
    B.velo(im, (0, 440, W, H), 'indigo_hondo', desde=0, hasta=255); B.velo(im, (0, 760, W, 1100), 'indigo_hondo', desde=120, hasta=200)
    L.aire_grano(im); L.logo_tl(im)
    capsula(im, M, 770, 'PARA MÉDICOS')
    y = titulo2(im, M, 880, [[('¿Eso se probó', 84, 'n', {})], [('en humanos?', 128, 'g', {'texto': 'cian'})]], 'blanco', lh=1.1)
    L_ = hel('regular', 34)
    y = B.parrafo(im, (M, y + 30), 'Tu paciente te lo va a preguntar.', L_, 'blanco', ancho_max=CW)
    texto(im, (M, y + 2), 'Responde con la cita.', hel('bold', 38), 'menta')
    return im

# ── 2 · clara ──
def l2():
    im = B.lienzo('c1440', 'gris_fondo'); im.paste(B.degradado((W, H), 'malla_clara'), (0, 0))
    L.aire_grano(im, 3); L.logo_tl(im, 'horizontal-navy')
    y = titulo2(im, M, 500, [[('Una dosis no es', 84, 'n', {})], [('una respuesta.', 124, 'g', {'texto': '#2830B0'})]], 'navy', lh=1.1)
    esc = B.elemento('escudo-linea', 'navy', alto=700); esc.putalpha(esc.getchannel('A').point(lambda v: int(v * .07)))
    cap = Image.new('RGBA', im.size, (0, 0, 0, 0)); cap.alpha_composite(esc, (W - esc.width + 120, 700))
    im.paste(Image.alpha_composite(im.convert('RGBA'), cap).convert('RGB'), (0, 0))
    f, fb = hel('regular', 44), hel('bold', 44)
    B.diamante(im, M + 14, y + 92, 14, 'azul_electrico')
    tr = [('Para decidir necesitas saber ', f, 'navy'), ('qué hace,', fb, 'azul'), (' ', f, 'navy'), ('qué se demostró', fb, 'azul'), (' y ', f, 'navy'), ('qué está aprobado.', fb, 'azul')]
    B.rico(im, (M + 56, y + 62), tr, ancho_max=CW - 56, interlinea=1.42)
    return im

# ── 3 · oscura, tres nodos ──
def l3():
    im = B.lienzo('c1440', 'indigo_hondo'); im.paste(B.degradado((W, H), 'malla_profunda'), (0, 0))
    B.patron_lai(im, 'blanco', 14, semilla=4); B.velo(im, (0, 0, W, 560), 'indigo_hondo', desde=120, hasta=0)
    B.velo(im, (0, 560, W, H), 'indigo_hondo', desde=0, hasta=215); L.aire_grano(im, 4); L.logo_tl(im)
    y = titulo2(im, M, 332, [[('Tres preguntas', 88, 'n', {})], [('por molécula.', 112, 'g', {'texto': 'blanco'})]], 'blanco', lh=1.1)
    items = [('Mecanismo:', 'cómo actúa.'), ('Evidencia:', 'en humanos, en animales o solo en células.'), ('Regulación:', 'qué dicen FDA, EMA e INVIMA.')]
    yy = 690; px = M + 18
    d = B.draw(im)
    d.line([(px, yy + 30), (px, yy + 2 * 230 + 30)], fill=B.rgb('cian', 200), width=3)
    for i, (a, b) in enumerate(items):
        cy = yy + i * 230
        B.circulo_numero(im, px, cy + 30, 30, i + 1, relleno='azul', color='blanco')
        texto(im, (px + 64, cy), a, lat('bold', 56), 'menta')
        B.parrafo(im, (px + 64, cy + 76), b, hel('regular', 40), 'blanco', ancho_max=W - M - (px + 64), interlinea=1.3)
    return im

# ── 4 · 12 libros ──
def sombra(im, img, xy, ang, blur=26):
    r = img.convert('RGBA').rotate(ang, expand=True, resample=Image.BICUBIC)
    sh = Image.new('RGBA', im.size, (0, 0, 0, 0)); a = r.getchannel('A').point(lambda v: int(v * .55))
    blk = Image.new('RGBA', r.size, (4, 2, 30, 255)); blk.putalpha(a)
    sh.alpha_composite(blk, (xy[0] + 8, xy[1] + 22)); sh = sh.filter(ImageFilter.GaussianBlur(blur))
    base = Image.alpha_composite(im.convert('RGBA'), sh); base.alpha_composite(r, xy)
    return base.convert('RGB')

def l4():
    im = B.lienzo('c1440', 'indigo_hondo'); im.paste(B.degradado((W, H), 'malla_profunda'), (0, 0))
    B.patron_lai(im, 'blanco', 12, semilla=2); B.velo(im, (0, 1000, W, H), 'indigo_hondo', desde=0, hasta=215); L.aire_grano(im, 4); L.logo_tl(im)
    y = titulo2(im, M, 332, [[('12 libros', 140, 'g', {'texto': 'cian'})], [('y sus fichas.', 84, 'n', {})]], 'blanco', lh=1.1)
    A = HERE + '/assets/'
    def cov(n, h):
        g = Image.open(A + n).convert('RGB'); return L.B.esquinas(g.resize((round(g.width * h / g.height), h), Image.LANCZOS), 8)
    f = cov('ficha-modulo-3.jpg', 400); b3 = cov('libro-modulo-3.jpg', 420); b1 = cov('libro-modulo-1.jpg', 420)
    im = sombra(im, f, (W - M - f.width - 6, 640), 5)
    im = sombra(im, b3, (M + 170, 610), -3)
    im = sombra(im, b1, (M - 10, 650), -7)
    d = B.draw(im)
    B.parrafo(im, (M, 1130), 'En línea y en PDF, sin fecha de vencimiento. Con bibliografía completa.', hel('regular', 32), 'blanco', ancho_max=CW, interlinea=1.35)
    return im

# ── 5 · clara ──
def l5():
    im = B.lienzo('c1440', 'gris_fondo'); im.paste(B.degradado((W, H), 'editorial_claro'), (0, 0))
    L.aire_grano(im, 3); L.logo_tl(im, 'horizontal-navy')
    y = titulo2(im, M, 400, [[('Lo que ', 88, 'n', {}), ('no', 150, 'g', {'barra': 'lila', 'texto': 'navy', 'radio': 90, 'padx': 34})], [('incluye.', 88, 'n', {})]], 'navy', lh=1.12)
    B.diamante(im, M + 14, y + 82, 14, 'azul_electrico')
    y2 = B.parrafo(im, (M + 56, y + 48), 'Clases, práctica ni certificado: eso es la Formación.', hel('bold', 46), 'navy', ancho_max=CW - 56, interlinea=1.35)
    cy0 = y2 + 70
    txt = 'Si te inscribes hasta el 30 de enero, lo que pagaste se te abona.'
    f = hel('regular', 40); n = len(B._cortar(txt, f, CW - 112)); ch = n * round(40 * 1.35) + 112
    B.caja(im, (M, cy0, W - M, cy0 + ch), 22, relleno='blanco', borde='lila', grosor=2, sombra=12)
    B.parrafo(im, (M + 56, cy0 + 56), txt, f, 'navy', ancho_max=CW - 112, interlinea=1.35)
    return im

# ── 6 · otra persona, precio ──
def l6():
    im = B.lienzo('c1440', 'indigo_hondo'); im.paste(B.degradado((W, H), 'boveda'), (0, 0))
    ph = foto_mono(FOTOS + '/lifestyle/ejecutiva-ventana-v.jpg', (0.5, 0.4)).convert('RGBA')
    ramp = Image.new('L', ph.size, 255); dr = ImageDraw.Draw(ramp)
    for yy in range(0, 260): dr.line([(0, yy), (W, yy)], fill=int(255 * (yy / 260) ** 1.3))
    ph.putalpha(ramp); cap = Image.new('RGBA', im.size, (0, 0, 0, 0)); cap.alpha_composite(ph, (0, 80))   # foto bajada 80 px: el rostro queda completo sobre el vidrio
    im.paste(Image.alpha_composite(im.convert('RGBA'), cap).convert('RGB'), (0, 0))
    PY = 750; L.vidrio(im, PY, alfa=200); L.aire_grano(im, 3); L.logo_tl(im)
    capsula(im, M, PY + 40, 'HASTA EL 7 DE ENERO')
    y = titulo2(im, M, PY + 150, [[('$184.000', 132, 'g', {'barra': 'cian', 'texto': 'indigo_hondo'}), ('   COP', 52, 'n', {})]], 'blanco')
    y = B.parrafo(im, (M, y + 16), 'Un solo pago.\nDesde otro país, US$ 53. Después, US$ 290.', hel('regular', 36), 'blanco', ancho_max=CW, interlinea=1.3)
    y = B.parrafo(im, (M, y + 16), 'Compendio con fichas, en el enlace del perfil.', hel('bold', 38), 'menta', ancho_max=CW, interlinea=1.3)
    texto(im, (W // 2, 1300), 'Material académico para médicos y profesionales de la salud.', hel('regular', 24), 'lila', anclaje='mm')
    return im

if __name__ == '__main__':
    only = [int(a) for a in sys.argv[1:]]
    for i, f in enumerate([l1, l2, l3, l4, l5, l6], 1):
        if only and i not in only: continue
        B.guardar(f(), f'{OUT}/{i:02d}.png')
    ims = [Image.open(f'{OUT}/{i:02d}.png').resize((540, 720)) for i in range(1, 7) if os.path.exists(f'{OUT}/{i:02d}.png')]
    S = Image.new('RGB', (3 * 544, 2 * 724), (30, 30, 30))
    for k, im in enumerate(ims): S.paste(im, ((k % 3) * 544, (k // 3) * 724))
    S.save(HERE+'/out/hoja.jpg', quality=88)
