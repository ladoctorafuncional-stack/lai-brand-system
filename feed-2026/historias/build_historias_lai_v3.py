"""Historias LAI 28-31 dic · v3. La Dra.: «¿por qué estás utilizando los espacios tan mal usados?… ¿dónde están las imágenes?».
Foto a sangre con el tratamiento índigo de LAI (B.mono_azul), el bloque de texto donde la foto deja aire, sin recuadros,
logo en esquina con aire, renglones juntos. Sin foto no se entrega. NO publicar."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_historias_lai_v2 import *
from PIL import ImageFilter, ImageDraw
import numpy as np
SC = '/tmp/claude-0/s/972431650956/scratchpad/dr/'
LCI = '/home/user/lci-brand-system/'
NV = BK_N = FOT + 'nuevas-2026-10-25/Gemini_Generated_Image_'
CIE = FOT + 'cientificas/'
ASS = '/home/user/lai-brand-system/feed-2026/compendio-con-fichas/assets/'
def cov(img, centro=(.5, .5), escala=None, size=(W, H)):
    r = escala or max(size[0]/img.width, size[1]/img.height)
    n = img.resize((round(img.width*r), round(img.height*r)), Image.LANCZOS)
    cx = max(0, min(n.width-size[0], round(centro[0]*n.width-size[0]/2))); cy = max(0, min(n.height-size[1], round(centro[1]*n.height-size[1]/2)))
    return n.crop((cx, cy, cx+size[0], cy+size[1]))
def ph(path, centro=(.5, .5), escala=None, mono=True, crop=None):
    im = Image.open(path).convert('RGB')
    if crop: w, h = im.size; im = im.crop((int(crop[0]*w), int(crop[1]*h), int(crop[2]*w), int(crop[3]*h)))
    im = cov(im, centro, escala); return B.mono_azul(im) if mono else im
def veil_b(im, y0, y1, a=235, col='indigo_hondo'):     # oscuro hacia abajo
    B.velo(im, (0, y0, W, y1), col, desde=0, hasta=a); B.velo(im, (0, y1, W, H), col, desde=a, hasta=a)
def veil_t(im, y0, y1, a=235, col='indigo_hondo'):     # oscuro hacia arriba
    B.velo(im, (0, 0, W, y0), col, desde=a, hasta=a); B.velo(im, (0, y0, W, y1), col, desde=a, hasta=0)
def base(im, dark=True, y=250):
    L.aire_grano(im, 3); L.logo_tl(im, 'horizontal-blanco' if dark else 'horizontal-navy', y); return im
def shifted(path, dy, mono=True):
    """foto corrida hacia abajo; el hueco superior se prolonga con la fila superior de la propia foto (sin IA)"""
    img = Image.open(path).convert('RGB'); r = max(W/img.width, (H-dy)/img.height) if False else W/img.width
    n = img.resize((W, round(img.height*r)), Image.LANCZOS); top = n.crop((0, 0, W, 1)).resize((W, dy+2)).filter(ImageFilter.GaussianBlur(5))
    cv = Image.new('RGB', (W, H)); cv.paste(top, (0, 0)); cv.paste(n, (0, dy)); return B.mono_azul(cv) if mono else cv
def trio(im, y, hook_lines=None):
    d = ImageDraw.Draw(im)
    for k, q in enumerate(['¿A quién estudiaron?', '¿Contra qué lo compararon?', '¿Qué midieron?']):
        yy = y + k*150
        d.ellipse((M, yy, M+104, yy+104), fill=(54, 64, 215)); f = lat('bold', 58); w = ancho_texto(str(k+1), f)
        texto(im, (M+52-w/2, yy+52+20), str(k+1), f, 'blanco', anclaje='ls')
        B.parrafo(im, (M+136, yy+22), q, hel('regular', 46), 'navy', ancho_max=CW-150, interlinea=1.2)
    return y + 3*150
# 28-1 · foto de la bata en el pasillo (la del carrusel aprobado), a color
def s28_1():
    p0 = ph(LCI + 'feed-2026/perfil-CR/fotos/dra-caminando-pasillo-bata.jpg', (.30, .5), mono=False); dy = 185
    top = p0.crop((0, 0, W, 1)).resize((W, dy+2)).filter(ImageFilter.GaussianBlur(6)); im = Image.new('RGB', (W, H)); im.paste(top, (0, 0)); im.paste(p0.crop((0, 0, W, H-dy)), (0, dy))
    B.velo(im, (0, 0, W, 520), 'indigo_hondo', desde=150, hasta=0)
    B.velo(im, (0, 0, W, H), 'indigo_hondo', desde=45, hasta=45); veil_b(im, 1080, 1300, 228); base(im)
    A.texto_hist(im, 1250, ['Enseño lo que'], ['practico.'], 'Nuevo en el feed: por qué fundé una escuela donde un médico puede preguntar «¿esto tiene ensayos en humanos?». Dra. Carolina Rodríguez.', True, 'cian', hpx=150); return im
# 28-2 · vial sin marca grande de fondo
def s28_2():
    im = shifted(NV + 'chlffgchlffgchlf.jpg', 560); base(im, False)
    A.texto_hist(im, 480, ['Te preguntan por un péptido.'], ['¿Qué buscas', 'primero?'], '¿La dosis o el ensayo? Respóndenos por mensaje.', False, '#1B1464', cpx=64, hpx=120); return im
# 28-3 · práctica real (sala)
def s28_3():
    im = ph(SC + 'sala.jpg', (.80, .5)); veil_t(im, 380, 620, 170); veil_b(im, 880, 1100, 236); base(im)
    A.texto_hist(im, 1130, ['Tu inscripción,'], ['hasta el 7', 'de enero.'], 'Formación en medicina peptídica. $1.620.000 virtual. $3.060.000 con práctica en Medellín. Solo para médicos titulados.', True, 'cian', hpx=130); return im
# 29-1 · la primera versión (le gustó), con los renglones juntos
def s29_1():
    im = B.lienzo('story', 'indigo_hondo'); im.paste(L.foto_cubrir(A.BK + 'k6bwnck6bwnck6bw.jpg', (W, H), centro=(0.5, 0.45)).transpose(Image.FLIP_LEFT_RIGHT), (0, 0))
    B.velo(im, (0, 0, W, 520), 'indigo_hondo', desde=200, hasta=0); B.velo(im, (0, 880, W, H), 'indigo_hondo', desde=0, hasta=248); L.aire_grano(im, 4); L.logo_tl(im, 'horizontal-blanco', 250)
    A.texto_hist(im, 1050, ['Un mecanismo'], ['no es', 'un ensayo.'], 'Que una molécula tenga sentido biológico no prueba que funcione en tu paciente.', True, 'cian', hpx=130); return im
# 29-2 · microscopio
def s29_2():
    im = ph(NV + '2l8j9r2l8j9r2l8j.jpg', (.5, .5)).transpose(Image.FLIP_LEFT_RIGHT); veil_b(im, 960, 1190, 235); base(im, False)
    A.texto_hist(im, 1130, ['¿Células, ratas'], ['o humanos?'], 'Es lo primero que se busca en el resumen, antes de leer la conclusión.', True, 'cian', hpx=130); return im
# 29-3 · las portadas reales de pie sobre un escritorio
def s29_3():
    im = ph(CIE + 'laboratorio-moderno.jpg', (.3, .5)).filter(ImageFilter.GaussianBlur(9))
    desk = 1400; a = np.asarray(im).astype(float)
    y = np.arange(H)[:, None, None]; m = np.clip((y-desk)/60, 0, 1)
    top = np.array([226, 230, 248.]) * (1 - 0.35*np.clip((y-desk)/(H-desk), 0, 1)) ; a = a*(1-m) + top*m
    im = Image.fromarray(a.astype('uint8'))
    def libro(path, w, xl, yb):
        b = Image.open(path).convert('RGB'); h = round(b.height*w/b.width); b = b.resize((w, h), Image.LANCZOS)
        sh = Image.new('RGBA', (w+260, 120), (0, 0, 0, 0)); ImageDraw.Draw(sh).ellipse((40, 40, w+220, 100), fill=(20, 20, 60, 120)); sh = sh.filter(ImageFilter.GaussianBlur(22))
        base_ = im.convert('RGBA'); base_.alpha_composite(sh, (xl-130, yb-60)); c = Image.new('RGBA', (w+22, h), (0, 0, 0, 0)); dc = ImageDraw.Draw(c)
        dc.rectangle((w, 4, w+20, h-1), fill=(18, 14, 90, 255)); dc.rectangle((w, 0, w+22, 6), fill=(232, 232, 245, 255)); c.paste(b, (0, 4)); base_.alpha_composite(c, (xl, yb-h)); im.paste(base_.convert('RGB'))
    libro(ASS + 'libro-modulo-1.jpg', 440, 90, 1640); libro(ASS + 'libro-modulo-3.jpg', 440, 540, 1670)
    B.velo(im, (0, 0, W, 1060), 'blanco', desde=225, hasta=160); B.velo(im, (0, 1060, W, 1200), 'blanco', desde=160, hasta=0); base(im, False)
    A.texto_hist(im, 480, ['12 libros'], ['y sus fichas', 'clínicas.'], 'Cómo actúa, qué se demostró y qué está aprobado, molécula por molécula. $184.000 COP o US$ 53, hasta el 7 de enero.', False, '#2830B0', hpx=130); return im
# 30-1 · paciente mayor en consulta, recorte vertical
def s30_1():
    im = ph(LCI + 'feed-2026/fotos/pacientes/Gemini_Generated_Image_een1d7een1d7een1.jpg', (.70, .5)); veil_b(im, 1040, 1250, 232); base(im, False)
    A.texto_hist(im, 1170, ['¿La metformina'], ['alarga la vida?'], 'Piensa tu respuesta. A las 2 te mostramos dos estudios que no coinciden.', True, 'cian', hpx=130); return im
# 30-2 · laboratorio, dos columnas sin cajas
def s30_2():
    im = ph(CIE + 'laboratorio-moderno.jpg', (.34, .5)); veil_b(im, 780, 1030, 236); base(im, False)
    y = A.texto_hist(im, 960, ['Misma pregunta,'], ['dos respuestas.'], None, True, 'cian', hpx=130)
    cw = (CW-60)//2; y0 = y+36; d = ImageDraw.Draw(im); d.line([(M+cw+30, y0+6), (M+cw+30, y0+230)], fill=(0, 246, 227), width=3)
    for k, t in enumerate(['Reino Unido, 2014: con metformina vivieron más que sus controles sin diabetes [1].', 'Dinamarca, 2022: más mortalidad, IRR ajustada 1,32 [2].']):
        B.parrafo(im, (M+k*(cw+60), y0), t, hel('regular', 36), 'blanco', ancho_max=cw, interlinea=1.34)
    C.ref(im, 1520, '[1] Bannister CA, et al. Diabetes Obes Metab. 2014;16(11):1165-73. doi:10.1111/dom.12354 [2] Keys MT, et al. Int J Epidemiol. 2022;51(6):1886-98. doi:10.1093/ije/dyac200', True); return im
# 30-3 · manos en el laboratorio
def s30_3():
    im = ph(CIE + 'manos-laboratorio.jpg', (.42, .5)); veil_b(im, 1040, 1250, 234); base(im)
    A.texto_hist(im, 1180, ['Los dos son'], ['observacionales.'], 'Ninguno prueba causa. Por eso el comparador importa tanto como el resultado.', True, 'cian', hpx=130); return im
# 31-1 · moléculas claras
def s31_1():
    im = ph(NV + 'oxuixboxuixboxui.jpg', (.5, .12), escala=.98); B.velo(im, (0, 820, W, 1000), 'blanco', desde=0, hasta=170); B.velo(im, (0, 1000, W, H), 'blanco', desde=170, hasta=170); base(im, False)
    y = titulo_t(im, M, 900, [[('Tres preguntas para', 84, 'n', {})], [('leer un estudio.', fit('leer un estudio.', 130, CW-68), 'g', {'barra': 'cian', 'texto': 'indigo_hondo', 'radio': 60, 'padx': 34})]], 'navy')
    trio(im, y+70); return im
# 31-2 · práctica (manos con la tableta)
def s31_2():
    im = ph(SC + 'manos.jpg', (.5, .5)); veil_t(im, 760, 1180, 238); base(im)
    A.texto_hist(im, 480, ['¿Qué tema quieres'], ['dominar en 2027?'], 'Escríbenos. Con lo que más se repita preparamos contenido para enero.', True, 'cian', hpx=130); return im
# 31-3 · práctica (grupo)
def s31_3():
    im = ph(SC + 'grupo.jpg', (.62, .5)); veil_b(im, 1000, 1220, 236); base(im, False)
    A.texto_hist(im, 1130, ['Feliz año,'], ['colega.'], 'Gracias por estudiar con nosotros en 2026.', True, 'cian', hpx=190, cpx=84); return im
ST = [('28-1', s28_1), ('28-2', s28_2), ('28-3', s28_3), ('29-1', s29_1), ('29-2', s29_2), ('29-3', s29_3), ('30-1', s30_1), ('30-2', s30_2), ('30-3', s30_3), ('31-1', s31_1), ('31-2', s31_2), ('31-3', s31_3)]
if __name__ == '__main__':
    sel = sys.argv[1:]
    for n, f in ST:
        if sel and not any(n.startswith(s) for s in sel): continue
        B.guardar(f(), f'{A.OUT}/{n}-v3.png')
