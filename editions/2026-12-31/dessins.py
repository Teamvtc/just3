"""Édition du 31/12/2026 : tempête Éric (un signal ferroviaire au bord de la voie, un arbre plié par le vent, la pluie),
prisonniers (un car qui roule sur une route enneigée bordée de bouleaux), cinéma (une salle : écran, rideaux, fauteuils, un pot de pop-corn)."""
from dessins import *
from scenes import Scene

# --- France : le signal au bord de la voie, dans la tempête
SOL_F = '#5E2442'
fond_f = D('M0 132Q140 122 300 130T540 124V176H0Z', '#9E4570') + R(0, 146, 540, 30, SOL_F) + \
    ''.join(R(x, 149, 14, 6, '#3A0A22', 1.5) for x in range(-240, 780, 24)) + R(0, 146, 540, 3, '#F2A9C6') + R(0, 153, 540, 2.5, '#D9739F')


def arbre_plie(x, y, k=0.0):
    """Arbre plié par le vent vers la gauche (tronc courbe, houppier ovale)."""
    b = D('M-4 0Q-6 -30 -18 -58L-11 -60Q0 -32 4 0Z', '#3A0A22')
    b += '<ellipse cx="-30" cy="-70" rx="30" ry="17" fill="#B54A7C" transform="rotate(-16 -30 -70)"/>'
    b += '<ellipse cx="-12" cy="-80" rx="20" ry="13" fill="#D9739F" transform="rotate(-20 -12 -80)"/>'
    return G(b, x, y, 1, k)


ARBRE_SVG = D('M-5 0Q-7 -28 -16 -52L-7 -55Q2 -30 5 0Z', '#3A0A22') + L('M-12 -40L-26 -46M-10 -30L-2 -40', '#3A0A22', 3) + '<ellipse cx="-30" cy="-62" rx="34" ry="21" fill="#B54A7C" transform="rotate(-14 -30 -62)"/><ellipse cx="-46" cy="-50" rx="18" ry="13" fill="#B54A7C"/><ellipse cx="-12" cy="-76" rx="24" ry="17" fill="#D9739F" transform="rotate(-18 -12 -76)"/><ellipse cx="-34" cy="-70" rx="14" ry="9" fill="#D9739F"/>'
ARBRE_FIXE = G(ARBRE_SVG, 430, 146, 1, -4) + G(G(ARBRE_SVG, 0, 0, 1, -2), 96, 146, 0.7)
ARBRES = """(()=>{const a=-4-5*Math.abs(Math.sin(t*2.3)), b=-2-4*Math.abs(Math.sin(t*2.3+0.8));return `<g transform="translate(430 146) rotate(${a.toFixed(2)})">ARBRE_SVG_ICI</g><g transform="translate(96 146) scale(0.7) rotate(${b.toFixed(2)})">ARBRE_SVG_ICI</g>`})()""".replace('ARBRE_SVG_ICI', ARBRE_SVG)
FEUILLES = """(()=>{let o='';for(let k=0;k<9;k++){const p=((t*0.55+k/9)%1);const x=640-p*780;const y=40+((k*37)%90)+Math.sin(t*5+k*2)*10;o+=`<ellipse cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" rx="4.5" ry="2.2" fill="${k%2?'#F2A9C6':'#D9739F'}" transform="rotate(${(t*300+k*40)%360} ${x.toFixed(1)} ${y.toFixed(1)})"/>`}return o})()"""
FEUILLES_FIXE = ''.join(f'<ellipse cx="{x}" cy="{y}" rx="4.5" ry="2.2" fill="{c}" transform="rotate({r} {x} {y})"/>' for x, y, c, r in ((360, 52, '#F2A9C6', 30), (230, 84, '#D9739F', -40), (500, 108, '#F2A9C6', 70)))
# rafales : de longs traits clairs qui traversent de droite à gauche
RAFALES = """(()=>{let o='';for(let k=0;k<4;k++){const p=((t*0.7+k/4)%1);const x=700-p*900;const y=30+k*26;o+=`<path d="M${x.toFixed(1)} ${y}q30 -8 60 0t60 0" fill="none" stroke="#FFE9F2" stroke-width="2.4" stroke-linecap="round" opacity="${(0.5*Math.sin(Math.PI*p)).toFixed(2)}"/>`}return o})()"""


def signal(q):
    """Signal ferroviaire massif : mât épais, grande tête noire à deux feux (trous à éclairer derrière), visières, socle. 48 de large, 140 de haut. Ancrage : sol, pied du mât."""
    ink = q['ink']
    b = R(-5, -104, 10, 100, ink) + R(-16, -8, 32, 8, ink, 2)                                                   # mât, socle
    b += D('M-24 -140H24V-62H-24Z M-12 -120A12 12 0 1 0 12 -120A12 12 0 1 0 -12 -120Z M-12 -84A12 12 0 1 0 12 -84A12 12 0 1 0 -12 -84Z', ink, 'fill-rule="evenodd"')
    b += D('M-16 -134Q0 -140 16 -134V-131H-16Z', '#5B1A3C') + D('M-16 -98Q0 -104 16 -98V-95H-16Z', '#5B1A3C')                          # visières
    return b


