"""Carrusel LAI (academia) 2-3 ene — «¿Péptidos para el cerebro?» 6 láminas, 1080x1440. Textos aprobados por la Dra. NO publicar ni programar: ella aprueba las láminas."""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE + '/../compendio-con-fichas'); sys.path.insert(0, HERE + '/../academia-30-dic-metformina')
import build_metformina as MF
from build_compendio import titulo2, capsula, B, L, W, H, M, CW, hel, lat, texto, Image
OUT = HERE + '/out'; os.makedirs(OUT, exist_ok=True)
CER = HERE + '/assets/cerebro-fotorrealista.png'
def cuerpo(im, y, txt, color, tam=40, il=1.36): return B.parrafo(im, (M, y), txt, hel('regular', tam), color, ancho_max=CW, interlinea=il)
def refs(im, y, lista, color):
    for t in lista: y = B.parrafo(im, (M, y), t, hel('regular', 22), color, ancho_max=CW, interlinea=1.28) + 8
    return y

from build_compendio import lat, ancho_texto
def ft(im, x, base, txt, tam, col): texto(im, (x, base), txt, lat('bold', tam), col, anclaje='ls')
def l1():
    im = B.lienzo('c1440', 'indigo_hondo')
    ph = Image.open(CER).convert('RGB').resize((W, 1440)); top = ph.crop((0, 0, W, 1)).resize((W, 90)); im.paste(top, (0, 0)); im.paste(ph, (0, 50))
    B.velo(im, (0, 0, W, 330), 'indigo_hondo', desde=240, hasta=0); B.velo(im, (0, 860, W, H), 'indigo_hondo', desde=0, hasta=252)
    L.aire_grano(im); L.logo_tl(im)
    capsula(im, M, 880, 'LECTURA CRÍTICA · CEREBRO')
    y = titulo2(im, M, 955, [[('¿Péptidos para', 92, 'n', {})], [('el cerebro?', 134, 'g', {'barra': 'cian', 'texto': 'indigo_hondo'})]], 'blanco')
    B.parrafo(im, (M, y + 10), 'Cuatro nombres que tu paciente ya buscó.\nCuatro niveles de evidencia.', hel('regular', 34), 'menta', ancho_max=CW, interlinea=1.3)
    return im

