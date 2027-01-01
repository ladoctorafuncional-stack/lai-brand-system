# -*- coding: utf-8 -*-
"""Iconos de las destacadas, redibujados desde cero con geometría (círculos, rectángulos, rectas, arcos). Mismo dibujo que la biblioteca, trazo único de 10 px, caja 350.
Salida: máscara L del icono a 350 px (lado mayor). Render con Chromium a 4× y reducción."""
import os, io, math
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
FONT = HERE + '/../../plugins/lai-suite/skills/lai-design-system/assets/fonts/lato-latin-700-normal.ttf'
SW = 10
S = f'fill="none" stroke="#000" stroke-width="{SW}" stroke-linecap="round" stroke-linejoin="round"'
M = f'fill="none" stroke="#000" stroke-width="{SW}" stroke-linecap="butt" stroke-linejoin="miter"'
def arc(cx, cy, r, a0, a1):
    p = lambda a: (cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a)))
    (x0, y0), (x1, y1) = p(a0), p(a1); large = 1 if (a1 - a0) % 360 > 180 else 0
    return f'<path d="M{x0:.2f} {y0:.2f} A{r} {r} 0 {large} 1 {x1:.2f} {y1:.2f}" {S}/>'
def live():
    cx, cy = 175, 168
    a = arc(cx, cy, 158, 130, 50) + arc(cx, cy, 134, 127, 53)        # dos arcos concéntricos, abiertos abajo
    tri = f'<path d="M143 124 L143 212 L222 168 Z" {S}/>'             # triángulo simétrico (eje y=168)
    cap = f'<rect x="100" y="270" width="150" height="70" rx="16" {S}/>'
    txt = '<text x="175" y="318" text-anchor="middle" font-family="LatoB" font-weight="700" font-size="42" letter-spacing="3" fill="#000">LIVE</text>'
    return a + tri + cap + txt
def docente():
    head = f'<circle cx="175" cy="62" r="46" {S}/>'
    torso = f'<path d="M158 226 H100 V196 A75 66 0 0 1 250 196 V226 H192" {S}/>'
    mic = '<ellipse cx="175" cy="162" rx="9" ry="15" fill="#000"/><line x1="175" y1="176" x2="175" y2="246" stroke="#000" stroke-width="10"/>'
    lect = f'<rect x="8" y="246" width="334" height="78" {M}/>'
    return head + torso + mic + lect
def calculadora():
    o = f'<rect x="48" y="5" width="254" height="340" rx="16" {S}/><rect x="74" y="28" width="202" height="50" rx="5" {S}/>'
    xs = [74, 147, 220]; k = ''
    for x in xs: k += f'<rect x="{x}" y="98" width="56" height="28" rx="4" {S}/>'
    for y in (142, 206, 270):
        for i, x in enumerate(xs):
            if i == 2 and y == 206: k += f'<rect x="{x}" y="206" width="56" height="112" rx="4" {S}/>'
            elif i == 2 and y == 270: continue
            else: k += f'<rect x="{x}" y="{y}" width="56" height="48" rx="4" {S}/>'
    return o + k
def libros():
    dx, T, t = 165, 10, 44; L, R = 175 - dx, 175 + dx; hy = 95        # rombo superior: T(175,10) R(340,85) B(175,160) L(10,85)
    top = f'<path d="M175 {T} L{R} {T+hy} L175 {T+2*hy} L{L} {T+hy} Z" {M}/>'
    s = ''
    for k in (1, 2, 3): s += f'<path d="M{L} {T+hy+(k-1)*t*0+ (k-1)*t} L{L} {T+hy+k*t} L175 {T+2*hy+k*t} L{R} {T+hy+k*t} L{R} {T+hy+(k-1)*t}" {M}/>' if False else ''
    s += f'<path d="M{L} {T+hy} V{T+hy+3*t} L175 {T+2*hy+3*t} L{R} {T+hy+3*t} V{T+hy}" {M}/>'
    s += f'<path d="M{L} {T+hy+t} L175 {T+2*hy+t} L{R} {T+hy+t}" {M}/><path d="M{L} {T+hy+2*t} L175 {T+2*hy+2*t} L{R} {T+hy+2*t}" {M}/>'
    lab = f'<path d="M148 78 L205 50 L228 62 L171 90 Z" fill="#000"/>'
    tabs = ''.join(f'<line x1="{x}" y1="{T+hy+ (x-L)*hy/dx - 0:.2f}" x2="{x}" y2="{T+hy+(x-L)*hy/dx*0 + ( (x-L)*hy/dx ) + t - 0:.2f}" stroke="#000" stroke-width="{SW}"/>' for x in (60,) ) if False else ''
    return top + lab + s
