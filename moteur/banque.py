"""JUST 3 : banque d'éléments dessinés (idée de Simon, 16/12/2026).

Le but : ne pas repartir de zéro chaque matin. Les éléments déjà dessinés (une loutre, un tank, un cadenas…)
sont rangés ici, avec leurs mots-clés dans banque.json, et resservent en décor ou comme point de départ.
Mais le lecteur ne doit jamais avoir l'impression d'avoir déjà vu le dessin : on reprend des éléments,
jamais une scène entière. Règles complètes : DESSINS.md, section « Banque d'éléments ».

Dans editions/DATE/dessins.py :
    from dessins import *
    import banque as B
    b += B.placer(B.loutre(), 300, 137, 0.9)                 # x, y, échelle
    b += B.placer(B.sapin(q=P['r']), 80, 150, 0.7, miroir=True)

Attention : dans un élément, un tracé ne commence jamais par « M0 » suivi d'un nombre positif (« M0 8… ») :
svg() le prendrait pour un sol à prolonger jusqu'au bord. Écrire « M0.0 8… » (verifie le contrôle).

Chaque élément est une fonction qui renvoie du SVG. Avec ses réglages par défaut, il est identique au dessin
d'origine ; `q=P['r']`, `P['b']` ou `P['j']` le recolore aux teintes d'une autre rubrique. Point d'ancrage
(0, 0) : au sol, au milieu (« bas »), sauf indication « centre » ou « absolu » dans banque.json.

    python3 moteur/banque.py cherche loutre rivière     # éléments qui correspondent, leur taille, et ce qu'on a le droit d'en faire
    python3 moteur/banque.py planche /tmp/p.png r loutre roseau   # ces éléments sur une image, recolorés à la rubrique (r, b ou j)
    python3 moteur/banque.py controle AAAA-MM-JJ loutre:principal roseau:decor   # avant les rendus : règles respectées ?
    python3 moteur/banque.py recents AAAA-MM-JJ         # les dessins des 7 éditions d'avant, pour le relecteur « dessin »
    python3 moteur/banque.py note AAAA-MM-JJ loutre:principal roseau:decor       # après la publication
    python3 moteur/banque.py mesure                     # tailles des éléments dans banque.json (après un ajout)
    python3 moteur/banque.py verifie                    # cohérence banque.py / banque.json
"""
import os, re, sys, json, math, random, datetime, unicodedata

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dessins import P, R, C, D, L, G, T  # noqa: E402

ICI = os.path.dirname(os.path.abspath(__file__))
INDEX = os.path.join(ICI, 'banque.json')
DELAI_PRINCIPAL = 30   # jours avant qu'un élément puisse redevenir le sujet principal


# ---------------------------------------------------------------- outils
def placer(el, x=0, y=0, s=1, r=0, miroir=False, e=''):
    """Pose un élément : position, échelle, rotation (degrés), miroir gauche-droite (refusé s'il y a du texte)."""
    if miroir and '<text' in el:
        raise ValueError('miroir impossible : cet élément contient du texte, qui serait écrit à l’envers')
    return f'<g transform="translate({x} {y}) rotate({r}) scale({-s if miroir else s} {s})" {e}>{el}</g>'


def melange(c1, c2, t):
    """Couleur entre c1 et c2 (t = 0 donne c1, t = 1 donne c2)."""
    a = [int(c1[i:i + 2], 16) for i in (1, 3, 5)]
    b = [int(c2[i:i + 2], 16) for i in (1, 3, 5)]
    return '#' + ''.join(f'{round(x + (y - x) * t):02X}' for x, y in zip(a, b))


def _q(q, defaut):
    return P[defaut] if q is None else q


# ================================================================ ÉLÉMENTS
# ---- ciel, nature
def soleil(c='#FFC93C', r=30, halo=True):
    """Soleil rond avec halo. Ancrage : centre."""
    return (C(0, 0, r * 46 / 30, c, 'opacity=".25"') if halo else '') + C(0, 0, r, c)


def soleil_rayons(c='#FFC93C', r=62):
    """Soleil levant à rayons (rayons sur la moitié haute). Ancrage : centre du disque."""
    k = r / 62
    return ''.join(L(f'M{78 * k * math.cos(a):.1f} {-78 * k * math.sin(a):.1f}L{94 * k * math.cos(a):.1f} {-94 * k * math.sin(a):.1f}',
                     c, 7 * k) for a in [math.pi * i / 8 for i in range(9)]) + C(0, 0, r, c)


def sapin(q=None, c=None, neige=True):
    """Sapin, pointe enneigée. Ancrage : bas du tronc."""
    c = c or ('#6FA3C2' if q is None else q['soft'])
    t = '#4B6C82' if q is None else q['ink']
    b = D('M0 -58L17 -26H9L22 -2H-22L-9 -26H-17Z', c) + (D('M0 -58L7 -44Q0 -40 -7 -44Z', '#fff') if neige else '') + R(-2.5, -2, 5, 8, t)
    return placer(b, 0, -6)


def palmier(q=None, c=None):
    """Palmier en silhouette. Ancrage : pied."""
    c = c or ('#16405F' if q is None else q['ink'])
    return L('M0.0 0Q4 -26 0 -50', c, 4) + ''.join(L(f'M0 -50Q{dx * .5} {-62 + abs(dy) * .1} {dx} {dy - 50}', c, 4.2)
                                                for dx, dy in ((-20, 4), (20, 4), (-15, -9), (15, -9), (-9, 10), (9, 10)))


def fleur(c='#fff', coeur='#FFC93C', tige='#5F7326'):
    """Petite fleur à 5 pétales sur sa tige. Ancrage : pied de la tige."""
    y = -14
    return L(f'M0 {y}v14', tige, 2.5) + ''.join(C(5 * math.cos(t), y + 5 * math.sin(t), 3.6, c) for t in [k * 1.2566 for k in range(5)]) + C(0, y, 2.8, coeur)


def roseau(h=48, tige='#5F7326', epi='#7A4E2D'):
    """Roseau (massette) de hauteur h, pour une rive. Ancrage : niveau de l'eau (la tige descend de 8 dessous)."""
    return L(f'M0.0 8V{-h}', tige, 3.5) + R(-4, -h - 8, 8, 22, epi, 4)


def neige(seed=11, n=70, evite=(160, 400, 62), zone=(4, 536, 4, 160)):
    """Flocons au hasard sur le bandeau. evite = (x1, x2, y) : pas de flocon dans x1 < x < x2 sous y. Ancrage : absolu."""
    rnd = random.Random(seed); b = ''
    for _ in range(n):
        x, y = rnd.randint(zone[0], zone[1]), rnd.randint(zone[2], zone[3])
        if not (evite and evite[0] < x < evite[1] and y > evite[2]):
            b += C(x, y, rnd.choice([1.4, 1.9, 2.5]), '#fff')
    return b


# ---- animaux
def loutre(brun='#7A4E2D', clair='#E9CFA6', fonce='#33241A'):
    """Loutre qui nage, tête hors de l'eau, dos et queue derrière (à gauche, jusqu'à x = -150). Ancrage : centre de la tête ; l'eau doit passer devant vers y = +6."""
    t = C(-28, -18, 5.5, brun) + C(28, -18, 5.5, brun) + D('M-34 14V4Q-40 -31 0 -32Q40 -31 34 4V14Z', brun)
    t += f'<ellipse cx="0" cy="-6" rx="21" ry="12" fill="{clair}"/>' + f'<ellipse cx="0" cy="-13" rx="7.5" ry="4.5" fill="{fonce}"/>'
    t += C(-18, -20, 3, fonce) + C(18, -20, 3, fonce) + L('M0 -8V-4M-6 -2Q-3 1 0 -4Q3 1 6 -2', fonce, 1.8)
    t += L('M-20 -6L-42 -10M-20 -2L-42 -1M20 -6L42 -10M20 -2L42 -1', fonce, 1.5)
    corps = placer(D('M150 148Q170 124 192 148Z', brun) + D('M186 148Q224 102 272 148Z', brun), -300, -137)
    return corps + placer(t, 0, 0, 1.25)


def albatros_vol(c='#33363B', bec='#F08A3C'):
    """Grand oiseau marin en vol plané (albatros, goéland). Ancrage : centre."""
    b = D('M-96 -20Q-58 -34 -26 -14Q-12 -5 -4 -4L10 -7Q20 -34 62 -50Q84 -57 104 -50Q70 -38 50 -18Q36 -3 26 3Q16 12 -6 10Q-20 6 -34 0Q-62 -16 -96 -20Z', c)
    return b + D('M-34 10L-18 2Q4 -6 26 -8Q36 -10 40 -2Q42 6 32 9Q8 18 -20 13Z', '#fff') + D('M39 -5L54 0Q57 3 55 7L50 4L40 4Z', bec) + C(34, -3, 1.9, c)


def oiseau_vol(c='#0B4F86'):
    """Oiseau en vol vu de face, ailes ouvertes (silhouette). Ancrage : centre."""
    return D('M0.0 4Q-12 -20 -44 -26Q-26 -10 -16 8Q-6 14 0 12Q6 14 16 8Q26 -10 44 -26Q12 -20 0 4Z', c) + D('M-5 8Q0 26 5 8Z', c)


def echassier(c='#8A4B12'):
    """Oiseau échassier de profil (héron, cigogne), silhouette. Ancrage : pieds."""
    return placer(L('M-2 8V38M5 8V38', c, 2.4) + D('M-26 -2Q-8 -16 8 -10Q14 -22 10 -32Q8 -44 20 -45Q27 -45 28 -39L48 -34L28 -33Q20 -34 20 -28Q24 -10 12 4Q0 14 -26 -2Z', c), 0, -38)


def martin_pecheur(c='#9A2B2B'):
    """Martin-pêcheur posé sur une branche, silhouette. Ancrage : branche."""
    return placer(D('M-40 -14L-8 -21Q-4 -33 10 -33Q26 -32 27 -14Q28 6 14 20L20 38L8 36L4 21Q-8 12 -9 -10Z', c) + C(7, -21, 2.8, '#fff') + L('M-12 25H34', c, 3.5), 0, -25)


# ---- symboles
def coeur(c='#E2364C'):
    """Cœur. Ancrage : centre."""
    return D('M0.0 12C-16 2 -17 -13 -7 -14C-3 -14 -1 -11 0 -9C1 -11 3 -14 7 -14C17 -13 16 2 0 12Z', c)


def bulle_coeur(c='#E2557F', interieur='#fff'):
    """Bulle de message (queue à droite) avec un cœur. Ancrage : centre."""
    return R(-25, -21, 50, 42, c, 13) + D('M8 18l14 16 1-18z', c) + coeur(interieur)


def bulle_points(c='#fff', points='#B54A7C'):
    """Bulle de message (queue à gauche) avec « … ». Ancrage : centre."""
    return R(-27, -20, 54, 40, c, 13) + D('M-8 18l-14 15 0-18z', c) + ''.join(C(x, 0, 4, points) for x in (-13, 0, 13))


def drapeau_tricolore(couleurs=('#2B4FA8', '#fff', '#E2364C'), mat='#fff', h=40):
    """Drapeau à 3 bandes verticales sur son mât (France par défaut ; Italie, Belgique, Irlande… en changeant les couleurs). Ancrage : pied du mât."""
    b = L(f'M0.0 0V{-h}', mat, 3)
    return b + ''.join(R(1.5 + 13 * i, -h + 1, 13, 24, c) for i, c in enumerate(couleurs))


def feuille_erable(c='#D52B1E'):
    """Feuille d'érable (Canada, automne). Ancrage : centre."""
    return D('M0 -30L6 -19L14 -23L11 -7L20 -14L22 -8L31 -9L27 1L31 4L15 15L17 21L1.5 18.5L2 31H-2L-1.500 18.5L-17 21L-15 15L-31 4L-27 1L-31 -9L-22 -8L-20 -14L-11 -7L-14 -23L-6 -19Z', c)


def drapeau_canada(q=None):
    """Drapeau du Canada sur son mât. Ancrage : pied du mât."""
    k = _q(q, 'b')['ink']
    b = L('M424 166V76', k, 4.5) + C(424, 74, 4.5, k) + R(426, 80, 24, 48, '#D52B1E') + R(450, 80, 48, 48, '#fff') + R(498, 80, 24, 48, '#D52B1E') + placer(feuille_erable(), 474, 104, .62)
    return placer(b, -424, -166)


def globe(q=None):
    """Globe avec méridiens et une orbite en pointillé, sans pays. Ancrage : centre."""
    q = _q(q, 'b')
    b = f'<circle cx="0" cy="0" r="66" fill="{q["mid"]}"/>' + ''.join(f'<ellipse cx="0" cy="0" rx="{a}" ry="66" fill="none" stroke="{q["b"]}" stroke-width="3.5"/>' for a in (24, 50))
    b += L('M0 -66V66M-66 0H66M-57 -33H57M-57 33H57', q['b'], 3.5) + f'<circle cx="0" cy="0" r="66" fill="none" stroke="{q["ink"]}" stroke-width="5"/>'
    return b + '<ellipse cx="0" cy="0" rx="104" ry="26" fill="none" stroke="#fff" stroke-width="3" stroke-dasharray="2 9" stroke-linecap="round" transform="rotate(-18)"/>'


def helice_adn(cy=122, am=42, per=214, x0=-80, x1=620, brins=(('#5B4B00', '#A8912A'), ('#E0A800', '#C9AE3F')), barreaux=('#F08A3C', '#2F9C8F')):
    """Double hélice d'ADN en relief, d'un bord à l'autre du bandeau. Ancrage : absolu."""
    N = 260; seg = []
    f = lambda x, ph: (cy + am * math.sin(2 * math.pi * x / per + ph), math.cos(2 * math.pi * x / per + ph))
    for j in range(36):
        x = -70 + j * 19.5; y1, z1 = f(x, 0); y2, z2 = f(x, math.pi); m = (y1 + y2) / 2
        if abs(y1 - y2) < 20:
            continue
        for y, z, c in ((y1, z1, barreaux[0]), (y2, z2, barreaux[1])):
            seg.append((-.2 + z * .1, L(f'M{x:.1f} {m:.1f}V{y:.1f}', c, 6.5)))
    for ph, (av, ar) in zip((0, math.pi), brins):
        X = [x0 + i * (x1 - x0) / N for i in range(N + 1)]
        for a, c in zip(X, X[1:]):
            y1, z = f(a, ph); y2, _ = f(c, ph); t = (z + 1) / 2
            seg.append((z, L(f'M{a:.1f} {y1:.1f}L{c:.1f} {y2:.1f}', av if z > -.05 else ar, round(8 + 6 * t, 1))))
    return ''.join(s for z, s in sorted(seg, key=lambda s: s[0]))


def hemicycle(q=None, nb=577, en_avant=172, c1='#fff', c2=None):
    """Hémicycle de points (sièges d'une assemblée) ; les `en_avant` premiers en blanc. Ancrage : milieu de la base."""
    c2 = c2 or _q(q, 'r')['soft']; pts = []
    rows = [(52 + i * 13.2) for i in range(8)]; s = sum(rows); cnt = [round(nb * r / s) for r in rows]; cnt[-1] += nb - sum(cnt)
    for r, c in zip(rows, cnt):
        for k in range(c):
            pts.append((math.pi * (1 - k / (c - 1)), r))
    pts.sort(key=lambda t: -t[0])
    return ''.join(C(round(r * math.cos(a), 1), round(-r * math.sin(a), 1), 2, c1 if k < en_avant else c2, '' if k < en_avant else 'opacity=".5"')
                   for k, (a, r) in enumerate(pts))


# ---- argent
def billet(valeur='10', fond='#FFCFC6', fonce='#9A2B2B', motif=None):
    """Billet de banque (euro) ; motif = fonction(couleur) -> SVG, par ex. martin_pecheur. Ancrage : centre."""
    g = R(-88, -47, 176, 94, '#fff', 6) + R(-82, -41, 164, 82, fond, 3)
    g += D('M-82 20q14 -9 28 0t28 0t28 0t28 0t28 0t24 -3V38Q82 41 79 41H-79Q-82 41 -82 38Z', fonce, 'opacity=".22"') + D('M-82 29q14 -8 28 0t28 0t28 0t28 0t28 0t24 -3V38Q82 41 79 41H-79Q-82 41 -82 38Z', fonce, 'opacity=".3"')
    g += T(-73, -8, valeur, 34, fonce, "Anton", "start") + T(-73, 9, 'EURO', 11, fonce, "Inter", "start", 800) + R(-88, -47, 176, 94, 'none', 6, f'stroke="{fonce}" stroke-width="2.5"')
    pos = {'oiseau_vol': (36, -6, .95), 'echassier': (32, 34.96, .92), 'martin_pecheur': (34, 19.75, .95)}
    x, y, s = pos.get(getattr(motif, '__name__', ''), (34, -4, .95))
    return g + (placer(motif(fonce), x, y, s) if motif else '')


