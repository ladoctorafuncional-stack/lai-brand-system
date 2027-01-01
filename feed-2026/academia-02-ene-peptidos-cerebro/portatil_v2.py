"""Portátil realista dibujado en 3D (perspectiva real) con la pantalla del aula (módulo 04 · lección 3) mapeada en el panel. Sin fotos de terceros ni personas. NO publicar."""
import math, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFilter
def rot(p, yaw, pitch):
    x, y, z = p; cy, sy = math.cos(yaw), math.sin(yaw); x, z = x * cy + z * sy, -x * sy + z * cy
    cp, sp = math.cos(pitch), math.sin(pitch); y, z = y * cp - z * sp, y * sp + z * cp; return (x, y, z)
class Cam:
    def __init__(s, yaw, pitch, D=95, f=1000, cx=0, cy=0): s.yaw, s.pitch, s.D, s.f, s.cx, s.cy = math.radians(yaw), math.radians(pitch), D, f, cx, cy
    def __call__(s, p):
        x, y, z = rot(p, s.yaw, s.pitch); k = s.f / (s.D - z); return (s.cx + x * k, s.cy - y * k)
def render(pantalla, yaw=-16, pitch=13, ancho_final=820, ss=3, ang=104):
    cam = Cam(yaw, pitch); BW, BD, BH = 30.0, 21.0, 1.5; SW = 29.0; SH = SW * pantalla.height / pantalla.width
    LH = SH + 1.9; th = math.radians(ang - 90)               # el panel se inclina th hacia atrás
    d = (0, math.cos(th), -math.sin(th)); n = (0, math.sin(th), math.cos(th))          # dirección del panel y normal frontal
    hz = -BD / 2 + 0.6; hy = BH                                # bisagra
    P = lambda x, y, z: cam((x, y, z))
    pts = {}
    def lid(u, v, off=0.0):   # u: -BW/2..BW/2 ; v: 0..LH a lo largo del panel ; off: espesor hacia atrás
        return (u + 0, hy + d[1] * v - n[1] * off, hz + d[2] * v - n[2] * off)
    sc = lambda poly: [(x * ss, y * ss) for x, y in poly]
    # lienzo provisional para medir la caja
    allp = [P(x, y, z) for x in (-BW / 2, BW / 2) for y in (0, BH) for z in (-BD / 2, BD / 2)] + [P(*lid(u, v, o)) for u in (-BW / 2, BW / 2) for v in (0, LH) for o in (0, .75)]
    xs = [p[0] for p in allp]; ys = [p[1] for p in allp]; k = ancho_final / (max(xs) - min(xs)); pad = 120
    ox, oy = -min(xs) * k + pad, -min(ys) * k + pad; Wc = int((max(xs) - min(xs)) * k + 2 * pad); Hc = int((max(ys) - min(ys)) * k + 2 * pad + 40)
    T = lambda x, y, z: (P(x, y, z)[0] * k + ox, P(x, y, z)[1] * k + oy)
    im = Image.new('RGBA', (Wc * ss, Hc * ss), (0, 0, 0, 0)); dr = ImageDraw.Draw(im, 'RGBA')
    poly = lambda pts, col: dr.polygon([(x * ss, y * ss) for x, y in pts], fill=col)
    # sombra sobre la superficie (apoyo): huella de la base desplazada hacia atrás-derecha + sombra ambiental
    foot = [T(x, 0, z) for x, z in [(-BW / 2, -BD / 2), (BW / 2, -BD / 2), (BW / 2, BD / 2), (-BW / 2, BD / 2)]]
    sh = Image.new('RGBA', im.size, (0, 0, 0, 0)); ds = ImageDraw.Draw(sh)
    ds.polygon([((x + 26) * ss, (y + 14) * ss) for x, y in foot], fill=(2, 2, 22, 150)); sh = sh.filter(ImageFilter.GaussianBlur(26 * ss))
    sh2 = Image.new('RGBA', im.size, (0, 0, 0, 0)); ds = ImageDraw.Draw(sh2); ds.polygon([((x + 4) * ss, (y + 3) * ss) for x, y in foot], fill=(0, 0, 14, 210)); sh2 = sh2.filter(ImageFilter.GaussianBlur(5 * ss))
    im = Image.alpha_composite(im, sh); im = Image.alpha_composite(im, sh2); dr = ImageDraw.Draw(im, 'RGBA')
    # base: costado derecho, frente, cubierta
    poly([T(BW / 2, 0, -BD / 2), T(BW / 2, 0, BD / 2), T(BW / 2, BH, BD / 2), T(BW / 2, BH, -BD / 2)], (148, 153, 166, 255))
    poly([T(-BW / 2, 0, BD / 2), T(BW / 2, 0, BD / 2), T(BW / 2, BH, BD / 2), T(-BW / 2, BH, BD / 2)], (176, 181, 192, 255))
    deck = [T(-BW / 2, BH, -BD / 2), T(BW / 2, BH, -BD / 2), T(BW / 2, BH, BD / 2), T(-BW / 2, BH, BD / 2)]; poly(deck, (205, 209, 217, 255))
    dr.line([(x * ss, y * ss) for x, y in [deck[3], deck[2], deck[1]]], fill=(240, 243, 248, 255), width=2 * ss)          # filo de luz en el borde delantero
    # teclado
    kx0, kx1, kz0, kz1 = -13.4, 13.4, -9.2, 1.6; rows = 6; gap = .28
    for r in range(rows):
        z0 = kz0 + (kz1 - kz0) * r / rows + gap / 2; z1 = kz0 + (kz1 - kz0) * (r + 1) / rows - gap / 2
        if r == 0: z1 = z0 + (kz1 - kz0) / rows * .62
        ncol = 14 if r < 5 else 10; kw = (kx1 - kx0) / ncol
        for c in range(ncol):
            x0 = kx0 + c * kw + gap / 2; x1 = kx0 + (c + 1) * kw - gap / 2
            if r == 5 and c == 3: x1 += kw * 3 - gap          # barra espaciadora
            if r == 5 and 3 < c < 6: continue
            q = [T(x0, BH, z0), T(x1, BH, z0), T(x1, BH, z1), T(x0, BH, z1)]; poly(q, (24, 26, 33, 255))
            dr.line([(q[0][0] * ss, q[0][1] * ss), (q[1][0] * ss, q[1][1] * ss)], fill=(70, 74, 86, 255), width=ss)
    tp = [T(-5.0, BH, 3.6), T(5.0, BH, 3.6), T(5.0, BH, 8.8), T(-5.0, BH, 8.8)]; poly(tp, (196, 200, 209, 255)); dr.line([(x * ss, y * ss) for x, y in tp + [tp[0]]], fill=(160, 165, 176, 255), width=ss)
    # panel: espesor (arista superior y derecha), cara trasera no visible; cara frontal con marco, bisel y pantalla
    ol = lambda u, v, o=0.0: T(*lid(u, v, o))
    poly([ol(BW / 2, 0, .75), ol(BW / 2, LH, .75), ol(BW / 2, LH, 0), ol(BW / 2, 0, 0)], (150, 155, 168, 255))
    poly([ol(-BW / 2, LH, 0), ol(BW / 2, LH, 0), ol(BW / 2, LH, .75), ol(-BW / 2, LH, .75)], (226, 229, 236, 255))
    poly([ol(-BW / 2, 0, 0), ol(BW / 2, 0, 0), ol(BW / 2, LH, 0), ol(-BW / 2, LH, 0)], (182, 187, 198, 255))       # marco de aluminio
    m = .14; poly([ol(-BW / 2 + m, m), ol(BW / 2 - m, m), ol(BW / 2 - m, LH - m), ol(-BW / 2 + m, LH - m)], (9, 10, 14, 255))   # bisel
    sx0, sx1 = -SW / 2, SW / 2; sy0 = (LH - SH) - 0.55; sy1 = sy0 + SH
    quad = [ol(sx0, sy1), ol(sx1, sy1), ol(sx1, sy0), ol(sx0, sy0)]
    # pantalla mapeada en perspectiva (supersampleada)
    tex = np.asarray(pantalla.convert('RGB')); h, w = tex.shape[:2]
    Mx = cv2.getPerspectiveTransform(np.float32([[0, 0], [w, 0], [w, h], [0, h]]), np.float32([[x * ss, y * ss] for x, y in quad]))
    wp = cv2.warpPerspective(tex, Mx, (im.width, im.height), flags=cv2.INTER_AREA if False else cv2.INTER_CUBIC)
    mk = np.zeros((im.height, im.width), np.uint8); cv2.fillConvexPoly(mk, np.int32([[x * ss, y * ss] for x, y in quad]), 255)
    # brillo de cristal muy suave (diagonal), sin tocar el texto
    yy, xx = np.mgrid[0:im.height, 0:im.width]; qx = [p[0] * ss for p in quad]; qy = [p[1] * ss for p in quad]
    g = np.clip(((xx - min(qx)) / (max(qx) - min(qx)) * .6 + (yy - min(qy)) / (max(qy) - min(qy)) * .4), 0, 1)
    gl = (np.clip(1 - np.abs(g - .32) / .16, 0, 1) * 10)[..., None]; wp = np.clip(wp.astype(float) + gl, 0, 255).astype('uint8')
    base = np.asarray(im).copy(); mm = mk > 0; base[mm, :3] = wp[mm]; base[mm, 3] = 255; im = Image.fromarray(base)
    # cámara frontal
    cxy = ol(0, LH - .27); ImageDraw.Draw(im).ellipse([cxy[0] * ss - 2.2 * ss, cxy[1] * ss - 2.2 * ss, cxy[0] * ss + 2.2 * ss, cxy[1] * ss + 2.2 * ss], fill=(30, 34, 46, 255))
    im = im.resize((Wc, Hc), Image.LANCZOS); bb = im.getbbox(); return im.crop(bb)
if __name__ == '__main__':
    S = '/tmp/claude-0/s/972431650956/scratchpad/'
    r = render(Image.open(S + 'aula.png')); print(r.size); bg = Image.new('RGB', r.size, (40, 40, 120)); bg.paste(r, (0, 0), r); bg.save(S + 'lap.png')
