"""LAI academia — A1 (31 dic, 4 láminas, SPRINT) y A2 (1 ene, 1 lámina con persona). 1080x1440. Textos SIN aprobar: solo para mostrar. NO publicar ni programar."""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE + '/../compendio-con-fichas'); sys.path.insert(0, HERE + '/../academia-30-dic-metformina')
import build_metformina as MF
from build_compendio import titulo2, B, L, W, H, M, CW, hel, lat, texto, Image
OUT = HERE + '/out'; os.makedirs(OUT, exist_ok=True)
def cuerpo(im, y, txt, color, tam=40, il=1.36, aw=None): return B.parrafo(im, (M, y), txt, hel('regular', tam), color, ancho_max=aw or CW, interlinea=il)
def foto(path, crop=None, off=(0.5, 0.5)):
    im = Image.open(path).convert('RGB')
    if crop: w, h = im.size; im = im.crop((int(crop[0]*w), int(crop[1]*h), int(crop[2]*w), int(crop[3]*h)))
    s = max(W/im.width, H/im.height); im = im.resize((round(im.width*s), round(im.height*s)), Image.LANCZOS)
    x = round((im.width-W)*off[0]); y = round((im.height-H)*off[1]); return im.crop((x, y, x+W, y+H))
REF = '[1] SPRINT Research Group. N Engl J Med. 2015;373(22):2103-16. doi:10.1056/NEJMoa1511939'
def ref(im, color): B.parrafo(im, (M, 1440 - 108 - 52), REF, hel('regular', 22), color, ancho_max=CW, interlinea=1.28)
def cover1():
    im = foto(HERE + '/assets/medico-clipboard.jpg', None, (0.5, 0.3)); B.velo(im, (0, 0, W, 340), 'indigo_hondo', desde=200, hasta=0); B.velo(im, (0, 740, W, H), 'indigo_hondo', desde=0, hasta=240)
    L.logo_tl(im)
    y = titulo2(im, M, 1050, [[('25 % menos riesgo.', 76, 'n', {})], [('¿De cuánto?', 124, 'g', {'barra': 'cian', 'texto': 'indigo_hondo'})]], 'blanco')
    return im
def s2():
    im = MF.fondo_cl()
    y = titulo2(im, M, 440, [[('25 %', 300, 'g', {'texto': '#2830B0'})]], 'navy')
    y = cuerpo(im, y + 28, 'Reducción relativa de eventos cardiovasculares con control intensivo de la presión en SPRINT, 9.361 personas (HR 0,75; IC 95 %: 0,64 a 0,89) [1].', 'navy', 40, 1.36, 800)
    ref(im, 'navy'); return im
def s3():
    im = MF.fondo_osc(3); B.velo(im, (0, 1130, W, H), 'indigo_hondo', desde=0, hasta=215)
    y = titulo2(im, M, 440, [[('0,54', 300, 'g', {'texto': 'cian'})], [('puntos al año.', 84, 'n', {})]], 'blanco')
    y = cuerpo(im, y + 28, 'La misma diferencia en términos absolutos: 1,65 % frente a 2,19 % por año [1].', 'blanco', 40, 1.36, 800)
    ref(im, 'blanco'); return im
def s4():
    im = MF.fondo_cl()
    y = titulo2(im, M, 480, [[('Pregunta siempre', 92, 'n', {})], [('por las dos.', 134, 'g', {'barra': 'cian', 'texto': 'indigo_hondo'})]], 'navy')
    cuerpo(im, y + 40, 'La relativa convence. La absoluta te deja decidir con tu paciente.', 'navy', 40)
    return im
def a2():
    im = foto(HERE + '/assets/mujer-ventana-cafe.jpg', None, (0.8, 0.0)); B.velo(im, (0, 0, W, 330), 'indigo_hondo', desde=170, hasta=0); B.velo(im, (0, 760, W, H), 'indigo_hondo', desde=0, hasta=246)
    L.logo_tl(im)
    y = titulo2(im, M, 960, [[('2027.', 84, 'n', {})], [('Menos protocolos copiados.', 66, 'n', {})], [('Más criterio.', 140, 'g', {'barra': 'cian', 'texto': 'indigo_hondo'})]], 'blanco')
    return im
if __name__ == '__main__':
    for n, f in (('A1-02', s2), ('A1-03', s3), ('A1-04', s4)): B.guardar(f(), f'{OUT}/{n}-v2.png')
    raise SystemExit
    S = Image.new('RGB', (5 * 544, 724), (30, 30, 30))
    for k, n in enumerate(('A1-01', 'A1-02', 'A1-03', 'A1-04', 'A2-01')): S.paste(Image.open(f'{OUT}/{n}.png').resize((540, 720)), (k * 544, 0))
    S.save(OUT + '/hoja.jpg', quality=88)
