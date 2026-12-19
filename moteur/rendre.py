#!/usr/bin/env python3
"""Rend une édition JUST 3 : Instagram 4:5 (1080 × 1350) et TikTok 9:16 (1080 × 1920), puis contrôle.

Utilisation : python3 moteur/rendre.py editions/AAAA-MM-JJ/actu.json
Écrit à côté du JSON : actu-instagram-1..5.jpg, actu-tiktok-1..5.jpg, actu-controle.json
Code de sortie 0 si tout est bon, 1 s'il reste un problème (lire actu-controle.json).
"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import just3 as J

def verifier_contenu(e, a):
    pb = []
    if len(e['infos']) != 3: pb.append('il faut exactement 3 infos')
    for k, i in enumerate(e['infos']):
        n = k + 1
        if i['rub'] != a['rubriques'][k]: pb.append(f'info {n} : rubrique « {i["rub"]} » au lieu de « {a["rubriques"][k]} »')
        if i['ic'] not in J.ICONES: pb.append(f'info {n} : icône « {i["ic"]} » absente des icônes validées')
        if len(i['word']) > 12: pb.append(f'info {n} : mot géant de {len(i["word"])} lettres (12 au plus)')
        if i['word'].endswith('.'): pb.append(f'info {n} : pas de point après le mot géant')
        # explication en deux temps (Simon, 19/12) : obligatoire à partir du 20/12, avec des textes plus courts
        if e['compte'] == 'actu' and e['date'] >= '2026-12-20' and not i.get('q'): pb.append(f'info {n} : il manque la question `q` (« Pourquoi ? », « Comment ? », « Concrètement »…)')
        ms, md = (95, 112) if i.get('q') else (115, 240)
        if len(i.get('q', '')) > 12: pb.append(f'info {n} : question de {len(i["q"])} signes (12 au plus)')
        if len(i['s']) > ms: pb.append(f'info {n} : phrase de {len(i["s"])} signes ({ms} au plus)')
        if len(i['d']) > md: pb.append(f'info {n} : détail de {len(i["d"])} signes ({md} au plus)')
        if len([s for s in i['src'].split(',') if s.strip()]) < 2: pb.append(f'info {n} : il faut au moins 2 sources')
    return pb

def main(chemin):
    e = json.load(open(chemin))
    a = J.COMPTES[e['compte']]
    dossier = os.path.dirname(os.path.abspath(chemin)); nom = e['compte']
    import dessins
    if '--sans-dessin' not in sys.argv:
        e['dessins'] = dessins.charger(dossier)   # None s'il en manque un : design sans dessin
    rapport = {'contenu': verifier_contenu(e, a), 'instagram': [], 'tiktok': []}
    J.installer_polices()
    from playwright.sync_api import sync_playwright
    from PIL import Image
    chrome = '/usr/bin/google-chrome' if os.path.exists('/usr/bin/google-chrome') else None
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=chrome, args=['--no-sandbox']) if chrome else p.chromium.launch(args=['--no-sandbox'])
        pg = b.new_page(viewport={'width': 3200, 'height': 1100}, device_scale_factor=2)
        def poser(slides):
            pg.set_content(J.plain('<div style="display: flex; gap: 40px; align-items: flex-start">' + ''.join(slides) + '</div>'))
            pg.evaluate('document.fonts.ready')
        def y0(m, marge):
            Hb = max(x['cap'] + 34 + x['txt'] for x in m); top = max(x['head'] for x in m) + marge; bot = min(x['foot'] for x in m) - marge
            return Hb, top, bot
        def sous_dessin(carrousel, bas, ecart, tailles):
            # avec dessin : le texte rétrécit un peu si besoin, puis le bloc est posé sous le dessin, un peu plus haut que le centre
            haut = bas + 40
            for f in tailles:
                poser(carrousel(e, a, haut, f)); m = pg.evaluate(J.MESURE)
                Hb = max(x['cap'] + ecart + x['txt'] for x in m); reste = min(x['foot'] for x in m) - 18 - haut - Hb
                if reste >= 0: break
            else:
                rapport['contenu'].append('textes trop longs pour tenir sous le dessin : raccourcir la phrase ou le détail le plus long')
            poser(carrousel(e, a, haut + round(max(0, reste) * 0.35), f))
            return f
        # Instagram : position du mot géant commune aux 3 slides, bloc centré (biais 0,42)
        if e.get('dessins'):
            rapport['instagram_taille_texte'] = sous_dessin(J.ig_carrousel, J.HD, 26, (1.08, 1.04, 1.0, 0.97, 0.94, 0.91, 0.88))
        else:
            poser(J.ig_carrousel(e, a, 124)); Hb, top, bot = y0(pg.evaluate(J.MESURE), 34)
            Y0 = round(top + max(0, bot - top - Hb) * 0.42)
            poser(J.ig_carrousel(e, a, Y0))
        rapport['instagram'] = [r for r in pg.evaluate(J.CONTROLE, ['ig']) if r['problemes']]
        for k, el in enumerate(pg.query_selector_all('body > div > div'), 1):
            el.screenshot(path=os.path.join(dossier, 't.png'))
            Image.open(os.path.join(dossier, 't.png')).convert('RGB').save(os.path.join(dossier, f'{nom}-instagram-{k}.jpg'), 'JPEG', quality=90, optimize=True)
        # TikTok : textes agrandis tant que la place le permet (jusqu'à +15 %), même taille sur tout le carrousel
        # (en dessous de 1, les textes rétrécissent un peu pour que les plus longs tiennent ; au-delà, ils sont trop longs)
        if e.get('dessins'):
            rapport['tiktok_taille_texte'] = sous_dessin(J.tt_carrousel, J.TT_HAUT + J.HD, 28, (1.08, 1.04, 1.0, 0.97, 0.94, 0.91, 0.88))
        else:
            for f in (1.15, 1.11, 1.07, 1.04, 1.0, 0.97, 0.94, 0.91, 0.88):
                poser(J.tt_carrousel(e, a, 200, f)); Hb, top, bot = y0(pg.evaluate(J.MESURE), 40)
                if bot - top - Hb >= 24: break
            else:
                rapport['contenu'].append('TikTok : textes trop longs pour tenir sur la slide, raccourcir la phrase ou le détail le plus long')
            rapport['tiktok_taille_texte'] = f
            Y0 = round(top + max(0, bot - top - Hb) * 0.4)
            poser(J.tt_carrousel(e, a, Y0, f))
        rapport['tiktok'] = [r for r in pg.evaluate(J.CONTROLE, ['tt']) if r['problemes']]
        for k, el in enumerate(pg.query_selector_all('body > div > div'), 1):
            el.screenshot(path=os.path.join(dossier, 't.png'))
            Image.open(os.path.join(dossier, 't.png')).convert('RGB').save(os.path.join(dossier, f'{nom}-tiktok-{k}.jpg'), 'JPEG', quality=90, optimize=True)
        b.close()
    os.remove(os.path.join(dossier, 't.png'))
    rapport['dessins'] = bool(e.get('dessins'))
    rapport['ok'] = not (rapport['contenu'] or rapport['instagram'] or rapport['tiktok'])
    json.dump(rapport, open(os.path.join(dossier, f'{nom}-controle.json'), 'w'), ensure_ascii=False, indent=1)
    print(json.dumps(rapport, ensure_ascii=False, indent=1))
    return 0 if rapport['ok'] else 1

if __name__ == '__main__':
    sys.exit(main(sys.argv[1]))
