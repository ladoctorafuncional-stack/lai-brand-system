"""LAI academia · 8 ene (4 láminas, desenlaces subrogados), 9 ene (3 láminas, práctica real) y 10 ene (lámina única con persona). 1080x1440.
Foto a sangre con el tratamiento índigo de LAI. Textos SIN aprobar: solo para mostrar. NO publicar ni programar."""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE + '/../academia-30-dic-metformina')
from build_metformina_v3 import *
from build_compendio import ancho_texto
HERE = os.path.dirname(os.path.abspath(__file__)); OUTD = HERE + '/out'
SC = '/tmp/claude-0/s/972431650956/scratchpad/dr/'
GE = '/home/user/lci-brand-system/feed-2026/fotos/'
RE = '[1] Echt DS, et al. N Engl J Med. 1991;324(12):781-8. doi:10.1056/NEJM199103213241201'
def a1():  # PENDIENTE foto «médico frente a un trazo»: provisional con médico revisando exámenes
    im = pic('/home/user/lai-brand-system/feed-2026/compendio-con-fichas/assets/medico-pensando.jpg', (.6, .5), people=True); v_dn(im, 760, 1010, 240); base(im, True)
    y = titulo2(im, M, 1000, [[('Mejoró el examen.', 84, 'n', {})], [('¿Y el paciente?', 128, 'g', {'texto': 'cian'})]], 'blanco'); return im
def a2():
    im = pic(FB + 'cientificas/laboratorio-vintage-1921.jpg', (.5, .5), people=True); v_up(im, 640, 960, 238); base(im, True)
    y = titulo2(im, M, 410, [[('La idea', 84, 'n', {})], [('sonaba bien.', 150, 'g', {'texto': 'cian'})]], 'blanco')
    cu(im, y + 28, 'Después de un infarto, suprimir las extrasístoles debía evitar muertes súbitas. Encainida y flecainida las suprimían.', 'blanco', 40, 900); return im
def a3():
    im = pic(glob.glob(FB + 'nuevas-2026-10-25/Gemini_Generated_Image_f80r88*.jpg')[0], (.5, .62)); v_up(im, 560, 900, 236); base(im, True)
    f1, f2 = lat('bold', 200), lat('regular', 64); gap = 26; y0 = 560
    w1, w2, w3 = ancho_texto('63', f1), ancho_texto('frente a', f2), ancho_texto('26', f1)
    x = M; texto(im, (x, y0), '63', f1, 'cian', anclaje='ls'); x += w1 + gap; texto(im, (x, y0), 'frente a', f2, 'blanco', anclaje='ls'); x += w2 + gap; texto(im, (x, y0), '26', f1, 'cian', anclaje='ls')
    y = cu(im, y0 + 44, 'Muertes con el fármaco y con placebo, entre 1.498 pacientes seguidos 10 meses en promedio [1].', 'blanco', 40, 860)
    rf(im, y + 18, RE, 'blanco'); return im
def a4():
    import glob as g
    im = pic(g.glob('/home/user/lci-brand-system/**/cdc-Y2lUjUiay-o-unsplash.jpg', recursive=True)[0], (.55, .3), people=True, dy=330); v_up(im, 330, 470, 245); v_dn(im, 700, 960, 242); base(im, True)
    y = titulo2(im, M, 900, [[('Un desenlace subrogado', 62, 'n', {})], [('no es el desenlace.', 100, 'g', {'barra': 'cian', 'texto': 'indigo_hondo'})]], 'blanco')
    cu(im, y + 30, 'Antes de formular, pregunta qué midió el estudio: un marcador o lo que le importa a tu paciente.', 'blanco', 40, 860); return im
def b1():
    im = pic(SC + 'sala.jpg', (.78, .5), people=True); v_up(im, 330, 560, 150); v_dn(im, 760, 1010, 240); base(im, True)
    y = titulo2(im, M, 960, [[('27 y 28 de febrero.', 76, 'n', {})], [('Medellín.', 150, 'g', {'texto': 'cian'})]], 'blanco')
    cu(im, y + 24, 'Práctica Clínica Intensiva.', 'menta', 44); return im
def b2():
    im = pic(SC + 'grupo.jpg', (.62, .5), people=True); v_dn(im, 760, 1010, 240); base(im, False if False else True)
    y = titulo2(im, M, 940, [[('Dos días.', 76, 'n', {})], [('Doce médicos.', 130, 'g', {'barra': 'cian', 'texto': 'indigo_hondo'})]], 'blanco')
    cu(im, y + 28, '16 horas presenciales para quienes ya hicieron el programa.', 'blanco', 40, 860); return im
def b3():
    im = pic(SC + 'manos.jpg', (.5, .5), people=True); v_up(im, 640, 1000, 240); base(im, True)
    y = titulo2(im, M, 400, [[('Trae', 84, 'n', {})], [('tu caso difícil.', 128, 'g', {'texto': 'cian'})]], 'blanco')
    cu(im, y + 28, 'Reserva en el enlace del perfil.', 'menta', 44); return im
def c1():
    import glob as g
    im = pic(g.glob('/home/user/lci-brand-system/**/perfil-mujer-bn-claro.jpg', recursive=True)[0], (.5, .5), people=True); v_dn(im, 640, 960, 245); base(im, False)
    y = titulo2(im, M, 880, [[('¿Qué molécula quieres que', 62, 'n', {})], [('leamos en enero?', 108, 'g', {'texto': 'cian'})]], 'blanco')
    cu(im, y + 28, 'Escríbela en los comentarios.', 'menta', 44); return im
import glob
if __name__ == '__main__':
    sel = sys.argv[1:]
    for n, f in (('A8-1-PENDIENTE-foto', a1), ('A8-2', a2), ('A8-3', a3), ('A8-4', a4), ('A9-1', b1), ('A9-2', b2), ('A9-3', b3), ('A10-1', c1)):
        if sel and not any(n.startswith(s) for s in sel): continue
        B.guardar(f(), f'{OUTD}/{n}.png')
