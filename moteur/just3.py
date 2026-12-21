# JUST 3 : rendu des slides (Instagram 4:5 et TikTok 9:16) à partir d'un fichier d'édition JSON.
# Design validé par Simon les 2 et 3 décembre 2026 (voir le document « just3-decisions.md » du projet).
# TikTok : zone sûre recalée et slides d'info centrées (piste B), validées par Simon le 7 décembre 2026.
import os, re, json, glob, shutil, subprocess

ICI = os.path.dirname(os.path.abspath(__file__))
POLICES = os.path.join(ICI, 'polices')

# ---------- polices : on les installe si la machine ne les a pas ----------
def installer_polices():
    out = subprocess.run(['fc-list'], capture_output=True, text=True).stdout
    if 'Anton' in out and 'Inter Display' in out:
        return
    dest = os.path.expanduser('~/.fonts'); os.makedirs(dest, exist_ok=True)
    for f in glob.glob(os.path.join(POLICES, '*')):
        shutil.copy(f, dest)
    subprocess.run(['fc-cache', '-f'], capture_output=True)

def chemin_anton():
    for p in ['/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf', os.path.join(POLICES, 'Anton-Regular.ttf')]:
        if os.path.exists(p):
            return p

# ---------- charte ----------
HBG, HINK = '#FFF9F2', '#2A1A1F'
C = [('#FFD6E4', '#4A0E2B'), ('#B8E3FF', '#0B2E4A'), ('#FFF08A', '#3D3400')]  # rubrique 1 rose, 2 bleu, 3 jaune
AN = "Anton, sans-serif"
CAP = 1760 / 2048
HLP = (0.19, 0.19)
NB, NNB = ' ', ' '
LAB = "font-size: 14px; font-weight: 700; letter-spacing: 0.08em; text-transform: uppercase"
CAPS = 'font-size: 13px; font-weight: 700; letter-spacing: 0.14em; text-transform: uppercase; opacity: 0.72'
TRIM = "text-box: trim-both cap alphabetic; line-height: 1"
GRAIN = ("<div data-deco style=\"position: absolute; inset: 0; pointer-events: none; opacity: 0.05; mix-blend-mode: multiply; "
         "background-image: url(&quot;data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='240' height='240'>"
         "<filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='2' stitchTiles='stitch'/>"
         "<feColorMatrix values='0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 1 0'/></filter><rect width='100%' height='100%' filter='url(%23n)'/></svg>&quot;)\"></div>")
MENTION_IA = 'Réalisé avec l’aide de l’IA.'  # dans la légende TikTok et la bio ; sur Instagram, étiquette « Infos sur l’IA » de Meta

COMPTES = {
    'actu':  dict(suffixe='', rubriques=['FRANCE', 'MONDE', 'LE SMILE'], labels=['France', 'Monde', 'Le smile'], icones=['flag', 'world', 'mood-happy'], compte='@just3.actu'),
    'sport': dict(suffixe='Sport', rubriques=['FRANCE', 'MONDE', 'LA BELLE HISTOIRE'], labels=['France', 'Monde', 'La belle histoire'], icones=['flag', 'world', 'heart'], compte='@just3.sport'),
    'tech':  dict(suffixe='Tech', rubriques=['IA', 'TECH', 'LE SMILE'], labels=['IA', 'Tech', 'Le smile'], icones=['robot', 'cpu', 'mood-happy'], compte='@just3.tech'),
}

ICONES = {e['nom']: e['svg'] for e in json.load(open(os.path.join(ICI, 'icones.json')))}
_ANTON = None
def fit(word, avail, cap):
    global _ANTON
    if _ANTON is None:
        from PIL import ImageFont
        _ANTON = ImageFont.truetype(chemin_anton(), 100)
    return int(min(cap, avail * 0.97 * 100 / _ANTON.getlength(word.upper())))

