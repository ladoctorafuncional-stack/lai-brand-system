# -*- coding: utf-8 -*-
"""Recortes de las 7 fotos nuevas (Drive › FOTOS, 29 ago). Los originales NO van al repo (público).
Uso: python3 recortar_fotos.py <carpeta_originales> <carpeta_salida>   (originales nombrados 165A4302.jpg …, ya girados)
Cajas en píxeles del original girado. Pantalla proyectada: se apaga (desenfoque + índigo) para que no se lea; carné: se desenfoca."""
import sys, os, numpy as np
from PIL import Image, ImageFilter, ImageOps
SRC, OUT = sys.argv[1], sys.argv[2]
INDIGO = np.array([20, 16, 78], float)
CAJAS = {  # pieza: (id, (x0,y0,x1,y1), y_max_pantalla_en_original | None, caja_carne | None)   — v3
 'c3': ('165A4324', (3405, 690, 5886, 3999), 1700, None),
 'c4': ('165A4286', (3180, 705, 5649, 3999), 2050, None),
 'h1': ('165A4292', (2790, 3450, 3999, 5599), None, None),
 'h3': ('165A4298', (2955, 0, 5205, 4000), 1950, None),
}
LISTAS = {'c5': 'LAI-practica-feb-lamina-5-DSC04902.jpg', 'h4': 'LAI-practica-feb-historia-4-DSC05079.jpg'}   # ya recortadas en el Drive (carpeta «LAI · @longevityacademicinstitute»)
def tapar_pantalla(im, y_max_local):
    """Tapa letras y logo de la pantalla con el mismo blanco de la pantalla (cierre morfológico); no recorta ni apaga: no deja borde de luz en las cabezas."""
    import cv2
    a = np.asarray(im); mn, mx = a.min(2).astype(int), a.max(2).astype(int)
    m = (((mn > 135) & ((mx - mn) < 34)) * 255).astype(np.uint8); m[int(y_max_local):, :] = 0
    ker = cv2.getStructuringElement(cv2.MORPH_RECT, (41, 41))
    cerr = cv2.morphologyEx(m, cv2.MORPH_CLOSE, ker)
    k = cv2.GaussianBlur(cerr, (0, 0), 3).astype(float)[..., None] / 255
    fill = cv2.GaussianBlur(cv2.dilate(a, cv2.getStructuringElement(cv2.MORPH_RECT, (51, 51))), (0, 0), 6).astype(float)
    return Image.fromarray((a * (1 - k) + fill * k).clip(0, 255).astype(np.uint8))
for n, (fid, box, ys, carne) in CAJAS.items():
    im = ImageOps.exif_transpose(Image.open(os.path.join(SRC, fid + '.jpg'))).convert('RGB')
    if carne:
        c = im.crop(carne).filter(ImageFilter.GaussianBlur(28)); im.paste(c, carne[:2])
    c = im.crop(box)
    if ys: c = tapar_pantalla(c, ys - box[1])
    c.save(os.path.join(OUT, n + '_raw.jpg'), quality=95); print(n, fid, c.size)
import shutil
for n, f in LISTAS.items():
    shutil.copy(os.path.join(SRC, f), os.path.join(OUT, n + '_raw.jpg')); print(n, f)
