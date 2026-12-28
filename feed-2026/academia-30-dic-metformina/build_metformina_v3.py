"""Carrusel metformina (academia) · v3: láminas 2 a 5 con composición fotográfica en lugar de degradado; referencias completas
con la numeración del texto de publicación ([1] Bannister · [3] Keys · [4] Konopka). Textos iguales. NO publicar ni programar.
+ Lámina única 7 ene «Hoy es el último día.» (persona, sin conteo regresivo)."""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import build_metformina as MF
from build_compendio import titulo2, B, L, W, H, M, CW, hel, lat, texto, Image
from PIL import ImageFilter, ImageDraw
OUT = MF.OUT
FB = '/home/user/lci-brand-system/plugins/lci-fotos/skills/lci-banco-fotos/fotos/'
def pic(path, centro=(.5, .5), dy=0, people=False, tinte=True):
    """foto a sangre 1080x1440; dy>0 la corre hacia abajo y prolonga el borde superior con su propia primera fila (sin IA)"""
    img = Image.open(path).convert('RGB'); r = max(W / img.width, (H - dy) / img.height)
    n = img.resize((round(img.width * r), round(img.height * r)), Image.LANCZOS)
    cx = max(0, min(n.width - W, round(centro[0] * n.width - W / 2))); cy = max(0, min(n.height - (H - dy), round(centro[1] * n.height - (H - dy) / 2)))
    c = n.crop((cx, cy, cx + W, cy + H - dy))
    cv = Image.new('RGB', (W, H))
    if dy: cv.paste(c.crop((0, 0, W, 1)).resize((W, dy + 2)).filter(ImageFilter.GaussianBlur(5)), (0, 0))
    cv.paste(c, (0, dy))
    if people: return B.mono_azul(cv)
    tri = B.tritono(cv, sombra='#09052C', medio='#3640D7', luz='#FFFFFF')
    return Image.blend(B.duotono(cv, sombra='#141428', luz='#FFFFFF').convert('RGB'), tri, .6)
def v_dn(im, y0, y1, a=235, col='indigo_hondo'):
    B.velo(im, (0, y0, W, y1), col, desde=0, hasta=a)
    if y1 < H: B.velo(im, (0, y1, W, H), col, desde=a, hasta=a)
def v_up(im, y0, y1, a=235, col='indigo_hondo'):
    if y0 > 0: B.velo(im, (0, 0, W, y0), col, desde=a, hasta=a)
    B.velo(im, (0, y0, W, y1), col, desde=a, hasta=0)
def cu(im, y, txt, color, tam=40, aw=None, il=1.36): return B.parrafo(im, (M, y), txt, hel('regular', tam), color, ancho_max=aw or CW, interlinea=il)
def rf(im, y, txt, color, tam=27): return B.parrafo(im, (M, y), txt, hel('regular', tam), color, ancho_max=CW, interlinea=1.28)
R1 = '[1] Bannister CA, et al. Diabetes Obes Metab. 2014;16(11):1165-73. doi:10.1111/dom.12354'
R3 = '[3] Keys MT, et al. Int J Epidemiol. 2022;51(6):1886-98. doi:10.1093/ije/dyac200'
R4 = '[4] Konopka AR, et al. Aging Cell. 2019;18(1):e12880. doi:10.1111/acel.12880'
def base(im, dark): L.aire_grano(im, 3); L.logo_tl(im, 'horizontal-blanco' if dark else 'horizontal-navy'); return im
# 2 · 78.241 (claro): tubos de sangre, texto arriba y la foto abajo
def s2():
    im = pic(FB + 'cientificas/ia-tubos-sangre-guante.jpg', (.5, .66), dy=800); base(im, False)
    y = titulo2(im, M, 390, [[('78.241', 170, 'g', {'texto': '#2830B0'})]], 'navy')
    y = cu(im, y + 18, 'personas con diabetes tipo 2. Con metformina sobrevivieron más que controles sin diabetes [1].', 'navy', 40, 860)
    rf(im, y + 14, R1, 'navy'); return im