X_F, Y_F, S_F = 290, 148, 0.98
RX, RY1, RY2 = X_F, Y_F - 120 * S_F, Y_F - 84 * S_F
# feux : vert au début, puis passage au rouge à la révélation ; le rouge bat doucement
FEUX = """(()=>{const rouge=t>=T1-0.2;const a=0.75+0.25*Math.abs(Math.sin(t*3));return `<circle cx="%X%" cy="%Y1%" r="12" fill="${rouge?'#FF3B4E':'#5A1730'}" opacity="${rouge?a.toFixed(2):1}"/><circle cx="%X%" cy="%Y2%" r="12" fill="${rouge?'#2A3A2E':'#5BE08A'}"/>`+(rouge?`<circle cx="%X%" cy="%Y1%" r="24" fill="#FF3B4E" opacity="${(0.25*a).toFixed(2)}"/>`:`<circle cx="%X%" cy="%Y2%" r="22" fill="#5BE08A" opacity=".22"/>`)})()""".replace('%X%', f'{RX:.1f}').replace('%Y1%', f'{RY1:.1f}').replace('%Y2%', f'{RY2:.1f}')
FEUX_FIXE = C(RX, RY1, 24, '#FF3B4E', 'opacity=".25"') + C(RX, RY1, 12, '#FF3B4E') + C(RX, RY2, 12, '#2A3A2E')
S1 = Scene('r', fond=fond_f, sujet=signal(P['r']), x=X_F, y=Y_F, s=S_F, haut=142, bas=SOL_F, entree='grandit', mystere='ombre', vie='fixe', ambiance='pluie',
           vif=ARBRES + '+' + FEUILLES + '+' + RAFALES + '+' + FEUX, fixe=ARBRE_FIXE + FEUILLES_FIXE + FEUX_FIXE, eclat=(), cx=300, sol=146, ysol=760, z1=1.25)


# --- Monde : le car sur la route enneigée
NEIGE_SOL = '#F4FAFF'
fond_m = D('M0 126Q120 112 270 122T540 116V176H0Z', '#FFFFFF') + D('M0 138Q160 130 320 136T540 132V176H0Z', '#E3F0FA') + \
    R(0, 148, 540, 16, '#8DA3B5') + R(0, 164, 540, 12, NEIGE_SOL)


def bouleau(x, y, h):
    b = R(-2.5, -h, 5, h, '#FFFFFF') + ''.join(R(-2.5, -h + k * h / 5 + 4, 3, 2, '#0B2E4A') for k in range(5))
    b += '<ellipse cx="0" cy="%s" rx="11" ry="%s" fill="#6AAFD9" opacity=".55"/>' % (-h - 2, h * 0.28)
    return G(b, x, y)


BOULEAUX = bouleau(20, 146, 36) + bouleau(205, 146, 40) + bouleau(470, 146, 58) + bouleau(500, 146, 70) + bouleau(532, 146, 50) + bouleau(-30, 146, 60) + bouleau(580, 146, 56)
BOULEAUX = BOULEAUX.replace(bouleau(-30, 146, 60), '')
fond_m += BOULEAUX


def car(q):
    """Car (autocar) de profil, vers la droite : caisse claire, bandeau de fenêtres, pare-brise, deux roues. 220 de large, 72 de haut. Ancrage : sol, milieu du car."""
    ink, mid = q['ink'], q['mid']
    b = D('M-108 -12V-62Q-108 -72 -98 -72H92Q104 -72 108 -60L112 -30V-12Z', '#EFF8FF')                      # caisse
    b += R(-108, -30, 220, 10, mid) + R(-108, -20, 220, 6, '#2F5D80')                                       # bande, bas de caisse
    b += ''.join(R(-100 + i * 30, -64, 24, 22, '#E6D9A8', 3) for i in range(6))                            # fenêtres éclairées
    b += D('M84 -64H96Q102 -64 104 -58L108 -40H84Z', '#2F5D80')                                             # pare-brise
    b += C(106, -24, 3.2, '#FFC93C')                                                                         # phare
    for x in (-66, 66):
        b += C(x, -12, 14, ink) + C(x, -12, 5.5, '#B9C7D2')
    return b


X_M, Y_M, S_M = 296, 160, 0.95
NEIGE = """(()=>{let o='';for(let k=0;k<26;k++){const v=Math.sin(k*91.7)*43758.5,h=v-Math.floor(v);const y=((t*(18+10*h)+k*31)%190)-8;const x=-60+((k*53+Math.sin(t*1.2+k)*8)%660);o+=`<circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="${(1.6+1.6*h).toFixed(1)}" fill="#FFFFFF" opacity=".9"/>`}return o})()"""
NEIGE_FIXE = ''.join(C(x, y, r, '#FFFFFF', 'opacity=".9"') for x, y, r in ((200, 30, 2.4), (250, 70, 1.8), (360, 40, 2.6), (430, 90, 2), (180, 110, 2.2), (520, 100, 1.8), (330, 108, 1.6), (60, 100, 2)))
FUMEE_M = """(()=>{let o='';for(let k=0;k<5;k++){const p=((t*0.9+k/5)%1);o+=`<circle cx="${(%X%-p*40).toFixed(1)}" cy="${(%Y%-p*14).toFixed(1)}" r="${(3+p*7).toFixed(1)}" fill="#FFFFFF" opacity="${(0.7*(1-p)).toFixed(2)}"/>`}return o})()""".replace('%X%', f'{X_M - 112 * S_M:.1f}').replace('%Y%', f'{Y_M - 16 * S_M:.1f}')
def car_gauche(q):
    """Le même car, tourné vers la gauche, teintes plus pâles (plus loin). Ancrage : sol, milieu."""
    return G(car(q), 0, 0, 1, 0, '').replace('translate(0 0) rotate(0) scale(1)', 'scale(-1 1)')


CAR2_FIXE = G(car_gauche(P['b']), 112, 146, 0.5)
CAR2 = """(()=>{const x=600-((t*42)%900);return `<g transform="translate(${x.toFixed(1)} 146) scale(0.5)">CAR_GAUCHE_ICI</g>`})()""".replace('CAR_GAUCHE_ICI', car_gauche(P['b']))
fond_m += ''


S2 = Scene('b', fond=fond_m, sujet=car(P['b']), x=X_M, y=Y_M, s=S_M, haut=74, bas='#8DA3B5', entree='gauche', mystere='visible', vie='roule', ambiance='route',
           vif=CAR2 + '+' + NEIGE + '+' + FUMEE_M, fixe=CAR2_FIXE + NEIGE_FIXE, eclat=(), cx=300, sol=148, ysol=720, z1=1.45)