def fr(t):
    t = t.replace("'", '’')
    t = re.sub(r' ([:])', NB + r'\1', t)
    t = re.sub(r' ([;!?»])', NNB + r'\1', t)
    t = re.sub(r'« ', '«' + NNB, t)
    # citation courte entre guillemets jamais coupée (« zoos humains », « un acte de justice »)
    t = re.sub(r'«([^»]{1,24})»', lambda m: '«' + m.group(1).replace(' ', NB) + '»', t)
    for _ in range(2):
        t = re.sub(r'(\d) (\d{3})\b', r'\1' + NNB + r'\2', t)
    t = re.sub(r'(\d) (€|%|ans|min|s|h|m|km|dollars|euros|sièges|semaines|mois|jours|millions|milliards)\b', r'\1' + NB + r'\2', t)
    t = re.sub(r'(\d) (€|%)', r'\1' + NB + r'\2', t)
    # un petit nombre ne finit jamais seul en bout de ligne (« 13 personnes », « 6 Amérindiens »)
    t = re.sub(r'(?<![\d,.])(\d{1,3}(?:,\d+)?) (?=[a-zà-ÿA-ZÀ-Ý])', r'\1' + NB, t)
    # nombre écrit en lettres jamais seul en bout de ligne (« deux ans », « trois pays »)
    t = re.sub(r'(?<![\w’-])(deux|trois|quatre|cinq|six|sept|huit|neuf|dix|onze|douze|quinze|vingt|trente|cent|mille) ', r'\1' + NB, t)
    t = re.sub(r'(?<![\w’])([àaAÀyY]) ', r'\1' + NB, t)
    t = re.sub(r'(^|[.!?…] )([A-ZÀ-Ý][a-zà-ÿ]{0,2}) ', r'\1\2' + NB, t)
    t = re.sub(r'(?<![\w’-])([a-zà-ÿ]{2}|ils|les|des|une|aux|par|sur|chaque) ', r'\1' + NB, t)
    t = re.sub(r'([A-ZÀ-Ý][a-zà-ÿ]+)-(?=[A-ZÀ-Ý])', r'\1' + '‑', t)
    t = re.sub(r'(?<![\w’])([A-ZÀ-Ý][\w’-]*[a-zà-ÿ]) (?=[A-ZÀ-Ý][\w’-]*[a-zà-ÿ])', r'\1' + NB, t)
    return t

def icon(name, size, color, sw=2):
    return f'<svg aria-hidden="true" width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="{color}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" style="flex: none; display: block">{ICONES[name]}</svg>'
def arrow(c):
    return f'<svg aria-hidden="true" width="34" height="14" viewBox="0 0 34 14" fill="none" stroke="{c}" stroke-width="2" style="display: block"><path d="M0 7h31M25 1l6 6-6 6"/></svg>'
def bars(cols, active=None, w=22, h=5, op=0.25):
    return '<div style="display: flex; gap: 5px; align-items: center">' + ''.join(
        f'<div style="width: {w}px; height: {h}px; border-radius: {h/2}px; background: {c}; opacity: {1 if active is None or k == active else op}"></div>' for k, c in enumerate(cols)) + '</div>'

JOURS = ['LUNDI', 'MARDI', 'MERCREDI', 'JEUDI', 'VENDREDI', 'SAMEDI', 'DIMANCHE']
MOIS = ['JANVIER', 'FÉVRIER', 'MARS', 'AVRIL', 'MAI', 'JUIN', 'JUILLET', 'AOÛT', 'SEPTEMBRE', 'OCTOBRE', 'NOVEMBRE', 'DÉCEMBRE']
def date_longue(iso):
    import datetime
    d = datetime.date.fromisoformat(iso)
    return f'{JOURS[d.weekday()]} {d.day}{NB}{MOIS[d.month - 1]}'

def anton(size, ink=HINK):
    return f'font-family: {AN}; font-size: {size}px; line-height: 1; text-transform: uppercase; color: {ink}'
def donut(s):
    inner = f'<div style="width: {s*0.62}px; height: {s*0.62}px; border-radius: 50%; background: {HBG}; display: flex; align-items: center; justify-content: center; {anton(s*0.46)}"><span style="transform: translateY(0.03em)">3</span></div>'
    return f'<div style="width: {s}px; height: {s}px; border-radius: 50%; background: conic-gradient({C[0][0]} 0 120deg, {C[1][0]} 120deg 240deg, {C[2][0]} 240deg 360deg); display: flex; align-items: center; justify-content: center; flex: none">{inner}</div>'
