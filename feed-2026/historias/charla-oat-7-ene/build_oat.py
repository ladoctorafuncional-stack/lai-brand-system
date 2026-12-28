# -*- coding: utf-8 -*-
"""Historias LAI × BioReferencia · Charla «Test de Ácidos Orgánicos» con Lindsay Goddard (jueves 7 de enero) · 1080×1920.
Mismo modelo (composición, orden y jerarquía) que las cinco de la charla de Ana Sabater; cambian textos, foto y fecha.
Cambios frente al modelo: logos desde y=250 (el modelo los tenía en 204 y Instagram los tapa); banda blanca y contenido bajan lo mismo (+46 px).
Uso:  OAT_ASSETS=<carpeta con imagenes/ del zip> OAT_FOTO=<lindsay-foto.jpg> [OAT_CORTE=<lindsay-recorte.png>] python3 build_oat.py [1 2 3 4 5 2b]
Las fotos de personas y las imágenes de terceros NO se suben al repositorio: viven en el zip de Drive (ver LEEME.md). Solo se versionan el código y las láminas terminadas."""
import os, sys, asyncio, json
from playwright.async_api import async_playwright
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import _navegador   # lanzador de Chromium robusto (copia del de lci-piezas-graficas)
HERE = os.path.dirname(os.path.abspath(__file__))
AS = os.environ.get('OAT_ASSETS', '/tmp/claude-0/s/972431650956/scratchpad/oat/imagenes')
FOTO = os.environ.get('OAT_FOTO', AS + '/lindsay-foto.jpg')
CORTE = os.environ.get('OAT_CORTE', '/tmp/claude-0/s/972431650956/scratchpad/oat/lindsay-cut.png')
FONTS = os.path.abspath(os.path.join(HERE, '../../../plugins/lai-suite/skills/lai-design-system/assets/fonts'))
OUT = os.environ.get('OAT_OUT', '/tmp/claude-0/s/972431650956/scratchpad/oat/out'); os.makedirs(OUT, exist_ok=True)
DYGAP = 18                   # historia 4: renglones del titular a 14–20 px de tinta (regla de la academia); el aire hasta las tarjetas se conserva
DY = 46                      # logos de 204 → 250: la banda y el contenido bajan lo mismo
GOLD = 'linear-gradient(90deg,#F6EABF 0%,#D1BA80 18%,#896B38 42%,#BB9E66 68%,#D1BA80 86%,#8A6C39 100%)'
def U(p): return 'file://' + os.path.abspath(p)
CSS = ''.join(f"@font-face{{font-family:'Lato';font-weight:{w};src:url('{U(FONTS)}/lato-latin-{w}-normal.ttf')}}" for w in (300, 400, 700)) + \
      ''.join(f"@font-face{{font-family:'Arimo';font-weight:{w};src:url('{U(FONTS)}/arimo-latin-{w}-normal.ttf')}}" for w in (400, 700)) + 'body{margin:0}*{-webkit-font-smoothing:antialiased}'
def page(inner, bg): return f"<!doctype html><html><head><meta charset='utf-8'><style>{CSS}</style></head><body><div id='s' style=\"width:1080px;height:1920px;box-sizing:border-box;position:relative;overflow:hidden;background:{bg}\">{inner}</div></body></html>"
def logos(top=250):
    return (f'<div style="position:absolute;left:108px;top:{top}px"><div style="display:flex;align-items:center;gap:36px">'
            f'<img src="{U(AS)}/logo-lai-horizontal-navy.png" style="width:367px;height:auto;display:block"><div style="width:2px;height:90px;background:#1B1464;opacity:.6"></div>'
            f'<img src="{U(AS)}/logo-bioreferencia.png" style="height:103px;width:auto;display:block"></div></div>')
def eyebrow(txt, col, fs=25):
    return (f'<div style="display:flex;flex-direction:column;gap:17px"><div style="width:34px;height:3px;background:{GOLD}"></div>'
            f'<div style="font-family:Lato;font-weight:700;font-size:{fs}px;letter-spacing:5px;line-height:1.2;color:{col}">{txt}</div></div>')