def enlace():
    g = f'<g transform="rotate(-45 175 175)"><rect x="32" y="133" width="152" height="84" rx="42" {S}/><rect x="166" y="133" width="152" height="84" rx="42" {S}/></g>'
    r = ''
    for ang, r1, r2 in ((100, 112, 152), (135, 108, 150), (170, 112, 152)):
        for sgn in (1, -1):
            c, s_ = math.cos(math.radians(ang)) * sgn, -math.sin(math.radians(ang)) * sgn
            r += f'<line x1="{175+c*r1:.2f}" y1="{175+s_*r1:.2f}" x2="{175+c*r2:.2f}" y2="{175+s_*r2:.2f}" {S}/>'
    return g + r
def certificado():
    cx, cy = 268, 248
    m = f'<mask id="m" maskUnits="userSpaceOnUse" x="0" y="0" width="350" height="350"><rect width="350" height="350" fill="#fff"/><circle cx="{cx}" cy="{cy}" r="52" fill="#000"/></mask>'
    fr = f'<g mask="url(#m)"><rect x="8" y="8" width="334" height="262" rx="6" {S}/><rect x="36" y="36" width="278" height="206" rx="4" {S}/></g>'
    ln = f'<line x1="105" y1="92" x2="245" y2="92" {S}/><line x1="128" y1="128" x2="222" y2="128" {S}/>'
    seal = f'<circle cx="{cx}" cy="{cy}" r="38" {S}/><circle cx="{cx}" cy="{cy}" r="17" {S}/>'
    rib = f'<path d="M248 282 L234 340 L252 330 L266 342 L270 288" {S}/><path d="M{2*cx-248} 282 L{2*cx-234} 340 L{2*cx-252} 330 L{2*cx-266} 342 L{2*cx-270} 288" {S}/>'
    return m + fr + ln + seal + rib
ICONOS = dict(live=live, docente=docente, calculadora=calculadora, libros=libros, **{'enlace-roto': enlace}, certificado=certificado)
def svg(n):
    import base64; css = '@font-face{font-family:LatoB;src:url(data:font/ttf;base64,' + base64.b64encode(open(FONT, 'rb').read()).decode() + ');font-weight:700}'
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="1400" height="1400" viewBox="-25 -25 400 400"><style>{css}</style>{ICONOS[n]()}</svg>'
_br = None
def render_todos(box=350):
    from playwright.sync_api import sync_playwright
    out = {}
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path='/opt/pw-browsers/chromium'); pg = b.new_page(viewport={'width': 1400, 'height': 1400})
        for n in ICONOS:
            pg.set_content('<body style="margin:0;background:transparent">' + svg(n) + '</body>'); pg.wait_for_timeout(300)
            png = pg.screenshot(omit_background=True); a = Image.open(io.BytesIO(png)).convert('RGBA').split()[3]
            a = a.crop(a.getbbox()); k = box / max(a.size)
            out[n] = a.resize((round(a.width * k), round(a.height * k)), Image.LANCZOS)
        b.close()
    return out
if __name__ == '__main__':
    d = render_todos(); os.makedirs(HERE + '/iconos_limpios', exist_ok=True)
    for n, m in d.items(): m.save(f'{HERE}/iconos_limpios/{n}_mask.png'); print(n, m.size)
    c = Image.new('L', (1800, 1200), 255)
    for i, n in enumerate(ICONOS):
        im = Image.eval(d[n], lambda v: 255 - v); big = im.resize((im.width * 5 // 3, im.height * 5 // 3), Image.LANCZOS); c.paste(big, ((i % 3) * 600 + 10, (i // 3) * 600 + 10))
    c.save('/tmp/claude-0/s/972431650956/scratchpad/dest/svg_sheet.png')
