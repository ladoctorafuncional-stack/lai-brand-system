"""Muestra lámina 2 como composición fotográfica (caja real sobre la mesa de laboratorio). NO publicar."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_peptidos_cerebro import *
import numpy as np
from PIL import ImageFilter, ImageDraw
LAB = '/home/user/lci-brand-system/plugins/lci-fotos/skills/lci-banco-fotos/fotos/cientificas/laboratorio-moderno.jpg'
def coefs(src, dst):
    A = []; b = []
    for (x, y), (u, v) in zip(dst, src):
        A += [[x, y, 1, 0, 0, 0, -u*x, -u*y], [0, 0, 0, x, y, 1, -v*x, -v*y]]; b += [u, v]
    return np.linalg.solve(np.array(A, float), np.array(b, float))
def caja_en_mesa(im, nombre, x, ybase, w, yaw=0.045, tint=(0.93, 0.96, 1.0), refl=0.16):
    """Caja apoyada en la mesa: perspectiva leve, canto lateral, sombra de contacto, sombra suave y reflejo tenue."""
    p = Image.open(PROD + nombre).convert('RGBA'); w = min(w, p.width + 40); h = round(p.height * w / p.width); p = p.resize((w, h), Image.LANCZOS)
    a = np.asarray(p).astype(float); a[..., :3] = np.clip(a[..., :3] * np.array(tint) * np.linspace(1.0, 0.88, w)[None, :, None], 0, 255); p = Image.fromarray(a.astype('uint8'))
    pad = 120; cw, ch = w + 2 * pad, h + 2 * pad + 140; X0, Y0 = pad, pad
    rh = yaw * h; dst = [(X0, Y0), (X0 + w, Y0 + rh), (X0 + w, Y0 + h - rh), (X0, Y0 + h)]
    c = coefs([(0, 0), (w, 0), (w, h), (0, h)], dst)
    front = p.transform((cw, ch), Image.PERSPECTIVE, c, Image.BICUBIC)
    base = Y0 + h - rh * 0.5  # línea de apoyo media
    can = Image.new('RGBA', (cw, ch), (0, 0, 0, 0)); d = ImageDraw.Draw(can)
    # sombra suave (luz de arriba-izquierda → cae a la derecha y hacia atrás)
    sh = Image.new('RGBA', (cw, ch), (0, 0, 0, 0)); ds = ImageDraw.Draw(sh)
    ds.polygon([(X0 + 14, Y0 + h - rh), (X0 + w + 14, Y0 + h - rh), (X0 + w + 120, Y0 + h - rh - 34), (X0 + 120, Y0 + h - rh - 34)], fill=(20, 35, 65, 130))
    can = Image.alpha_composite(can, sh.filter(ImageFilter.GaussianBlur(22)))
    # reflejo tenue sobre la mesa
    rf = front.transpose(Image.FLIP_TOP_BOTTOM).crop((0, ch - (Y0 + h + 0) - 0, cw, ch)) if False else None
    fl = front.crop((0, Y0, cw, Y0 + h)).transpose(Image.FLIP_TOP_BOTTOM); fl = fl.crop((0, 0, cw, int(h * 0.45)))
    al = np.linspace(refl, 0, fl.height)[:, None]; fa = np.asarray(fl).astype(float); fa[..., 3] = fa[..., 3] * al; fl = Image.fromarray(fa.astype('uint8')).filter(ImageFilter.GaussianBlur(3))
    can.alpha_composite(fl, (0, Y0 + h - 2))
    # sombra de contacto
    ct = Image.new('RGBA', (cw, ch), (0, 0, 0, 0)); dc = ImageDraw.Draw(ct); dc.rectangle((X0 + 2, Y0 + h - rh - 3, X0 + w + 6, Y0 + h - rh + 6), fill=(8, 16, 40, 210))
    can = Image.alpha_composite(can, ct.filter(ImageFilter.GaussianBlur(4)))
    # canto lateral derecho (grosor) en tono oscuro del propio empaque
    col = tuple(int(v * 0.62) for v in np.asarray(p.convert('RGB')).reshape(-1, 3).mean(0)); t = 16
    d.polygon([(X0 + w, Y0 + rh), (X0 + w + t, Y0 + rh - 4), (X0 + w + t, Y0 + h - rh - 6), (X0 + w, Y0 + h - rh)], fill=col + (255,))
    can = Image.alpha_composite(can, front)
    base_im = im.convert('RGBA'); base_im.alpha_composite(can, (x - X0, ybase - (Y0 + h)))
    im.paste(base_im.convert('RGB'))
def veil(im, y0, y1, col=(27, 20, 100), al=0.86):
    a = np.asarray(im).astype(float); a[y0:y1] = a[y0:y1] * (1 - al) + np.array(col) * al; im.paste(Image.fromarray(a.astype('uint8')))
def l2e():
    im = L.foto_cubrir(LAB, (W, H), centro=(0.23, 0.5)).convert('RGB')
    L.logo_tl(im, 'horizontal-navy', 180)
    veil(im, 340, 1000)
    capsula(im, M, 372, 'CEREBROLYSIN · DEMENCIA VASCULAR', claro=True)
    y = titulo2(im, M, 462, [[('0,36', 190, 'g', {'texto': 'cian'})]], 'blanco')
    y = cuerpo(im, y + 26, 'Mejoría cognitiva combinada (SMD; IC 95 %: 0,13 a 0,58) en 3 ensayos con 420 personas. Certeza muy baja [1].', 'blanco', 36)
    y = B.parrafo(im, (M, y + 20), 'Hay señal.\nFalta un ensayo que la confirme.', hel('bold', 38), 'menta', ancho_max=CW, interlinea=1.3)
    caja_en_mesa(im, 'cerebrolysin.png', 972 - 520, 1196, 520)
    refs(im, 1238, ['1. ' + R1], 'navy')
    return im
if __name__ == '__main__':
    B.guardar(l2e(), OUT + '/02-escena.png')