def logo_hdr(suffix, size=30, ink=HINK):
    suf = f'<span style="{anton(size, ink)}">{suffix}</span>' if suffix else ''
    return f'<div style="display: inline-flex; align-items: center; gap: {size*0.2}px"><span style="{anton(size, ink)}">Just</span>{donut(size*1.4)}{suf}</div>'
def logo_ftr(suffix, size=17):
    suf = f'<span style="{anton(size, "currentColor")}">{suffix}</span>' if suffix else ''
    return f'<div style="display: inline-flex; align-items: center; gap: 4px"><span style="{anton(size, "currentColor")}">Just</span><span style="border-radius: 50%; box-shadow: 0 0 0 2px {HBG}; display: inline-flex">{donut(size*1.4)}</span>{suf}</div>'
def plain(body):
    return '<!doctype html><html lang="fr"><head><meta charset="utf-8"><style>body{margin:0; font-family: Inter, sans-serif}</style></head><body>' + body + '</body></html>'

# ======================= Instagram 4:5 (540 × 675, rendu en 1080 × 1350) =======================
SL = "position: relative; width: 540px; height: 675px; flex: none; box-sizing: border-box; overflow: hidden"
RUB_COUV = '2026-12-22'  # noms des rubriques au-dessus des mots de la couverture (Simon, 21/12), comme sur la vidéo ; avant cette date, sans
def rangees_couv(e, size, rond, ic, lab):
    """Couverture : pastille, nom de la rubrique, puis le mot surligné. Même disposition que la couverture de la vidéo (reel.py)."""
    return '\n'.join(f'''<div style="display: flex; align-items: center; gap: 16px">
<div style="width: {rond}px; height: {rond}px; border-radius: 50%; background: {C[k][0]}; display: flex; align-items: center; justify-content: center; flex: none">{icon(i["ic"], ic, C[k][1], 2.2)}</div>
<div style="display: flex; flex-direction: column; align-items: flex-start; gap: 9px">
<div style="{LAB}; font-size: {lab}px; font-family: Inter, sans-serif; line-height: 1.2; color: {HINK}">{i['rub']}</div>
<div style="background: {C[k][0]}; color: {C[k][1]}; padding: {HLP[0]}em 14px {HLP[1]}em; font-family: {AN}; font-size: {size}px; line-height: 1.08; text-transform: uppercase"><div style="{TRIM}">{i['word']}</div></div></div>
</div>''' for k, i in enumerate(e['infos']))

def ig_cover(e, a):
    size = min(fit(i['word'], 452 - 52 - 16 - 28, 88) for i in e['infos'])
    rows = '\n'.join(f'''<div style="display: flex; align-items: center; gap: 14px">
<div style="width: 60px; height: 60px; border-radius: 50%; background: {C[k][0]}; display: flex; align-items: center; justify-content: center; flex: none">{icon(i["ic"], 34, C[k][1], 2.2)}</div>
<div style="background: {C[k][0]}; color: {C[k][1]}; padding: {HLP[0]}em 14px {HLP[1]}em"><div style="{TRIM}">{i['word']}</div></div>
</div>''' for k, i in enumerate(e['infos']))
    ecart = 10
    if e['date'] >= RUB_COUV:
        size = min(fit(i['word'], 452 - 62 - 16 - 28, 80) for i in e['infos']); ecart = 17
        rows = rangees_couv(e, size, 62, 35, 14)
    return f'''<div style="{SL}; background: {HBG}; color: {HINK}; padding: 44px; display: flex; flex-direction: column; justify-content: space-between">
<div>
<div style="display: flex; justify-content: space-between; align-items: center">
{logo_hdr(a['suffixe'])}
<div style="{LAB}; font-size: 13px">{date_longue(e['date'])}</div>
</div>
<div style="margin-top: 26px; font-family: 'Inter Display', Inter, sans-serif; font-size: 30px; font-weight: 700; letter-spacing: -0.015em">3 infos. Pas plus.</div>
</div>
<div style="font-family: {AN}; font-size: {size}px; line-height: 1.08; text-transform: uppercase; display: flex; flex-direction: column; gap: {ecart}px">{rows}</div>
<div style="display: flex; justify-content: flex-end; align-items: center">
{arrow(HINK)}
</div>
{GRAIN}
</div>'''