def ficha(rot, val):
    return (f'<div class="fi" style="box-sizing:border-box;height:136px;padding:0 26px;border:2px solid #4E57FF;border-radius:14px;background:#1B1464;display:flex;flex-direction:column;justify-content:center;gap:12px">'
            f'<div style="font-family:Lato;font-weight:700;font-size:24px;letter-spacing:3px;line-height:1;color:#4AF1D2">{rot}</div>'
            f'<div style="font-family:Lato;font-weight:700;font-size:32px;line-height:1;color:#fff">{val}</div></div>')
BG1 = ('radial-gradient(circle at 8% 2%,rgba(78,87,255,.95) 0,rgba(78,87,255,0) 760px),radial-gradient(circle at 95% 12%,rgba(141,137,247,.75) 0,rgba(141,137,247,0) 560px),'
       'radial-gradient(circle at 72% 106%,rgba(0,246,227,.92) 0,rgba(0,246,227,0) 860px),radial-gradient(circle at 30% 92%,rgba(54,64,215,.6) 0,rgba(54,64,215,0) 980px),linear-gradient(180deg,#1B1464 0%,#09052C 55%,#09052C 100%)')
def s1(cs=80, hs=100):
    inner = (f'<img src="{U(AS)}/llama-contorno-blanco.png" style="position:absolute;left:470px;top:{430}px;height:1824px;width:auto;opacity:.16">'
             f'<div style="position:absolute;left:0;top:0;width:1080px;height:{419+DY}px;background:#fff"></div>' + logos() +
             f'<div style="position:absolute;left:108px;top:{483+DY}px;width:864px;display:flex;flex-direction:column">' + eyebrow('INVITAN A LA COMUNIDAD<br>MÉDICA Y CIENTÍFICA A:', '#B7FFF8') +
             '<div id="pill" style="margin-top:80px;align-self:flex-start;box-sizing:border-box;height:78px;padding:0 34px 2px 40px;border-radius:39px;background:#4E57FF;display:flex;align-items:center;justify-content:center;white-space:nowrap;font-family:Lato;font-weight:700;font-size:30px;letter-spacing:6.1px;line-height:1;color:#fff">CONFERENCIA INTERNACIONAL</div>'
             f'<h1 id="tit" style="margin:13.5px 0 0 0;font-family:Lato;font-weight:700;color:#B3B0FA"><div id="c" style="font-size:{cs}px;line-height:{round(cs*1.046)}px;white-space:nowrap">Test de</div>'
             f'<div id="h" style="font-size:{hs}px;line-height:{round(hs*1.046)}px;white-space:nowrap;color:#00F6E3"><span id="hs">Ácidos Orgánicos</span></div></h1>'
             '<div style="margin-top:106px;display:flex;align-items:center;gap:40px">'
             f'<div style="flex:none;width:220px;height:220px;border-radius:50%;border:3px solid #D2D2FC;box-sizing:border-box;overflow:hidden;position:relative"><img src="{U(FOTO)}" style="position:absolute;width:{700*220/560:.1f}px;left:{-50*220/560:.1f}px;top:0"></div>'
             '<div style="display:flex;flex-direction:column;gap:14px"><div style="font-family:Lato;font-weight:700;font-size:24px;letter-spacing:5px;line-height:1;color:#4AF1D2">CONFERENCISTA</div>'
             '<div style="font-family:Lato;font-weight:700;font-size:52px;line-height:1.1;color:#fff">Lindsay Goddard</div>'
             '<div style="font-family:Arimo;font-size:30px;line-height:1.2;color:#fff">Mosaic Diagnostics<sup style="font-size:.55em;line-height:0">®</sup> · Estados Unidos</div></div></div>'
             '<div style="margin-top:80px;display:grid;grid-template-columns:1fr 1fr;gap:20px">' + ficha('FECHA', 'Jueves 7 de enero') + ficha('HORA', '5:00 p. m., Colombia') + ficha('PRESENCIAL', 'Milla de Oro, Medellín') + ficha('STREAMING', 'Plataforma de LAI') + '</div></div>')
    return page(inner, BG1)
