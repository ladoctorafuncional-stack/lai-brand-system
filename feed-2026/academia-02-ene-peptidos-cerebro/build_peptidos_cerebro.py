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

def l1():
    im = B.lienzo('c1440', 'indigo_hondo')
    ph = Image.open(CER).convert('RGB').resize((W, 1440)); top = ph.crop((0, 0, W, 1)).resize((W, 90)); im.paste(top, (0, 0)); im.paste(ph, (0, 50))
    B.velo(im, (0, 0, W, 330), 'indigo_hondo', desde=240, hasta=0); B.velo(im, (0, 860, W, H), 'indigo_hondo', desde=0, hasta=252)
    L.aire_grano(im); L.logo_tl(im)
    capsula(im, M, 880, 'LECTURA CRÍTICA · CEREBRO')
    y = titulo2(im, M, 955, [[('¿Péptidos para', 92, 'n', {})], [('el cerebro?', 134, 'g', {'barra': 'cian', 'texto': 'indigo_hondo'})]], 'blanco')
    B.parrafo(im, (M, y + 10), 'Cuatro nombres que tu paciente ya buscó.\nCuatro niveles de evidencia.', hel('regular', 34), 'menta', ancho_max=CW, interlinea=1.3)
    return im

def stat(osc, rotulo, hook, tam, ctxt, txt, cierre, ref, hcol, y0=440):
    im = MF.fondo_osc(3) if osc else MF.fondo_cl()
    capsula(im, M, 330, rotulo, claro=not osc)
    y = titulo2(im, M, y0, [[(hook, tam, 'g', {'texto': hcol})]], 'blanco' if osc else 'navy')
    y = cuerpo(im, y + 28, txt, 'blanco' if osc else 'navy', 40)
    y = B.parrafo(im, (M, y + 24), cierre, hel('bold', 42), 'menta' if osc else 'azul', ancho_max=CW, interlinea=1.3)
    refs(im, 1440 - 108 - ref[1], [ref[0]], 'lila' if osc else 'navy')
    return im
R1 = 'Cui S, Chen N, Yang M, Guo J, Zhou M, Zhu C, et al. Cerebrolysin for vascular dementia. Cochrane Database Syst Rev. 2019;2019(11):CD008900. doi:10.1002/14651858.CD008900.pub3'
R2 = 'Ziganshina LE, Abakumova T, Nurkhametova D, Ivanchenko K. Cerebrolysin for acute ischaemic stroke. Cochrane Database Syst Rev. 2023;10(10):CD007026. doi:10.1002/14651858.CD007026.pub7'
def l2(): return stat(False, 'CEREBROLYSIN · DEMENCIA VASCULAR', '0,36', 300, '', 'Mejoría cognitiva combinada (SMD; IC 95 %: 0,13 a 0,58) en 3 ensayos con 420 personas. Certeza muy baja [1].', 'Hay señal.\nFalta un ensayo que la confirme.', ('1. ' + R1, 100), '#2830B0')
def l3(): return stat(True, 'CEREBROLYSIN · ICTUS ISQUÉMICO AGUDO', '2,39', 300, '', 'Riesgo relativo de eventos adversos graves no fatales (IC 95 %: 1,10 a 5,23). El total de eventos graves no cambió: RR 1,16 (0,81 a 1,66). Sin beneficio en mortalidad: RR 0,96 (0,65 a 1,41) [2].', 'La misma molécula,\notra indicación, otra respuesta.', ('2. ' + R2, 100), 'rojo')
def l4():
    im = MF.fondo_cl(); capsula(im, M, 330, 'CORTEXIN · DETERIORO COGNITIVO VASCULAR', claro=True)
    y = titulo2(im, M, 440, [[('201', 300, 'g', {'texto': '#2830B0'})]], 'navy')
    y = cuerpo(im, y + 28, 'Pacientes en un ensayo de 2026, doble ciego y controlado con placebo. Con la dosis más alta mejoraron MoCA y MMSE a los 30 y 60 días [3]. En 2021, una revisión solo había encontrado un ensayo, con 80 personas [4].', 'navy', 38)
    B.parrafo(im, (M, y + 22), 'La señal creció.\nFalta que otro equipo la confirme.', hel('bold', 42), 'azul', ancho_max=CW, interlinea=1.3)
    refs(im, 1172, ['3. Shirmanova EV, Cherdak MA, Banko VV, Saverskaya EN, Vozniuk OP, Vaitkus KV. Zh Nevrol Psikhiatr Im S S Korsakova. 2026;126(11):104-11. doi:10.17116/jnevro2026126111104', '4. Alsulaimani RA, Quinn TJ. Cereb Circ Cogn Behav. 2021;2:100012. doi:10.1016/j.cccb.2021.100012'], 'navy')
    return im
def l5():
    im = MF.fondo_osc(5); capsula(im, M, 330, 'SEMAX')
    y = titulo2(im, M, 410, [[('Mucha biología,', 84, 'n', {})], [('pocos ensayos.', 124, 'g', {'texto': 'cian'})]], 'blanco')
    y = cuerpo(im, y + 30, 'En hipocampo de rata aumentó la proteína BDNF hasta 1,4 veces [5]. En 110 pacientes en rehabilitación tras un ictus se asoció con más BDNF en plasma y mejor índice de Barthel [6].', 'blanco', 40)
    refs(im, 1160, ['5. Dolotov OV, Karpenko EA, Inozemtseva LS, Seredenina TS, Levitskaya NG, Rozyczka J, et al. Brain Res. 2006;1117(1):54-60. doi:10.1016/j.brainres.2006.07.108', '6. Gusev EI, Martynov MYu, Kostenko EV, Petrova LV, Bobyreva SN. Zh Nevrol Psikhiatr Im S S Korsakova. 2018;118(3 Pt 2):61-8. doi:10.17116/jnevro20181183261-68'], 'lila')
    return im
def l6():
    im = MF.fondo_cl(); capsula(im, M, 330, 'SELANK', claro=True)
    y = titulo2(im, M, 410, [[('60 pacientes', 84, 'n', {})], [('no cierran', 140, 'g', {'texto': '#2830B0'})], [('la pregunta.', 84, 'n', {})]], 'navy')
    y = cuerpo(im, y + 24, 'Un estudio lo comparó con fenazepam en trastornos fóbico-ansiosos y somatomorfos, y describió efecto ansiolítico [7]. Es pequeño y está publicado en ruso.', 'navy', 40)
    B.parrafo(im, (M, y + 22), 'Interesante no es lo\nmismo que demostrado.', hel('bold', 42), 'azul', ancho_max=CW, interlinea=1.3)
    refs(im, 1236, ['7. Medvedev VE, Tereshchenko ON, Israelian AIu, Chobanu IK, Kost NV, Sokolov OIu, et al. Zh Nevrol Psikhiatr Im S S Korsakova. 2014;114(7):17-22. PMID: 25176261'], 'navy')
    return im
def l7():
    im = MF.fondo_osc(7)
    y = titulo2(im, M, 800, [[('Esto se estudia', 80, 'n', {})], [('en el módulo 4.', 104, 'g', {'texto': 'cian'})]], 'blanco')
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