# ---------- slides d'info avec dessin (Simon, 15/12/2026 ; publiées à partir du 16/12) ----------
# e['dessins'] = les 3 SVG de 540 × 144, chargés par rendre.py. Sans eux, tout est comme avant.
HD = 144            # hauteur du bandeau (176 au premier essai, affiné le 15/12 à la demande de Simon)
TT_HAUT = 160       # TikTok : ciel ajouté au-dessus, sous la barre de recherche
def rubrique_dessin(i, bg, fg, h=44):
    return f'<div style="display: flex; align-items: center; gap: 8px; background: {bg}; border-radius: {h / 2}px; padding: 0 17px 0 10px; height: {h}px">{icon(i["ic"], 26, fg, 2)}<div style="{LAB}; font-size: 13px">{i["rub"]}</div></div>'

def detail(i, fg, corps, titre, lh, f, centre=False):
    """Le texte du bas. Depuis le 20/12 (Simon, 19/12 : « l'explication en deux temps »), une question (i['q'], même
    surlignage que dans les vidéos), puis sa réponse (i['d']). Sans `q` (éditions d'avant), le détail seul, comme avant."""
    if not i.get('q'):
        return f'''<div style="font-size: {corps * f:.1f}px; line-height: {lh}; opacity: 0.82; text-wrap: pretty">{fr(i['d'])}</div>'''
    return f'''<div style="display: flex; flex-direction: column; gap: {12 if centre else 11}px; margin-top: 10px; align-items: {'center' if centre else 'flex-start'}">
<div style="font-family: {AN}; font-size: {titre * f:.1f}px; text-transform: uppercase; white-space: nowrap; background: color-mix(in srgb, {fg} 13%, transparent); padding: 0.2em 10px; margin-left: {0 if centre else -2}px"><div style="{TRIM}">{fr(i['q'])}</div></div>
<div style="font-size: {corps * f:.1f}px; line-height: {lh}; opacity: 0.82; text-wrap: pretty">{fr(i['d'])}</div></div>'''

def ig_info_dessin(e, a, k, size, Y0, f=1.0):
    i = e['infos'][k]; bg, fg = C[k]
    ytxt = Y0 + round(size * CAP) + 26
    return f'''<div style="{SL}; background: {bg}; color: {fg}">
<div data-deco style="position: absolute; left: 0; top: 0; width: 540px; height: {HD}px; overflow: hidden">{e['dessins'][k]}</div>
<div data-zone="head" style="position: absolute; left: 30px; right: 30px; top: 24px; height: 40px; display: flex; justify-content: space-between; align-items: center">
{rubrique_dessin(i, bg, fg, 40)}
<div style="background: {bg}; border-radius: 12px; padding: 9px 11px">{bars([fg] * 3, k)}</div>
</div>
<div data-zone="word" style="position: absolute; left: 44px; top: {Y0}px; margin-left: -0.022em; font-family: {AN}; font-size: {size}px; text-transform: uppercase; {TRIM}">{i['word']}</div>
<div data-zone="txt" style="position: absolute; left: 44px; right: 44px; top: {ytxt}px; display: flex; flex-direction: column; gap: 12px">
<div style="font-family: 'Inter Display', Inter, sans-serif; font-size: {26.5 * f:.1f}px; font-weight: 700; line-height: 1.18; letter-spacing: -0.015em; text-wrap: balance">{fr(i['s'])}</div>
{detail(i, fg, 17.5, 27, 1.42, f)}
</div>
<div data-zone="foot" style="position: absolute; left: 44px; right: 44px; bottom: 38px">
<div style="height: 1px; background: {fg}; opacity: 0.22; margin-bottom: 12px"></div>
<div style="display: flex; justify-content: space-between; align-items: baseline; gap: 16px">
<div style="font-size: 13px; font-weight: 600"><span style="letter-spacing: 0.08em; font-weight: 700">SOURCES</span>{NB}{NB}{fr(i['src'])}</div>
{logo_ftr(a['suffixe'])}
</div></div>
{GRAIN}
</div>'''