def recorte_limpio():
    """Solo el borde del recorte (canal alfa): se erosiona 2 px y se suaviza 1 px para que no quede aureola oscura. Los píxeles de la persona (cara, pelo, ropa) no se tocan."""
    from PIL import Image, ImageFilter
    im = Image.open(CORTE).convert('RGBA'); r, g, b, a = im.split(); a = a.filter(ImageFilter.MinFilter(5)).filter(ImageFilter.GaussianBlur(1.0))
    im.putalpha(a); p = f'{OUT}/_recorte.png'; im.save(p); return p
def s2(corte=True):
    src = recorte_limpio() if corte else FOTO
    ph = 900; left = 90; top = 392
    foto = (f'<img src="{U(src)}" style="position:absolute;left:{left}px;top:{top}px;width:{ph}px;height:{ph}px;">')
    inner = (f'<div style="position:absolute;left:0;top:0;width:1080px;height:{1222+DY}px;overflow:hidden"><img src="{U(AS)}/fondo-laboratorio.jpg" style="width:1080px;height:{1222+DY}px;object-fit:cover;object-position:80% 50%;display:block"></div>'
             f'<div style="position:absolute;left:0;top:0;width:1080px;height:{430+DY}px;background:linear-gradient(180deg,rgba(255,255,255,.85) 0%,rgba(255,255,255,0) 100%)"></div>' + logos() + foto +
             f'<div style="position:absolute;left:0;top:{1080+DY}px;width:1080px;height:141px;background:linear-gradient(180deg,rgba(27,20,100,0) 0%,#1B1464 100%)"></div>'
             f'<div style="position:absolute;left:0;top:{1220+DY}px;width:1080px;height:{700-DY}px;background:linear-gradient(180deg,#1B1464 0%,#09052C 100%)"></div>'
             f'<div style="position:absolute;left:108px;top:{1152+DY}px;width:864px;display:flex;flex-direction:column;align-items:flex-start">'
             '<div id="pill" style="height:68px;padding:0 28px 0 34px;border-radius:34px;background:#4E57FF;display:flex;align-items:center;font-family:Lato;font-weight:700;font-size:26px;letter-spacing:6px;line-height:1;color:#fff">CONFERENCISTA INVITADA</div>'
             '<h1 style="margin:30px 0 0 0;font-family:Lato;font-weight:700;font-size:100px;line-height:120px;color:#fff">Lindsay Goddard</h1>'
             '<h2 style="margin:6px 0 0 0;font-family:Lato;font-weight:700;font-size:42px;line-height:1.2;color:#4AF1D2">Casi ocho años en Mosaic Diagnostics<sup style="font-size:.55em;line-height:0">®</sup></h2>'
             '<div style="margin-top:22px;display:flex;align-items:center;gap:18px"><span role="img" aria-label="Bandera de Estados Unidos" style="flex:none;width:45px;height:30px;border-radius:4px;position:relative;overflow:hidden;background:repeating-linear-gradient(180deg,#B22234 0,#B22234 2.31px,#fff 2.31px,#fff 4.62px)"><span style="position:absolute;left:0;top:0;width:20px;height:16px;background:#3C3B6E"></span></span>'
             '<span style="font-family:Lato;font-weight:700;font-size:32px;line-height:1.2;color:#fff">Estados Unidos</span></div>'
             '<p style="margin:22px 0 0 0;font-family:Arimo;font-size:35px;line-height:1.38;color:#fff;text-wrap:balance">Dietista registrada (RD, LD/N), con maestría en Nutrición. Educa a profesionales de la salud en la interpretación y la aplicación clínica de los datos de laboratorio.</p></div>')
    return page(inner, '#fff')
