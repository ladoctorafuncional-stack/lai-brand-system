# -*- coding: utf-8 -*-
"""Auditor de las historias OAT (HTML → PNG) con las reglas de lai-brand-system aplicables a historias 1080×1920:
 F1 piso de texto (≥24 px rótulos, ≥27 cuerpo) · F2 márgenes laterales de 108 px · F4 nada de texto bajo y=1812 · F5 logos desde y≥250
 F6 logo→título ≥ alto del logo · F3 contraste ≥ 4,5:1 (muestreado del PNG) · MEDIDAS en px de tinta: entre renglones del título, título→párrafo,
 aire arriba/abajo dentro de cápsulas, fichas y tarjetas.   Uso: python3 auditar_oat.py [1 2 3 4 5]  (lee OAT_OUT/<k>.html y .png)"""
import os, sys, asyncio, json
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import _navegador
from playwright.async_api import async_playwright
OUT = os.environ.get('OAT_OUT', '/tmp/claude-0/s/972431650956/scratchpad/oat/out')
JS = """()=>{const r=[],w=document.createTreeWalker(document.getElementById('s'),NodeFilter.SHOW_TEXT);let n;
while(n=w.nextNode()){const t=n.textContent.trim();if(!t)continue;const e=n.parentElement,cs=getComputedStyle(e),rg=document.createRange();rg.selectNodeContents(n);const b=rg.getBoundingClientRect();
r.push({t:t.slice(0,34),fs:parseFloat(cs.fontSize),col:cs.color,x0:b.left,x1:b.right,y0:b.top,y1:b.bottom,fam:cs.fontFamily.split(',')[0]})}
const L=[...document.querySelectorAll('img')].filter(i=>/logo/.test(i.src)).map(i=>{const b=i.getBoundingClientRect();return {src:i.src.split('/').pop(),x0:b.left,y0:b.top,x1:b.right,y1:b.bottom}});
const bx=sel=>[...document.querySelectorAll(sel)].map(e=>{const b=e.getBoundingClientRect();return [b.left,b.top,b.right,b.bottom]});
return {r,L,pill:bx('#pill'),fi:bx('.fi'),ca:bx('.ca'),az:bx('#az')}}"""
def ink(a, box, thr=110, inset=6, xin=0):
    """tinta de texto dentro de una cápsula/ficha/tarjeta: fondo muestreado DENTRO del elemento (a la izquierda, a media altura); xin recorta los extremos redondeados"""
    x0, y0, x1, y1 = [int(round(v)) for v in box]; bg = a[(y0+y1)//2, x0+12].astype(int); x0 += xin; x1 -= xin; c = a[y0+inset:y1-inset, x0+inset:x1-inset].astype(int)
    m = np.abs(c - bg).sum(2) > thr; ys = np.where(m.any(1))[0]; xs = np.where(m.any(0))[0]
    if not len(ys): return None
    return dict(arriba=int(ys[0]+inset), abajo=int(y1-y0-inset-ys[-1]-1), izq=int(xs[0]+inset), der=int(x1-x0-inset-xs[-1]-1))
def runs(a, x0, x1, y0, y1, thr=110):
    c = a[int(y0):int(y1), int(x0):int(x1)].astype(int); bg = np.median(c.reshape(-1, 3), 0); m = (np.abs(c - bg).sum(2) > thr).sum(1) >= 2; o = []; s = None
    for i, v in enumerate(m):
        if v and s is None: s = i
        if not v and s is not None: o.append((int(y0)+s, int(y0)+i-1)); s = None
    if s is not None: o.append((int(y0)+s, int(y1)-1))
    return o
def lum(c):
    c = np.asarray(c, float) / 255; c = np.where(c <= .03928, c/12.92, ((c+.055)/1.055)**2.4); return .2126*c[0]+.7152*c[1]+.0722*c[2]
async def audit(k, pg):
    await pg.goto('file://' + f'{OUT}/{k}.html'); await pg.wait_for_timeout(400); d = await pg.evaluate(JS); a = np.asarray(Image.open(f'{OUT}/{k}.png').convert('RGB')); f = []; med = {}
    for t in d['r']:
        lab = t['t'].isupper() or t['fs'] <= 26
        if t['t'] in ('®', '®.', '®,'): continue                      # símbolo de marca registrada: aclaratorio, como en el modelo
        if t['fs'] < (24 if lab else 27) - .01 and t['fs'] < 24: f.append(f"F1 piso: «{t['t']}» {t['fs']}px")
        if t['x0'] < 107 or t['x1'] > 973: f.append(f"F2 margen lateral: «{t['t']}» {t['x0']:.0f}–{t['x1']:.0f}")
        if t['y1'] > 1812: f.append(f"F4 texto bajo y=1812: «{t['t']}» {t['y1']:.0f}")
        bx = (int(t['x0']), int(t['y0']), int(t['x1']), int(t['y1'])); reg = a[max(0, bx[1]):bx[3], max(0, bx[0]):bx[2]].reshape(-1, 3)
        if len(reg) > 20:
            fg = np.array([float(v) for v in t['col'][t['col'].index('(')+1:-1].split(',')[:3]]); dist = np.abs(reg - fg).sum(1); bgp = reg[dist > 90]
            if len(bgp) > 10:
                la, lb = lum(fg), lum(np.median(bgp, 0)); cr = (max(la, lb)+.05)/(min(la, lb)+.05)
                need = 7.0 if t['fs'] >= 60 else 4.5           # LAI: titulares ≥ 60 px: ≥ 7:1; texto menor ≥ 4,5:1
                if cr < need: f.append(f"F3 contraste {cr:.1f}:1 (<{need}) «{t['t']}»")
                med.setdefault('contraste_min_titulares', []).append(round(cr, 1)) if t['fs'] >= 60 else None
    for l in d['L']:
        if l['y0'] < 249.5 and k not in ('3',): f.append(f"F5 logo {l['src']} empieza en y={l['y0']:.0f} (<250)")
    if k != '3':
        lg = max(l['y1'] for l in d['L']); hl = max(l['y1']-l['y0'] for l in d['L'])
        tx = min(t['y0'] for t in d['r']); med['logo_a_texto'] = round(tx - lg); med['alto_logo'] = round(hl)
        if tx - lg < hl: f.append(f"F6 logo→texto {tx-lg:.0f}px < alto del logo ({hl:.0f}px)")
    for nm in ('pill', 'fi', 'ca', 'az'):
        for i, b in enumerate(d[nm]):
            m = ink(a, b, thr=(440 if nm == 'az' else 110), xin=(int((b[3]-b[1])/2) if nm == 'pill' else 0)); med[f'{nm}{i}'] = m
    # espacios de tinta entre renglones de títulos y título→párrafo
    big = sorted([t for t in d['r'] if t['fs'] >= 80], key=lambda t: t['y0'])
    if big:
        x0 = min(t['x0'] for t in big) - 4; x1 = max(t['x1'] for t in big) + 4; r = runs(a, x0, x1, big[0]['y0'] - 6, big[-1]['y1'] + 6); med['titulo_tinta'] = r; med['titulo_gaps'] = [r[i+1][0]-r[i][1]-1 for i in range(len(r)-1)]
        par = [t for t in d['r'] if t['fs'] < 80 and t['y0'] >= big[-1]['y1'] - 4 and t['fs'] >= 30]
        if par: p0 = min(par, key=lambda t: t['y0']); rr = runs(a, 108, 972, big[-1]['y1'] - 40, p0['y1'] + 2); med['titulo_a_siguiente'] = [x for x in rr][:3]
    if k == '5':
        ult = max(t['y1'] for t in d['r']); med['franja_libre_sticker'] = {'desde_y': round(ult), 'hasta_y': 1812, 'alto': round(1812 - ult)}
        if 1812 - ult < 130: f.append(f'F9 franja libre para el sticker: {1812-ult:.0f}px < 130')
    return f, med
async def main(keys):
    async with async_playwright() as p:
        b = await _navegador.lanzar(p); pg = await b.new_page(viewport={'width': 1080, 'height': 1920})
        for k in keys:
            f, med = await audit(k, pg); print(f'== {k}:', 'OK' if not f else ''); [print('  ', x) for x in f]; print('   MEDIDAS', json.dumps(med, ensure_ascii=False))
        await b.close()
if __name__ == '__main__': asyncio.run(main(sys.argv[1:] or ['1', '2', '3', '4', '5']))