def ig_info(e, a, k, size, Y0):
    i = e['infos'][k]; bg, fg = C[k]
    ytxt = Y0 + round(size * CAP) + 34
    hico = f'<div style="width: 54px; height: 54px; border-radius: 50%; background: color-mix(in srgb, {fg} 13%, transparent); display: flex; align-items: center; justify-content: center">{icon(i["ic"], 34, fg, 2)}</div>'
    return f'''<div style="{SL}; background: {bg}; color: {fg}">
<div data-zone="head" style="position: absolute; left: 44px; right: 44px; top: 44px; height: 54px; display: flex; justify-content: space-between; align-items: center">
<div style="display: flex; align-items: center; gap: 12px">{hico}<div style="{LAB}">{i['rub']}</div></div>
{bars([fg] * 3, k)}
</div>
<div data-zone="word" style="position: absolute; left: 44px; top: {Y0}px; margin-left: -0.022em; font-family: {AN}; font-size: {size}px; text-transform: uppercase; {TRIM}">{i['word']}</div>
<div data-zone="txt" style="position: absolute; left: 44px; right: 44px; top: {ytxt}px; display: flex; flex-direction: column; gap: 14px">
<div style="font-family: 'Inter Display', Inter, sans-serif; font-size: 27px; font-weight: 700; line-height: 1.18; letter-spacing: -0.015em; text-wrap: balance">{fr(i['s'])}</div>
<div style="font-size: 18px; line-height: 1.45; opacity: 0.82; text-wrap: pretty">{fr(i['d'])}</div>
</div>
<div data-zone="foot" style="position: absolute; left: 44px; right: 44px; bottom: 44px">
<div style="height: 1px; background: {fg}; opacity: 0.22; margin-bottom: 14px"></div>
<div style="display: flex; justify-content: space-between; align-items: baseline; gap: 16px">
<div style="font-size: 12px; font-weight: 600"><span style="letter-spacing: 0.08em; font-weight: 700">SOURCES</span>{NB}{NB}{fr(i['src'])}</div>
{logo_ftr(a['suffixe'])}
</div></div>
{GRAIN}
</div>'''

def fin_blocs(a, taille, demain, rond, label, ecart):
    """Dernière slide (Simon, 15/12 au soir) : tout est gardé, mais en deux blocs alignés à gauche comme la couverture :
    la félicitation, puis « demain » avec les 3 rubriques. Le site est à part, en pied de page, comme les sources."""
    rub = ''.join(f'''<div style="display: flex; align-items: center; gap: {round(rond * 0.27)}px"><div style="width: {rond}px; height: {rond}px; border-radius: 50%; background: {C[k][0]}; display: flex; align-items: center; justify-content: center; flex: none">{icon(ic, round(rond * 0.58), C[k][1], 2)}</div>
<div style="{CAPS}; font-size: {label}px; white-space: nowrap">{lab}</div></div>''' for k, (ic, lab) in enumerate(zip(a['icones'], a['labels'])))
    haut = f'''<div style="display: flex; flex-direction: column; align-items: flex-start; gap: {round(taille * 0.23)}px">
<div style="font-family: {AN}; font-size: {taille}px; text-transform: uppercase; {TRIM}">Bravo{NNB}!</div>
<div style="font-family: {AN}; font-size: {taille}px; text-transform: uppercase; white-space: nowrap; background: {C[1][0]}; color: {C[1][1]}; padding: {HLP[0]}em 14px {HLP[1]}em"><div style="{TRIM}">Tu es à jour</div></div></div>'''
    bas = f'''<div><div style="font-family: 'Inter Display', Inter, sans-serif; font-size: {demain}px; font-weight: 700; letter-spacing: -0.015em; margin-bottom: 20px">Demain, 3 autres. Pas plus.</div>
<div style="display: flex; gap: {ecart}px">{rub}</div></div>'''
    pied = f'''<div><div style="height: 1px; background: {HINK}; opacity: 0.18; margin-bottom: 16px"></div>
<div style="font-size: 16px; font-weight: 600"><span style="opacity: 0.6">Pour creuser{NNB}: </span>just3.fr</div></div>'''
    return haut, bas, pied

