#!/usr/bin/env python3
"""Maquette « dessins » d'une édition (essai à blanc, rien n'est publié).
Utilisation : python3 essais/dessins/rendre_essai.py AAAA-MM-JJ france monde smile
où france, monde, smile sont des fonctions de essais/dessins/AAAA-MM-JJ/dessins.py ou, à défaut, de outils.py.
Écrit essais/dessins/AAAA-MM-JJ/maquette.jpg. Ne touche ni au moteur ni aux éditions."""
import sys, os, json, importlib.util
sys.dont_write_bytecode = True
ICI = os.path.dirname(os.path.abspath(__file__)); RAC = os.path.dirname(os.path.dirname(ICI))
sys.path[:0] = [ICI, os.path.join(RAC, 'moteur')]
import just3 as J, outils as X
from PIL import Image
H = X.H
def slide(e, k, im, size, fp, fd):
    i = e['infos'][k]; bg, fg = J.C[k]; Y = H + 40; yt = Y + round(size * J.CAP) + 26
    return f'''<div style="{J.SL}; background:{bg}; color:{fg}">
<div style="position:absolute;left:0;top:0;width:540px;height:{H}px;overflow:hidden">{im}</div>
<div style="position:absolute;left:30px;right:30px;top:24px;height:44px;display:flex;justify-content:space-between;align-items:center">
<div style="display:flex;align-items:center;gap:8px;background:{bg};border-radius:22px;padding:0 17px 0 10px;height:44px">{J.icon(i["ic"],26,fg,2)}<div style="{J.LAB}; font-size:13px">{i['rub']}</div></div>
<div style="background:{bg};border-radius:12px;padding:9px 11px">{J.bars([fg]*3,k)}</div></div>
<div style="position:absolute;left:44px;top:{Y}px;margin-left:-0.022em;font-family:{J.AN};font-size:{size}px;text-transform:uppercase;{J.TRIM}">{i['word']}</div>
<div data-t style="position:absolute;left:44px;right:44px;top:{yt}px;display:flex;flex-direction:column;gap:12px">
<div style="font-family:'Inter Display',Inter,sans-serif;font-size:{fp}px;font-weight:700;line-height:1.18;letter-spacing:-0.015em;text-wrap:balance">{J.fr(i['s'])}</div>
<div style="font-size:{fd}px;line-height:1.42;opacity:.82;text-wrap:pretty">{J.fr(i['d'])}</div></div>
<div data-f style="position:absolute;left:44px;right:44px;bottom:38px"><div style="height:1px;background:{fg};opacity:.22;margin-bottom:12px"></div>
<div style="display:flex;justify-content:space-between;align-items:baseline;gap:12px"><div style="font-size:12px;font-weight:600"><b style="letter-spacing:.08em">SOURCES</b>&nbsp; {J.fr(i['src'])}</div>{J.logo_ftr('')}</div></div>{J.GRAIN}</div>'''
def main(date, noms):
    dos = os.path.join(ICI, date); os.makedirs(dos, exist_ok=True); mod = X
    p = os.path.join(dos, 'dessins.py')
    if os.path.exists(p):
        sp = importlib.util.spec_from_file_location('jour', p); mod = importlib.util.module_from_spec(sp); sp.loader.exec_module(mod)
    f = lambda n: getattr(mod, n, None) or getattr(X, n)
    e = json.load(open(os.path.join(RAC, 'editions', date, 'actu.json')))
    ims = [f(n)(f'{date.replace("-", "")}{k}') for k, n in enumerate(noms)]
    J.installer_polices()
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pw:
        b = pw.chromium.launch(args=['--no-sandbox']); pg = b.new_page(viewport={'width': 1668, 'height': 675}, device_scale_factor=2)
        size = min(J.fit(i['word'], 452, 136) for i in e['infos'])
        for fp, fd in ((26.5, 17.5), (26, 17), (25.5, 16.5), (25, 16), (24.5, 15.5)):
            pg.set_content(J.plain('<div style="display:flex;gap:24px;width:1668px">' + ''.join(slide(e, k, ims[k], size, fp, fd) for k in range(3)) + '</div>')); pg.evaluate('document.fonts.ready')
            g = pg.evaluate("[...document.querySelectorAll('[data-t]')].map((t,k)=>Math.round(document.querySelectorAll('[data-f]')[k].getBoundingClientRect().top-t.getBoundingClientRect().bottom))")
            if min(g) >= 18: break
        t = os.path.join(dos, 't.png'); pg.screenshot(path=t); b.close()
    Image.open(t).convert('RGB').save(os.path.join(dos, 'maquette.jpg'), 'JPEG', quality=88, optimize=True); os.remove(t)
    print(json.dumps({'maquette': os.path.join(dos, 'maquette.jpg'), 'mot': size, 'texte': [fp, fd], 'marge_avant_sources': g}))
if __name__ == '__main__': main(sys.argv[1], sys.argv[2:5])