# --- Le smile : la salle de cinéma
ROUGE, ROUGE2 = '#C8463C', '#9E3029'
ECRAN = R(196, 26, 208, 82, '#FFFFFF', 3)
fond_s = R(0, 112, 540, 64, '#8A6A14') + ECRAN
fond_s += D('M166 14H202V112Q190 104 178 112Q170 104 166 112Z', ROUGE) + D('M398 14H434V112Q430 104 422 112Q410 104 398 112Z', ROUGE)  # rideaux
fond_s += L('M178 16V108M190 16V106M410 16V106M422 16V108', ROUGE2, 2)
fond_s += R(150, 8, 300, 9, ROUGE2, 2)                                                                      # cantonnière
# deux rangées de fauteuils vus de dos, avec des spectateurs (têtes derrière les dossiers)
ARRIERE = range(-236, 780, 52)
fond_s += ''.join(C(x + 22, 128, 11, '#5A4310') for k, x in enumerate(ARRIERE) if k % 3 != 1)
fond_s += ''.join(R(x, 128, 44, 30, ROUGE2, 9) for x in ARRIERE)
fond_s += ''.join(C(x + 48, 147, 12, '#4A370C') for k, x in enumerate(ARRIERE) if k % 4 in (0, 2) and not 190 < x + 48 < 330)
fond_s += ''.join(R(x + 26, 146, 48, 32, ROUGE, 10) for x in ARRIERE)
# la lumière qui joue sur l'écran
LUMIERE = """(()=>{const a=0.5+0.5*Math.sin(t*1.7);return `<rect x="200" y="30" width="200" height="74" fill="#FFF0B3" opacity="${(0.25+0.45*a).toFixed(2)}"/>`})()"""
LUMIERE_FIXE = R(200, 30, 200, 74, '#FFF0B3', 0, 'opacity=".5"')


def pot_popcorn(q):
    """Pot de pop-corn à rayures rouges et blanches, débordant de grains. 64 de large, 86 de haut. Ancrage : sol, milieu du pot."""
    b = D('M-30 -64H30L22 0H-22Z', '#FFFFFF')
    b += ''.join(D(f'M{-30 + i * 12:.1f} -64H{-24 + i * 12:.1f}L{-17.6 + i * 8.8:.1f} 0H{-22 + i * 8.8:.1f}Z', '#E8473C') for i in range(5))
    b += R(-32, -68, 64, 6, '#E8473C', 2)
    for x, y, r in ((-22, -72, 9), (-8, -78, 10), (8, -76, 10), (22, -71, 9), (0, -86, 8), (-15, -84, 7), (15, -85, 7)):
        b += C(x, y, r, '#FFF3C4') + C(x + 2, y - 2, r * 0.45, '#FFFFFF')
    return b


X_S, Y_S, S_S = 282, 168, 0.55
GRAINS = """(()=>{let o='';for(let k=0;k<5;k++){const per=1.1+0.17*k,ph=((t+k*0.37)%per)/per;const u=ph<0.6?ph/0.6:0;const x=%X%-9+k*4.5+(k-2)*6*u;const y=%Y%-46-34*(4*u*(1-u));if(u>0) o+=`<circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="3" fill="#FFF3C4"/><circle cx="${(x+0.6).toFixed(1)}" cy="${(y-0.6).toFixed(1)}" r="1.3" fill="#FFFFFF"/>`}return o})()""".replace('%X%', f'{X_S:.1f}').replace('%Y%', f'{Y_S:.1f}')
GRAINS_FIXE = ''
S3 = Scene('j', fond=fond_s, sujet=pot_popcorn(P['j']), x=X_S, y=Y_S, s=S_S, haut=96, bas='#8A6A14', entree='grandit', mystere='ombre', vie='respire',
           vif=LUMIERE + '+' + GRAINS, fixe=LUMIERE_FIXE + GRAINS_FIXE, eclat=('#FFF3C4', '#FFFFFF'), cx=300, sol=170, ysol=760, z1=1.3)

SCENES = [S1, S2, S3]
def f1(n): return S1.image(n)
def f2(n): return S2.image(n)
def f3(n): return S3.image(n)


# ===== Scènes des vidéos (après la relecture des vidéos ; les slides gardent S1 à S3) =====
# France : le signal est déjà là (pas de silhouette ni d'éclair blanc à la révélation) ; le feu vert clignote avant de passer au rouge
FEUX_V = """(()=>{const rouge=t>=T1-0.2;const a=0.75+0.25*Math.abs(Math.sin(t*3));const v=(Math.sin(t*7)>-0.2)?1:0.25;return `<circle cx="%X%" cy="%Y1%" r="12" fill="${rouge?'#FF3B4E':'#5A1730'}" opacity="${rouge?a.toFixed(2):1}"/><circle cx="%X%" cy="%Y2%" r="12" fill="${rouge?'#2A3A2E':'#5BE08A'}" opacity="${rouge?1:v}"/>`+(rouge?`<circle cx="%X%" cy="%Y1%" r="24" fill="#FF3B4E" opacity="${(0.25*a).toFixed(2)}"/>`:`<circle cx="%X%" cy="%Y2%" r="22" fill="#5BE08A" opacity="${(0.22*v).toFixed(2)}"/>`)})()""".replace('%X%', f'{RX:.1f}').replace('%Y1%', f'{RY1:.1f}').replace('%Y2%', f'{RY2:.1f}')
V1 = Scene('r', fond=fond_f, sujet=signal(P['r']), x=X_F, y=Y_F, s=S_F, haut=142, bas=SOL_F, entree='grandit', mystere='visible', vie='fixe', ambiance='pluie',
           vif=ARBRES + '+' + FEUILLES + '+' + RAFALES + '+' + FEUX_V, fixe=ARBRE_FIXE + FEUILLES_FIXE + FEUX_FIXE, eclat=(), cx=300, sol=146, ysol=760, z1=1.25)