def ig_fin(a):
    haut, bas, pied = fin_blocs(a, 88, 27, 48, 14, 26)
    return f'''<div style="{SL}; background: {HBG}; color: {HINK}; padding: 44px; display: flex; flex-direction: column; justify-content: space-between; font-family: Inter, sans-serif">
<div>{logo_hdr(a['suffixe'])}</div>
{haut}
{bas}
{pied}
{GRAIN}
</div>'''

def ig_carrousel(e, a, Y0, f=1.0):
    if e.get('dessins'):
        size = min(fit(i['word'], 452, 146) for i in e['infos'])
        return [ig_cover(e, a)] + [ig_info_dessin(e, a, k, size, Y0, f) for k in range(3)] + [ig_fin(a)]
    size = min(fit(i['word'], 452, 190) for i in e['infos'])
    return [ig_cover(e, a)] + [ig_info(e, a, k, size, Y0) for k in range(3)] + [ig_fin(a)]

# ======================= TikTok 9:16 (540 × 960, rendu en 1080 × 1920) =======================
# Zone sûre (mesurée sur l'iPhone de Simon le 7/12) : x 34–450 (68–900 px) ; y 184–776 (368–1552 px), sous la barre de recherche
# et le compteur « 1/5 », au-dessus de la légende ; au-dessus de 1 000 px, le mot géant peut aller jusqu'à 486 (972 px).
W, H = 540, 960
L, R, RU, TOP, BOT = 34, 450, 486, 184, 776
FR = f"position: relative; width: {W}px; height: {H}px; flex: none; overflow: hidden; box-sizing: border-box"

def tt_info_dessin(e, a, k, size, Y0, f=1.0):
    from dessins import prolonger
    i = e['infos'][k]; bg, fg = C[k]
    ytxt = Y0 + round(size * CAP) + 28
    return f"""<div style="{FR}; background: {bg}; color: {fg}; text-align: center">
<div data-deco style="position: absolute; left: 0; top: 0; width: {W}px; height: {TT_HAUT + HD}px; overflow: hidden">{prolonger(e['dessins'][k], TT_HAUT)}</div>
<div data-zone="head" style="position: absolute; left: {L}px; right: {W - R}px; top: {TOP + 2}px; height: 40px; display: flex; align-items: center">{rubrique_dessin(i, bg, fg, 40)}</div>
<div data-zone="word" style="position: absolute; left: {L}px; right: {W - R}px; top: {Y0}px; font-family: {AN}; font-size: {size}px; text-transform: uppercase; {TRIM}">{i['word']}</div>
<div data-zone="txt" style="position: absolute; left: {L}px; right: {W - R}px; top: {ytxt}px; display: flex; flex-direction: column; gap: 14px; align-items: center">
<div style="font-family: 'Inter Display', Inter, sans-serif; font-size: {29 * f:.1f}px; font-weight: 700; line-height: 1.16; letter-spacing: -0.015em; text-wrap: balance">{fr(i['s'])}</div>
{detail(i, fg, 19, 29, 1.4, f, True)}
</div>
<div data-zone="foot" style="position: absolute; left: {L}px; right: {W - R}px; bottom: {H - BOT}px">
<div style="height: 1px; background: {fg}; opacity: 0.22; margin: 0 60px 12px"></div>
<div style="font-size: 14px; font-weight: 600"><span style="letter-spacing: 0.08em; font-weight: 700">SOURCES</span>{NB}{NB}{fr(i['src'])}</div></div>
{GRAIN}
</div>"""

