"""Carrusel LAI (academia) miércoles 30 dic — «¿La metformina alarga la vida?» 6 láminas, 1080x1440. BORRADOR: textos sin aprobar. No publicar."""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE + '/../compendio-con-fichas')
import build_compendio as C
from build_compendio import titulo2, B, L, W, H, M, CW, hel, lat, texto, Image
OUT = HERE + '/out'; os.makedirs(OUT, exist_ok=True)
NB = '/home/user/lci-brand-system/plugins/lci-fotos/skills/lci-banco-fotos/fotos/nuevas-2026-10-25/'
def foto(n, centro=(0.5, 0.5)):
    g = L.foto_cubrir(NB + n, (W, H), mono=False, centro=centro)
    tri = B.tritono(g, sombra='#09052C', medio='#3640D7', luz='#FFFFFF'); return Image.blend(B.duotono(g, sombra='#141428', luz='#FFFFFF').convert('RGB'), tri, .6)
def fondo_osc(sem):
    im = B.lienzo('c1440', 'indigo_hondo'); im.paste(B.degradado((W, H), 'malla_profunda'), (0, 0)); B.patron_lai(im, 'blanco', 12, semilla=sem)
    B.velo(im, (0, 0, W, 520), 'indigo_hondo', desde=120, hasta=0); L.aire_grano(im, 4); L.logo_tl(im); return im
def fondo_cl(): 
    im = B.lienzo('c1440', 'gris_fondo'); im.paste(B.degradado((W, H), 'malla_clara'), (0, 0)); L.aire_grano(im, 3); L.logo_tl(im, 'horizontal-navy'); return im
def cuerpo(im, y, txt, color, tam=38): return B.parrafo(im, (M, y), txt, hel('regular', tam), color, ancho_max=CW, interlinea=1.38)

def l1():
    im = B.lienzo('c1440', 'indigo_hondo'); im.paste(foto('Gemini_Generated_Image_quwzk5quwzk5quwz.jpg'), (0, 0))
    B.velo(im, (0, 0, W, 520), 'indigo_hondo', desde=235, hasta=0); B.velo(im, (0, 640, W, H), 'indigo_hondo', desde=0, hasta=250)
    L.aire_grano(im); L.logo_tl(im)
    titulo2(im, M, 860, [[('¿La metformina', 90, 'n', {})], [('alarga la vida?', 118, 'g', {'barra': 'cian', 'texto': 'indigo_hondo'})]], 'blanco')
    return im
def stat(osc, hook, tam, txt, extra=None, ref=''):
    im = fondo_osc(3) if osc else fondo_cl()
    y = titulo2(im, M, 500, [[(hook, tam, 'g', {'barra': 'cian' if osc else 'lila', 'texto': 'indigo_hondo' if osc else 'navy'})]], 'blanco' if osc else 'navy')
    y = cuerpo(im, y + 40, txt, 'blanco' if osc else 'navy', 44)
    if extra: y = B.parrafo(im, (M, y + 22), extra, hel('bold', 44), 'menta' if osc else 'azul', ancho_max=CW, interlinea=1.38)
    texto(im, (M, 1215), ref, hel('regular', 24), 'lila' if osc else 'navy')
    return im
def l2(): return stat(False, '78.241', 200, 'personas con diabetes tipo 2. Con metformina sobrevivieron más que controles sin diabetes [1].', None, '[1] doi:10.1111/dom.12354')
def l3(): return stat(True, '1,32', 230, 'En Dinamarca pasó lo contrario: más mortalidad que sin diabetes (IRR ajustada; IC 95 %: 1,16 a 1,50) [2].', 'Los dos son observacionales.', '[2] doi:10.1093/ije/dyac200')
def l4(): return stat(False, '12 semanas', 150, 'En mayores atenuó la mejoría del VO2 máx con ejercicio. Ensayo aleatorizado, 53 participantes [3].', None, '[3] doi:10.1111/acel.12880')
def l5():
    im = fondo_osc(5)
    y = titulo2(im, M, 400, [[('Una hipótesis,', 96, 'n', {})], [('no una indicación.', 100, 'g', {'barra': 'cian', 'texto': 'indigo_hondo'})]], 'blanco')
    cuerpo(im, y + 36, 'Falta un ensayo con desenlaces duros.', 'menta', 44)
    return im
def l6():
    im = B.lienzo('c1440', 'indigo_hondo'); im.paste(foto('Gemini_Generated_Image_uqi65euqi65euqi6.jpg'), (0, 0))
    B.velo(im, (0, 0, W, 460), 'indigo_hondo', desde=235, hasta=0); L.vidrio(im, 640, alfa=205); L.aire_grano(im, 3); L.logo_tl(im)
    y = titulo2(im, M, 700, [[('Así se lee,', 90, 'n', {})], [('molécula por molécula.', 80, 'g', {'barra': 'cian', 'texto': 'indigo_hondo'})]], 'blanco')
    cuerpo(im, y + 30, 'Temario en el enlace del perfil.', 'menta', 40)
    for k, t in enumerate(['[1] doi:10.1111/dom.12354', '[2] doi:10.1093/ije/dyac200', '[3] doi:10.1111/acel.12880']): texto(im, (M, 1130 + k * 36), t, hel('regular', 24), 'lila')
    return im
if __name__ == '__main__':
    for i, f in enumerate([l1, l2, l3, l4, l5, l6], 1): B.guardar(f(), f'{OUT}/{i:02d}.png')
    S = Image.new('RGB', (3 * 544, 2 * 724), (30, 30, 30))
    for k in range(6): S.paste(Image.open(f'{OUT}/0{k+1}.png').resize((540, 720)), ((k % 3) * 544, (k // 3) * 724))
    S.save(OUT + '/hoja.jpg', quality=88)