# Monde : le second car, plus grand, arrive de la droite pendant l'ouverture et croise le premier pendant l'info
CAR2_V = """(()=>{const x=680-t*40;return `<g transform="translate(${x.toFixed(1)} 142) scale(0.75)">CAR_GAUCHE_ICI</g>`})()""".replace('CAR_GAUCHE_ICI', car_gauche(P['b']))
V2 = Scene('b', fond=fond_m, sujet=car(P['b']), x=X_M, y=Y_M, s=S_M, haut=74, bas='#8DA3B5', entree='gauche', mystere='visible', vie='roule', ambiance='route',
           vif=CAR2_V + '+' + NEIGE + '+' + FUMEE_M, fixe=CAR2_FIXE + NEIGE_FIXE, eclat=(), cx=300, sol=148, ysol=720, z1=1.45)

# Le smile : un film passe sur l'écran (collines qui défilent, soleil qui monte), le pot de pop-corn n'apparaît qu'à la révélation
FILM = """(()=>{const d=(t*30)%120;let p=`M${(80-d).toFixed(1)} 84`;for(let k=0;k<5;k++){const x=80-d+k*120;p+=`Q${(x+30).toFixed(1)} 66 ${(x+60).toFixed(1)} 84T${(x+120).toFixed(1)} 84`}let h=`<path d="${p}V104H${(80-d).toFixed(1)}Z" fill="#C9A93A"/>`;const sy=86-Math.min(1,t/6)*40;const a=0.7+0.3*Math.sin(t*9)*Math.sin(t*5.3);return `<defs><clipPath id="ecran31"><rect x="200" y="30" width="200" height="74"/></clipPath></defs><g clip-path="url(#ecran31)" opacity="${a.toFixed(2)}"><rect x="200" y="30" width="200" height="74" fill="#FFF0B3"/><circle cx="340" cy="${sy.toFixed(1)}" r="13" fill="#FFC93C"/>${h}</g>`})()"""
V3 = Scene('j', fond=fond_s, sujet=pot_popcorn(P['j']), x=X_S, y=Y_S, s=S_S, haut=96, bas='#8A6A14', entree='grandit', mystere='cache', vie='respire',
           vif=FILM + '+' + GRAINS, fixe=LUMIERE_FIXE, eclat=('#FFF3C4', '#FFFFFF'), cx=300, sol=170, ysol=760, z1=1.3)

SCENES = [V1, V2, V3]


# ===== Vidéos v2 (31/12, 11 h : évaluateur indépendant demandé par Simon ; les slides publiées gardent S1 à S3) =====
# --- France : un TER arrive et s'arrête devant le signal rouge ; la voie a deux rails et des traverses ; un seul arbre plié, un buisson
fond_w1 = D('M0 128Q140 118 300 126T540 120V176H0Z', '#9E4570') + R(0, 136, 540, 40, SOL_F) + \
    R(0, 151.5, 540, 7, '#4A1430') + ''.join(R(x, 143, 10, 8, '#2A0716', 1) for x in range(-240, 780, 20)) + \
    R(0, 141, 540, 3, '#D9739F') + R(0, 147, 540, 4.5, '#F2A9C6')


def ter(phares=True):
    """TER de profil, nez arrondi à droite, posé sur le rail avant (y = 147) ; la rame continue hors du cadre à gauche."""
    pale, ink, mid = '#FFE9F2', '#3A0A22', '#B54A7C'
    b = D('M-320 92H214Q244 92 252 118L256 134Q256 141 249 141H-320Z', pale)
    b += R(-320, 124, 570, 7, mid) + R(-320, 139, 560, 4, ink)
    b += ''.join(R(x, 100, 30, 16, ink, 3) for x in range(-300, 170, 44))
    b += D('M206 99H222Q236 100 243 118H206Z', ink)
    b += L('M180 98V139M196 98V139', '#E58AB0', 1.6)
    for x in (8, 186):
        b += R(x - 8, 139, 42, 4, ink, 1.5) + C(x, 142.5, 4.5, ink) + C(x + 26, 142.5, 4.5, ink) + C(x, 142.5, 1.6, '#E58AB0') + C(x + 26, 142.5, 1.6, '#E58AB0')
    b += C(250, 132, 3.6, '#FFE27A' if phares else '#E58AB0')
    return b


TRAIN_W1 = """(()=>{const dx=-170*(1-eo(Math.min(1,t/T1)));const on=t<T1+0.5;return `<g transform="translate(${dx.toFixed(1)} 0)">${on?'TRAIN_ALLUME':'TRAIN_ETEINT'}</g>`+(on?`<circle cx="${(250+dx).toFixed(1)}" cy="132" r="9" fill="#FFE27A" opacity=".35"/>`:'')})()""".replace('TRAIN_ALLUME', ter(True)).replace('TRAIN_ETEINT', ter(False))
TRAIN_W1_FIXE = ter(False)


def signal_w1(q):
    """Signal : mât, tête noire à deux feux (trous), petites casquettes au-dessus des feux, sans rien qui les barre."""
    ink = q['ink']
    b = R(-5, -64, 10, 60, ink) + R(-16, -8, 32, 8, ink, 2)
    b += D('M-24 -146H24V-62H-24Z M-12 -120A12 12 0 1 0 12 -120A12 12 0 1 0 -12 -120Z M-12 -84A12 12 0 1 0 12 -84A12 12 0 1 0 -12 -84Z', ink, 'fill-rule="evenodd"')
    return b


