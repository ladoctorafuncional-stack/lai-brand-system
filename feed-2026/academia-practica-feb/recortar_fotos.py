# -*- coding: utf-8 -*-
"""Recortes de las 7 fotos nuevas (Drive › FOTOS, 29 ago). Los originales NO van al repo (público).
Uso: python3 recortar_fotos.py <carpeta_originales> <carpeta_salida>   (originales nombrados 165A4302.jpg …, ya girados)
Cajas en píxeles del original girado. Pantalla proyectada: se apaga (desenfoque + índigo) para que no se lea; carné: se desenfoca."""
import sys, os, numpy as np
from PIL import Image, ImageFilter, ImageOps
SRC, OUT = sys.argv[1], sys.argv[2]
INDIGO = np.array([20, 16, 78], float)
CAJAS = {  # pieza: (id, (x0,y0,x1,y1), y_max_pantalla_en_original | None, caja_carne | None)
 'c3': ('165A4302', (2189, 750, 4619, 3990), 2000, None),   # x0 corrido 2880→2189: la cabeza del Dr. queda a la derecha del logo
 'c4': ('165A4286', (3240, 1095, 5400, 3975), 2000, None),
 'c5': ('165A9130', (640, 600, 4000, 5080), None, None),    # sin el pendón +Wellness (x0 330→640, ancho 3360 = borde derecho del original) y y0 1140→600: la cara del Dr. sale del logo
 'h1': ('165A4292', (2500, 3030, 4000, 5700), None, None),
 'h2': ('165A4280', (1440, 3400, 2580, 5427), None, None),
 'h3': ('165A4324', (3330, 90, 5520, 3980), 2000, None),
 'h4': ('165A4401', (30, 1770, 1305, 4038), None, (900, 3690, 1190, 4030)),
}
def apagar_pantalla(im, y_max_local):
    a = np.asarray(im).astype(float); H, W, _ = a.shape
    mn, mx = a.min(2), a.max(2)
    m = ((mn > 150) & ((mx - mn) < 24)).astype(np.uint8) * 255
    m[int(y_max_local):, :] = 0
    mk = Image.fromarray(m).filter(ImageFilter.MaxFilter(15)).filter(ImageFilter.GaussianBlur(14))
    k = np.asarray(mk).astype(float)[..., None] / 255
    bl = np.asarray(im.filter(ImageFilter.GaussianBlur(40))).astype(float)
    dark = bl * 0.12 + INDIGO * 0.5
    return Image.fromarray((a * (1 - k) + dark * k).clip(0, 255).astype(np.uint8))
for n, (fid, box, ys, carne) in CAJAS.items():
    im = ImageOps.exif_transpose(Image.open(os.path.join(SRC, fid + '.jpg'))).convert('RGB')
    if carne:
        c = im.crop(carne).filter(ImageFilter.GaussianBlur(28)); im.paste(c, carne[:2])
    c = im.crop(box)
    if ys: c = apagar_pantalla(c, ys - box[1])
    c.save(os.path.join(OUT, n + '_raw.jpg'), quality=95); print(n, fid, c.size)
