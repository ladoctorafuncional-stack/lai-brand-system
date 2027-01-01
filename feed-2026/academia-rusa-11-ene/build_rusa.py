# -*- coding: utf-8 -*-
"""LAI · Carrusel «La escuela rusa de péptidos» (6 láminas, 1080×1440) para el lunes 11-ene-2027. NO publicar ni programar.
Fotos a sangre con su color real (sin tinte, sin oscurecer la foto): velo índigo SOLO bajo el texto de abajo y, donde hace falta, bajo el texto de arriba.
Las fotos (privadas) NO van al repo: RUSA_SRC=<carpeta con l1.jpg … l5.jpg y l6.jpg>. Una lámina por proceso:  python3 build_rusa.py 1 … 6"""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE + '/../academia-practica-feb')
from build_practica_feb import B, L, Bloque, fit, cubrir, veil, CW, M, Image, ancho_texto, lat
SRC = os.environ.get('RUSA_SRC', '/tmp/claude-0/s/972431650956/scratchpad/rusa'); OUT = HERE + '/out'; os.makedirs(OUT, exist_ok=True)
RETRATO = HERE + '/../../plugins/lai-suite/skills/lai-design-system/assets/retratos/carolina-sentada.jpg'  # retrato de marca (público), sin ampliar: cover = x0.50
W, H = 1080, 1440; FY = 1260; CY = 'cian'

def hook(b, lineas, barra, smax, antes=None, gb=17, acento=CY):
    """gancho: todas sus líneas al mismo tamaño (el mayor que cabe); barra cian (resalte) o color cian"""
    s = min(fit(l, 'bold', CW - (36 if barra else 0), smax) for l in lineas)
    for i, l in enumerate(lineas):
        b.titulo(l, s, ('blanco' if acento == 'azul_electrico' else 'navy') if barra else acento, barra=acento if barra else None, antes=antes if i == 0 else 44, gap=17, alto=True, gb=gb)
    return s

def pieza(foto, b, top=None, veil_a=185, top_a=0, logo=('lt', M, 180, 'horizontal-blanco', round(.34 * W)), centro=(.5, .5), escala=None, veil_h=300, top_h=470):
    im = B.lienzo('c1440', 'indigo_hondo'); im.paste(cubrir(foto, (W, H), centro, escala), (0, 0))
    h = b.layout(); y0 = FY - h
    veil(im, y0 - veil_h, y0 + 40, veil_a)
    if top_a: B.velo(im, (0, 0, W, top_h), 'indigo_hondo', desde=top_a, hasta=0)
    an, x, y, nom, anc = logo; B.poner_logo(im, nom, x, y, ancho=anc, anclaje=an)
    L.aire_grano(im, 2) if False else None
    if top: t = top['b']; t.layout(); t.dibujar(im, M, top['y'])
    b.dibujar(im, M, y0)
    return im, y0, h

def par(b, txt, tam=30, antes=36, maxw=CW, color='blanco', peso='regular', lead=1.33):
    b.par([(txt, peso, color)], tam, antes=antes, maxw=maxw, lead=lead); return b

def carrusel(n):
    R = '/rusa'
    if n == 1:
        b = Bloque(); ls = fit('La escuela rusa de péptidos,', 'bold', CW, 64); b.titulo('La escuela rusa de péptidos,', ls, 'blanco')
        hook(b, ['de principio a fin.'], True, 118, antes=44, acento='lila')
        par(b, 'Tres módulos. Y qué tan sólida es la evidencia de cada parte.', 30)
        return pieza(SRC + '/l1.jpg', b, veil_a=190, logo=('rt', 972, 180, 'vertical-blanco', 170), centro=(1, 0), escala=.72)
    if n == 2:
        t = Bloque(); par(t, 'Módulo 4. Cerebro', 34, antes=0, color='menta', peso='bold'); par(t, 'Cerebrolysin, Cortexin, Semax y Selank.', 30, antes=18, maxw=430)
        b = Bloque(); hook(b, ['7 ensayos,', '1.773 personas.'], False, 92, antes=0)
        par(b, 'En ACV isquémico agudo, Cerebrolysin y Cortexin probablemente no cambian la mortalidad. Certeza moderada [1].', 30)
        par(b, '[1] Ziganshina LE, et al. Cochrane. 2023.', 27, antes=22)
        return pieza(SRC + '/l2.jpg', b, top=dict(b=t, y=388), veil_a=185, centro=(0, 0), escala=.78)
    if n == 3:
        t = Bloque(); par(t, 'Módulo 9. Sistema Khavinson', 34, antes=0, color='menta', peso='bold'); par(t, 'Epithalon, Pinealon, Cortagen, Vilon, Thymalin y Thymogen.', 30, antes=18, maxw=450)
        b = Bloque(); hook(b, ['266 personas,', '6 a 8 años.'], True, 92, antes=0, acento='menta')
        par(b, 'Con Thymalin la mortalidad fue la mitad que en el grupo control. Lo publicó el propio instituto de Khavinson. Falta que otros lo repitan [2].', 30)
        par(b, '[2] Khavinson VKh, Morozov VG. 2003.', 27, antes=22)
        return pieza(SRC + '/l3.jpg', b, top=dict(b=t, y=388), veil_a=185, top_a=120)
    if n == 4:
        b = Bloque(); par(b, 'Epithalon', 36, antes=0, color='menta', peso='bold')
        hook(b, ['En células, sí.', 'En pacientes, falta.'], False, 92, antes=23, acento='lila')
        par(b, 'En Londres alargó telómeros en células humanas [3]. Una revisión de 2026 no halló ningún ensayo aleatorizado que demuestre eficacia [4].', 30)
        par(b, '[3] Al-Dulaimi S, et al. 2025. [4] Jain A, et al. 2026.', 27, antes=22)
        return pieza(SRC + '/l4.jpg', b, veil_a=190)
    if n == 5:
        t = Bloque(); par(t, 'Módulo 10. Citomedinas por órgano', 34, antes=0, maxw=400, color='menta', peso='bold', lead=1.2); par(t, 'Cardiogen, Vesugen, Bronchogen, Livagen, Pancragen.', 30, antes=18, maxw=400)
        b = Bloque(); hook(b, ['Mucho laboratorio,', 'pocos pacientes.'], True, 88, antes=0, gb=15, acento='menta')
        par(b, 'Pancragen bajó la glucosa en un estudio con 33 personas con diabetes tipo 2 [5].', 30)
        par(b, '[5] Korkushko OV, et al. 2011.', 27, antes=22)
        return pieza(SRC + '/l5.jpg', b, top=dict(b=t, y=388), veil_a=190, top_a=190, top_h=800)
    if n == 6:
        b = Bloque(); ls = fit('No te pedimos que creas.', 'bold', CW, 74); b.titulo('No te pedimos que creas.', ls, 'blanco')
        hook(b, ['Te enseñamos a leerlos.'], False, 104, antes=44, acento='lila')
        par(b, 'Curso de péptidos. Módulos 4, 9 y 10. Enlace en el perfil.', 30)
        return pieza(RETRATO, b, veil_a=195, top_a=150, logo=('rt', 972, 180, 'vertical-blanco', 170))

if __name__ == '__main__':
    for a in sys.argv[1:]:
        im, y0, h = carrusel(int(a)); f = B.auditar(im)
        print('rusa-%s' % a, 'bloque y=%d–%d' % (y0, y0 + h), 'AUDITOR:', 'OK' if not f else f)
        B.guardar(im, f'{OUT}/rusa-{a}.png', auditoria=False)