def tt_info(e, a, k, size, Y0, f=1.0):
    i = e['infos'][k]; bg, fg = C[k]
    ytxt = Y0 + round(size * CAP) + 34
    hico = f'<div style="width: 58px; height: 58px; border-radius: 50%; background: color-mix(in srgb, {fg} 13%, transparent); display: flex; align-items: center; justify-content: center">{icon(i["ic"], 36, fg, 2)}</div>'
    return f"""<div style="{FR}; background: {bg}; color: {fg}; text-align: center">
<div data-zone="head" style="position: absolute; left: {L}px; right: {W - R}px; top: {TOP}px; height: 58px; display: flex; justify-content: center; align-items: center; gap: 12px">{hico}<div style="{LAB}; font-size: 15px">{i['rub']}</div></div>
<div data-zone="word" style="position: absolute; left: {L}px; right: {W - R}px; top: {Y0}px; font-family: {AN}; font-size: {size}px; text-transform: uppercase; {TRIM}">{i['word']}</div>
<div data-zone="txt" style="position: absolute; left: {L}px; right: {W - R}px; top: {ytxt}px; display: flex; flex-direction: column; gap: 18px; align-items: center">
<div style="font-family: 'Inter Display', Inter, sans-serif; font-size: {31.5 * f:.1f}px; font-weight: 700; line-height: 1.15; letter-spacing: -0.015em; text-wrap: balance">{fr(i['s'])}</div>
<div style="font-size: {20 * f:.1f}px; line-height: 1.42; opacity: 0.82; text-wrap: pretty">{fr(i['d'])}</div>
</div>
<div data-zone="foot" style="position: absolute; left: {L}px; right: {W - R}px; bottom: {H - BOT}px">
<div style="height: 1px; background: {fg}; opacity: 0.22; margin: 0 60px 14px"></div>
<div style="font-size: 13px; font-weight: 600"><span style="letter-spacing: 0.08em; font-weight: 700">SOURCES</span>{NB}{NB}{fr(i['src'])}</div></div>
{GRAIN}
</div>"""

def tt_cover(e, a):
    size = min(fit(i['word'], (R - L) - 62 - 14 - 28, 100) for i in e['infos'])
    rows = '\n'.join(f'''<div style="display: flex; align-items: center; gap: 14px">
<div style="width: 62px; height: 62px; border-radius: 50%; background: {C[k][0]}; display: flex; align-items: center; justify-content: center; flex: none">{icon(i["ic"], 35, C[k][1], 2.2)}</div>
<div style="background: {C[k][0]}; color: {C[k][1]}; padding: {HLP[0]}em 14px {HLP[1]}em"><div style="{TRIM}">{i['word']}</div></div>
</div>''' for k, i in enumerate(e['infos']))
    ecart, haut = 22, 140
    if e['date'] >= RUB_COUV:
        size = min(fit(i['word'], (R - L) - 64 - 16 - 28, 82) for i in e['infos']); ecart = 20; haut = 166
        rows = rangees_couv(e, size, 64, 36, 15)
    return f'''<div style="{FR}; background: {HBG}; color: {HINK}">
<div style="position: absolute; left: {L}px; right: {W - R}px; top: {TOP}px; display: flex; justify-content: space-between; align-items: center">
{logo_hdr(a['suffixe'], 32)}<div style="{LAB}; font-size: 13px">{date_longue(e['date'])}</div></div>
<div style="position: absolute; left: {L}px; right: {W - R}px; top: {TOP + 66}px; font-family: 'Inter Display', Inter, sans-serif; font-size: 34px; font-weight: 700; letter-spacing: -0.015em">3 infos. Pas plus.</div>
<div style="position: absolute; left: {L}px; right: {W - R}px; top: 0; bottom: 0; display: flex; flex-direction: column; justify-content: center; padding: {TOP + haut}px 0 {H - BOT + 40}px">
<div style="font-family: {AN}; font-size: {size}px; line-height: 1.08; text-transform: uppercase; display: flex; flex-direction: column; gap: {ecart}px">{rows}</div></div>
{GRAIN}
</div>'''