# 3 · 1,32 (oscuro): rostros, texto abajo
def s3():
    im = pic(FB + 'cientificas/rostros-edades.jpg', (.5, .3), people=True, dy=330); v_up(im, 330, 480, 240); v_dn(im, 640, 900, 242); base(im, True)
    y = titulo2(im, M, 765, [[('1,32', 196, 'g', {'texto': 'cian'})]], 'blanco')
    y = cu(im, y + 24, 'En Dinamarca pasó lo contrario: más mortalidad que sin diabetes (IRR ajustada; IC 95 %: 1,16 a 1,50) [3].', 'blanco', 40, 920)
    y = B.parrafo(im, (M, y + 14), 'Los dos son observacionales.', hel('bold', 40), 'menta', ancho_max=CW, interlinea=1.3)
    rf(im, y + 18, R3, 'blanco'); return im
# 4 · 12 semanas (claro/medio): corredor, texto arriba a la izquierda sobre follaje con velo
def s4():
    im = pic(FB + 'lifestyle/ia-corredor-presidenta-v.jpg', (.62, .30), people=True, dy=430); v_up(im, 780, 1010, 247); base(im, True)
    y = titulo2(im, M, 390, [[('12 semanas', 150, 'g', {'texto': 'cian'})]], 'blanco')
    y = cu(im, y + 22, 'En mayores atenuó la mejoría del VO2 máx con ejercicio. Ensayo aleatorizado, 53 participantes [4].', 'blanco', 40, 900)
    rf(im, y + 18, R4, 'blanco'); return im
# 5 · hipótesis (oscuro): células, texto arriba
def s5():
    im = pic(FB + 'nuevas-2026-10-25/Gemini_Generated_Image_nalaivnalaivnala.jpg', (.5, .5)); v_up(im, 400, 540, 255); v_dn(im, 700, 960, 232); base(im, True)
    y = titulo2(im, M, 1000, [[('Una hipótesis,', 96, 'n', {})], [('no una indicación.', 100, 'g', {'texto': 'cian'})]], 'blanco')
    cu(im, y + 30, 'Falta un ensayo con desenlaces duros.', 'menta', 40); return im
# 6 · como v2, con la numeración [1] [3] [4]
def s6():
    im = B.lienzo('c1440', 'indigo_hondo'); im.paste(MF.foto('Gemini_Generated_Image_uqi65euqi65euqi6.jpg'), (0, 0))
    B.velo(im, (0, 0, W, 460), 'indigo_hondo', desde=235, hasta=0); L.vidrio(im, 640, alfa=205); L.aire_grano(im, 3); L.logo_tl(im)
    y = titulo2(im, M, 700, [[('Así se lee,', 90, 'n', {})], [('molécula por molécula.', 80, 'g', {'texto': 'lila'})]], 'blanco')
    cu(im, y + 30, 'Temario en el enlace del perfil.', 'menta', 40)
    for k, t in enumerate((R1, R3, R4)): B.parrafo(im, (M, 1090 + k * 70), t, hel('regular', 27), 'lila', ancho_max=CW, interlinea=1.2)
    return im
# 7 ene · lámina única con persona
def e7():
    im = pic(FB + 'lifestyle/ia-wearables-escritorio.jpg', (.36, .5), people=True); v_up(im, 120, 330, 160); v_dn(im, 480, 720, 242); base(im, True)
    y = titulo2(im, M, 700, [[('Hoy es', 84, 'n', {})], [('el último día.', 132, 'g', {'barra': 'cian', 'texto': 'indigo_hondo'})]], 'blanco')
    for lab, pr in (('Curso virtual: ', '$1.620.000'), ('Con práctica en Medellín: ', '$3.060.000'), ('Compendio con fichas: ', '$184.000')):
        w = texto(im, (M, y + 26), lab, hel('regular', 38), 'blanco') if False else None
        y = B.parrafo(im, (M, y + 12), lab + pr, hel('regular', 38), 'blanco', ancho_max=CW, interlinea=1.3)
    B.parrafo(im, (M, 1440 - 108 - 70), 'Pesos colombianos. Hasta las 11:59 p. m. Cursos solo para médicos titulados.', hel('regular', 27), 'blanco', ancho_max=CW, interlinea=1.28); return im
if __name__ == '__main__':
    sel = sys.argv[1:]
    for n, f in (('02', s2), ('03', s3), ('04', s4), ('05', s5), ('06', s6), ('07ene', e7)):
        if sel and n not in sel: continue
        B.guardar(f(), f'{OUT}/{n}-v3.png')
