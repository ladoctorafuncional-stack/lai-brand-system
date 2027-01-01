"""Fondos fotográficos de las láminas 2-6 (v2): fotos del banco LCI / Gemini aprobadas, a sangre, sin IA nueva. NO publicar."""
import numpy as np, cv2
from PIL import Image, ImageFilter, ImageEnhance
BK = '/home/user/lci-brand-system/plugins/lci-fotos/skills/lci-banco-fotos/fotos/cientificas/'
NEU = '/home/user/lci-brand-system/feed-2026/fotos/gemini/neuronas-negro.jpg'
W, H = 1080, 1440
def _cv(img): return np.asarray(img.convert('RGB'))
def clara(nombre, bw, bbox, cx, cy, cool=0.0):
    """Foto de fondo blanco: el cerebro (bbox en px de la foto) queda con ancho bw y centro (cx, cy); el resto se prolonga con el propio borde (sin IA)."""
    im = Image.open(BK + nombre).convert('RGB'); s = bw / (bbox[2] - bbox[0])
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    ox = round(cx - (bbox[0] + bbox[2]) / 2 * s); oy = round(cy - (bbox[1] + bbox[3]) / 2 * s)
    a = _cv(im); t, l = max(oy, 0), max(ox, 0)
    # relleno por réplica del borde + desenfoque fuerte solo fuera de la foto
    pt, pl = max(oy, 0), max(ox, 0); pb = max(H - (oy + im.height), 0); pr = max(W - (ox + im.width), 0)
    big = cv2.copyMakeBorder(a, pt, pb, pl, pr, cv2.BORDER_REPLICATE); bl = cv2.GaussianBlur(big, (0, 0), 45)
    inner = np.zeros(big.shape[:2], np.float32); inner[pt:pt + a.shape[0], pl:pl + a.shape[1]] = 1
    inner = cv2.GaussianBlur(cv2.erode(inner, np.ones((3, 3))), (0, 0), 22)[..., None]
    mix = (big * inner + bl * (1 - inner)).astype(np.uint8)
    x0 = -min(ox, 0); y0 = -min(oy, 0); out = mix[y0:y0 + H, x0:x0 + W]
    out = Image.fromarray(out)
    if out.size != (W, H): out = out.resize((W, H))
    if cool: out = _frio(out, cool)
    return out
def _frio(img, k):
    """Lleva beige y blanco cálido hacia los neutros fríos de la academia (balance de color global, sin tocar la forma)."""
    a = np.asarray(img).astype(float); g = np.array([1 - .02 * k, 1 - .005 * k, 1 + .035 * k]); return Image.fromarray(np.clip(a * g, 0, 255).astype('uint8'))
def oscura(path, escala, cx, cy, sharp=True):
    im = Image.open(path).convert('RGB'); s = escala
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    if sharp: im = im.filter(ImageFilter.UnsharpMask(1.4, 70, 2))
    if im.width < W:   # la foto no llega al borde: se prolonga con su propia última columna (sin IA)
        a = np.asarray(im); im = Image.fromarray(np.concatenate([a, np.repeat(a[:, -1:], W - im.width, 1)], 1))
    ox = round(W / 2 - cx * s); oy = round(H / 2 - cy * s)
    ox = min(0, max(W - im.width, ox)); oy = min(0, max(H - im.height, oy)); return im.crop((-ox, -oy, -ox + W, -oy + H))
if __name__ == '__main__':
    S = '/tmp/claude-0/s/972431650956/scratchpad/v2/'
    L = {2: clara('cerebro-anatomico-base.jpg', 560, (222, 276, 1118, 1064), 920, 560, 1),
         4: clara('cerebro-anatomico-lateral.jpg', 600, (295, 367, 1491, 1424), 900, 600, 1),
         6: clara('cerebro-anatomico-inferior-2.jpg', 520, (277, 182, 1075, 1149), 900, 640, 1)}
    D = {3: oscura(BK + 'resonancia-cerebral.jpg', 1440 / 1350, 760, 640), 5: oscura(NEU, 1440 / 1024, 382, 512)}
    c = Image.new('RGB', (5 * 360, 480), (40, 40, 40))
    for i, k in enumerate([2, 3, 4, 5, 6]): c.paste((L.get(k) or D.get(k)).resize((360, 480)), (i * 360, 0))
    c.save(S + 'bg.jpg', quality=88)