X_W1, Y_W1, S_W1 = 312, 138, 0.75
RXw, RY1w, RY2w = X_W1, Y_W1 - 120 * S_W1, Y_W1 - 84 * S_W1
FEUX_W1 = """(()=>{const a=0.8+0.2*Math.abs(Math.sin(t*2.4));return `<circle cx="%X%" cy="%Y1%" r="10" fill="#FF3B4E" opacity="${a.toFixed(2)}"/><circle cx="%X%" cy="%Y1%" r="18" fill="#FF3B4E" opacity="${(0.25*a).toFixed(2)}"/><circle cx="%X%" cy="%Y2%" r="9" fill="#24302A"/>`})()""".replace('%X%', f'{RXw:.1f}').replace('%Y1%', f'{RY1w:.1f}').replace('%Y2%', f'{RY2w:.1f}')
ARBRE_W1 = D('M-6 0Q-6 -28 -15 -50L-6 -53Q3 -28 6 0Z', '#3A0A22') + D('M4 -54C2 -76 -26 -90 -52 -80C-72 -72 -78 -56 -66 -48C-56 -42 -44 -46 -34 -42C-20 -36 -2 -40 4 -54Z', '#B54A7C') + D('M-2 -60C-6 -74 -24 -82 -40 -76C-30 -70 -18 -66 -2 -60Z', '#D9739F')
BUISSON_W1 = '<ellipse cx="-8" cy="-14" rx="24" ry="15" fill="#8E3A62" transform="rotate(-10 -8 -14)"/><ellipse cx="8" cy="-20" rx="15" ry="12" fill="#B54A7C"/>'
ARBRES_W1 = """(()=>{const a=-3-5*Math.abs(Math.sin(t*2.3)),b=-2-6*Math.abs(Math.sin(t*2.3+0.9));return `<g transform="translate(450 138) rotate(${a.toFixed(2)})">ARBRE_ICI</g><g transform="translate(548 138) rotate(${b.toFixed(2)})">BUISSON_ICI</g>`})()""".replace('ARBRE_ICI', ARBRE_W1).replace('BUISSON_ICI', BUISSON_W1)
FIXE_W1 = TRAIN_W1_FIXE + G(ARBRE_W1, 450, 138, 1, -4) + G(BUISSON_W1, 548, 138, 1, -4) + \
    C(RXw, RY1w, 18, '#FF3B4E', 'opacity=".25"') + C(RXw, RY1w, 10, '#FF3B4E') + C(RXw, RY2w, 9, '#24302A')
W1 = Scene('r', fond=fond_w1, sujet=signal_w1(P['r']), x=X_W1, y=Y_W1, s=S_W1, haut=148, bas=SOL_F, entree='grandit', mystere='visible', vie='fixe', ambiance='pluie',
           vif=TRAIN_W1 + '+' + ARBRES_W1 + '+' + RAFALES + '+' + FEUX_W1, fixe=FIXE_W1, eclat=(), cx=300, sol=140, ysol=800, z1=1.25)


# --- Monde : deux cars de même taille, face à face, de part et d'autre d'une barrière ; la barrière se lève à la deuxième page
fond_w2 = D('M0 126Q120 112 270 122T540 116V176H0Z', '#FFFFFF') + D('M0 138Q160 130 320 136T540 132V176H0Z', '#E3F0FA') + \
    R(0, 148, 540, 16, '#8DA3B5') + R(0, 164, 540, 12, NEIGE_SOL)


def bouleau_nu(x, y, h, sens=1):
    b = R(-2.5, -h, 5, h, '#FFFFFF') + ''.join(R(-2.5, -h + k * h / 5 + 4, 3, 2, '#0B2E4A') for k in range(5))
    b += L(f'M0.0 {-h * 0.6:.0f}L{9 * sens} {-h * 0.85:.0f}M0.0 {-h * 0.75:.0f}L{-7 * sens} {-h * 0.98:.0f}', '#E3F0FA', 2)
    return G(b, x, y)




def car_w2(q, bande=None, n=5, graine=0):
    """Autocar de profil vers la droite : passagers aux fenêtres, porte avant, vitre arrière, pare-chocs, pare-brise, deux roues. Ancrage : sol, milieu."""
    ink, mid = q['ink'], q['mid']
    b = D('M-108 -12V-62Q-108 -72 -98 -72H92Q104 -72 108 -60L112 -30V-12Z', '#EFF8FF')
    b += R(-108, -30, 220, 10, bande or mid) + R(-108, -20, 220, 6, '#2F5D80')
    occupes = [0, 1, 2, 3, 4] if n == 5 else [0, 2, 3, 4]
    for i in range(5):
        wx = -100 + i * 30
        b += R(wx, -64, 24, 22, '#D9DFC4', 3)
        if i in occupes:
            r = 4.2 + ((i * 7 + graine * 3) % 4) * 0.6
            b += C(wx + 9 + ((i + graine) % 3) * 3, -42 - r - ((i + graine) % 2) * 2, r, '#2F5D80')
    b += R(-106, -62, 4, 20, '#2F5D80', 1.5)                                                       # vitre arrière
    b += R(56, -64, 22, 52, '#BFD2DE', 2) + L('M67 -62V-14', '#8DA3B5', 1.4)                       # porte avant
    b += D('M84 -64H96Q102 -64 104 -58L108 -40H84Z', '#2F5D80') + C(106, -24, 3.2, '#FFC93C')
    b += R(-114, -18, 10, 6, ink, 2) + R(106, -18, 10, 6, ink, 2)                                    # pare-chocs
    for x in (-66, 66):
        b += C(x, -12, 14, ink) + C(x, -12, 5.5, '#B9C7D2')
    return b