def tt_fin(a):
    haut, bas, pied = fin_blocs(a, 82, 29, 44, 13, 17)
    return f'''<div style="{FR}; background: {HBG}; color: {HINK}">
<div style="position: absolute; left: {L}px; right: {W - R}px; top: {TOP}px; bottom: {H - BOT}px; display: flex; flex-direction: column; justify-content: space-between">
<div>{logo_hdr(a['suffixe'], 32)}</div>
{haut}
{bas}
{pied}
</div>
{GRAIN}
</div>'''

def tt_carrousel(e, a, Y0, f=1.0):
    if e.get('dessins'):
        size = min(fit(i['word'], R - L, 118) for i in e['infos'])
        return [tt_cover(e, a)] + [tt_info_dessin(e, a, k, size, Y0, f) for k in range(3)] + [tt_fin(a)]
    size = min(fit(i['word'], RU - L, 220) for i in e['infos'])
    return [tt_cover(e, a)] + [tt_info(e, a, k, size, Y0, f) for k in range(3)] + [tt_fin(a)]

# ======================= contrôles automatiques (dans le navigateur) =======================
MESURE = """() => [...document.querySelectorAll('body > div > div')].slice(1, 4).map(s => {
  const R = s.getBoundingClientRect(); const w = s.querySelector('[data-zone=word]').getBoundingClientRect();
  const t = s.querySelector('[data-zone=txt]').getBoundingClientRect(); const f = s.querySelector('[data-zone=foot]').getBoundingClientRect();
  const h = s.querySelector('[data-zone=head]').getBoundingClientRect();
  return {cap: w.height, txt: t.height, foot: f.top - R.top, head: h.bottom - R.top}; })"""

# Pour chaque slide : tout texte, icône ou anneau doit rester dans la zone permise ; le texte ne doit pas toucher le pied.
CONTROLE = """([fmt]) => [...document.querySelectorAll('body > div > div')].map((f, n) => {
  const R = f.getBoundingClientRect(); const bad = []; const tt = fmt === 'tt';
  const test = (b, lab) => { if (!b.width || !b.height) return;
    const x0 = (b.left - R.left) * 2, x1 = (b.right - R.left) * 2, y0 = (b.top - R.top) * 2, y1 = (b.bottom - R.top) * 2;
    const ko = tt ? (x0 < 60 || y0 < 360 || y1 > 1590 || x1 > (y1 > 1000 ? 900 : 975))
                  : (x0 < 60 || y0 < 60 || x1 > 1020 || y1 > 1290);
    if (ko) bad.push(lab.slice(0, 30) + ' [' + [x0, x1, y0, y1].map(Math.round).join(', ') + ']'); };
  const w = document.createTreeWalker(f, NodeFilter.SHOW_TEXT); let n2;
  while ((n2 = w.nextNode())) { if (!n2.textContent.trim() || n2.parentElement.closest('[data-deco]')) continue;
    const r = document.createRange(); r.selectNodeContents(n2); for (const b of r.getClientRects()) test(b, n2.textContent.trim()); }
  f.querySelectorAll('svg').forEach(s => { if (!s.closest('[data-deco]') && !s.parentElement.closest('svg')) test(s.getBoundingClientRect(), 'icône'); });
  const t = f.querySelector('[data-zone=txt]'), ft = f.querySelector('[data-zone=foot]'), wd = f.querySelector('[data-zone=word]'), hd = f.querySelector('[data-zone=head]');
  if (t && ft) { const gap = (ft.getBoundingClientRect().top - t.getBoundingClientRect().bottom) * 2; if (gap < 30) bad.push('texte trop près des sources (' + Math.round(gap) + ' px)'); }
  if (wd && hd) { const gap = (wd.getBoundingClientRect().top - hd.getBoundingClientRect().bottom) * 2; if (gap < 30) bad.push('mot géant trop près de l’en-tête (' + Math.round(gap) + ' px)'); }
  return {slide: n + 1, problemes: bad}; })"""