def s3():
    li = lambda t: f'<li style="display:flex;gap:22px;align-items:flex-start"><span style="flex:none;width:12px;height:12px;margin-top:13px;border-radius:50%;background:#00F6E3"></span><span>{t}</span></li>'
    inner = (f'<img src="{U(AS)}/bioreferencia-recepcion.jpg" style="position:absolute;left:0;top:0;width:1080px;height:1440px;object-fit:cover">'
             '<div style="position:absolute;left:0;top:760px;width:1080px;height:141px;background:linear-gradient(180deg,rgba(27,20,100,0) 0%,#1B1464 100%)"></div>'
             '<div style="position:absolute;left:0;top:900px;width:1080px;height:1020px;box-sizing:border-box;padding:36px 108px 0 108px;background:linear-gradient(180deg,#1B1464 0%,#09052C 100%);display:flex;flex-direction:column">'
             f'<img id="lg" src="{U(AS)}/logo-lai-horizontal-blanco.png" style="width:367px;height:auto;display:block"><div style="margin-top:58px">' + eyebrow('ALIANZA OFICIAL · BIOREFERENCIA + LAI', '#B7FFF8', 24) + '</div>'
             '<h1 style="margin:20px 0 0 0;font-family:Lato;font-weight:700;font-size:84px;line-height:104px;color:#fff">Cómo se solicita</h1>'
             '<h2 style="margin:4px 0 0 0;font-family:Lato;font-weight:700;font-size:36px;line-height:50px;white-space:nowrap;color:#4AF1D2">el Test de Ácidos Orgánicos,<br>a través de BioReferencia.</h2>'
             '<ul style="margin:26px 0 0 0;padding:0;list-style:none;display:flex;flex-direction:column;gap:16px;font-family:Arimo;font-size:32px;line-height:1.3;color:#fff;text-wrap:pretty">'
             + li('Muestra de orina en casa, con el kit de Mosaic Diagnostics<sup style="font-size:.55em;line-height:0">®</sup>.') + li('Resultado en línea: un informe estructurado que se interpreta con la historia clínica.') + li('El paso a paso, en la charla.') + '</ul></div>')
    return page(inner, '#09052C')
def card(ic, tit, lines):
    return (f'<div class="ca" style="box-sizing:border-box;height:264px;padding:26px 40px 26px 22px;border-radius:22px;background:#fff;box-shadow:0 12px 32px rgba(27,20,100,.19);display:flex;align-items:center;gap:36px">'
            '<div style="flex:none;align-self:stretch;width:4px;border-radius:2px;background:#4E57FF"></div>'
            f'<div style="flex:none;width:124px;height:124px;border-radius:50%;background:#D2D2FC;display:flex;align-items:center;justify-content:center"><img src="{U(AS)}/{ic}" style="width:78px;height:78px"></div>'
            f'<div style="display:flex;flex-direction:column;gap:16px"><div style="font-family:Lato;font-weight:700;font-size:50px;line-height:1.1;color:#1B1464">{tit}</div>'
            f'<div style="font-family:Arimo;font-size:33px;line-height:46px;color:#4D4D4D">{lines}</div></div></div>')
def s4():
    inner = (f'<img src="{U(AS)}/llama-contorno-navy.png" style="position:absolute;left:680px;top:330px;height:1500px;width:auto;opacity:.07">'
             f'<div style="position:absolute;left:108px;top:{250}px;width:864px;display:flex;flex-direction:column"><div style="display:flex;align-items:center;gap:36px"><img src="{U(AS)}/logo-lai-horizontal-navy.png" style="width:367px;height:auto;display:block"><div style="width:2px;height:90px;background:#1B1464;opacity:.6"></div><img src="{U(AS)}/logo-bioreferencia.png" style="height:103px;width:auto;display:block"></div>'
             '<div style="margin-top:116px">' + eyebrow('JUEVES 7 DE ENERO · 5:00 P. M.', '#1B1464') + '</div>'
             f'<h1 style="margin:52px 0 0 0;font-family:Lato;font-weight:300;font-size:104px;line-height:118px;color:#1B1464">Dos formas<br><span style="display:block;margin-top:-{DYGAP}px;font-weight:700;font-size:118.5px;color:#2B33C2">de asistir:</span></h1>'
             f'<div style="margin-top:{64+DYGAP}px;display:flex;flex-direction:column;gap:30px">' + card('icono-presencial.png', 'Presencial', 'Milla de Oro, Medellín.<br>Cupo para 50 personas.') + card('icono-streaming.png', 'Streaming', 'Transmisión en directo por la<br>plataforma de la academia.') + '</div>'
             '<div id="az" style="margin-top:44px;box-sizing:border-box;height:244px;padding:0 60px 0 44px;border-radius:22px;background:linear-gradient(70deg,#1B1464 0%,#3640D7 100%);display:flex;align-items:center;justify-content:space-between">'
             '<div style="display:flex;flex-direction:column;gap:18px"><div style="font-family:Lato;font-weight:700;font-size:54px;line-height:1.1;color:#fff">En inglés</div><div style="font-family:Arimo;font-size:33px;line-height:46px;color:#fff">con traducción simultánea.</div></div>'
             f'<img src="{U(AS)}/llama-maciza-blanca.png" style="height:96px;width:auto"></div></div>')
    return page(inner, 'radial-gradient(circle at 95% 5%,rgba(210,210,252,.9) 0,rgba(210,210,252,0) 1050px),#F6F6F6')