S_CAR = 0.66
XG, XD, YC = 150, 450, 160
CAR_G = G(car_w2(P['b']), 0, 0, S_CAR)
CAR_D = '<g transform="scale(-%s %s)">%s</g>' % (S_CAR, S_CAR, car_w2(P['b'], '#E3B23C', 4, 1))
CARS_W2 = """(()=>{const k=1-eo(Math.min(1,t/2.0));return `<g transform="translate(${(XG-190*k).toFixed(1)} YC)">CAR_G_ICI</g><g transform="translate(${(XD+190*k).toFixed(1)} YC)">CAR_D_ICI</g>`})()""".replace('XG', str(XG)).replace('XD', str(XD)).replace('YC', str(YC)).replace('CAR_G_ICI', CAR_G).replace('CAR_D_ICI', CAR_D)
X_W2, Y_W2, S_W2 = 300, 156, 1.0
PIVOT = (X_W2, Y_W2 - 26)
BRAS = R(-58, -4, 62, 8, '#FFFFFF', 3, 'stroke="#0B2E4A" stroke-width="1.4"') + ''.join(R(-54 + i * 16, -3.3, 8, 6.6, '#E2364C') for i in range(4))
BRAS_W2 = """(()=>{const u=eo(Math.max(0,Math.min(1,(t-T2+0.1)/0.9)));const a=80*u;return `<g transform="translate(%PX% %PY%) rotate(${a.toFixed(1)})">BRAS_ICI</g><circle cx="%PX%" cy="%LY%" r="4" fill="${u>0.5?'#7BE08A':'#FF4D5E'}"/>`})()""".replace('%PX%', str(PIVOT[0])).replace('%PY%', str(PIVOT[1])).replace('%LY%', str(PIVOT[1] - 0)).replace('BRAS_ICI', BRAS)
NEIGE_W2 = """(()=>{let o='';for(let k=0;k<48;k++){const v=Math.sin(k*91.7)*43758.5,h=v-Math.floor(v);const y=((t*(16+12*h)+k*23)%190)-8;const x=-60+((k*37+Math.sin(t*1.1+k)*9)%660);o+=`<circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="${(1.6+1.8*h).toFixed(1)}" fill="#FFFFFF" opacity=".95"/>`}return o})()"""
NEIGE_W2_FIXE = ''.join(C(x, y, r, '#FFFFFF', 'opacity=".95"') for x, y, r in ((200, 24, 2.4), (250, 62, 1.8), (360, 36, 2.6), (420, 82, 2), (180, 100, 2.2), (520, 96, 1.8), (330, 70, 1.6), (230, 40, 2), (300, 18, 1.8), (390, 100, 2.4), (480, 30, 1.6), (120, 112, 2)))
POTEAU = R(-4.5, -32, 9, 32, P['b']['ink'], 3) + R(-8, -3, 16, 3, P['b']['ink'], 1.5)
FIXE_W2 = G(car_w2(P['b']), XG, YC, S_CAR) + '<g transform="translate(%s %s) scale(-%s %s)">%s</g>' % (XD, YC, S_CAR, S_CAR, car_w2(P['b'], '#E3B23C', 4, 1)) + \
    G(BRAS, PIVOT[0], PIVOT[1]) + C(PIVOT[0], PIVOT[1], 4, '#FF4D5E') + NEIGE_W2_FIXE
W2 = Scene('b', fond=fond_w2, sujet=POTEAU, x=X_W2, y=Y_W2, s=S_W2, haut=34, bas='#8DA3B5', entree='grandit', mystere='visible', vie='fixe',
           vif=CARS_W2 + '+' + NEIGE_W2 + '+' + BRAS_W2, fixe=FIXE_W2, eclat=(), cx=300, sol=148, ysol=800, z1=1.45)


# --- Le smile : salle pleine (une tête par fauteuil, coiffures variées), fauteuils à accoudoirs, rideaux droits, un film à l'écran, un pot de pop-corn tenu à bout de bras
SALLE = '#7A3A2E'
fond_w3 = R(0, 112, 540, 64, SALLE) + R(196, 26, 208, 82, '#FFFFFF', 3)
fond_w3 += R(166, 14, 36, 98, ROUGE) + R(398, 14, 36, 98, ROUGE) + L('M178 16V110M190 16V110M410 16V110M422 16V110', ROUGE2, 2) + R(160, 8, 280, 10, ROUGE2, 2)
TETE_C = ['#4A2A1C', '#2E1E14', '#6B4A2A', '#3A2A20']
CASQ = ['#2F5D80', '#3DBE8B', '#E8873C']


def tete(x, y, k, r=10):
    c = TETE_C[k % 4]; v = k % 5
    b = ''
    if v == 1: b += '<ellipse cx="%s" cy="%s" rx="%s" ry="%s" fill="%s"/>' % (x, y + 5, r + 3, r + 4, c)          # cheveux longs
    b += C(x, y + (k % 3) - 1, r, c)
    if v == 2: b += C(x, y - r - 2, r * 0.45, c)                                                                  # chignon
    if v == 3: b += R(x - r - 1, y - r + 1, 2 * r + 7, 4, CASQ[k % 3], 2) + D(f'M{x - r} {y - 2}A{r} {r} 0 0 1 {x + r} {y - 2}Z', CASQ[k % 3])   # casquette
    return b


def fauteuil(x, y, w, h, c, c2):
    return R(x + 4, y, w - 8, h, c, 8) + R(x, y + 10, 6, h - 10, c2, 2) + R(x + w - 6, y + 10, 6, h - 10, c2, 2)


RANG1, RANG2 = range(-236, 780, 52), range(-210, 780, 52)
fond_w3 += ''.join(tete(x + 22, 124 - (k % 2) * 2, k) for k, x in enumerate(RANG1))
fond_w3 += ''.join(fauteuil(x, 128, 44, 30, ROUGE2, '#7E2620') for x in RANG1)
fond_w3 += ''.join(tete(x + 22, 143 - (k % 3), k + 2, 11) for k, x in enumerate(RANG2))
fond_w3 += ''.join(fauteuil(x, 148, 44, 30, ROUGE, ROUGE2) for x in RANG2)