PROD = os.environ.get('PROD_DIR', '/tmp/claude-0/s/972431650956/scratchpad/prod/')  # fotos de terceros: fuera del repo
def producto(im, nombre, x, y, w, rot=0, dark=False):
    from PIL import ImageFilter
    p = Image.open(PROD + nombre).convert('RGBA'); w = min(w, p.width); p = p.resize((w, round(p.height * w / p.width)), Image.LANCZOS)
    pad = 90; can = Image.new('RGBA', (p.width + 2 * pad, p.height + 2 * pad), (0, 0, 0, 0))
    a = p.split()[3]
    sh = Image.new('RGBA', can.size, (0, 0, 0, 0)); blk = Image.new('RGBA', p.size, (10, 10, 40, 255 if dark else 150)); sh.paste(blk, (pad + 6, pad + 16), a)
    can = Image.alpha_composite(can, sh.filter(ImageFilter.GaussianBlur(16)))
    sh2 = Image.new('RGBA', can.size, (0, 0, 0, 0)); sh2.paste(Image.new('RGBA', p.size, (10, 10, 40, 220 if dark else 110)), (pad + 1, pad + 4), a)
    can = Image.alpha_composite(can, sh2.filter(ImageFilter.GaussianBlur(4)))
    can.alpha_composite(p, (pad, pad))
    if rot: can = can.rotate(rot, expand=True, resample=Image.BICUBIC)
    base = im.convert('RGBA'); base.alpha_composite(can, (x - (can.width - p.width) // 2 - 0, y - (can.height - p.height) // 2)); im.paste(base.convert('RGB'))
def stat(osc, rotulo, hook, tam, ctxt, txt, cierre, ref, hcol, y0=480):
    im = MF.fondo_osc(3) if osc else MF.fondo_cl()
    if osc: B.velo(im, (0, 1130, W, H), 'indigo_hondo', desde=0, hasta=215)
    capsula(im, M, y0 - 110, rotulo, claro=not osc)
    y = titulo2(im, M, y0, [[(hook, tam, 'g', {'texto': hcol})]], 'blanco' if osc else 'navy')
    y = cuerpo(im, y + 28, txt, 'blanco' if osc else 'navy', 40)
    y = B.parrafo(im, (M, y + 24), cierre, hel('bold', 42), 'menta' if osc else 'azul', ancho_max=CW, interlinea=1.3)
    refs(im, 1440 - 108 - ref[1], [ref[0]], 'blanco' if osc else 'navy')
    return im
R1 = 'Cui S, Chen N, Yang M, Guo J, Zhou M, Zhu C, et al. Cerebrolysin for vascular dementia. Cochrane Database Syst Rev. 2019;2019(11):CD008900. doi:10.1002/14651858.CD008900.pub3'
R2 = 'Ziganshina LE, Abakumova T, Nurkhametova D, Ivanchenko K. Cerebrolysin for acute ischaemic stroke. Cochrane Database Syst Rev. 2023;10(10):CD007026. doi:10.1002/14651858.CD007026.pub7'
def stat3(osc, rotulo, hook, tam, prod, pw, txt, cierre, rlist, hcol, refy, rot=0, bsz=40, csz=42, ptop=412, stack=False, dy=0, cap=410, gap=14):
    """Producto protagonista. stack: caja bajo la cápsula y cifra debajo (ancho máximo que cabe); si no, cifra a la izquierda y caja a la derecha."""
    while True:
        im = MF.fondo_osc(3) if osc else MF.fondo_cl()
        if osc: B.velo(im, (0, 1130, W, H), 'indigo_hondo', desde=0, hasta=215)
        capsula(im, M, cap, rotulo, claro=not osc)
        p = Image.open(PROD + prod); pw = min(pw, p.width + 40); ph = round(p.height * pw / p.width)
        if stack:
            ptop = 436; y = titulo2(im, M, ptop + ph + 60, [[(hook, tam, 'g', {'texto': hcol})]], 'blanco' if osc else 'navy'); px = M + 6
        else:
            y = titulo2(im, M, cap + 58 + gap, [[(hook, tam, 'g', {'texto': hcol})]], 'blanco' if osc else 'navy'); y = max(y, cap + 58 + gap + ph + 10); px = W - M - pw
        y = cuerpo(im, y + 30, txt, 'blanco' if osc else 'navy', bsz)
        y = B.parrafo(im, (M, y + 20), cierre, hel('bold', csz), 'menta' if osc else 'azul', ancho_max=CW, interlinea=1.3)
        if y <= refy - 26 or pw <= 300: break
        pw -= 10
    producto(im, prod, px, (cap + 58 + gap + 4) if not stack else ptop, pw, rot, osc)
    refs(im, refy, rlist, 'blanco' if osc else 'navy')
    print(prod, 'ancho', pw, 'fin texto', y, 'refs', refy); return im
def l2():
    return stat3(False, 'CEREBROLYSIN · DEMENCIA VASCULAR', '0,36', 180, 'cerebrolysin.png', 468, 'Mejoría cognitiva combinada (SMD; IC 95 %: 0,13 a 0,58) en 3 ensayos con 420 personas. Certeza muy baja [1].', 'Hay señal.\nFalta un ensayo que la confirme.', ['1. ' + R1], '#2830B0', 1232, rot=-1.5, bsz=38, csz=42)
def l3():
    return stat3(True, 'CEREBROLYSIN · ICTUS ISQUÉMICO AGUDO', '2,39', 180, 'cerebrolysin.png', 468, 'Riesgo relativo de eventos adversos graves no fatales (IC 95 %: 1,10 a 5,23). El total de eventos graves no cambió: RR 1,16 (0,81 a 1,66). Sin beneficio en mortalidad: RR 0,96 (0,65 a 1,41) [2].', 'La misma molécula,\notra indicación, otra respuesta.', ['2. ' + R2], 'rojo', 1232, rot=-1.5, bsz=38, csz=42)
def l4():
    return stat3(False, 'CORTEXIN · DETERIORO COGNITIVO VASCULAR', '201', 180, 'cortexin.png', 490, 'Pacientes en un ensayo de 2026, doble ciego y controlado con placebo. Con la dosis más alta mejoraron MoCA y MMSE a los 30 y 60 días [3]. En 2021, una revisión solo había encontrado un ensayo, con 80 personas [4].', 'La señal creció.\nFalta que otro equipo la confirme.', ['3. Shirmanova EV, Cherdak MA, Banko VV, Saverskaya EN, Vozniuk OP, Vaitkus KV. Zh Nevrol Psikhiatr Im S S Korsakova. 2026;126(11):104-11. doi:10.17116/jnevro2026126111104', '4. Alsulaimani RA, Quinn TJ. Cereb Circ Cogn Behav. 2021;2:100012. doi:10.1016/j.cccb.2021.100012'], '#2830B0', 1196, rot=1.5, bsz=32, csz=36)
def l5():
    im = MF.fondo_osc(5); B.velo(im, (0, 1130, W, H), 'indigo_hondo', desde=0, hasta=215)
    capsula(im, M, 410, 'SEMAX')
    b1 = 410 + 58 + 14 + 62
    ft(im, M, b1, 'Mucha biología,', 84, 'blanco'); ft(im, M, b1 + 109, 'pocos ensayos.', 124, 'cian')
    y = b1 + 109 + 21 + 30
    y = B.parrafo(im, (M, y + 30), 'En hipocampo de rata aumentó la proteína BDNF hasta 1,4 veces [5]. En 110 pacientes en rehabilitación tras un ictus se asoció con más BDNF en plasma y mejor índice de Barthel [6].', hel('regular', 36), 'blanco', ancho_max=520, interlinea=1.36)
    print('semax fin texto', y)
    producto(im, 'semax.png', 700, y - 330, 280, 2, True)
    refs(im, 1196, ['5. Dolotov OV, Karpenko EA, Inozemtseva LS, Seredenina TS, Levitskaya NG, Rozyczka J, et al. Brain Res. 2006;1117(1):54-60. doi:10.1016/j.brainres.2006.07.108', '6. Gusev EI, Martynov MYu, Kostenko EV, Petrova LV, Bobyreva SN. Zh Nevrol Psikhiatr Im S S Korsakova. 2018;118(3 Pt 2):61-8. doi:10.17116/jnevro20181183261-68'], 'blanco')
    return im
def l6():
    im = MF.fondo_cl(); capsula(im, M, 410, 'SELANK', claro=True)
    t0 = 410 + 58 + 14
    ft(im, M, t0 + 52, '60 pacientes', 68, 'navy'); ft(im, M, t0 + 148, 'no cierran', 116, '#2830B0'); ft(im, M, t0 + 226, 'la pregunta.', 68, 'navy')
    py = t0 + 226 + 40; ph = round(221 * 600 / 693)
    producto(im, 'selank.png', M + 6, py, 600, -1.5)
    y = py + ph + 34
    y = cuerpo(im, y, 'Un estudio lo comparó con fenazepam en trastornos fóbico-ansiosos y somatomorfos, y describió efecto ansiolítico [7]. Es pequeño y está publicado en ruso.', 'navy', 34)
    y = B.parrafo(im, (M, y + 16), 'Interesante no es lo\nmismo que demostrado.', hel('bold', 38), 'azul', ancho_max=CW, interlinea=1.3)
    print('selank fin texto', y)
    refs(im, 1280, ['7. Medvedev VE, Tereshchenko ON, Israelian AIu, Chobanu IK, Kost NV, Sokolov OIu, et al. Zh Nevrol Psikhiatr Im S S Korsakova. 2014;114(7):17-22. PMID: 25176261'], 'navy')
    return im
def l7():
    im = MF.fondo_osc(7)
    ft(im, M, 891, 'Esto se estudia', 80, 'blanco'); ft(im, M, 997, 'en el módulo 4.', 104, 'cian'); y = 997 + 17 + 30
    y = cuerpo(im, y + 22, 'Nootrópicos biológicos y sintéticos: 8 lecciones sobre mecanismo, evidencia y contraindicaciones.', 'blanco', 36)
    y = B.parrafo(im, (M, y + 22), 'Dra. Carolina Rodríguez Morales, docente.', hel('bold', 32), 'lila', ancho_max=CW, interlinea=1.3)
    B.parrafo(im, (M, y + 26), 'Temario completo en el enlace del perfil.', hel('bold', 38), 'menta', ancho_max=CW, interlinea=1.3)
    return im
SL = [l1, l2, l3, l4, l5, l6, l7]
if __name__ == '__main__':
    for i, f in enumerate(SL, 1): B.guardar(f(), f'{OUT}/{i:02d}.png')
    S = Image.new('RGB', (4 * 544, 2 * 724), (30, 30, 30))
    for k in range(7): S.paste(Image.open(f'{OUT}/0{k+1}.png').resize((540, 720)), ((k % 4) * 544, (k // 4) * 724))
    S.save(OUT + '/hoja.jpg', quality=88)
