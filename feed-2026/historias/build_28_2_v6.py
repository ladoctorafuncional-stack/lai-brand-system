"""LAI historia 28-2 v4 (a: oscura, b: clara). Escena fotográfica compuesta SOLO con fotos del banco (sin IA):
vial completo (chlffg) sobre su superficie con sombra/reflejo propios, fundido en un fondo de moléculas de vidrio (oxuixb) desenfocado.
Textos sin cambios; más aire entre el conector y la pregunta. NO publicar."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_historias_lai_v3 import *
import numpy as np
def escena(var):
    vi = Image.open(NV + 'chlffgchlffgchlf.jpg').convert('RGB')
    s = 0.41; vi = vi.resize((round(vi.width*s), round(vi.height*s)), Image.LANCZOS)        # 706 x 1266
    vi = vi.filter(ImageFilter.UnsharpMask(radius=3, percent=150, threshold=2))              # bordes del vidrio y tapa más definidos
    a = np.asarray(vi).astype(float)
    pad = (W - vi.width)//2
    a = np.pad(a, ((0, 0), (pad, W-vi.width-pad), (0, 0)), mode='edge')                     # prolonga la pared/superficie lisa
    cap = Image.fromarray(a.astype('uint8')).filter(ImageFilter.GaussianBlur(0))
    # lado: la extensión por borde se suaviza
    cap = Image.fromarray(a.astype('uint8'))
    sd = np.asarray(cap.filter(ImageFilter.GaussianBlur(22))).astype(float)
    xs = np.arange(W)[None, :, None]; ext = np.clip((np.minimum(xs-pad, W-pad-xs))/-60.0+1, 0, 1)   # 1 fuera de la foto
    a = a*(1-ext*0) ; a = a*(1-ext) + sd*ext
    ph = Image.fromarray(a.astype('uint8'))
    bg = Image.open(NV + 'oxuixboxuixboxui.jpg').convert('RGB'); r = H/bg.height
    bg = bg.resize((round(bg.width*r), H), Image.LANCZOS).crop((0, 0, W, H)).filter(ImageFilter.GaussianBlur(7))
    top = H - ph.height
    full = bg.copy(); full.paste(ph, (0, top))
    m = np.zeros((H, W), float); y = np.arange(H)[:, None]
    m[:] = np.clip((y-top-40)/320, 0, 1)                                                      # fundido superior hacia las moléculas
    out = np.asarray(bg).astype(float)*(1-m[..., None]) + np.asarray(full).astype(float)*m[..., None]
    return Image.fromarray(out.astype('uint8')), top
def grade(im, stops, g=1.0):
    a = np.asarray(im.convert('L')).astype(float)/255.; a = np.clip((a-.08)/.86, 0, 1)**g
    xs = [p for p, _ in stops]; out = np.zeros(a.shape+(3,))
    for c in range(3): out[..., c] = np.interp(a, xs, [col[c] for _, col in stops])
    return Image.fromarray(out.astype('uint8'))
def sombra(im, top):
    base_y = top + int(.752*1156)
    sh = Image.new('L', (W, H), 0); d = ImageDraw.Draw(sh)
    d.ellipse((W//2-170, base_y-6, W//2+260, base_y+24), fill=150); sh1 = sh.filter(ImageFilter.GaussianBlur(10))
    sh = Image.new('L', (W, H), 0); d = ImageDraw.Draw(sh); d.ellipse((W//2-105, base_y-10, W//2+115, base_y+12), fill=230); sh2 = sh.filter(ImageFilter.GaussianBlur(6))
    m = np.maximum(np.asarray(sh1).astype(float), np.asarray(sh2).astype(float))/255.*.62
    a = np.asarray(im).astype(float); col = np.array([40, 48, 200.])
    a = a*(1-m[..., None]) + col*m[..., None]; return Image.fromarray(a.astype('uint8'))
def glow(im, cx, cy, rad, col, k):
    a = np.asarray(im).astype(float); yy, xx = np.mgrid[0:H, 0:W]
    d = np.clip(1-np.sqrt((xx-cx)**2+(yy-cy)**2)/rad, 0, 1)**2*k
    for c in range(3): a[..., c] = a[..., c] + (255-a[..., c])*d*(col[c]/255.)
    return Image.fromarray(np.clip(a, 0, 255).astype('uint8'))
def texto(im, y, dark):
    col = 'blanco' if dark else 'navy'; hc = 'cian' if dark else '#2830B0'
    y = titulo2(im, M, y, [[('Te preguntan por un péptido.', 64, 'n', {})]], col)
    y1 = titulo2(im, M, y+28, [[('¿Qué buscas', 124, 'g', {'texto': hc})]], col)
    y = titulo2(im, M, y1-30+20, [[('primero?', 124, 'g', {'texto': hc})]], col)
    return B.parrafo(im, (M, y+26), '¿La dosis o el ensayo? Respóndenos por mensaje.', hel('regular', 42), col, ancho_max=CW, interlinea=1.34)
def v4a():
    im, top = escena('a')
    im = grade(im, [(0, (9, 5, 44)), (.35, (27, 20, 100)), (.7, (54, 64, 215)), (1, (183, 255, 248))], 3.0)
    im = glow(im, 1080, 1250, 620, (0, 246, 227), .42); im = glow(im, 0, 1500, 560, (210, 210, 252), .22)
    veil_t(im, 960, 1130, 225); L.aire_grano(im, 3); L.logo_tl(im, 'horizontal-blanco', 250); texto(im, 475, True); return im
def v4b():
    im, top = escena('b')
    im = grade(im, [(0, (14, 10, 70)), (.4, (70, 82, 214)), (.78, (205, 208, 252)), (1, (255, 255, 255))], 1.7)
    im = sombra(im, top)
    im = glow(im, 1080, 900, 760, (0, 246, 227), .45); im = glow(im, 0, 1500, 700, (210, 210, 252), .5)
    veil_t(im, 700, 1060, 175, 'blanco'); L.aire_grano(im, 2); L.logo_tl(im, 'horizontal-navy', 250); texto(im, 475, False); return im
if __name__ == '__main__':
    for n, f in (('28-2-v6', v4b),): B.guardar(f(), f'{A.OUT}/{n}.png')
