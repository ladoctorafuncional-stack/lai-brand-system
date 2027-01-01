import sys, os, asyncio
sys.path.insert(0,'/home/user/lai-brand-system/plugins/lai-suite/skills/lai-design-system')
D='/home/user/lai-brand-system/plugins/lai-suite/skills/lai-design-system/assets/iconos/svg/'
from playwright.sync_api import sync_playwright
OUTD=os.path.dirname(os.path.abspath(__file__))+'/iconos_limpios'
names=['live','docente','calculadora','libros','enlace-roto','certificado']
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium'); pg=b.new_page(viewport={'width':2800,'height':2800})
    for n in names:
        svg=open(D+n+'.svg').read()
        import re
        print(n, re.search(r'viewBox="([^"]+)"',svg).group(1), 'fill=' , set(re.findall(r'fill="([^"]+)"',svg)), 'stroke' in svg, len(svg))
        svg2=re.sub(r'<svg ([^>]*)>', lambda m:'<svg %s width="2800" height="2800" preserveAspectRatio="xMidYMid meet" style="color:#000">'%re.sub(r'\s(width|height)="[^"]*"','',m.group(1)), svg, count=1)
        svg2=re.sub(r'color="[^"]*"','',svg2)
        pg.set_content('<body style="margin:0;background:#fff">'+svg2.replace('currentColor','#000')+'</body>')
        pg.screenshot(path=os.path.join(OUTD, f'{n}_raw.png'))
    b.close()
