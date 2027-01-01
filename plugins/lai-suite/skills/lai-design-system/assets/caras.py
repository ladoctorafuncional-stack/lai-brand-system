"""Detector de caras para los auditores (regla 13, 28-dic-2026): el logo y el texto nunca van sobre una cara.
Requiere OpenCV < 5 (opencv-python-headless==4.10.0.84 trae CascadeClassifier); con OpenCV 5.x no hay cascadas y el chequeo se omite con un aviso.
Cascadas Haar (OpenCV, licencia Apache-2.0) incluidas junto a este archivo."""
import os
D = os.path.dirname(os.path.abspath(__file__))
try:
    import cv2, numpy as np
    _F = cv2.CascadeClassifier(D + '/haarcascade_frontalface_alt2.xml'); _P = cv2.CascadeClassifier(D + '/haarcascade_profileface.xml')
    DISPONIBLE = not _F.empty() and not _P.empty()
except Exception:
    DISPONIBLE = False
def caras(im, minfrac=0.045):
    """cajas (x, y, w, h) de las caras (frontales y de perfil) de una imagen PIL; [] si no hay detector"""
    if not DISPONIBLE: return []
    g = cv2.equalizeHist(cv2.cvtColor(np.asarray(im.convert('RGB')), cv2.COLOR_RGB2GRAY)); W = g.shape[1]; mn = int(W * minfrac)
    out = [tuple(map(int, b)) for b in _F.detectMultiScale(g, 1.08, 4, minSize=(mn, mn))]
    out += [tuple(map(int, b)) for b in _P.detectMultiScale(g, 1.08, 4, minSize=(mn, mn))]
    out += [(W - int(b[0]) - int(b[2]), int(b[1]), int(b[2]), int(b[3])) for b in _P.detectMultiScale(cv2.flip(g, 1), 1.08, 4, minSize=(mn, mn))]
    # una caja que contiene por completo a otra detección mucho más chica es un falso positivo grande (torso, hombro): se descarta
    def dentro(p, q): return p[0] >= q[0]-2 and p[1] >= q[1]-2 and p[0]+p[2] <= q[0]+q[2]+2 and p[1]+p[3] <= q[1]+q[3]+2
    return [q for q in out if not any(p is not q and p[2] * p[3] * 2.2 < q[2] * q[3] and dentro(p, q) for p in out)]
def toca(caja, cara, pad=0.12):
    """¿la caja (x0, y0, x1, y1) pisa la cara (x, y, w, h)? (se reduce la cara un 12 % por lado)"""
    x, y, w, h = cara; x0, y0, x1, y1 = x + pad*w, y + pad*h, x + (1-pad)*w, y + (1-pad)*h
    return min(caja[2], x1) > max(caja[0], x0) and min(caja[3], y1) > max(caja[1], y0)