def pile_pieces(n=5, face='#FFC93C', tranche='#D99A1C'):
    """Pile de n pièces d'or. Ancrage : sous la première pièce."""
    o = ''
    for i in range(n):
        y = -i * 9
        o += D(f'M-21 {y - 6}V{y}Q0 {y + 8} 21 {y}V{y - 6}Z', tranche) + f'<ellipse cx="0" cy="{y - 6}" rx="21" ry="5.5" fill="{face}"/>'
    return o


# ---- bâtiments
def maison(q=None, w=34, h=30, t=16, mur=None):
    """Petite maison de village (mur, toit pointu, porte). Ancrage : bas, milieu."""
    q = _q(q, 'r')
    return R(-w / 2, -h, w, h, mur or q['pale']) + D(f'M{-w / 2 - 5} {-h}L0 {-h - t}L{w / 2 + 5} {-h}Z', q['mid']) + R(-4, -14, 8, 14, q['ink'])


def mairie(q=None, drapeau=True):
    """Mairie à fronton, horloge et drapeau tricolore. Ancrage : bas, milieu."""
    q = _q(q, 'r')
    b = R(244, 82, 96, 66, '#fff') + D('M238 82L292 54L346 82Z', q['mid']) + ''.join(R(x, y, 11, 15, q['ink'], 2) for x in (256, 322) for y in (92, 120))
    b += R(283, 118, 18, 30, q['ink'], 2) + C(292, 71, 6, '#fff') + R(286.5, 92, 11, 15, q['ink'], 2)
    b += placer(drapeau_tricolore(), 292, 54) if drapeau else ''
    return placer(b, -292, -148)


def batiment_etat(q=None, drapeau=True):
    """Bâtiment officiel à colonnes et fronton (ministère, État, tribunal), drapeau. Ancrage : bas des marches."""
    q = _q(q, 'r')
    m = D('M0 -100L112 -58H-112Z', q['pale']) + D('M0 -90L82 -62H-82Z', q['soft']) + R(-106, -58, 212, 10, '#fff') + ''.join(R(-92 + i * 33.6, -46, 16, 52, q['pale']) for i in range(6))
    m += R(-12, -34, 24, 40, q['ink']) + R(-106, 6, 212, 8, '#fff') + R(-116, 14, 232, 8, q['pale'])
    if drapeau:
        m += L('M0 -100V-132', '#fff', 3) + R(1, -132, 11, 20, '#2B4FA8') + R(12, -132, 11, 20, '#fff') + R(23, -132, 11, 20, '#E2364C')
    return placer(m, 0, -22)


def parlement_tour(q=None):
    """Long bâtiment officiel à toits verts, tour centrale à horloge (style parlement nord-américain). Ancrage : bas, milieu."""
    k = _q(q, 'b')['ink']; c = '#C9A877'; v = '#2E7D6B'; f = ''
    f += ''.join(D(f'M{x} -50L{x + 15} -84L{x + 30} -50Z', v) for x in (-152, -70, 40, 122))
    f += R(-152, -52, 304, 54, c) + D('M-156 -50L-146 -64H146L156 -50Z', v) + ''.join(R(x, -52, 30, 54, '#B8955F') for x in (-152, -70, 40, 122))
    f += R(-16, -122, 32, 124, '#B8955F') + D('M-19 -121L0 -152L19 -121Z', v) + C(0, -102, 10, '#fff') + L('M0 -102V-109M0 -102H5', k, 2) + D('M-9 2V-18Q0 -30 9 -18V2Z', k)
    f += ''.join(R(x, -38, 8, 24, k, 4) for x in (-141, -112, -94, -59, -31, 23, 51, 80, 100, 133))
    return placer(f, 0, -2)