def s5():
    num = lambda n, t: f'<li style="display:flex;align-items:center;gap:32px"><span style="flex:none;width:80px;height:80px;border-radius:50%;background:#4E57FF;display:flex;align-items:center;justify-content:center;font-family:Lato;font-weight:700;font-size:46px;line-height:1;color:#fff">{n}</span><span style="text-wrap:balance">{t}</span></li>'
    inner = (f'<img src="{U(AS)}/escudo-linea-blanco.png" style="position:absolute;left:480px;top:520px;height:1250px;width:auto;opacity:.11">'
             f'<div style="position:absolute;left:0;top:0;width:1080px;height:{419+DY}px;background:#fff"></div>' + logos() +
             f'<div style="position:absolute;left:108px;top:{489+DY}px;width:864px;display:flex;flex-direction:column">' + eyebrow('REGISTRO GRATUITO', '#B7FFF8') +
             '<h1 style="margin:52px 0 0 0;font-family:Lato;font-weight:300;font-size:104px;line-height:118px;color:#fff">Regístrate<br><span style="font-weight:700">y queda en tu<br><span style="color:#00F6E3">calendario</span></span></h1>'
             '<ol style="margin:100px 0 0 0;padding:0;list-style:none;display:flex;flex-direction:column;gap:70px;font-family:Arimo;font-size:40px;line-height:52px;color:#fff">'
             + num(1, 'Abre el enlace de esta historia.') + num(2, 'Deja tus datos en el formulario.') + num(3, 'La charla queda agendada en tu calendario.') + '</ol>'
             '<div style="margin-top:90px;height:2px;background:#8D89F7"></div>'
             '<div id="pie" style="margin-top:44px;font-family:Lato;font-weight:700;font-size:24px;letter-spacing:3px;line-height:1.2;color:#4AF1D2">7 DE ENERO · 5:00 P. M. · MEDELLÍN Y STREAMING</div></div>')
    bg = 'radial-gradient(circle at 95% 10%,rgba(54,64,215,.65) 0,rgba(54,64,215,0) 780px),linear-gradient(180deg,#09052C 0%,#1B1464 100%)'
    return page(inner, bg)
BUILD = {'1': s1, '2': s2, '2b': lambda: s2(False), '3': s3, '4': s4, '5': s5}
async def main(keys):
    async with async_playwright() as p:
        b = await _navegador.lanzar(p); pg = await b.new_page(viewport={'width': 1080, 'height': 1920})
        for k in keys:
            html = BUILD[k]()
            if k == '1':                                       # «Ácidos Orgánicos» (gancho, el más grande) ajustado a los 864 px sin pasarse y sin partirse
                hs = 100
                for _ in range(4):
                    html = s1(80, hs); open(f'{OUT}/_t.html', 'w').write(html); await pg.goto('file://' + f'{OUT}/_t.html'); await pg.wait_for_timeout(300)
                    w = await pg.evaluate("document.getElementById('hs').getBoundingClientRect().width"); hs = int(hs * 864 / w * 0.995)
                html = s1(80, hs); print('gancho', hs, 'px')
            fn = f'{OUT}/{k}.html'; open(fn, 'w').write(html); await pg.goto('file://' + fn); await pg.wait_for_timeout(500)
            await pg.evaluate('document.fonts.ready'); await pg.locator('#s').screenshot(path=f'{OUT}/{k}.png'); print(k, 'ok')
        await b.close()
if __name__ == '__main__': asyncio.run(main(sys.argv[1:] or ['1', '2', '3', '4', '5']))