def popcorn_main(q):
    """Le bras d'un spectateur du premier rang lève un petit pot de pop-corn. Ancrage : épaule du spectateur."""
    b = L('M-10 4L0.0 -14', '#3A2A20', 5) + C(0, -16, 4, '#C98B5A')
    return b + G(pot_popcorn(q), 0, -18, 0.22)


X_W3, Y_W3 = 452, 146
FILM_FIXE = '<defs><clipPath id="ecranfixe31"><rect x="200" y="30" width="200" height="74"/></clipPath></defs><g clip-path="url(#ecranfixe31)">' + R(200, 30, 200, 74, '#FFF0B3') + C(340, 56, 13, '#FFC93C') + D('M80 84' + ''.join(f'Q{x + 30} 66 {x + 60} 84T{x + 120} 84' for x in range(80, 680, 120)) + 'V104H80Z', '#C9A93A') + '</g>'
GRAINS_W3 = GRAINS.replace('if(u>0)', 'if(u>0&&r)').replace(f'{X_S:.1f}', f'{X_W3:.1f}').replace(f'{Y_S:.1f}', f'{Y_W3 + 18:.1f}').replace('k*4.5+(k-2)*6*u', 'k*2.5+(k-2)*4*u').replace('-46-34*', '-58-20*')
W3 = Scene('j', fond=fond_w3, sujet=popcorn_main(P['j']), x=X_W3, y=Y_W3, s=1.0, haut=60, bas=SALLE, entree='grandit', mystere='cache', vie='respire',
           vif=FILM + '+' + GRAINS_W3, fixe=FILM_FIXE, eclat=('#FFF3C4', '#FFFFFF'), cx=300, sol=170, ysol=800, z1=1.3)

SCENES = [W1, W2, W3]


# ===== Vidéos v3 (31/12, Simon vers 11 h 35) : barrière qui s'ouvre tôt, cars qui se croisent, petit feu d'artifice du Nouvel An ; pop-corn plus grand =====
# Monde : les cars arrivent pendant l'ouverture, la barrière se lève à la révélation, puis chacun passe de l'autre côté (l'échange)
CARS_X2 = """(()=>{const k=1-eo(Math.min(1,t/2.0));const u=eio(Math.max(0,Math.min(1,(t-T1-0.7)/(T3-T1-0.9))));const xg=XG-190*k+300*u, xd=XD+190*k-300*u;return `<g transform="translate(${xd.toFixed(1)} 154)">CAR_D_ICI</g><g transform="translate(${xg.toFixed(1)} YC)">CAR_G_ICI</g>`})()""".replace('XG', str(XG)).replace('XD', str(XD)).replace('YC', str(YC + 4)).replace('CAR_G_ICI', CAR_G).replace('CAR_D_ICI', CAR_D.replace('scale(-%s %s)' % (S_CAR, S_CAR), 'scale(-%s %s)' % (S_CAR * 0.94, S_CAR * 0.94)))
BRAS_X2 = """(()=>{const u=eo(Math.max(0,Math.min(1,(t-T1+0.1)/0.7)));const a=80*u;return `<g transform="translate(%PX% %PY%) rotate(${a.toFixed(1)})">BRAS_ICI</g><circle cx="%PX%" cy="%PY%" r="4" fill="${u>0.5?'#7BE08A':'#FF4D5E'}"/>`})()""".replace('%PX%', str(PIVOT[0])).replace('%PY%', str(PIVOT[1])).replace('BRAS_ICI', BRAS)
# petit feu d'artifice au fond du ciel, discret : des gerbes qui s'ouvrent et s'éteignent tour à tour
ARTIFICE = """(()=>{const G=[[230,44,0.0,'#E2364C'],[352,30,0.9,'#FFC93C'],[296,62,1.7,'#2F7FB3'],[410,52,2.5,'#E8873C'],[190,72,3.2,'#FFC93C']];let o='';for(const [x,y,d,c] of G){const p=((t+d)%3.4)/1.3;if(p>1)continue;const r=4+20*eo(p),a=(1-p)*(1-p);for(let k=0;k<10;k++){const an=k*Math.PI/5;const x1=x+Math.cos(an)*r*0.45,y1=y+Math.sin(an)*r*0.45,x2=x+Math.cos(an)*r,y2=y+Math.sin(an)*r+3*p*p;o+=`<path d="M${x1.toFixed(1)} ${y1.toFixed(1)}L${x2.toFixed(1)} ${y2.toFixed(1)}" stroke="${c}" stroke-width="2.2" stroke-linecap="round" opacity="${a.toFixed(2)}"/>`}if(p<0.15)o+=`<circle cx="${x}" cy="${y}" r="3" fill="#FFFFFF" opacity=".9"/>`}return o})()"""
X2 = Scene('b', fond=fond_w2, sujet=POTEAU, x=X_W2, y=Y_W2, s=S_W2, haut=34, bas='#8DA3B5', entree='grandit', mystere='visible', vie='fixe',
           vif=ARTIFICE + '+' + CARS_X2 + '+' + NEIGE_W2 + '+' + BRAS_X2, fixe=FIXE_W2, eclat=(), cx=300, sol=148, ysol=800, z1=1.45)


# Le smile : le spectateur lève un pot de pop-corn bien visible, devant le bas de l'écran
def popcorn_grand(q):
    """Le bras d'un spectateur du premier rang lève un grand pot de pop-corn. Ancrage : épaule du spectateur."""
    b = L('M-14 30L0.0 -12', '#3A2A20', 9) + C(0, -15, 8, '#C98B5A')
    return b + G(pot_popcorn(q), 0, -19, 0.85)