def basilique(q=None):
    """Basilique à hautes tours effilées (Barcelone), en silhouette. Ancrage : bas, milieu."""
    if q is None:
        c, d, f = '#1B4D78', '#2F6E9E', '#BFE0F5'
    else:
        c, d, f = melange(q['ink'], q['mid'], .35), melange(q['ink'], q['mid'], .7), q['b']

    def tour(x, h, w, col):
        t = D(f'M{x - w} 152V{152 - h * .45:.0f}Q{x - w * .95:.1f} {152 - h * .85:.0f} {x} {152 - h}Q{x + w * .95:.1f} {152 - h * .85:.0f} {x + w} {152 - h * .45:.0f}V152Z', col)
        t += ''.join(R(x - 1.3, 152 - h + 14 + i * 9, 2.6, 5, f, 1.3) for i in range(int((h * .5) // 9)))
        return t + L(f'M{x} {152 - h}V{152 - h - 5}M{x - 3.5} {152 - h - 3}H{x + 3.5}', col, 2.2)
    b = tour(268, 134, 13, d) + tour(240, 106, 9, d) + tour(296, 106, 9, d)
    for x, h in ((208, 98), (225, 114), (311, 114), (328, 98)):
        b += tour(x, h, 7.5, c)
    b += D('M196 152V116L232 100L268 78L304 100L340 116V152Z', c) + D('M258 152V128Q268 112 278 128V152ZM228 152V134Q235 122 242 134V152ZM294 152V134Q301 122 308 134V152Z', f) + C(268, 104, 6.5, f)
    return placer(b, -268, -152)


def ville(x0=-60, x1=600, seed=3, c='#8DBFE0', hmin=18, hmax=48):
    """Ligne d'immeubles au hasard, de x0 à x1 (ville lointaine). Ancrage : sol à y = 0, x absolus."""
    rnd = random.Random(seed); x = x0; b = ''
    while x < x1:
        w = rnd.randint(16, 34); hh = rnd.randint(hmin, hmax); b += R(x, -hh, w + 1, hh, c); x += w
    return b


def bloc_operatoire(q=None, vert='#3E9C93', fonce='#1F5F59'):
    """Double porte de bloc opératoire avec son enseigne (hôpital). Ancrage : bas, milieu."""
    b = R(172, 12, 226, 142, '#fff', 6) + R(180, 36, 103, 118, vert) + R(287, 36, 103, 118, vert) + T(285, 30, 'BLOC OPÉRATOIRE', 14.5, fonce, "Inter", "middle", 800)
    for x in (231, 339):
        b += C(x, 76, 19, '#fff') + C(x, 76, 15, '#CDEDEA') + L(f'M{x - 7} 82L{x + 6} 69', '#fff', 3)
    b += R(272, 94, 6, 26, '#fff', 3) + R(292, 94, 6, 26, '#fff', 3) + R(180, 138, 103, 16, fonce, 0, 'opacity=".35"') + R(287, 138, 103, 16, fonce, 0, 'opacity=".35"')
    return placer(b, -285, -154)


def baie_serveurs(q=None, seed=5):
    """Armoire de serveurs informatiques avec voyants. Ancrage : bas, milieu."""
    q = _q(q, 'r'); rnd = random.Random(seed); x = -31
    o = R(x, -124, 62, 124, q['ink'], 5)
    for i in range(7):
        y = -115 + i * 16
        o += R(x + 7, y, 48, 10, melange(q['ink'], q['mid'], .35), 2.5)
        o += C(x + 14, y + 5, 2.2, rnd.choice(['#FFC93C', '#8CCBF2', q['pale']]))
        o += C(x + 21, y + 5, 2.2, rnd.choice(['#8CCBF2', q['pale'], q['b']]))
    return o


def cadenas(q=None, corps='#FFC93C', anse=None):
    """Gros cadenas fermé. Ancrage : bas, milieu."""
    q = _q(q, 'r')
    b = L('M271 92V70A29 29 0 0 1 329 70V92', anse or q['pale'], 11) + R(252, 88, 96, 70, corps, 11) + C(300, 117, 9, q['ink']) + D('M295 119H305L308 140H292Z', q['ink'])
    return placer(b, -300, -158)


# ---- transports, route
def voiture_face(q=None, c='#8CCBF2'):
    """Voiture vue de face (ou de dos), feux rouges. Ancrage : bas des roues."""
    k = _q(q, 'r')['ink']
    b = D('M-27 -24Q-23 -46 -14 -46H14Q23 -46 27 -24Z', c) + D('M-20 -26Q-17 -40 -11 -40H11Q17 -40 20 -26Z', k) + R(-35, -26, 70, 27, c, 9)
    b += R(-31, -18, 12, 8, '#E2364C', 3) + R(19, -18, 12, 8, '#E2364C', 3) + R(-12, -13, 24, 8, '#fff', 2) + R(-30, -1, 13, 9, k, 3) + R(17, -1, 13, 9, k, 3)
    return placer(b, 0, -8)


def voiture_profil(q=None, c='#E2364C', bas='#B5202F'):
    """Voiture de profil, vers la droite (miroir=True pour la gauche). Ancrage : sol sous les roues."""
    k = _q(q, 'b')['ink']; v = _q(q, 'b')['b']
    car = D('M-74 -18Q-76 -36 -56 -39L-38 -41Q-20 -66 4 -66H24Q44 -66 58 -41Q78 -38 78 -18Z', c)
    car += D('M-26 -41Q-13 -58 2 -58H8V-41Z', v) + D('M14 -41V-58H24Q36 -58 46 -41Z', v)
    car += R(-76, -24, 156, 12, bas, 5) + C(-70, -29, 4, '#FFC93C')
    car += ''.join(C(x, -11, 15, k) + C(x, -11, 6.5, v) for x in (-42, 46))
    return placer(car, 0, -4)


def pompe_essence(q=None):
    """Pompe de station-service avec son tuyau. Ancrage : bas, milieu."""
    q = _q(q, 'b'); k = q['ink']
    p = R(-25, -84, 50, 84, '#fff', 6) + R(-25, -84, 50, 12, q['mid'], 6) + R(-17, -64, 34, 22, k, 3) + R(-30, -5, 60, 8, k, 3)
    return p + L('M25 -18H33Q42 -18 42 -28V-52L30 -60', k, 4.5) + R(24, -66, 12, 12, k, 3)


def gare_peage(q=None):
    """Gare de péage d'autoroute : auvent, 4 cabines, enseigne « PÉAGE », barrière. Ancrage : bas, milieu (large : 460)."""
    q = _q(q, 'r')
    b = D('M66 70H486L506 94H46Z', '#fff') + R(46, 94, 460, 8, q['mid'])
    for x in (60, 190, 332, 462):
        b += R(x, 102, 30, 48, q['pale'], 3) + R(x + 6, 109, 18, 15, q['ink'], 3)
    b += R(246, 74, 60, 15, q['ink'], 4) + T(276, 86, 'PÉAGE', 12, '#fff', "Inter", "middle", 800)
    b += ''.join(R(226 + i * 15, 122, 15, 7, '#E2364C' if i % 2 == 0 else '#fff') for i in range(7)) + R(221, 116, 9, 34, q['ink'], 3)
    return placer(b, -276, -150)


def char(q=None, clair=None, fonce=None):
    """Char d'assaut (tank) de profil, canon à droite, sobre. Ancrage : bas des chenilles."""
    k = clair or ('#3F5566' if q is None else melange(q['ink'], q['mid'], .3))
    k2 = fonce or ('#2B3D4B' if q is None else q['ink'])
    ch = D('M-92 -18Q-92 -36 -74 -36H74Q92 -36 92 -18Q92 -2 74 -2H-74Q-92 -2 -92 -18Z', k2) + ''.join(C(x, -18, 11, k) + C(x, -18, 4, '#9DB3C2') for x in (-70, -42, -14, 14, 42, 70))
    ch += D('M-96 -38L-70 -58H76L94 -38Z', k) + D('M-46 -57Q-44 -86 -20 -88H24Q46 -86 50 -57Z', k) + L('M44 -74H128', k, 9) + R(124, -82, 16, 16, k, 3)
    return ch


def neige_sur_char():
    """Neige posée sur le char : à poser aux mêmes x, y, échelle que char(). Ancrage : absolu (coordonnées de char)."""
    return D('M-38 -86Q-8 -97 34 -87Q10 -82 -38 -82Z', '#fff') + D('M-88 -58Q-66 -66 -47 -59Z', '#fff') + D('M54 -59Q66 -65 86 -58Z', '#fff') + L('M62 -79H112', '#fff', 3.5)


# ---- énergie
def eolienne(c='#fff', contour='#B59A1E', angle=18, trait=1.6):
    """Éolienne (mât de 170, pales tournées de `angle`). trait = épaisseur voulue à l'écran ÷ échelle. Ancrage : pied du mât."""
    bl = ''.join(f'<path transform="rotate({angle + a})" d="M0 -3C6 -14 6 -30 1.500 -72L-1.500 -72C-3.500 -40 -6 -20 -3.500 -3Z"/>' for a in (0, 120, 240))
    return f'<g transform="translate(0 -170)" fill="{c}" stroke="{contour}" stroke-width="{trait}" stroke-linejoin="round"><path d="M-3 0L-5.500 170H5.500L3 0Z"/>{bl}<circle r="6"/></g>'


def panneau_solaire(q=None, c='#1F4E79'):
    """Panneau solaire incliné sur ses pieds. Ancrage : bas des pieds."""
    k = _q(q, 'j')['ink']
    return placer(D('M-30 0L-18 -28H34L22 0Z', c, 'stroke="#fff" stroke-width="2.500"') + L('M-12 0L0 -28M5 0L17 -28M-24 -14H28', '#fff', 1.6) + L('M-8 1V12M12 1V12', k, 3), 0, -12)


# ---- numérique
def smartphone(q=None, coeur_c='#E2364C'):
    """Smartphone avec deux publications (une vidéo, un cœur), 132 × 250 : à poser vers l'échelle 0,5. Ancrage : centre."""
    q = _q(q, 'r')
    pub = lambda y, k: R(-52, y, 104, 66, '#fff', 9) + C(-39, y + 13, 6.5, q['mid']) + R(-28, y + 9, 46, 7, q['soft'], 3.5) + R(-43, y + 26, 86, 30, (q['soft'], melange(q['soft'], '#FFFFFF', .3))[k], 5)
    b = R(-66, -96, 132, 250, q['ink'], 21) + R(-58, -88, 116, 234, q['pale'], 14) + R(-18, -86, 36, 8, q['ink'], 4) + pub(-70, 0) + pub(4, 1) + D('M-8 -42L10 -32L-8 -22Z', '#fff') + placer(coeur(coeur_c), 0, 44, .95)
    return placer(b, 0, -29)   # origine au centre (le téléphone fait 250 de haut : le prendre à l'échelle 0,5 environ)


# ---- maison, objets
def table(q=None, w=88):
    """Petite table. Ancrage : bas des pieds."""
    k = _q(q, 'j')['ink']; a = w / 2 - 10
    return R(-w / 2, -52, w, 7, k, 3.5) + L(f'M{-a} -45V0M{a} -45V0M{-a} -20H{a}', k, 4.5)


def verre_eau(q=None, eau='#4FB3E8'):
    """Verre d'eau. Ancrage : pied du verre."""
    k = _q(q, 'j')['ink']
    return D('M-12 -34H12L9.500 0H-9.500Z', '#fff') + D('M-11 -22H11L9.500 0H-9.500Z', eau) + L('M-12 -34L-9.500 0H9.500L12 -34', k, 2.4)


def jaguar_couche(c='#F0A23A', ombre='#DD8A2C', ta='#4A2C14', gorge='#FFE3B0', queue=True):
    """Jaguar allongé, tête à gauche, une patte avant étendue et l'autre qui pend (redessiné à la demande de Simon).
    Ancrage : branche sous le ventre, au milieu ; la patte et la queue descendent jusqu'à y = +56."""
    def ros(x, y, e):
        return G(''.join(f'<path d="M0.0 -5.4A5.4 5.4 0 0 1 4.6 -2.8" transform="rotate({a})" fill="none" stroke="{ta}" stroke-width="2.6" stroke-linecap="round"/>' for a in (0, 95, 190, 280)) + C(0, 0, 1.3, ta), x, y, e)
    def patte(x, y, f):
        return G(f'<ellipse cx="0" cy="0" rx="11.5" ry="8.6" fill="{f}"/>' + ''.join(L(f'M{dx} {2.2 - abs(dx) * .12:.1f}V7', ta, 1.5) for dx in (-3.8, 0.3, 4.4)), x, y)
    b = L('M66 -20Q88 -10 84 20Q80 44 92 56', c, 11) + L('M86 43Q84 50 92 56', ta, 11) + L('M85 12L80 11M84 28L79 27', ta, 3.4) if queue else ''
    b += D('M-30 -20Q-60 -16 -86 -12Q-92 -2 -84 1L-30 1Z', ombre) + patte(-87, -5.5, ombre)
    b += D('M-50 -8Q-54 -42 -18 -45Q8 -47 30 -44Q58 -47 72 -32Q82 -18 74 -2Q70 3 56 3H-36Q-48 3 -50 -8Z', c) + D('M-30 3Q-4 -7 34 3Z', gorge)
    b += ''.join(ros(*a) for a in ((6, -31, 1), (23, -26, .95), (10, -15, .8), (25, -39, .7), (41, -37, .8), (-13, -38, .7), (57, -38, .65)))
    b += D('M34 3Q26 -14 38 -26Q52 -36 67 -27Q79 -17 73 -2Q70 3 60 3Z', c) + L('M35 -3Q29 -16 39 -26Q47 -33 57 -32', ombre, 2.6) + patte(34, -1.5, c)
    b += ''.join(ros(*a) for a in ((54, -19, .95), (66, -10, .65), (50, -5, .6)))
    b += D('M-38 -30Q-22 -40 -8 -27Q2 -14 -6 0Q-12 10 -12 22Q-12 31 -20 32Q-29 32 -29 22Q-29 8 -33 -2Q-40 -16 -38 -30Z', c) + L('M-7 -26Q2 -14 -5 -1Q-9 6 -10.5 13', ombre, 2.6)
    b += patte(-20.5, 32, c) + ros(-14, -19, .8) + ''.join(C(x, y, 1.8, ta) for x, y in ((-21, -4), (-13, -5), (-22, 6), (-16, 12), (-24, 17), (-17, 22)))
    t = C(-19, -17, 8.5, c) + C(19, -17, 8.5, c) + C(-19, -17, 4, ta) + C(19, -17, 4, ta) + D('M-27 -1Q-27 -23 0 -23Q27 -23 27 -1Q27 21 0 22Q-27 21 -27 -1Z', c)
    t += f'<ellipse cx="0" cy="10" rx="15" ry="10.5" fill="{gorge}"/>' + ''.join(C(x, 0, 3.6, '#33241A') + C(x + 1.1, -1.2, 1.1, '#fff') for x in (-11.5, 11.5))
    t += D('M-5.5 3.5H5.5L0 9.5Z', ta) + L('M-7 14Q-3 17 0 13Q3 17 7 14', ta, 2) + L('M0.0 9.5V13', ta, 2)
    t += ''.join(C(x, y, 1.9, ta) for x, y in ((-6, -14), (6, -14), (0, -18), (-13, -12), (13, -12), (-21, 5), (21, 5), (-19, 11), (19, 11)))
    return b + G(t, -52, -34, 1.08)


def chaise_bureau(q=None, c='#FFC93C'):
    """Chaise de bureau à roulettes, vide, de profil, dossier à gauche. Ancrage : sol sous les roulettes."""
    k = _q(q, 'r')['ink']
    b = L('M-0.5 -8V-34M-0.5 -12L-24 -5M-0.5 -12L24 -5M-0.5 -12V-5', k, 5) + ''.join(C(x, -4, 4.5, k) for x in (-25, 0, 25))
    return b + R(-29, -44, 58, 12, c, 6) + L('M-24 -40Q-32 -48 -30 -62', k, 5) + G(R(-9, -50, 17, 52, c, 8), -31, -54, 1, -6) + L('M-4 -44V-60H14', k, 4.5)


def bureau_ordinateur(q=None):
    """Bureau avec tiroir et écran éteint, de face. Ancrage : sol, milieu du bureau."""
    q = _q(q, 'r')
    b = R(-62, -50, 124, 8, q['pale'], 3) + R(-54, -42, 7, 42, q['soft']) + R(47, -42, 7, 42, q['soft']) + R(8, -42, 39, 24, melange(q['soft'], q['mid'], .3), 2) + R(23, -32, 9, 3, q['mid'], 1.5)
    return b + R(-22, -90, 50, 32, q['ink'], 4) + R(-18, -86, 42, 24, melange(q['ink'], q['mid'], .4), 2) + R(0, -58, 6, 8, q['ink']) + R(-9, -52, 24, 3, q['ink'], 1.5)


def autocar_face(q=None, c='#2F7FB3', bas='#1F5F8B'):
    """Autocar vu de face, phares ronds. Ancrage : sol sous les roues."""
    k = _q(q, 'b')['ink']
    b = R(-34, -16, 16, 16, k, 4) + R(18, -16, 16, 16, k, 4) + R(-42, -94, 84, 84, c, 11) + R(-42, -22, 84, 12, bas, 4) + R(-35, -82, 70, 40, k, 6) + R(-31, -78, 62, 32, '#BFE3F7', 4)
    b += L('M-0.2 -78V-46', k, 2.5) + R(-20, -92, 40, 6, '#FFF6D6', 2) + R(-49, -70, 7, 20, k, 3) + R(42, -70, 7, 20, k, 3)
    return b + C(-29, -30, 6.5, '#FFF8DC') + C(29, -30, 6.5, '#FFF8DC') + R(-12, -33, 24, 6, k, 3)


def barriere_routiere(q=None, angle=40, feu='#7BE08A', rouge='#E2364C'):
    """Barrière rouge et blanche, bras vers la gauche (angle : 0 fermée, 40 levée). Ancrage : pied de la borne."""
    k = _q(q, 'b')['ink']
    bras = R(-158, -5, 162, 10, '#fff', 4) + ''.join(R(-146 + i * 24, -5, 12, 10, rouge) for i in range(6))
    return G(bras, -1, -44, 1, angle) + R(-11, -54, 22, 54, k, 4) + C(0, -44, 5, feu)


# ---- édition du 18/12/2026
def lampadaire(q=None, lumiere='#FFE9B0'):
    """Réverbère à globe allumé, 60 de haut. Ancrage : pied."""
    k = _q(q, 'r')['ink']
    return L('M-0.2 0V-46', k, 4) + R(-9, -4, 18, 4, k, 2) + C(0, -53, 15, '#FFD76A', 'opacity=".22"') + C(0, -53, 7, lumiere)


def palais_justice(q=None, ouverture=1.0):
    """Palais de justice à colonnes, fronton à la balance, porte lumineuse (ouverture : 0 fermée, 1 ouverte), 280 × 134. Ancrage : sol, milieu."""
    c = _q(q, 'r'); cl, mi, fo = c['pale'], c['soft'], c['mid']; o = ouverture
    bal = L('M-0.2 -11V9M-13 -6H13M-13 -6L-18 4M-13 -6L-8 4M13 -6L8 4M13 -6L18 4', fo, 2.2) + D('M-20 4H-6Q-13 12 -20 4Z', fo) + D('M6 4H20Q13 12 6 4Z', fo) + R(-6, 8, 12, 2.6, fo, 1)
    b = R(-112, -82, 224, 64, fo) + R(-118, -90, 236, 10, cl, 2) + D('M-122 -90L-0.2 -134L122 -90Z', cl) + D('M-92 -94L-0.2 -126L92 -94Z', mi, 'opacity=".45"') + G(bal, 0, -103)
    b += R(-120, -18, 240, 6, cl, 1) + R(-130, -12, 260, 6, mi, 1) + R(-140, -6, 280, 6, mi, 1) + R(-24, -74, 48, 56, c['ink'], 2) + R(-22, -72, 44, 54, '#FFD76A')
    w, e = 22 * (1 - .68 * o), 5 * o
    for s in (-1, 1):
        b += D(f'M{s * 22} -72L{s * (22 - w):.1f} {-72 - e:.1f}V{-18 + e:.1f}L{s * 22} -18Z', c['a'] if c['a'] != cl else fo) + C(round(s * (22 - w * .78), 1), -44, 1.8, '#FFC93C')
    for x in (-101, -74, -47, 47, 74, 101):
        b += R(x - 7.5, -80, 15, 5, cl, 1) + R(x - 5.5, -76, 11, 56, '#fff') + R(x + 1.5, -76, 4, 56, mi, 0, 'opacity=".6"') + R(x - 7.5, -22, 15, 4, cl, 1)
    return b


def telephone_machine_a_sous(q=None, angle=26):
    """Smartphone qui est aussi une machine à sous (cœurs, lecture, étoiles, levier à droite), 134 de haut. Ancrage : bas, milieu."""
    c = _q(q, 'b'); k, m = c['ink'], c['mid']
    coeur_ = D('M-0.1 9C-16 -2 -11 -13 -4.5 -11.5Q-1 -10.5 0 -7Q1 -10.5 4.5 -11.5C11 -13 16 -2 0 9Z', '#E2364C')
    lect = R(-11, -9, 22, 18, m, 5) + D('M-3.5 -5L5 0L-3.5 5Z', '#fff')
    etoile = D('M-0.1 -11L3.2 -3.8L11 -3.2L5 2L7 9.5L0 5.3L-7 9.5L-5 2L-11 -3.2L-3.2 -3.8Z', '#FFC93C')
    b = G(L('M-0.1 0V-50', '#6E8CA5', 6) + C(0, -54, 10, '#E2364C') + C(-3, -57, 3, '#fff', 'opacity=".6"'), 68, -52, 1, angle) + R(50, -60, 24, 17, k, 5)
    b += R(-52, -134, 104, 134, k, 15) + R(-45, -126, 90, 113, c['soft'], 9) + ''.join(R(x - 12.5, -126, 25, 113, '#fff') for x in (-27, 0, 27))
    b += ''.join(G(s, x, y) for x in (-27, 0, 27) for s, y in ((etoile, -102.5), (coeur_, -67.5), (lect, -32.5)))
    return b + R(-14, -130.5, 28, 5, m, 2.5) + R(-49, -84, 98, 33, 'none', 6, 'stroke="#FFC93C" stroke-width="4"')


def musaraigne(poil='#8B6F5A', fonce='#6F5646', ventre='#DCC7AE', rose='#F0A79A'):
    """Musaraigne de profil, tournée vers la gauche, long museau pointu, 170 × 62. Ancrage : sol sous les pattes, milieu."""
    def pied(x, c, l=15):
        return D(f'M{x + 4} 2Q{x + 5} 7 {x + 1} 7H{x - l + 2}Q{x - l - 2} 6.5 {x - l} 4Q{x - 6} 2 {x - 3} -0.1Z', c) + ''.join(L(f'M{x - l + d} 4.5V7', '#B8665C', 1.1) for d in (2.5, 5.5))
    def av(c, p, x): return pied(x, p) + D(f'M{x - 9} -14Q{x + 2} -22 {x + 11} -12Q{x + 8} -2 {x + 5} 4H{x - 4}Q{x - 4} -4 {x - 9} -14Z', c)
    def ar(c, p, x): return pied(x, p, 19) + D(f'M{x - 18} -14Q{x - 14} -34 {x + 4} -32Q{x + 17} -27 {x + 13} -10Q{x + 10} 0 {x + 5} 4H{x - 5}Q{x - 6} -3 {x - 18} -14Z', c)
    b = L('M50 -14Q68 -8 75 -22Q80 -36 73 -46', fonce, 4.4) + av(fonce, '#D98C80', -14) + ar(fonce, '#D98C80', 24)
    b += D('M56 -14Q58 -50 12 -54Q-18 -56 -36 -42Q-54 -34 -84 -19Q-90 -14 -84 -11Q-62 -5 -42 -5Q-10 4 34 2Q54 0 56 -14Z', poil) + D('M-82 -11Q-62 -5 -42 -5Q-10 4 34 2Q40 2 42 -6Q20 -13 -16 -12Q-50 -12 -82 -11Z', ventre)
    b += ar(poil, rose, 38) + L('M20 -14Q24 -34 42 -32', fonce, 2.2, 'opacity=".6"') + av(poil, rose, -32) + L('M-41 -14Q-38 -5 -36 2', fonce, 2, 'opacity=".6"')
    b += C(-17, -45, 8.6, fonce) + C(-18, -44, 4.8, rose) + C(-44, -28, 3.8, '#2E221B') + C(-45.2, -29.3, 1.2, '#fff') + C(-86, -15, 4.6, rose) + L('M-70 -17L-61 -22M-70 -14.5L-59 -15', fonce, 1.4)
    return placer(b, 5, -7)


def pomme_de_pin(clair='#B57A45', moyen='#A06A3A', fonce='#7A4A2B'):
    """Pomme de pin posée debout, écailles en quinconce, petite tige, 112 de haut. Ancrage : base."""
    b = L('M-0.2 -98Q1 -108 7 -112', '#5F3B20', 7) + D('M-0.2 -102C34 -96 44 -48 36 -18Q28 0 0 0Q-28 0 -36 -18C-44 -48 -34 -96 -0.2 -102Z', fonce)
    for i, (y, w) in enumerate(((-12, 30), (-28, 37), (-44, 37), (-60, 33), (-75, 25), (-89, 14))):
        n = max(1, round(w / 9)); p = 2 * w / n
        for j in range(n):
            x = -w + j * p
            b += D(f'M{x - .1:.1f} {y - 8}Q{x + p / 2:.1f} {y + 13} {x + p:.1f} {y - 8}Q{x + p / 2:.1f} {y - 15} {x:.1f} {y - 8}Z', clair if (i + j) % 2 else moyen)
    return b


def tirelire_cochon(clair='#FFC9DB', moyen='#F09DBD', fonce='#D9709A', trait='#8A2F5C', neige=True):
    """Tirelire cochon de profil vers la droite, fente sur le dos, un peu de neige (neige=False pour l'enlever), 148 de large sur 110 de haut. Ancrage : bas des pattes."""
    b = L('M-56 -58Q-72 -62 -70 -74Q-66 -82 -61 -74Q-60 -66 -74 -67', moyen, 4.5)
    b += ''.join(R(x, -24, 18, 24, fonce, 5) for x in (-24, 30)) + R(-42, -26, 19, 26, moyen, 5) + R(14, -26, 19, 26, moyen, 5)
    b += D('M-62 -54C-62 -82 -36 -94 -4 -94C34 -94 60 -80 62 -50C62 -24 34 -13 0 -13C-38 -13 -62 -26 -62 -54Z', clair)
    b += D('M-60 -44C-56 -24 -34 -13 0 -13C34 -13 58 -22 62 -46C48 -30 26 -26 0 -26C-28 -26 -50 -30 -60 -44Z', moyen)
    b += D('M30 -86Q34 -108 54 -110Q58 -94 46 -80Z', moyen) + D('M35 -87Q38 -101 50 -104Q52 -93 43 -83Z', fonce)
    b += D('M46 -75C56 -75 64 -72 75 -69V-41C67 -35 58 -30 44 -25Z', clair) + D('M40 -32Q62 -35 75 -46V-41C67 -35 58 -29 40 -22Z', moyen)
    b += f'<ellipse cx="75" cy="-55" rx="10" ry="15.5" fill="{moyen}"/><ellipse cx="76.5" cy="-55" rx="8" ry="13" fill="#F9BCD2"/>' + ''.join(f'<ellipse cx="{x}" cy="-55" rx="1.9" ry="4" fill="{trait}"/>' for x in (73.5, 79.5))
    b += C(46, -64, 4.2, '#3A0A22') + C(44.7, -65.4, 1.3, '#fff') + L('M51 -36.500L60 -37.500', trait, 2.2)
    b += f'<ellipse cx="-6" cy="-91" rx="18" ry="3.4" fill="{trait}"/>'
    return b + (D('M-58 -66Q-48 -90 -27 -93Q-25 -86 -31 -82Q-36 -78 -40 -81Q-44 -72 -49 -73Q-53 -66 -58 -66Z', '#FFFFFF') if neige else '')


def piece_glacon(glace=True):
    """Pièce d'or prise dans un glaçon (glace=False : la pièce seule), 43 de côté. Ancrage : centre."""
    b = C(0, 0, 15, '#D99A1C') + C(0, 0, 13, '#FFC93C') + R(-2.2, -7, 4.4, 14, '#D99A1C', 2)
    return b + (R(-20, -20, 40, 40, '#CFEBFF', 8, 'opacity=".62"') + R(-20, -20, 40, 40, 'none', 8, 'stroke="#fff" stroke-width="2.6"') + L('M-13 -4L-4 -13M-13 5L-9 1', '#fff', 3) if glace else '')


def navire_militaire(coque='#5B7891', moyen='#48637B', clair='#7F9AB0', fonce='#33495D'):
    """Navire militaire générique, sans drapeau ni numéro, proue à gauche, 178 de large. Ancrage : ligne de flottaison (la coque descend de 10 : dessiner l'eau par-dessus)."""
    b = D('M-96 -27L-40 -23H84L80 10H-74Z', coque) + D('M-79 1H82L80 10H-74Z', fonce)
    b += R(-57, -34, 17, 11, moyen, 3) + L('M-56 -30L-76 -34', moyen, 3.4)
    b += D('M-30 -23L-24 -48H14L18 -23Z', clair) + R(-21, -43, 32, 5, fonce, 1)
    b += D('M-14 -48L-10 -62H4L8 -48Z', moyen) + L('M-3 -62V-84M-11 -74H5M-8 -80H2', fonce, 2.8)
    return b + D('M22 -23L25 -40H42L45 -23Z', moyen) + D('M48 -23V-34H68V-23Z', clair)


def mont_fuji(c='#86AED1', neige='#FFFFFF'):
    """Grand volcan en cône évasé, sommet enneigé (style mont Fuji), 600 de large sur 119 de haut. Ancrage : milieu de la base."""
    return D('M-300 0Q-110 -18 -32 -116L-17 -119L0.0 -115.500L17 -119L32 -116Q110 -18 300 0Z', c) + D('M-32 -116L-17 -119L0.0 -115.500L17 -119L32 -116Q44 -101 57 -86L43 -90L34 -76L19 -92L3 -72L-12 -91L-28 -76L-40 -91L-57 -86Q-44 -101 -32 -116Z', neige)


def monastere_himalaya(mur='#FFFDF5', ombre='#EADFC6', bandeau='#A8442E', toiture='#F2A516', toiture2='#C97F12', bois='#5F3B20'):
    """Forteresse-monastère de l'Himalaya (dzong) : murs blancs inclinés, bandeaux rouges, toits dorés, 176 de large sur 125 de haut. Ancrage : base, milieu."""
    toit = lambda w, y, h=13: D(f'M{-w} {y}Q{-w * .5:.1f} {y - 3} {-w * .42:.1f} {y - h}H{w * .42:.1f}Q{w * .5:.1f} {y - 3} {w} {y}L{w - 4} {y + 4}H{-w + 4}Z', toiture) + R(-w + 4, y + 3, 2 * w - 8, 3, toiture2, 1)
    fen = lambda x, y: R(x - 5, y - 1.5, 10, 14, bandeau, 1) + R(x - 3.5, y, 7, 11, bois, 1)
    b = D('M-82 0L-76 -46H76L82 0Z', mur) + D('M40 0V-46H76L82 0Z', ombre) + R(-76.5, -46, 153, 10, bandeau) + toit(88, -50)
    b += ''.join(fen(x, -28) for x in (-62, -42, 42, 62))
    b += D('M-32 0L-27 -78H27L32 0Z', mur) + D('M14 0V-78H27L32 0Z', ombre) + R(-27.5, -78, 55, 11, bandeau) + toit(39, -82, 12)
    b += R(-13, -102, 26, 10, bandeau) + toit(21, -104, 11) + L('M0.0 -114V-123', toiture, 3) + C(0, -116, 3, toiture)
    b += ''.join(fen(x, -60) for x in (-13, 0, 13)) + ''.join(fen(x, -38) for x in (-13, 13))
    return b + R(-8.5, -21, 17, 21, bandeau, 2) + R(-5.5, -18, 11, 18, bois, 1)


def guirlande_drapeaux(dx=175, dy=52, creux=16, n=9, couleurs=('#3F8FC4', '#FFFFFF', '#E2523C', '#4FA25A', '#F7B719')):
    """Guirlande de petits drapeaux colorés (drapeaux de prière, fête), tendue d'en haut à gauche vers en bas à droite (dx, dy). Ancrage : absolu, attache haute en (0, 0)."""
    mx, my = dx / 2, dy / 2 + creux
    b = L(f'M0.0 0Q{mx} {my} {dx} {dy}', '#7A5A2B', 1.3)
    for i in range(n):
        u = (i + .8) / (n + .6); x = 2 * u * (1 - u) * mx + u * u * dx; y = 2 * u * (1 - u) * my + u * u * dy
        b += D(f'M{x - 4:.1f} {y - .5:.1f}H{x + 4:.1f}L{x + 5.5:.1f} {y + 10:.1f}H{x - 2.5:.1f}Z', couleurs[i % len(couleurs)])
    return b


def megaphone(q=None, manche='#FFE9F2', bras=40):
    """Mégaphone jaune tenu par un bras levé, pavillon vers la droite, 76 de large ; bras = longueur de manche sous le poignet. Ancrage : bas de la manche, milieu."""
    f = '#8A2F5C' if q is None else q['ink']
    b = D(f'M-13 {bras}L-10 -22H10L13 {bras}Z', manche) + R(-11.5, -28, 23, 9, '#F2A9C6' if q is None else q['soft'], 4) + R(-6, -44, 12, 19, '#E9B59A', 6)
    m = R(-7, -2, 9, 22, '#D99A1C', 4) + D('M-24 -13H-2L36 -31V23L-2 9H-24Q-30 9 -30 3V-7Q-30 -13 -24 -13Z', '#FFC93C') + D('M-2 -2L36 4V23L-2 9H-24Q-30 9 -30 3V-2Z', '#E9AD22')
    m += '<ellipse cx="36" cy="-4" rx="8" ry="27" fill="#FFF3D1"/><ellipse cx="37.5" cy="-4" rx="5" ry="20" fill="#D99A1C"/>' + C(37, -4, 5, f) + R(-35, -9, 8, 14, f, 3)
    return placer(b + G(m + R(-9, 1, 13, 5, '#E9B59A', 2.5) + R(-9, 7, 12, 5, '#E9B59A', 2.5), 1, -46, 1, -14), 0, -bras)


def manifestant_dos(corps='#9A3A69', bonnet='#FFC93C', revers='#FFF6FA'):
    """Personnage de dos en bonnet à pompon, épaules et tête, 50 de large ; à répéter pour une foule. Ancrage : bas du buste (le buste fait 60 sous les épaules), milieu."""
    return placer(D('M-25 60V2Q-25 -13 -9 -16H9Q25 -13 25 2V60Z', corps) + C(0, -27, 13, '#E9B59A') + D('M-14.5 -25Q-15 -44 0 -44Q15 -44 14.5 -25Z', bonnet) + R(-16, -29, 32, 8, revers, 4) + C(0, -45, 4.6, revers), 0, -60)


def pancarte(w=54, h=36, long=62, c='#FFE9F2', trait='#C9487F'):
    """Pancarte de manifestation à gribouillis (aucun texte), w × h, manche de longueur long. Ancrage : bas du manche, milieu."""
    y = -long - h + 6
    return (R(-2.2, -long, 4.4, long, '#D9A066', 2) + R(-w / 2, y, w, h, c, 4) + L(f'M{-w/2+8} {y+h*.34:.1f}q4 -5 8 0t8 0t8 0' + ('t8 0' if w > 46 else ''), trait, 3.2)
            + L(f'M{-w/2+8} {y+h*.68:.1f}H{w/2-12}', trait, 3.2))


def pupitre(q=None):
    """Pupitre d'orateur vide avec deux micros, sans emblème, 76 de large sur 105 de haut. Ancrage : sol, milieu."""
    n, m, p = ('#0B2E4A', '#2F7FB3', '#8CCBF2') if q is None else (q['ink'], q['mid'], q['soft'])
    b = R(-34, -7, 68, 8, n, 2) + D('M-23 -6L-28 -58H28L23 -6Z', m) + D('M6 -6L8 -58H28L23 -6Z', n, 'opacity=".2"') + D('M-38 -58L-33 -71H33L38 -58Z', n) + C(0, -33, 10.5, p)
    b += L('M-12 -70Q-12 -84 -17 -93M12 -70Q12 -84 17 -93', '#33495D', 3)
    return b + G(R(-4, -8, 8, 14, '#33495D', 4), -18, -96, 1, -22) + G(R(-4, -8, 8, 14, '#33495D', 4), 18, -96, 1, 22)


def ours_assis(poil='#7A5236', ventre='#936746', clair='#DDB98C', nuit='#2E2017'):
    """Ours brun de face, tête et buste (à poser derrière un buisson ou un rocher), 86 × 104. Ancrage : bas du buste, milieu."""
    b = D('M-40 4C-46 -30 -32 -54 0 -54C32 -54 46 -30 40 4Z', poil) + D('M-22 4C-25 -22 -16 -39 0 -39C16 -39 25 -22 22 4Z', ventre)
    b += ''.join(C(s * 24, -90, 10, poil) + C(s * 24, -89.5, 5.4, clair) for s in (-1, 1)) + D('M-34 -68C-34 -88 -20 -97 0 -97C20 -97 34 -88 34 -68C34 -52 20 -43 0 -43C-20 -43 -34 -52 -34 -68Z', poil)
    b += f'<ellipse cx="0" cy="-59" rx="16" ry="12" fill="{clair}"/><ellipse cx="0" cy="-65" rx="6.4" ry="4.4" fill="{nuit}"/><ellipse cx="-1.8" cy="-66.4" rx="1.9" ry="1" fill="#fff" opacity=".5"/>'
    b += ''.join(C(x, -72, 3.5, nuit) + C(x + 1.1, -73.2, 1.1, '#fff') for x in (-15, 15))
    return placer(b + L('M0.0 -61V-57M-6.5 -56Q-3 -51.5 0 -56.5Q3 -51.5 6.5 -56', nuit, 1.9), 0, -4)


def buisson_baies(c='#6C8F2F', baies='#E2523C'):
    """Buisson rond à baies rouges, 138 de large sur 50 de haut. Ancrage : sol, milieu."""
    b = ''.join(C(x, y, r, c) for x, y, r in ((-52, -24, 16), (-30, -30, 18), (-2, -26, 18), (24, -31, 19), (50, -25, 17))) + R(-64, -24, 128, 24, c, 8)
    return b + ''.join(C(x, y, 3, baies) for x, y in ((-48, -26), (-24, -33), (4, -22), (30, -32), (52, -20)))


def avion_ligne(train=1):
    """Avion de ligne sans marque, de profil, nez à droite, 190 de long. `train=0` : sans les roues. Ancrage : centre du fuselage."""
    b = D('M-86 -8L-104 -50H-84L-58 -10Z', '#FF7FA8') + D('M-80 -2L-106 -12H-92L-62 -4Z', '#F2A9C6')
    if train: b += R(12, 12, 4, 22, '#5B1738') + R(60, 10, 4, 21, '#5B1738') + C(8, 36, 6, '#3A0A22') + C(20, 36, 6, '#3A0A22') + C(62, 33, 5.4, '#3A0A22')
    b += D('M-98 -6Q-92 -15 -70 -16H56Q82 -15 94 1Q96 8 82 12Q70 16 48 16H-42Q-74 14 -98 -6Z', '#FFF6FA') + D('M-98 -6Q-20 9 94.500 3Q94 8.500 82 12Q70 16 48 16H-42Q-74 14 -98 -6Z', '#F2A9C6')
    b += D('M60 -9H72Q80 -6 84 -1H62Q60 -1 60 -4Z', '#7C2450') + ''.join(R(x, -8, 7, 8, '#7C2450', 3) for x in range(-62, 50, 14))
    b += R(-26, 15, 25, 11, '#C9487F', 5.5) + D('M12 5L-34 31H-50L-26 5Z', '#FFD9E6')
    return b


def olivier(c='#7E8F63', c2='#93A574'):
    """Olivier au tronc noueux, 64 de large sur 59 de haut. Ancrage : sol, milieu."""
    b = L('M-2 2Q4 -10 -3 -20Q-8 -28 -14 -33M-1 -18Q6 -26 13 -32', '#5B2A3E', 7) + ''.join(C(a, h, r, c) for a, h, r in ((-19, -36, 13), (18, -36, 13), (0, -42, 17))) + ''.join(C(a, h, r, c2) for a, h, r in ((-20, -41, 7.5), (4, -48, 9), (20, -41, 7)))
    return b


def cypres(c='#5F7355', tronc='#5B2A3E'):
    """Cyprès fin, 28 de large sur 70 de haut. Ancrage : sol, milieu."""
    return R(-2.5, -8, 5, 9, tronc) + D('M0.0 -70Q15 -32 10 -7H-10Q-15 -32 0 -70Z', c)


def robot_marie(c='#F7B719', c2='#D99A1C', voile=False):
    """Petit robot de face, 93 de haut, avec un voile et un bouquet, ou un nœud papillon. Ancrage : sol, milieu."""
    v = (D('M-26 -76Q-48 -34 -42 -3H42Q48 -34 26 -76Z', '#FFFFFF') if voile else '')
    b = v + R(-15, -10, 11, 11, '#0B2E4A', 3) + R(4, -10, 11, 11, '#0B2E4A', 3) + L('M-19 -33Q-28 -26 -20 -18M19 -33Q28 -26 20 -18' if not voile else 'M-19 -33Q-26 -22 -7 -22M19 -33Q26 -22 7 -22', c2, 6.5)
    b += R(-20, -40, 40, 32, c, 8) + R(-5, -46, 10, 8, c2, 2) + R(-26, -78, 52, 35, c, 11) + R(-20, -72, 40, 23, '#0B2E4A', 7)
    b += ''.join(f'<g transform="translate({x} -61) scale(1 1)">{C(0, 0, 4, "#8FE3FF")}</g>' for x in (-9, 9)) + L('M-4.500 -54.500Q0 -51.500 4.500 -54.500', '#8FE3FF', 1.9)
    if voile:
        b += D('M-27 -73Q-20 -89 0 -89Q20 -89 27 -73Q0 -83 -27 -73Z', '#FFFFFF') + ''.join(C(x, y, 4, k) for x, y, k in ((-15, -81, '#FF7FA8'), (0, -84.5, '#FFC93C'), (15, -81, '#FF7FA8')))
        b += D('M-6 -20L0 -6L6 -20Z', '#4FA88F') + ''.join(C(x, y, 4.6, k) for x, y, k in ((-6, -23, '#FF7FA8'), (6, -23, '#FF7FA8'), (0, -28, '#FFC93C'), (0, -20, '#FFFFFF')))
    else:
        b += L('M0.0 -78V-87', c2, 3) + C(0, -89, 4, '#FFC93C') + D('M-11 -39L11 -27V-39L-11 -27Z', '#E8544F') + C(0, -33, 2.8, '#B93A36')
    return b


def arche_fleurie():
    """Arche de mariage blanche garnie de fleurs, 208 de large sur 150 de haut, avec son socle. Ancrage : sol, milieu."""
    b = L('M206 152V88C206 38 248 16 300 16S394 38 394 88V152', '#FFFFFF', 7)
    pts = [(206, 122 - 17 * i) for i in range(2)] + [(300 + 94 * math.cos(math.pi - math.pi * i / 10), 88 - 72 * math.sin(math.pi * i / 10)) for i in range(11)] + [(394, 105 + 17 * i) for i in range(2)]
    for i, (x, y) in enumerate(pts): b += C(round(x, 1), round(y, 1), 9.5, '#5FA878')
    for i, (x, y) in enumerate(pts): b += C(round(x + (3 if i % 2 else -3), 1), round(y + (2 if i % 3 else -3), 1), 5.6, ['#FF7FA8', '#FFFFFF', '#FFC93C'][i % 3])
    return placer(b + R(196, 150, 208, 9, '#EFF8FF', 2), -300, -159)


def coyote():
    """Coyote de profil, tête à droite, debout, 152 de long sur 92 de haut. Ancrage : sol, milieu."""
    g, g2, cr, k = '#B98A55', '#94683B', '#F6E3C3', '#2E2017'
    b = D('M-40 -46Q-62 -44 -70 -22Q-74 -8 -66 -5Q-57 -8 -54 -20Q-50 -32 -36 -36Z', g2) + D('M-70 -20Q-74 -8 -66 -5Q-60 -7 -57 -14Z', k)
    b += D('M-46 -38Q-44 -51 -24 -51Q0 -48 18 -54Q28 -58 36 -52L38 -36Q32 -22 12 -22Q-10 -24 -26 -21Q-44 -22 -46 -38Z', g) + D('M-40 -44Q-32 -51 -20 -50Q0 -47 18 -53Q8 -42 -10 -41Q-28 -40 -40 -44Z', g2) + D('M10 -22Q-6 -23 -18 -21.500Q-2 -27 10 -26Z', cr)
    h = D('M28 -68L24 -86L41 -74Z', g2) + D('M40 -72L45 -89L54 -69Z', g) + D('M44 -73L46.500 -83L51 -70.500Z', cr)
    h += D('M12 -46Q22 -70 40 -74Q55 -75 60 -63L80 -54.500Q84 -51 80 -47Q68 -42 57 -44Q50 -36 40 -28Q20 -28 12 -46Z', g) + D('M80 -54.500Q84 -51 80 -47Q68 -42 57 -44Q48 -36 39 -31Q33 -35 38 -45Q48 -54 62 -53.500Z', cr)
    h += C(80.500, -52.500, 3.3, k) + f'<g transform="translate(56 -61) scale(1 1)">{C(0, 0, 2.9, k)}{C(1, -1, 1, "#fff")}</g>' + L('M77 -46.500Q69 -45 62 -48', k, 1.5)
    def pat(c, arriere):
        return (D('M-10 -9Q-13 6 -5.5 12L-7 29H1.5L4 13Q13 3 9 -9Z', c) + D('M-8 32Q-8 26.5 -2.5 26.5Q6 26.5 6 32Z', c)) if arriere else (D('M-7 -9L-3.5 29H4L7.5 -9Z', c) + D('M-5 32Q-5 26.5 1 26.5Q9.5 26.5 9.5 32Z', c))
    loin = G(pat(g2, 1), -34, -26, 1, 12) + G(pat(g2, 0), 26, -26, 1, -13)
    pres = G(pat(g, 1), -27, -26, 1, -9) + G(pat(g, 0), 18, -26, 1, 9)
    return placer(loin + b + G(h, -4, 3) + pres, 0, -5)


def voiture_route(c='#E2523C', face=True):
    """Petite voiture de face (phares) ou de dos (feux rouges), 44 de large, 36 de haut. Ancrage : sol, milieu."""
    b = R(-18, -9, 8, 10, '#2E2A1A', 2) + R(10, -9, 8, 10, '#2E2A1A', 2) + D('M-15 -20L-11 -34Q-10 -36 -7 -36H7Q10 -36 11 -34L15 -20Z', c) + D('M-11.500 -20L-8.500 -31H8.500L11.500 -20Z', '#CFE8F2') + R(-21, -21, 42, 16, c, 5)
    return b + ''.join(R(x, -17, 8, 5, '#FFF3C4' if face else '#C8201E', 2) for x in (-18, 10)) + R(-7, -12, 14, 4, '#2E2A1A', 1, ' opacity=".55"')


def immeuble_boutique():
    """Petit immeuble avec boutique au rez-de-chaussée (store rayé, vêtements en vitrine), 260 de large, 136 de haut. Ancrage : sol, milieu."""
    b = R(-130, -136, 260, 136, '#FFE9F2') + R(-136, -140, 272, 8, '#B54A7C', 2)
    b += ''.join(R(x, -122, 34, 36, '#7C2450', 3) + R(x - 4, -88, 42, 5, '#B54A7C', 1) + L(f'M{x+17} -122V-86', '#FFE9F2', 2) for x in (-104, -17, 70))
    b += ''.join(C(x, -91, 4.5, '#5FA878') + C(x + 9, -92, 4, '#E5679A') + C(x + 18, -91, 4.5, '#5FA878') for x in (-102, -15, 72))
    b += R(-130, -80, 260, 6, '#B54A7C')
    b += ''.join(D(f'M{x} -74h26v22q-13 9 -26 0Z', '#E5679A' if i % 2 == 0 else '#FFFFFF') for i, x in enumerate(range(-130, 130, 26)))
    b += R(-116, -48, 88, 48, '#5B1738', 3) + R(28, -48, 88, 48, '#5B1738', 3) + R(-16, -50, 32, 50, '#3A0A22', 2) + C(9, -24, 2, '#F2A9C6')
    b += L('M-108 -40H-36', '#F2A9C6', 2.5) + D('M-94 -38l-7 5v28h24v-28l-7 -5q-5 4 -10 0Z', '#FFC93C') + D('M-66 -38l-11 7 4 7 5-3v22h18v-22l5 3 4-7-11-7q-7 4 -14 0Z', '#E8544F')
    b += L('M36 -40H108', '#F2A9C6', 2.5) + D('M54 -38q7 4 14 0l9 9-4 6-5-4v23h-14v-23l-5 4-4-6Z', '#8FD3C1') + D('M88 -38l-6 6v26h20v-26l-6 -6q-4 4 -8 0Z', '#FFFFFF')
    return b

def lanceur_missile():
    """Camion lanceur de profil, missile dressé vers le ciel, 170 de long. Ancrage : sol, milieu."""
    b = ''.join(C(x, -10, 10, '#0B2E4A') + C(x, -10, 4, '#6AAFD9') for x in (-58, -32, 26, 52))
    b += R(-80, -34, 174, 18, '#2F5D45', 3) + D('M58 -34V-60H78Q86 -60 88 -50L92 -34Z', '#2F5D45') + R(68, -56, 14, 12, '#9DD3F0', 2)
    b += D('M-52 -36L-40 -36L18 -118L6 -124Z', '#4C7A5E')
    b += G(D('M-7 0V-92Q-7 -104 0 -112Q7 -104 7 -92V0Z', '#F4F7FA') + R(-7, -70, 14, 5, '#9DB3C2'), -30, -40, 1, 33)
    return b

def soutien_gorge(c='#F7CFDC', c2='#E9AFC3'):
    """Soutien-gorge simple suspendu à deux pinces, 70 de large sur 40 de haut. Ancrage : centre."""
    b = L('M-34 2Q-30 30 -8 34M34 2Q30 30 8 34', c2, 3) + D('M-30 8Q-30 34 -12 36Q0 36 0 22Q0 8 -14 6Z', c) + D('M30 8Q30 34 12 36Q0 36 0 22Q0 8 14 6Z', c)
    b += L('M-24 8L-28 0M24 8L28 0', c2, 2.5)
    pince = lambda x, y: R(x - 2, y - 6, 4, 10, '#B59A1E', 1)
    return placer(b + pince(-28, 0) + pince(28, 0), 0, -15)


def cuves_stockage(q=None):
    """Deux cuves de stockage cylindriques (une grande, une petite) reliées par un tuyau, avec une échelle, 236 de large sur 106 de haut. Ancrage : sol, milieu."""
    q = _q(q, 'r')
    def cuve(x, w, h, c, c2):
        b = R(x - w / 2, -h, w, h, c, 4) + D(f'M{x - w/2} {-h + 4}Q{x} {-h - 14} {x + w/2} {-h + 4}Z', c2)
        return b + R(x - w / 2, -h * 0.62, w, 5, c2) + R(x - w / 2, -h * 0.3, w, 5, c2)
    b = cuve(-44, 130, 96, q['pale'], q['soft']) + cuve(76, 84, 64, q['pale'], q['soft'])
    b += L('M24 -20H34', q['mid'], 7) + ''.join(R(-114, y, 14, 3, q['mid']) for y in range(-88, 0, 12)) + R(-116, -96, 3, 96, q['mid']) + R(-101, -96, 3, 96, q['mid'])
    return b


def puce_electronique(corps='#16324A', reflet='#244A69', ecran='#6AAFD9', pattes='#C9D6E0'):
    """Puce électronique de face, pattes au sol, 128 de large sur 56 de haut. Ancrage : sol, milieu."""
    b = ''.join(R(x, -10, 6, 10, pattes, 1) for x in range(-56, 60, 14))
    b += R(-64, -56, 128, 48, corps, 6) + R(-64, -56, 128, 8, reflet, 6)
    return b + C(-50, -42, 4, '#0B2E4A') + R(-26, -46, 52, 28, '#2C5677', 4) + R(-18, -40, 36, 16, ecran, 3)


def arbre_ville(c1='#7FA83A', c2='#8FBF45', c3='#9CCB52', tronc='#8C6A3A'):
    """Grand arbre de ville au feuillage rond (cinq boules), 124 de large sur 134 de haut. Ancrage : sol, milieu."""
    b = D('M-7 0L-5 -54Q-16 -64 -26 -66L-24 -72Q-12 -70 -4 -62V-70H4V-60Q12 -72 24 -74L26 -68Q14 -64 6 -54L8 0Z', tronc)
    b += C(-32, -82, 30, c1) + C(30, -84, 30, c1) + C(0, -100, 34, c2) + C(-14, -78, 22, c3) + C(18, -76, 20, c2)
    return b + C(-8, -108, 9, '#B4DA6E') + C(22, -96, 6, '#B4DA6E')


def urne_vote(cadre='#FFFFFF', vitre='#FFFFFF', env='#F2A9C6', rabat='#E58AB0', table='#F7D6E4', pieds='#E3B3C8', fente='#7C2450'):
    """Urne de vote transparente (cadre clair, fente, quatre enveloppes) posée sur une petite table, 148 de large sur 156 de haut. Ancrage : sol, milieu."""
    b = R(-64, -40, 7, 40, pieds) + R(57, -40, 7, 40, pieds) + R(-74, -48, 148, 9, table, 3)
    b += R(-40, -146, 80, 98, vitre, 3, 'fill-opacity=".4"')
    e = lambda x, y, r: G(R(-14, -9, 28, 18, env, 2) + D('M-14 -9L0 1L14 -9Z', rabat), x, y, 1, r)
    b += e(-20, -60, -8) + e(12, -59, 10) + e(-4, -72, -3) + e(20, -78, 18)
    return b + L('M-40 -49V-146H40V-49', cadre, 5) + R(-47, -156, 94, 11, cadre, 3) + R(-17, -153, 34, 4, fente, 2)


def arbre_en_fleurs(tronc='#5A1E3C', c1='#F2A9C6', c2='#F7C3D8', c3='#FFE9F2'):
    """Arbre de printemps en fleurs (cerisier), tronc fin et cinq boules roses, 92 de large sur 106 de haut. Ancrage : sol, milieu."""
    b = D('M-6 0L-4 -40Q-14 -48 -22 -50L-20 -55Q-10 -53 -3 -46V-56H3V-46Q11 -56 20 -58L22 -53Q12 -49 5 -40L7 0Z', tronc)
    return b + C(-24, -64, 22, c1) + C(22, -66, 22, c1) + C(0, -80, 26, c2) + C(-10, -60, 16, c3) + C(14, -58, 14, c2)


def camera_cinema(corps='#0B2E4A', objectif='#244A69', bois='#8C6A3A', moyeu='#6AAFD9', bande='#2F7FB3'):
    """Caméra de cinéma à deux bobines sur un trépied en bois, objectif tourné vers la droite, 80 de large sur 112 de haut. Ancrage : sol, milieu."""
    b = L('M0.0 -58L-28 0M0.0 -58L28 0M0.0 -58L3 0', bois, 4.5) + R(-8, -62, 16, 6, corps, 2)
    b += C(-16, -98, 14, corps) + C(12, -98, 14, corps) + C(-16, -98, 4, moyeu) + C(12, -98, 4, moyeu)
    return b + R(-30, -88, 54, 28, corps, 4) + D('M24 -84L40 -90V-58L24 -64Z', objectif) + R(-24, -82, 14, 5, bande, 2)


def cactus_saguaro(c='#5E8B5A'):
    """Cactus saguaro à deux bras, 44 de large sur 58 de haut. Ancrage : sol, milieu."""
    return R(-6, -58, 12, 58, c, 6) + R(-22, -40, 8, 22, c, 4) + R(-22, -22, 18, 7, c, 3) + R(14, -48, 8, 22, c, 4) + R(4, -30, 18, 7, c, 3)


def tour_lancement(c='#5A5440', treillis='#8A836A', bras=True):
    """Tour de lancement en treillis avec, à droite, deux grands bras horizontaux (pour attraper une fusée), 136 de large sur 134 de haut. Ancrage : sol, milieu du pied de la tour."""
    b = R(206, 22, 34, 128, c, 2) + ''.join(L(f'M209 {y}L237 {y+16}M237 {y}L209 {y+16}', treillis, 1.8) for y in range(28, 140, 18)) + R(200, 16, 46, 8, c, 2)
    if bras:
        b += R(238, 62, 96, 8, c, 3) + R(238, 80, 96, 8, c, 3) + R(328, 58, 8, 34, c, 3)
    return placer(b, -223, -150)


def fusee_argent(corps='#F4F1E6', bande='#D8D2BE', ailerons='#6B6450', moteur='#8A836A'):
    """Grande fusée argentée à nez arrondi, deux paires d'ailerons, 56 de large sur 132 de haut. Ancrage : sol, milieu (bas de la fusée)."""
    b = D('M-16 0V-104Q-16 -130 0 -132Q16 -130 16 -104V0Z', corps) + R(-16, -60, 32, 5, bande)
    b += D('M-16 -112L-26 -100V-90L-16 -96Z', ailerons) + D('M16 -112L26 -100V-90L16 -96Z', ailerons)
    return b + D('M-16 -20L-28 -6V2L-16 -4Z', ailerons) + D('M16 -20L28 -6V2L16 -4Z', ailerons) + R(-12, -2, 24, 4, moteur, 2)


def boite_medicament_gelules(q=None, croix='#3FB37F'):
    """Boîte de médicament en carton vue de trois quarts (face blanche, côté et dessus roses), croix verte, bande rose, avec trois gélules bicolores couchées au sol, 200 de large sur 122 de haut. Ancrage : sol, milieu."""
    q = q or P['r']
    b = D('M46 -110L66 -122V-12L46 0Z', '#E3B3C8') + D('M-46 -110L-26 -122H66L46 -110Z', q['pale'])
    b += R(-46, -110, 92, 110, '#FFFFFF', 2) + R(-46, -36, 92, 12, q['b']) + R(-46, -18, 92, 4, q['soft'])
    b += R(-7, -92, 14, 42, croix, 2) + R(-21, -78, 42, 14, croix, 2)
    gel = lambda x, y, r: G(R(-15, -6, 30, 12, q['soft'], 6) + R(0, -6, 15, 12, '#FFFFFF', 6) + R(-2, -6, 6, 12, '#FFFFFF'), x, y, 0.85, r)
    return b + gel(-84, -6, -8) + gel(-72, -17, 14) + gel(92, -6, 6)


def maisons_tole(mur1='#DCE8F1', toit1='#8FA9BD', mur2='#B9CCDB', toit2='#7895AB', vitre='#0B2E4A'):
    """Deux maisons basses à toit de tôle ondulée en pointe (une grande devant, une petite derrière à droite), 230 de large sur 116 de haut. Ancrage : sol, milieu."""
    def maison(w, h, mur, toit, deux):
        m = R(-w / 2, -h, w, h, mur, 2) + D(f'M{-w/2-8} {-h}L0.0 {-h-26}L{w/2+8} {-h}Z', toit)
        m += ''.join(L(f'M{x} {-h-2}L{x*0.15:.1f} {-h-22}', '#5C7F99', 1.4, 'opacity=".6"') for x in range(int(-w / 2) + 6, int(w / 2), 12))
        m += R(w / 2 - 32, -h + 16, 20, 18, vitre, 2) + (R(-w / 2 + 12, -h + 16, 20, 18, vitre, 2) if deux else '')
        return m
    return G(maison(92, 74, mur2, toit2, False), 60, -8) + G(maison(124, 90, mur1, toit1, True), -34, 0)


def brin_gui(tige='#7A8F3A', f1='#8DAA45', f2='#A3BE58', baie='#FFFFFF'):
    """Brin de gui en gros plan : tige en Y qui se divise deux fois, feuilles allongées par paires au bout, baies blanches aux fourches, 170 de large sur 150 de haut. Ancrage : base de la tige, milieu."""
    seg = [((0.0, 0), (0.0, -30)), ((0.0, -30), (-34, -64)), ((0.0, -30), (34, -64)), ((-34, -64), (-64, -92)), ((-34, -64), (-30, -110)), ((34, -64), (30, -110)), ((34, -64), (64, -92))]
    b = ''.join(L(f'M{a[0]} {a[1]}L{c[0]} {c[1]}', tige, 7) for a, c in seg)
    for (x0, y0), (x, y) in seg[3:]:
        ang = math.degrees(math.atan2(y - y0, x - x0)) + 90
        for dv, col in ((-24, f1), (24, f2)):
            a2 = math.radians(ang - 90 + dv)
            cx, cy = x + 21 * math.cos(a2), y + 21 * math.sin(a2)
            b += f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="9" ry="23" fill="{col}" transform="rotate({ang + dv:.1f} {cx:.1f} {cy:.1f})"/>'
    for (x, y) in ((0.0, -30), (-34, -64), (34, -64)):
        b += C(x - 6, y + 3, 7, baie) + C(x + 6, y + 4, 7, baie) + C(x, y - 5, 6.5, baie) + C(x - 6, y + 3, 1.6, '#B59A1E') + C(x + 6, y + 4, 1.6, '#B59A1E')
    return b


def entree_grand_magasin(q=None):
    """Grande entrée cintrée de grand magasin en gros plan : pilastres, arc, verrière en éventail allumée, rideau de fer à moitié baissé, lumière dorée dessous, petite coupole au-dessus, 170 de large, 160 de haut. Ancrage : sol, milieu."""
    q = q or P['r']
    pierre, pierre2, toit, vitre, nuit = '#F7DCE8', '#E9BFD2', '#5E2343', '#FFE7A3', '#3A0A22'
    if q is not P['r']:
        pierre, pierre2, toit, nuit = q['pale'], q['soft'], q['ink'], q['ink']
    b = D('M-85 0V-80Q-85 -136 0 -136Q85 -136 85 -80V0Z', pierre) + R(-85, -6, 170, 6, pierre2)
    b += D('M-24 -134Q-24 -152 0 -154Q24 -152 24 -134Z', toit) + R(-2.5, -160, 5, 8, toit)
    b += R(-85, -84, 16, 84, pierre2) + R(69, -84, 16, 84, pierre2)
    b += D('M-62 0V-72Q-62 -124 0 -124Q62 -124 62 -72V0Z', nuit)
    b += D('M-54 -72Q-54 -116 0 -116Q54 -116 54 -72Z', vitre) + ''.join(L(f'M0.0 -72L{54*math.cos(a):.1f} {-72-44*math.sin(a):.1f}', pierre2, 2) for a in (0.5, 1.05, 1.57, 2.09, 2.64))
    b += R(-54, -74, 108, 4, pierre2)
    b += R(-54, -70, 108, 40, '#B8A3AF') + ''.join(L(f'M-53 {y}H53', '#8E7684', 1.4) for y in (-64, -57, -50, -43, -36)) + R(-54, -31, 108, 4, '#7A6472')
    b += R(-54, -27, 108, 27, '#FFD27A', 0, 'opacity=".85"')
    return b


def station_radar(c='#FFFFFF', c2='#C7D5E0'):
    """Station radar : dôme blanc sur une tour large, petit bâtiment au pied, 92 de large, 120 de haut. Ancrage : sol, milieu."""
    b = R(-46, -26, 92, 26, '#DCE6EE', 2) + R(-46, -30, 92, 6, '#FFFFFF') + R(-30, -16, 14, 10, '#0B2E4A', 2) + R(10, -16, 22, 16, '#6C8396', 1)
    b += R(-27, -72, 54, 46, c2) + R(-27, -72, 54, 4, '#AFC1CF')
    b += D('M-40 -72Q-42 -118 0 -120Q42 -118 40 -72Z', c) + D('M-40 -72Q-42 -118 0 -120Q-12 -110 -20 -72Z', '#EAF2F8')
    b += L('M-38 -86Q0 -80 38 -86M-30 -104Q0 -99 30 -104', '#D6E2EC', 1.6)
    return b


def mosaique_fouille(moitie=True):
    """Mosaïque de sol antique dans sa fosse de fouille, en légère perspective : cadre à méandres, rinceaux, fleur à quatre pétales ; `moitie=True` : la moitié droite encore sous un tas de terre. 260 de large, 62 de haut. Ancrage : sol (bord avant), milieu."""
    terre, terre2, cadre, fondm, galet = '#C9A46A', '#B88F55', '#7A5A2E', '#F6EBD2', '#E2CFA6'
    b = D('M-130 0L-100 -62H100L130 0Z', terre)
    b += D('M-118 -4L-92 -56H92L118 -4Z', cadre) + D('M-110 -8L-86 -52H86L110 -8Z', fondm)
    b += ''.join(L(f'M{x} -11V-16H{x+8}V-11', cadre, 2.2) for x in range(-100, 100, 16))
    b += ''.join(L(f'M{x*0.82:.1f} -46V-49H{(x+8)*0.82:.1f}V-46', cadre, 1.8) for x in range(-96, 96, 16))
    cx = -30 if moitie else 0
    b += L(f'M{cx-46} -30Q{cx-30} -40 {cx-14} -30T{cx+18} -30', '#8FA35A', 2.4)
    b += ''.join(f'<ellipse cx="{cx+dx}" cy="{-32+dy}" rx="{rx}" ry="{ry}" fill="#D9739F"/>' for dx, dy, rx, ry in ((0, -6, 5, 6.5), (0, 6, 5, 6.5), (-9, 0, 8, 4.5), (9, 0, 8, 4.5)))
    b += C(cx, -32, 3.6, '#FFC93C')
    b += ''.join(C(x, y, 1.6, galet) for x, y in ((-80, -22), (-62, -42), (-48, -20), (-6, -22), (-14, -44)))
    if moitie:
        b += D('M10 -54Q46 -60 98 -56Q122 -32 132 0H4Q-2 -28 10 -54Z', terre2) + D('M20 -53Q52 -58 90 -55Q66 -50 40 -50Z', '#D4B27A')
        b += ''.join(C(x, y, r, '#A67E46') for x, y, r in ((40, -30, 3), (78, -20, 2.5), (96, -42, 2.2), (60, -44, 2)))
    return b


def voiture_sport(q=None, caisse='#F7DCE8', caisse2='#E9BFD2'):
    """Voiture de sport électrique basse, profil fastback, sans marque, nez à droite (miroir=True pour la gauche), feux orange aux deux bouts, 214 de large, 68 de haut. Ancrage : sol sous les roues, milieu."""
    k = _q(q, 'r')['ink'] if q else '#3A0A22'
    pneu, jante = '#2A0718', '#B8A3AF'
    b = D('M-104 -16Q-106 -32 -88 -36L-60 -42Q-30 -60 4 -61Q38 -61 66 -44L94 -38Q108 -34 106 -16Z', caisse)
    b += D('M-50 -42Q-28 -54 0 -55V-42Z', k) + D('M8 -55Q36 -54 56 -42H8Z', k)
    b += R(-106, -24, 212, 10, caisse2, 5) + L('M-30 -30H40', caisse2, 1.6)
    b += R(-106, -34, 8, 6, '#FFB347', 2) + R(98, -34, 8, 6, '#FFB347', 2) + R(92, -38, 10, 4, '#FFF4D6', 2)
    b += ''.join(C(x, -14, 17, pneu) + C(x, -14, 8, jante) + C(x, -14, 2.5, pneu) for x in (-62, 64))
    return b


def tente_toile(q=None, porte=True):
    """Grande tente de toile vue de trois quarts : pignon triangulaire blanc avec une entrée sombre (porte=False : trou, pour dessiner l'intérieur derrière), long pan de toit sur le côté, cordes et piquets, 260 de large, 84 de haut. Ancrage : sol, milieu."""
    c = _q(q, 'b') if q else None
    toile, pan, pan2, corde = '#FFFFFF', '#E3ECF3', '#C7D5E0', '#8FA3B3'
    nuit = c['ink'] if c else '#0B2E4A'
    b = D('M-62 -82L84 -82L118 0L-12 0Z', pan) + L('M-62 -82H84', pan2, 2.4) + L('M-2 -82L30 0M40 -82L74 0', pan2, 1.6)
    b += D('M-112 0L-62 -82L-12 0Z M-48 0L-62 -38L-76 0Z', toile, 'fill-rule="evenodd"')
    if porte:
        b += D('M-48 0L-62 -38L-76 0Z', nuit)
    b += L('M-62 -82L-134 0M84 -82L140 0', corde, 1.4) + L('M-136 0V-6M142 0V-6', corde, 2.4)
    return b


def assiette_pizza(croquee=False):
    """Part de pizza (fromage, rondelles de tomate, basilic, croûte dorée) sur une assiette blanche vue de trois quarts, pointe à gauche ; croquee=True : une bouchée découpée à la pointe. 230 de large, 50 de haut. Ancrage : sol (dessous de l'assiette), milieu."""
    blanc, bord = '#FFFFFF', '#EFE6C8'
    b = '<ellipse cx="0" cy="-16" rx="112" ry="20" fill="#E3D49A"/>' + f'<ellipse cx="0" cy="-20" rx="112" ry="20" fill="{blanc}"/>' + f'<ellipse cx="0" cy="-20" rx="80" ry="12" fill="{bord}"/>'
    b += D('M-40 -31.1L66 -46Q78 -30 66 -12L-40 -25.3Q-33 -26.6 -40 -28.2Q-33 -29.8 -40 -31.1Z' if croquee else 'M-62 -28L66 -46Q78 -30 66 -12Z', '#FFD36B')
    b += D('M62 -48Q86 -30 62 -9Q72 -29 62 -48Z', '#C98A4B') + D('M62 -48Q80 -30 64 -11Q68 -30 62 -48Z', '#E0A45E')
    b += ''.join(f'<ellipse cx="{x}" cy="{y}" rx="7" ry="4.5" fill="#E2364C"/>' for x, y in ((-22, -30), (10, -34), (32, -22), (46, -38)))
    b += ''.join(f'<ellipse cx="{x}" cy="{y}" rx="4" ry="2.2" fill="#5E9E3A" transform="rotate(-20 {x} {y})"/>' for x, y in ((-2, -26), (24, -40), (52, -26)))
    return b


def porte_conteneurs(q=None, coque=None):
    """Porte-conteneurs générique, sans nom ni drapeau, proue à droite (miroir=True pour la gauche), chargé de conteneurs de couleurs, château blanc à l'arrière, 233 de large, 86 de haut. Ancrage : ligne de flottaison, milieu (la coque descend de 10 : dessiner l'eau par-dessus)."""
    c = _q(q, 'b')
    coque, coque2, chateau, vitre = coque or c['ink'], c['mid'], '#FFFFFF', c['ink']
    b = D('M-115 -22H104L118 -30L108 10H-104Z', coque) + R(-112, -22, 220, 5, coque2)
    b += R(-104, -58, 30, 36, chateau) + R(-100, -66, 22, 8, chateau) + R(-100, -52, 22, 5, vitre) + R(-90, -76, 4, 10, '#D6EEFF')
    cols = ['#E2364C', '#FFC93C', '#6AAFD9', '#F28C38', '#5E9E3A', '#FFFFFF']
    k = 0
    for i, x in enumerate(range(-66, 96, 24)):
        for j in range(3 if i % 3 else 2):
            b += R(x, -34 - j * 12, 22, 11, cols[k % len(cols)], 1.5) + L(f'M{x + 7} {-33 - j * 12}V{-24 - j * 12}M{x + 14} {-33 - j * 12}V{-24 - j * 12}', '#00000022', 1)
            k += 5
    return b


def robot_martien(q=None):
    """Robot d'exploration générique à six roues (une jambe par roue), caisse blanche, mât avec une tête-caméra à l'avant (droite), 136 de large, 104 de haut. Ancrage : sol sous les roues, milieu."""
    blanc, gris, fonce, roue = '#FFFFFF', '#D8D2C4', '#4A3A22', _q(q, 'j')['ink']
    b = L('M-56 -12L-30 -34L-4 -12M-30 -34H24L50 -12M-30 -34V-32M24 -34V-32', gris, 4)
    b += ''.join(C(x, -12, 12, roue) + C(x, -12, 5, gris) for x in (-56, -4, 50))
    b += R(-62, -52, 116, 22, blanc, 4) + R(-62, -34, 116, 5, gris) + R(-74, -50, 16, 18, gris, 3)
    b += L('M40 -52V-92', gris, 4) + R(28, -104, 30, 14, blanc, 3) + R(48, -100, 7, 6, fonce, 1.5) + C(36, -97, 2.4, fonce)
    return b


def usine_dents(q=None):
    """Usine à toit en dents de scie (quatre dents, vitrages jaunes), cheminée à droite, porte de quai sombre à droite, 156 de large, 126 de haut. Ancrage : sol, milieu."""
    q = _q(q, 'r')
    mur, mur2, vitre, fonce = q['pale'], q['soft'], '#FFC93C', q['ink']
    b = R(52, -122, 16, 70, mur2) + R(50, -126, 20, 7, fonce, 2) + R(52, -104, 16, 5, q['mid'])
    b += R(-78, -58, 156, 58, mur)
    b += ''.join(D(f'M{x} -58V-82L{x + 39} -58Z', mur) + D(f'M{x + 1.5} -60V-78L{x + 8} -74V-60Z', vitre) for x in (-78, -39, 0, 39))
    b += ''.join(R(x, -44, 18, 14, mur2, 2) for x in (-66, -40, -14))
    b += R(-78, -10, 156, 10, mur2) + R(40, -36, 30, 36, fonce, 2) + L('M44 -28H66M44 -20H66M44 -12H66', q['mid'], 1.6)
    return b


def phare_forteresse(q=None):
    """Phare de pierre sur une forteresse côtière crénelée posée sur un rocher (type château du Morro), lanterne vitrée claire, 194 de large, 166 de haut. Ancrage : ligne de l'eau, milieu (le rocher descend de 6 : dessiner l'eau par-dessus)."""
    q = _q(q, 'b')
    roche, roche2, pierre, pierre2, fonce = '#7C8C99', '#5E6E7B', '#F2E6CF', '#D9C7A6', q['ink']
    b = D('M-96 6L-86 -14L-60 -24L-20 -30L30 -30L70 -24L94 -10L98 6Z', roche) + D('M-96 6L-80 -6L-40 -12L10 -10L60 -14L98 6Z', roche2)
    b += D('M-70 -26L-66 -56H48L54 -26Z', pierre) + R(-66, -62, 114, 6, pierre2)
    b += ''.join(R(x, -70, 9, 8, pierre2) for x in range(-66, 10, 17))
    b += ''.join(R(x, -46, 5, 9, fonce, 2) for x in (-50, -26, -2, 22))
    b += D('M14 -62L20 -128H36L42 -62Z', pierre) + D('M30 -62L33 -128H36L42 -62Z', pierre2)
    b += R(16, -134, 24, 6, fonce, 1) + R(19, -150, 18, 16, '#FFF6C9') + L('M19 -142H37M28 -150V-134', fonce, 1.4)
    b += D('M17 -150L28 -160L39 -150Z', fonce)
    return b


def rangee_panneaux(q=None, cellule='#1F4E79'):
    """Rangée de trois grands panneaux solaires inclinés (cadre blanc, six cellules bleues chacun, pieds avec traverse), 330 de large, 72 de haut. Ancrage : sol, milieu."""
    k = _q(q, 'j')['ink']
    b = ''
    for dx in (-110, 0, 110):
        BL, BR, TL = (dx - 48, -30), (dx + 40, -30), (dx - 34, -70)
        pt = lambda u, v: (BL[0] + u * (BR[0] - BL[0]) + v * (TL[0] - BL[0]), BL[1] + v * (TL[1] - BL[1]))
        b += D(f'M{dx - 52} -28L{dx - 37} -72H{dx + 58}L{dx + 43} -28Z', '#FFFFFF')
        for i in range(3):
            for j in range(2):
                u0, u1, v0, v1 = i / 3 + .025, (i + 1) / 3 - .025, j / 2 + .05, (j + 1) / 2 - .05
                pts = [pt(u0, v0), pt(u1, v0), pt(u1, v1), pt(u0, v1)]
                b += D('M' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in pts) + 'Z', cellule)
        b += L(f'M{dx - 30} -28V0M{dx + 24} -28V0M{dx - 30} -14H{dx + 24}', k, 3.2)
    return b


def table_cendrier(q=None):
    """Table ronde de terrasse à pied central, cendrier et cigarette posée sur le bord (sans chaise), 132 de large, 76 de haut. Ancrage : sol, milieu de la table."""
    q = _q(q, 'r')
    pale, soft, mid, ink = q['pale'], q['soft'], q['mid'], q['ink']
    b = '<ellipse cx="0.0" cy="-2" rx="26" ry="5" fill="%s"/>' % ink + R(-4, -60, 8, 58, ink)
    b += D('M-66 -62A66 13 0 0 0 66 -62V-56A66 13 0 0 1 -66 -56Z', mid)
    b += '<ellipse cx="0.0" cy="-62" rx="66" ry="13" fill="%s"/>' % pale
    b += '<ellipse cx="-8" cy="-66" rx="22" ry="6.5" fill="%s"/>' % soft + '<ellipse cx="-8" cy="-67" rx="15" ry="4" fill="%s"/>' % mid
    b += R(-24, -76, 13, 7, '#E8A23A', 2) + R(-11, -76, 42, 7, '#FFFFFF', 1.5) + R(29, -76, 4, 7, '#9A9A9A', 1)
    return b


def coffre_ouvert(q=None):
    """Coffre-fort carré à porte entrouverte (charnières à gauche, porte vue de biais avec molette et poignée), sur quatre pieds courts ; l'intérieur est un trou (poser une lueur derrière). 156 de large, 112 de haut. Ancrage : sol, milieu du coffre."""
    q = _q(q, 'b')
    corps, corps2, ink, mid = '#2F5D80', '#244B69', q['ink'], q['mid']
    b = D('M-52 -112H52A6 6 0 0 1 58 -106V-12A6 6 0 0 1 52 -6H-52A6 6 0 0 1 -58 -12V-106A6 6 0 0 1 -52 -112Z M-44 -100V-18H44V-100Z', corps, 'fill-rule="evenodd"')
    b += R(-58, -24, 116, 4, corps2) + R(-50, -6, 12, 6, ink, 2) + R(38, -6, 12, 6, ink, 2)
    b += D('M-44 -100L-92 -110V-6L-44 -18Z', '#3E78A3') + D('M-92 -110L-98 -108V-8L-92 -6Z', corps2)
    b += C(-68, -60, 11, '#D6EEFF') + C(-68, -60, 7, mid) + L('M-68 -71V-66M-68 -54V-49M-79 -60H-74M-62 -60H-57', ink, 1.6)
    b += L('M-82 -36L-80 -24', '#D6EEFF', 3.2) + R(-46, -96, 4, 8, ink, 1) + R(-46, -30, 4, 8, ink, 1)
    return b


def fiole_portoir(q=None, liquide='#3DBE8B'):
    """Fiole conique de laboratoire (erlenmeyer, verre blanc, liquide coloré) et portoir à trois éprouvettes colorées à droite, 204 de large, 116 de haut. Ancrage : sol, milieu de la fiole."""
    q = _q(q, 'j')
    verre, ink = '#FFFFFF', q['ink']
    b = D('M-12 -116H12V-112H8V-74L46 -8A6 6 0 0 1 41 0H-41A6 6 0 0 1 -46 -8L-8 -74V-112H-12Z M-36 -10H36L12 -48H-12Z', verre, 'fill-rule="evenodd" opacity=".95"')
    b += D('M-36 -10H36L12 -47H-12Z', liquide) + ''.join(C(dx, -dy, r, '#BFF2DA', 'opacity=".85"') for dx, dy, r in ((-8, 22, 2.6), (6, 30, 1.8), (-2, 38, 2.2)))
    b += L('M-4 -104V-80', '#FFF6C9', 2.4)
    b += R(66, -46, 92, 8, ink, 2) + R(70, -8, 84, 8, ink, 2) + L('M72 -38V-8M152 -38V-8', ink, 3)
    for i, (x, c) in enumerate(((84, '#F2709C'), (110, '#3DBE8B'), (136, '#4FA9CF'))):
        b += R(x - 6, -84, 12, 68, '#FFFFFF', 6) + R(x - 4.5, -46 + i * 4, 9, 28 - i * 4, c, 4.5)
    return b


def signal_ferroviaire(q=None, haut='#5A1730', bas='#5BE08A'):
    """Signal ferroviaire massif : mât épais, tête noire à deux feux (haut, bas), visières, socle. 48 de large sur 140 de haut. Ancrage : sol, pied du mât."""
    q = _q(q, 'r')
    ink = q['ink']
    b = R(-5, -104, 10, 100, ink) + R(-16, -8, 32, 8, ink, 2) + R(-24, -140, 48, 78, ink, 3)
    b += C(0, -120, 12, haut) + C(0, -84, 12, bas)
    b += D('M-16 -134Q0 -140 16 -134V-131H-16Z', '#5B1A3C') + D('M-16 -98Q0 -104 16 -98V-95H-16Z', '#5B1A3C')
    return b


def arbre_plie_vent(tronc='#3A0A22', fonce='#B54A7C', clair='#D9739F'):
    """Arbre plié par le vent vers la gauche (tronc courbe, houppier ovale en plusieurs masses), 92 de large sur 95 de haut. Ancrage : sol, pied du tronc."""
    b = D('M-5 0Q-7 -28 -16 -52L-7 -55Q2 -30 5 0Z', tronc) + L('M-12 -40L-26 -46M-10 -30L-2 -40', tronc, 3)
    b += '<ellipse cx="-30" cy="-62" rx="34" ry="21" fill="%s" transform="rotate(-14 -30 -62)"/><ellipse cx="-46" cy="-50" rx="18" ry="13" fill="%s"/>' % (fonce, fonce)
    b += '<ellipse cx="-12" cy="-76" rx="24" ry="17" fill="%s" transform="rotate(-18 -12 -76)"/><ellipse cx="-34" cy="-70" rx="14" ry="9" fill="%s"/>' % (clair, clair)
    return b


def bouleau_neige(h=60, feuillage='#6AAFD9', marques='#0B2E4A'):
    """Bouleau d'hiver : tronc blanc à marques sombres, houppier léger et transparent, `h` de haut (40 à 70). Ancrage : sol, pied du tronc."""
    b = R(-2.5, -h, 5, h, '#FFFFFF') + ''.join(R(-2.5, -h + k * h / 5 + 4, 3, 2, marques) for k in range(5))
    return b + '<ellipse cx="0.0" cy="%s" rx="11" ry="%s" fill="%s" opacity=".55"/>' % (-h - 2, h * 0.28, feuillage)


def autocar(q=None, caisse='#EFF8FF', fenetres='#E6D9A8'):
    """Autocar de profil vers la droite : caisse claire, six fenêtres, pare-brise, phare, deux roues. 220 de large sur 72 de haut. Ancrage : sol, milieu (miroir=True pour aller à gauche)."""
    q = _q(q, 'b')
    ink, mid = q['ink'], q['mid']
    b = D('M-108 -12V-62Q-108 -72 -98 -72H92Q104 -72 108 -60L112 -30V-12Z', caisse)
    b += R(-108, -30, 220, 10, mid) + R(-108, -20, 220, 6, '#2F5D80')
    b += ''.join(R(-100 + i * 30, -64, 24, 22, fenetres, 3) for i in range(6))
    b += D('M84 -64H96Q102 -64 104 -58L108 -40H84Z', '#2F5D80') + C(106, -24, 3.2, '#FFC93C')
    for x in (-66, 66):
        b += C(x, -12, 14, ink) + C(x, -12, 5.5, '#B9C7D2')
    return b


def pot_popcorn_raye(rouge='#E8473C'):
    """Pot de pop-corn à rayures rouges et blanches, débordant de grains, 64 de large sur 94 de haut. Ancrage : sol, milieu du pot."""
    b = D('M-30 -64H30L22 0H-22Z', '#FFFFFF')
    b += ''.join(D(f'M{-30 + i * 12:.1f} -64H{-24 + i * 12:.1f}L{-17.6 + i * 8.8:.1f} 0H{-22 + i * 8.8:.1f}Z', rouge) for i in range(5))
    b += R(-32, -68, 64, 6, rouge, 2)
    for x, y, r in ((-22, -72, 9), (-8, -78, 10), (8, -76, 10), (22, -71, 9), (0, -86, 8), (-15, -84, 7), (15, -85, 7)):
        b += C(x, y, r, '#FFF3C4') + C(x + 2, y - 2, r * 0.45, '#FFFFFF')
    return b


def bureau_palais(q=None, dore='#E8B64A', dore2='#B98424'):
    """Bureau plat de palais, de face : plateau doré, ceinture à deux tiroirs, pieds galbés. 176 de large sur 52 de haut. Ancrage : sol, milieu."""
    q = _q(q, 'r')
    bois, bois2 = '#6E1F44', '#8E3A64'
    if q is not P['r']:
        bois, bois2 = q['ink'], q['mid']
    b = R(-88, -52, 176, 8, dore, 2) + R(-84, -44, 168, 18, bois) + R(-84, -44, 168, 2, dore2)
    b += R(-74, -40, 64, 11, bois2, 2) + R(10, -40, 64, 11, bois2, 2) + C(-42, -34.5, 2.2, dore) + C(42, -34.5, 2.2, dore)
    for sg in (-1, 1):
        b += D(f'M{sg*84} -26Q{sg*72} -14 {sg*80} 0H{sg*74}Q{sg*66} -14 {sg*76} -26Z', bois) + C(sg * 78, 0, 3, dore)
    return b


def pendule_doree(minutes=0.0, heures=0.0, dore='#E8B64A', dore2='#B98424', encre='#3A0A22'):
    """Petite pendule de cheminée dorée, cadran blanc, aiguilles (angles en degrés, 0 = midi/minuit). 32 de large sur 43 de haut. Ancrage : base, milieu."""
    b = R(-16, -6, 32, 6, dore2, 2) + D('M-13 -6V-24Q-13 -38 0.0 -38Q13 -38 13 -24V-6Z', dore) + C(0, -23, 9, '#FFF6E0') + C(0, -40, 2.5, dore)
    b += f'<path d="M0.0 -23L0 -30" stroke="{encre}" stroke-width="2" stroke-linecap="round" transform="rotate({heures:.1f} 0 -23)"/>'
    b += f'<path d="M0.0 -23L0 -31.5" stroke="{encre}" stroke-width="1.3" stroke-linecap="round" transform="rotate({minutes:.1f} 0 -23)"/>'
    return b


def drapeau_europe_pendu(bleu='#2A4A9A', etoiles='#FFD23C', pli=0.3):
    """Drapeau européen pendu à droite de sa hampe (sans la hampe), léger pli, cercle de 12 étoiles en points. 34 de large sur 60 de haut. Ancrage : absolu, attache en haut à gauche (0, 0)."""
    import math
    w = 3 * pli
    b = D(f'M0.0 0Q17 {6-w} 34 {2+w}V{58+w}Q17 {62-w} 0 56Z', bleu)
    b += ''.join(C(round(17 + 10 * math.cos(a * math.pi / 6), 1), round(29 + 10 * math.sin(a * math.pi / 6), 1), 1.7, etoiles) for a in range(12))
    return b


def chalet_neige(bois='#8A5A3C', toit='#4E6A80', neige='#F6FBFF', vitre='#3E5466'):
    """Petit chalet de montagne en bois, toit à deux pans chargé de neige, une fenêtre. 76 de large sur 68 de haut. Ancrage : sol, milieu."""
    b = R(-28, -40, 56, 40, bois) + R(-28, -40, 56, 3, '#6B4430') + R(-8, -28, 16, 14, vitre) + R(-1, -28, 2, 14, bois)
    b += D('M-36 -40L0 -64L36 -40Z', toit)
    b += D('M-38 -39Q-40 -44 -33 -46L-2 -66Q0 -68 2 -66L33 -46Q40 -44 38 -39Q32 -42 28 -44L0 -60L-28 -44Q-32 -42 -38 -39Z', neige)
    return b


def cacaoyer_cabosses(feuille1='#2F6B3A', feuille2='#3E8A47', feuille3='#5BAA52', cabosses=('#E8A23A', '#D9822B', '#C9C24A', '#E8A23A', '#E0B84A')):
    """Cacaoyer : tronc tordu, deux grosses branches, bouquets de grandes feuilles, cabosses accrochées au tronc et aux branches. 170 de large sur 150 de haut. Ancrage : sol, pied du tronc."""
    brun, brun2 = '#6B4A2A', '#4E331C'
    b = D('M-8 0Q-12 -40 -6 -70Q-30 -96 -52 -104L-46 -110Q-22 -100 -2 -82Q8 -104 30 -116L36 -110Q14 -96 8 -72Q12 -40 9 0Z', brun)
    b += L('M-2 -10Q-5 -40 0.0 -64', brun2, 2)
    for cx, cy, k in ((-52, -112, 1.0), (34, -120, 1.05), (-10, -128, 0.95), (62, -104, 0.8), (-78, -98, 0.75)):
        for a in (-70, -35, 0, 35, 70, 110, 145):
            b += f'<ellipse cx="{cx}" cy="{cy - 20*k}" rx="{7*k:.1f}" ry="{22*k:.1f}" fill="{feuille1 if a % 2 else feuille2}" transform="rotate({a} {cx} {cy})"/>'
        b += C(cx, cy, 10 * k, feuille3)
    for (x, y, r), c in zip(((-11, -34, 12), (12, -50, -12), (-10, -64, 14), (-30, -92, 22), (26, -96, -20)), cabosses):
        b += f'<g transform="translate({x} {y}) rotate({r})"><path d="M0.0 -2Q-8 6 -7 18Q-5 30 0 32Q5 30 7 18Q8 6 0 -2Z" fill="{c}"/><path d="M-3 2V28M3 2V28" stroke="#00000022" stroke-width="1.4"/><path d="M0.0 -5V0" stroke="#4E331C" stroke-width="2"/></g>'
    return b


def voiture_calcinee(q=None):
    """Voiture citadine vue de face, calcinée : caisse sombre, pare-brise ouvert (le feu de l'habitacle se voit au travers),
    phares éteints. 150 de large sur 74 de haut. Ancrage : sol sous les roues."""
    k, cl, mi, fo = '#1E0812', '#6A4456', '#4E2E3E', '#3A1E2C'
    b = R(-64, -12, 22, 12, k, 4) + R(42, -12, 22, 12, k, 4)
    b += D('M-52 -40Q-46 -70 -22 -72H22Q46 -70 52 -40ZM-42 -42Q-37 -64 -18 -65H18Q37 -64 42 -42Z', cl, 'fill-rule="evenodd"')
    b += R(-75, -44, 150, 36, cl, 12) + R(-75, -20, 150, 12, mi, 6)
    b += R(-66, -36, 24, 11, fo, 5) + R(42, -36, 24, 11, fo, 5)
    b += R(-26, -34, 52, 14, fo, 4) + ''.join(R(-22 + 9 * i, -31, 5, 8, k, 1) for i in range(5))
    b += R(-14, -18, 28, 7, '#8A6A78', 2)
    b += R(-84, -44, 12, 7, cl, 3) + R(72, -44, 12, 7, cl, 3)
    b += D('M-60 -44Q-40 -50 -20 -44L-30 -40Q-46 -44 -60 -40Z', '#2A1220', 'opacity=".6"') + D('M30 -44Q48 -48 66 -42L60 -38Q46 -42 34 -40Z', '#2A1220', 'opacity=".6"')   # traces de suie
    return b


def tour_porte_pierre(q=None, pierre='#EEE6D8', pierre2='#D3C6AE', pierre3='#B3A488'):
    """Tour-porte monumentale de pierre claire, de face, plus large que haute : deux pieds très évasés, grande arche en ogive,
    sommet resserré surmonté d'un bloc et d'une petite coupole. 150 de large sur 112 de haut. Ancrage : sol, milieu."""
    b = D('M-75 0Q-62 -30 -38 -58Q-22 -78 -18 -96H18Q22 -78 38 -58Q62 -30 75 0H46Q38 -32 0 -60Q-38 -32 -46 0Z', pierre)
    b += D('M-75 0Q-62 -30 -38 -58Q-22 -78 -18 -96H-8Q-12 -76 -28 -56Q-48 -30 -58 0Z', pierre2)
    b += D('M-34 0Q-28 -26 0 -46Q28 -26 34 0H26Q20 -22 0 -36Q-20 -22 -26 0Z', pierre3, 'opacity=".5"')
    b += L('M-60 -14Q-48 -40 -30 -62M60 -14Q48 -40 30 -62', pierre3, 1.6, 'opacity=".8"')
    b += R(-22, -106, 44, 12, pierre, 2) + R(-22, -106, 14, 12, pierre2, 2) + D('M-12 -106Q0 -118 12 -106Z', pierre2)
    b += ''.join(R(x, -103, 3, 6, pierre3, 1) for x in (-14, -7, 0, 7, 14))
    b += R(-80, -3, 160, 4, pierre3, 2)
    return b


def chat_sauvage_assis(poil='#A68B64', poil2='#8A6F4C', rayure='#4E3B28', ventre='#D9C7A4'):
    """Chatte sauvage assise de face : tête ronde à oreilles pointues sur un cou, poitrail clair, deux pattes avant bien visibles,
    cuisses de part et d'autre, grosse queue annelée à bout noir qui entoure les pattes. 96 de large sur 104 de haut. Ancrage : sol, milieu."""
    b = C(-26, -16, 16, poil2) + C(26, -16, 16, poil2)                                                        # cuisses
    b += D('M-30 -4Q-38 -34 -22 -56Q-12 -66 0 -66Q12 -66 22 -56Q38 -34 30 -4Z', poil)                        # corps
    b += ''.join(L(f'M{sg*x} {y}q{sg*5} 3 {sg*4} 9', rayure, 2.4) for sg in (-1, 1) for x, y in ((14, -54), (18, -42), (20, -30)))
    b += D('M-12 -62Q0 -54 12 -62Q15 -36 7 -8H-7Q-15 -36 -12 -62Z', ventre)                                  # poitrail
    for x in (-15, 4):                                                                                          # pattes avant
        b += R(x, -40, 11, 38, poil, 5) + L(f'M{x+2} -30h7M{x+2} -22h7', rayure, 1.6, 'opacity=".7"') + R(x - 1, -7, 13, 8, '#C9B38C', 4)
        b += L(f'M{x+3.5} -2v-4M{x+7.5} -2v-4', '#8A6F4C', 1)
    # queue : part de la cuisse droite, court au sol devant les pattes, anneaux et bout noir
    b += L('M36 -8Q44 4 20 4H-22', poil2, 11)
    b += ''.join(R(x, -1, 4, 10, rayure, 1) for x in (22, 10, -2, -12))
    b += D('M-22 -1.5Q-34 -1 -36 4Q-34 9 -22 9.5Z', '#2A1E12')
    # tête
    hx, hy = 0, -82
    b += D(f'M{hx-22} {hy-8}L{hx-19} {hy-32}L{hx-5} {hy-18}Z', poil2) + D(f'M{hx+5} {hy-18}L{hx+19} {hy-32}L{hx+22} {hy-8}Z', poil2)
    b += D(f'M{hx-19} {hy-12}L{hx-17} {hy-26}L{hx-9} {hy-17}Z', '#E8B9A0') + D(f'M{hx+9} {hy-17}L{hx+17} {hy-26}L{hx+19} {hy-12}Z', '#E8B9A0')
    b += D(f'M{hx-24} {hy}Q{hx-26} {hy-20} {hx} {hy-22}Q{hx+26} {hy-20} {hx+24} {hy}Q{hx+20} {hy+16} {hx} {hy+18}Q{hx-20} {hy+16} {hx-24} {hy}Z', poil)
    b += L(f'M{hx-6} {hy-20}l2 7M{hx:.1f} {hy-21}v8M{hx+6} {hy-20}l-2 7', rayure, 2.2) + L(f'M{hx-24} {hy+2}l6 -1M{hx+24} {hy+2}l-6 -1', rayure, 2)
    b += D(f'M{hx-10} {hy+6}Q{hx} {hy+2} {hx+10} {hy+6}Q{hx+8} {hy+16} {hx} {hy+16}Q{hx-8} {hy+16} {hx-10} {hy+6}Z', ventre)
    b += D(f'M{hx-3} {hy+5}H{hx+3}L{hx} {hy+9}Z', '#B5706A')
    b += L(f'M{hx:.1f} {hy+9}v3M{hx:.1f} {hy+12}q-3 2 -5 0M{hx:.1f} {hy+12}q3 2 5 0', '#4E3B28', 1.2)
    for sg in (-1, 1):
        b += f'<g transform="translate({hx+sg*9} {hy-4}) scale(1 1)"><ellipse cx="0" cy="0" rx="5" ry="4.2" fill="#C9C23A"/><ellipse cx="0" cy="0" rx="1.5" ry="3.6" fill="#1E1608"/></g>'
    b += L(f'M{hx-12} {hy+8}h-10M{hx-12} {hy+11}l-9 2M{hx+12} {hy+8}h10M{hx+12} {hy+11}l9 2', '#FFF6E0', 0.9, 'opacity=".8"')
    return b


# ================================================================ INDEX ET COMMANDES
# Les nouveaux éléments s'ajoutent JUSTE AU-DESSUS de cette ligne. Les fonctions de commande commencent par « _ »
# pour qu'aucun élément ne prenne leur nom.
_PETITS = {'de', 'du', 'des', 'la', 'le', 'les', 'l', 'd', 'un', 'une', 'en', 'et', 'sur', 'pour', 'aux', 'au', 'a', 'par', 'dans'}
_GRANDS_ENSEMBLES = {'helice_adn', 'gare_peage', 'hemicycle', 'parlement_tour', 'basilique'}   # presque des scènes entières : jamais sujet principal hors secours
_MAX_PRINCIPAUX = 3


def _norm(s):
    return ''.join(c for c in unicodedata.normalize('NFD', s.lower().replace('œ', 'oe')) if unicodedata.category(c) != 'Mn')


def _mots(s):
    """Mots d'un texte, sans accents, sans les petits mots, sans s ni x final."""
    out = []
    for m in re.split(r"[\s'’\-_,;.]+", _norm(s)):
        if m and m not in _PETITS:
            out.append(m[:-1] if len(m) > 3 and m[-1] in 'sx' else m)
    return out


def _correspond(x, c):
    return x == c or (len(x) >= 5 and len(c) >= 5 and (x.startswith(c) or c.startswith(x)))


def _charger():
    with open(INDEX, encoding='utf-8') as f:
        return json.load(f)


def _ecrire(ix):
    ix['elements'] = dict(sorted(ix['elements'].items()))
    with open(INDEX, 'w', encoding='utf-8') as f:
        json.dump(ix, f, ensure_ascii=False, indent=1)
        f.write('\n')


def _dernier(e, role='principal'):
    d = [u['date'] for u in e.get('utilisations', []) if u.get('role') == role]
    return max(d) if d else None


def _desc(nom):
    import inspect
    f = globals().get(nom)
    return (inspect.getdoc(f) or '').split('\n')[0] if f else '(fonction absente)'


def _statut(nom, e, jour):
    """Ce qu'on a le droit de faire avec l'élément ce jour-là."""
    dp = _dernier(e)
    if nom in _GRANDS_ENSEMBLES:
        t = 'grand ensemble tiré d’un modèle : en morceau ou en décor seulement'
    elif dp and dp < str(jour) and (jour - datetime.date.fromisoformat(dp)).days < DELAI_PRINCIPAL:
        t = f"décor seulement (modifié) jusqu'au {datetime.date.fromisoformat(dp) + datetime.timedelta(days=DELAI_PRINCIPAL)}"
    else:
        t = 'sujet principal possible'
    if any(u['date'] == str(jour - datetime.timedelta(days=1)) for u in e.get('utilisations', [])):
        t += ' · servi hier : aujourd’hui seulement en petit, dans le décor'
    return t


def _cherche(mots, date=None):
    ix = _charger()['elements']; q = [m for x in mots for m in _mots(x)]
    jour = datetime.date.fromisoformat(date) if date else datetime.date.today()
    res = []
    for nom, e in ix.items():
        cles = set(m for t in e['tags'] for m in _mots(t)) | set(_mots(nom))
        sc = sum(1 for x in q if any(_correspond(x, c) for c in cles))
        if sc:
            res.append((sc, nom, e))
    if not res:
        print('Aucun élément. Dessiner sur mesure, puis le ranger dans la banque après la publication.')
        return 0
    import inspect
    for sc, nom, e in sorted(res, key=lambda r: (-r[0], r[1]))[:12]:
        sig = ', '.join(inspect.signature(globals()[nom]).parameters) if nom in globals() else '?'
        t = e.get('taille'); taille = f" · {t[0]}×{t[1]}" if t else ''
        print(f"{nom}({sig}) [{e['ancrage']}{taille}] {_desc(nom)}\n    mots-clés : {', '.join(e['tags'][:10])}\n    {_statut(nom, e, jour)} · {len(e.get('utilisations', []))} utilisation(s)")
    return 0


def _controle(date, items, ecrire=False):
    """Vérifie (et, avec ecrire=True, note) les éléments de la banque utilisés le jour `date`."""
    ix = _charger(); el = ix['elements']; jour = datetime.date.fromisoformat(date); err = []; lus = []
    for it in items:
        nom, _, role = it.partition(':')
        if role not in ('principal', 'decor'):
            err.append(f'{it} : écrire nom:principal ou nom:decor'); continue
        if nom not in el:
            err.append(f'{nom} : absent de banque.json (le ranger d’abord)'); continue
        if role == 'principal':
            dp = _dernier(el[nom])
            if nom in _GRANDS_ENSEMBLES and not ecrire:
                err.append(f'{nom} : grand ensemble tiré d’un modèle, jamais sujet principal (sauf modèle de secours)')
            if dp and dp < date and (jour - datetime.date.fromisoformat(dp)).days < DELAI_PRINCIPAL:
                err.append(f'{nom} : déjà sujet principal le {dp}, moins de {DELAI_PRINCIPAL} jours')
        lus.append((nom, role))
    deja = [n for n, e in el.items() for u in e.get('utilisations', []) if u['date'] == date and u['role'] == 'principal']
    if len(set(deja) | {n for n, r in lus if r == 'principal'}) > _MAX_PRINCIPAUX:
        err.append(f'plus de {_MAX_PRINCIPAUX} sujets principaux le {date} : un seul par dessin, les autres en décor')
    if ecrire:
        for nom, role in lus:
            u = el[nom].setdefault('utilisations', [])
            if not any(x['date'] == date and x['role'] == role for x in u):
                u.append({'date': date, 'role': role})
        _ecrire(ix)
    print('\n'.join(err) if err else ('noté' if ecrire else 'OK'))
    return 1 if err else 0


def _verifie():
    """banque.json et les fonctions de ce fichier se correspondent, et chaque élément donne du SVG valide."""
    import ast, inspect, xml.etree.ElementTree as ET
    import dessins
    ix = _charger()['elements']; err = []
    arbre = ast.parse(open(os.path.abspath(__file__), encoding='utf-8').read())
    noms = [n.name for n in arbre.body if isinstance(n, ast.FunctionDef)]
    for n in sorted({n for n in noms if noms.count(n) > 1}):
        err.append(f'{n} : deux fonctions portent ce nom (la seconde remplace la première)')
    reserves = set(dir(dessins)) | {'placer', 'melange'}
    for n in noms:
        if not n.startswith('_') and n in reserves and n not in ('placer', 'melange'):
            err.append(f'{n} : nom déjà pris par moteur/dessins.py, en choisir un autre')
    fonctions = {n for n in noms if not n.startswith('_') and n not in ('placer', 'melange')}
    for n in sorted(fonctions - set(ix)):
        err.append(f'{n} : fonction sans entrée dans banque.json')
    for n, e in ix.items():
        if n not in fonctions:
            err.append(f'{n} : entrée sans fonction dans banque.py (la fonction doit être au-dessus de « INDEX ET COMMANDES »)'); continue
        for k in ('tags', 'ancrage', 'origine'):
            if not e.get(k):
                err.append(f'{n} : « {k} » manquant')
        if len(e.get('tags', [])) < 4:
            err.append(f'{n} : moins de 4 mots-clés')
        if e.get('ancrage') not in ('bas', 'centre', 'absolu'):
            err.append(f'{n} : ancrage « bas », « centre » ou « absolu »')
        b = e.get('boite')
        if b and e.get('ancrage') == 'bas' and not -4 <= b[1] + b[3] <= 16:
            err.append(f'{n} : noté « bas » mais son bas est à y = {b[1] + b[3]:.0f} (devrait être 0, ou un peu dessous)')
        try:
            f = globals()[n]; s = f()
            ET.fromstring(f'<svg xmlns="http://www.w3.org/2000/svg">{s}</svg>')
            if re.search(r'd="M0 \d', s) or 'H540' in s or 'V176H0Z' in s:
                err.append(f'{n} : tracé que svg() déformerait (« M0 » + nombre, « H540 » ou « V176H0Z ») : écrire « M0.0 »')
            if 'q' in inspect.signature(f).parameters:
                for q in P.values():
                    ET.fromstring(f'<svg xmlns="http://www.w3.org/2000/svg">{f(q=q)}</svg>')
        except Exception as x:
            err.append(f'{n} : {x}')
    print('\n'.join(err) if err else f'OK : {len(ix)} éléments')
    return 1 if err else 0


def _navigateur(travail):
    import just3
    from playwright.sync_api import sync_playwright
    just3.installer_polices()
    with sync_playwright() as pw:
        b = pw.chromium.launch(args=['--no-sandbox'])
        try:
            return travail(b, just3)
        finally:
            b.close()


def _mesure():
    """Calcule la taille (largeur × hauteur) et la boîte de chaque élément, à l'échelle 1, et les écrit dans banque.json."""
    ix = _charger(); el = ix['elements']
    html = '<svg xmlns="http://www.w3.org/2000/svg" width="10" height="10">' + ''.join(f'<g id="{n}">{globals()[n]()}</g>' for n in el if n in globals()) + '</svg>'

    def t(b, just3):
        pg = b.new_page(); pg.set_content(html)
        return pg.evaluate('() => Object.fromEntries([...document.querySelectorAll("svg > g")].map(g => { const b = g.getBBox(); return [g.id, [b.x, b.y, b.width, b.height]]; }))')
    boites = _navigateur(t)
    for n, (x, y, w, h) in boites.items():
        el[n]['boite'] = [round(x), round(y), round(w), round(h)]; el[n]['taille'] = [round(w), round(h)]
    _ecrire(ix); print(f'mesuré : {len(boites)} éléments')
    return 0


def _planche(sortie='/tmp/planche-banque.png', rubrique=None, noms=None):
    """Les éléments demandés (tous par défaut) sur une image, chacun recadré sur lui-même, avec son nom et sa taille.
    rubrique = r, b ou j : les éléments qui le permettent sont recolorés aux teintes de cette rubrique."""
    import inspect
    ix = _charger()['elements']; noms = [n for n in (noms or list(ix)) if n in ix and n in globals()]
    q = P.get(rubrique)
    el = lambda n: globals()[n](q=q) if q and 'q' in inspect.signature(globals()[n]).parameters else globals()[n]()
    fond = melange(q['a'], '#000000', .12) if q else '#8A9BAD'
    taille = lambda n: '×'.join(map(str, ix[n]['taille'])) if ix[n].get('taille') else ''
    cases = ''.join(f'<figure style="background:{fond}"><svg xmlns="http://www.w3.org/2000/svg" data-n="{n}"><g>{el(n)}</g></svg><figcaption>{n} <small>{taille(n)}</small></figcaption></figure>' for n in noms)
    html = ('<html><body style="margin:0;background:#fff;font:600 13px Inter,sans-serif"><div style="display:grid;grid-template-columns:repeat(6,200px);gap:10px;padding:10px">'
            + cases + '</div><style>figure{margin:0;border-radius:8px;padding:6px}svg{width:188px;height:120px;display:block}'
            'figcaption{text-align:center;margin-top:4px;color:#fff}small{opacity:.75}</style><script>for(const s of document.querySelectorAll("svg[data-n]")){const b=s.querySelector("g").getBBox();'
            'const m=Math.max(b.width,b.height)*.06;s.setAttribute("viewBox",`${b.x-m} ${b.y-m} ${b.width+2*m} ${b.height+2*m}`)}</script></body></html>')

    def t(b, just3):
        pg = b.new_page(viewport={'width': 1270, 'height': 400})
        pg.set_content(just3.plain(html)); pg.evaluate('document.fonts.ready')
        pg.screenshot(path=sortie, full_page=True)
    _navigateur(t); print(sortie, f'({len(noms)} éléments)')
    return 0


def _recents(date, n=7, sortie='/tmp/dessins-recents.jpg'):
    """Les dessins des n éditions publiées avant `date`, sur une image (pour le relecteur « dessin » : rien ne doit y ressembler)."""
    from PIL import Image, ImageDraw
    ed = os.path.join(os.path.dirname(ICI), 'editions')
    jours = sorted(d for d in os.listdir(ed) if len(d) == 10 and d < date and os.path.exists(os.path.join(ed, d, 'dessin-1.jpg')))[-n:]
    if not jours:
        print('aucun dessin publié avant cette date'); return 0
    w, h = 540, 144
    im = Image.new('RGB', (3 * w + 40, len(jours) * (h + 34) + 10), 'white'); dr = ImageDraw.Draw(im)
    for i, d in enumerate(jours):
        y = 10 + i * (h + 34); dr.text((10, y), d, fill='black')
        for k in range(3):
            f = os.path.join(ed, d, f'dessin-{k + 1}.jpg')
            if os.path.exists(f):
                im.paste(Image.open(f).convert('RGB').resize((w, h)), (10 + k * (w + 10), y + 18))
    im.save(sortie, quality=80); print(sortie, ', '.join(jours))
    return 0


def _cli(a):
    if not a:
        print(__doc__); return 0
    c = a[0]
    if c == 'cherche':
        return _cherche(a[1:])
    if c == 'controle':
        return _controle(a[1], a[2:])
    if c == 'note':
        return _controle(a[1], a[2:], ecrire=True)
    if c == 'verifie':
        return _verifie()
    if c == 'mesure':
        return _mesure()
    if c == 'planche':
        return _planche(a[1] if len(a) > 1 else '/tmp/planche-banque.png', a[2] if len(a) > 2 and a[2] in P else None, a[3:] if len(a) > 2 and a[2] in P else a[2:])
    if c == 'recents':
        return _recents(a[1])
    print(__doc__); return 1


if __name__ == '__main__':
    # on relit le fichier comme module : les éléments ajoutés plus bas par erreur sont quand même pris en compte
    import banque
    sys.exit(banque._cli(sys.argv[1:]))
