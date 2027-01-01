"""Historias LAI 30-31 dic. Solo diseño; NO publicar. Sin foto → *-PENDIENTE-foto.png."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_historias_lai import *
from PIL import ImageDraw
def tarjeta(im, x, y, w, h, fill=(255, 255, 255), line=(54, 64, 215)):
    d = ImageDraw.Draw(im); d.rounded_rectangle((x, y, x+w, y+h), 40, fill=fill, outline=line, width=3)
def ref(im, y, txt, dark=False):
    return B.parrafo(im, (M, y), txt, hel('regular', 26), 'blanco' if dark else 'navy', ancho_max=CW, interlinea=1.3)
def s30_1():
    im = osc(7); texto_hist(im, 520, ['¿La metformina'], ['alarga la vida?'], 'Piensa tu respuesta. A las 2 te mostramos dos estudios que no coinciden.', True, 'cian', hpx=130); return im
def s30_2():
    im = clar(); y = texto_hist(im, 420, ['Misma pregunta,'], ['dos respuestas.'], None, False, '#2830B0', hpx=130)
    cw = (CW - 28)//2; y0 = y + 70; ch = 260
    for k, t in enumerate(['Reino Unido, 2014: con metformina vivieron más que sus controles sin diabetes [1].', 'Dinamarca, 2022: más mortalidad, IRR ajustada 1,32 [2].']):
        x = M + k*(cw+28); tarjeta(im, x, y0, cw, ch, line=(54, 64, 215) if k == 0 else (27, 20, 100))
        B.parrafo(im, (x+28, y0+36), t, hel('regular', 34 if k == 0 else 36), 'navy', ancho_max=cw-56, interlinea=1.34)
    ref(im, y0 + ch + 80, '[1] Bannister CA, et al. Diabetes Obes Metab. 2014;16(11):1165-73. doi:10.1111/dom.12354<br>[2] Keys MT, et al. Int J Epidemiol. 2022;51(6):1886-98. doi:10.1093/ije/dyac200'.replace('<br>', ' '))
    return im
def s30_3():
    im = B.lienzo('story', 'blanco'); L.aire_grano(im, 2); L.logo_tl(im, 'horizontal-navy', 250)
    texto_hist(im, 560, ['Los dos son'], ['observacionales.'], 'Ninguno prueba causa. Por eso el comparador importa tanto como el resultado.', False, '#2830B0', hpx=130); return im
def s31_1():
    im = clar(); y = texto_hist(im, 400, ['Tres preguntas para'], ['leer un estudio.'], None, False, '#2830B0', barra='cian', hpx=130)
    d = ImageDraw.Draw(im); y += 90
    for k, q in enumerate(['¿A quién estudiaron?', '¿Contra qué lo compararon?', '¿Qué midieron?']):
        yy = y + k*190; d.rounded_rectangle((M, yy, M+CW, yy+150), 75, fill=(255, 255, 255), outline=(54, 64, 215), width=3)
        d.ellipse((M+22, yy+22, M+128, yy+128), fill=(27, 20, 100)); f = lat('bold', 64); w = ancho_texto(str(k+1), f)
        B.texto(im, (M+75-w/2, yy+75-40), str(k+1), f, 'blanco') if hasattr(B, 'texto') else None
        B.parrafo(im, (M+160, yy+44), q, hel('regular', 44), 'navy', ancho_max=CW-190, interlinea=1.2)
    return im
def s31_2():
    im = B.lienzo('story', 'blanco'); L.aire_grano(im, 2); L.logo_tl(im, 'horizontal-navy', 250)
    texto_hist(im, 520, ['¿Qué tema quieres'], ['dominar en 2027?'], 'Escríbenos. Con lo que más se repita preparamos contenido para enero.', False, '#2830B0', hpx=130); return im
def s31_3():
    im = osc(9); texto_hist(im, 760, ['Feliz año,'], ['colega.'], 'Gracias por estudiar con nosotros en 2026.', True, 'cian', hpx=190, cpx=84); return im
ST2 = [('30-1-PENDIENTE-foto', s30_1), ('30-2', s30_2), ('30-3', s30_3), ('31-1', s31_1), ('31-2-PENDIENTE-foto', s31_2), ('31-3-PENDIENTE-foto', s31_3)]
if __name__ == '__main__':
    for n, f in ST2: B.guardar(f(), f'{OUT}/{n}.png')
    S = Image.new('RGB', (6 * 364, 648), (30, 30, 30))
    for k, (n, f) in enumerate(ST2): S.paste(Image.open(f'{OUT}/{n}.png').resize((360, 640)), (k * 364, 0))
    S.save('/tmp/claude-0/s/972431650956/scratchpad/lai_h2.jpg', quality=88)