X_X3, Y_X3 = 418, 178
GRAINS_X3 = GRAINS.replace('if(u>0)', 'if(u>0&&r)').replace(f'{X_S:.1f}', f'{X_X3:.1f}').replace(f'{Y_S:.1f}', f'{Y_X3 - 10:.1f}').replace('-9+k*4.5+(k-2)*6*u', '-14+k*7+(k-2)*12*u').replace('-46-34*', '-82-30*').replace('r="3" fill="#FFF3C4"', 'r="5" fill="#FFF3C4"').replace('r="1.3"', 'r="2.2"')
X3 = Scene('j', fond=fond_w3, sujet=popcorn_grand(P['j']), x=X_X3, y=Y_X3, s=1.0, haut=110, bas=SALLE, entree='grandit', mystere='cache', vie='respire',
           vif=FILM + '+' + GRAINS_X3, fixe=FILM_FIXE, eclat=('#FFF3C4', '#FFFFFF'), cx=300, sol=170, ysol=800, z1=1.3)

SCENES = [W1, X2, X3]


# ===== Vidéos v4 (31/12, Simon vers 12 h 40, validées d'avance) =====
# Monde : le car bleu roule au premier plan et cache la barrière quand il passe ; le poteau et le bras sont dessinés entre les deux cars
CARS_Y2 = """(()=>{const k=1-eo(Math.min(1,t/2.0));const u=eio(Math.max(0,Math.min(1,(t-T1-0.7)/(T3-T1-0.9))));const xg=XG-190*k+300*u, xd=XD+190*k-300*u;const v=eo(Math.max(0,Math.min(1,(t-T1+0.1)/0.7)));return `<g transform="translate(${xd.toFixed(1)} 154)">CAR_D_ICI</g>`+`<g transform="translate(PX0 PY0)">POTEAU_ICI</g><g transform="translate(PX PY) rotate(${(80*v).toFixed(1)})">BRAS_ICI</g><circle cx="PX" cy="PY" r="4" fill="${v>0.5?'#7BE08A':'#FF4D5E'}"/>`+`<g transform="translate(${xg.toFixed(1)} YC)">CAR_G_ICI</g>`})()""".replace('XG', str(XG)).replace('XD', str(XD)).replace('YC', str(YC + 4)).replace('PX0', str(X_W2)).replace('PY0', str(Y_W2)).replace('PX', str(PIVOT[0])).replace('PY', str(PIVOT[1])).replace('POTEAU_ICI', POTEAU).replace('BRAS_ICI', BRAS).replace('CAR_G_ICI', CAR_G).replace('CAR_D_ICI', CAR_D.replace('scale(-%s %s)' % (S_CAR, S_CAR), 'scale(-%s %s)' % (S_CAR * 0.94, S_CAR * 0.94)))
VIDE = R(-1, -1, 2, 1, '#8DA3B5', 0, 'opacity="0"')
Y2 = Scene('b', fond=fond_w2, sujet=VIDE, x=X_W2, y=Y_W2, s=S_W2, haut=2, bas='#8DA3B5', entree='grandit', mystere='visible', vie='fixe',
           vif=ARTIFICE + '+' + CARS_Y2 + '+' + NEIGE_W2, fixe=FIXE_W2, eclat=(), cx=300, sol=148, ysol=800, z1=1.45)

# Le smile : trois paires de spectateurs trinquent avec leurs pots de pop-corn, comme avec du champagne (à partir de la révélation)
POT_PETIT = G(pot_popcorn(P['j']), 0, 0, 0.6)
TRINQUE = """(()=>{const e=eo(Math.max(0,Math.min(1,(t-T1+0.1)/0.45)));if(e<=0)return '';let o='';for(const [x,y,ph] of [[212,114,0.0],[322,116,1.1],[434,114,2.2]]){const s=0.5+0.5*Math.cos(t*3.6+ph);const d=10+11*s, lev=6*(1-s);const yy=y+ (1-e)*60;
 for(const sg of [-1,1]){const bx=x+sg*d, by=yy+lev*0.4;o+=`<path d="M${x+sg*20} ${yy+38}L${bx.toFixed(1)} ${(by+2).toFixed(1)}" stroke="#3A2A20" stroke-width="6" stroke-linecap="round"/><circle cx="${bx.toFixed(1)}" cy="${(by+1).toFixed(1)}" r="4.5" fill="#C98B5A"/><g transform="translate(${bx.toFixed(1)} ${by.toFixed(1)}) rotate(${(-sg*(10+8*(1-s))).toFixed(1)})">POT_ICI</g>`}
 if(s<0.18&&e>0.9){const a=1-s/0.18;for(let k=0;k<6;k++){const an=-Math.PI/2+(k-2.5)*0.45;o+=`<path d="M${(x+Math.cos(an)*8).toFixed(1)} ${(yy-58+Math.sin(an)*8).toFixed(1)}L${(x+Math.cos(an)*17).toFixed(1)} ${(yy-58+Math.sin(an)*17).toFixed(1)}" stroke="#FFFFFF" stroke-width="2.4" stroke-linecap="round" opacity="${a.toFixed(2)}"/>`}o+=`<circle cx="${x}" cy="${(yy-62).toFixed(1)}" r="3.5" fill="#FFF3C4" opacity="${a.toFixed(2)}"/>`}}return o})()""".replace('POT_ICI', POT_PETIT)
Y3 = Scene('j', fond=fond_w3, sujet=R(-1, -1, 2, 1, SALLE, 0, 'opacity="0"'), x=300, y=170, s=1.0, haut=2, bas=SALLE, entree='grandit', mystere='visible', vie='fixe',
           vif=FILM + '+' + TRINQUE, fixe=FILM_FIXE, eclat=(), cx=300, sol=170, ysol=800, z1=1.3)

SCENES = [W1, Y2, Y3]
