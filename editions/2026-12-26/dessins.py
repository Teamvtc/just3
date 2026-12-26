"""Édition du 26/12/2026 : BHV (la grande entrée cintrée d'un grand magasin parisien à coupole, le soir, rideau de fer à moitié baissé), Finlande (une station radar sur une colline enneigée, une fine traînée dans le ciel), smile (une mosaïque de galets à motif de fleurs, à moitié dégagée de la terre, parmi les oliviers). Premières versions gardées plus haut, remplacées après relecture."""
from dessins import *
from scenes import Scene
import banque as B

ETOILES = """[[200,22],[250,52],[420,30],[470,60],[520,18],[140,110],[560,90],[-30,60],[30,120]].map(([x,y],i)=>`<circle cx="${x}" cy="${y}" r="2.2" fill="#FFE9F2" opacity="${(0.35+0.45*Math.abs(Math.sin(t*1.6+i*1.3))).toFixed(2)}"/>`).join('')"""
ETOILES_FIXE = ''.join(C(x, y, 2.2, '#FFE9F2', 'opacity=".6"') for x, y in ((200, 22), (250, 52), (420, 30), (470, 60), (520, 18), (140, 110), (560, 90), (-30, 60), (30, 120)))

# --- France : la façade d'un grand magasin, le soir, rideau de fer à moitié baissé
def grand_magasin(q=None):
    """Façade de grand magasin parisien à l'ancienne : trois étages de baies vitrées allumées, toit d'ardoise, petite coupole au centre, grande entrée cintrée au rideau de fer à moitié baissé, 250 de large, 150 de haut. Ancrage : sol, milieu."""
    mur, mur2, toit, vitre = '#F7DCE8', '#E9BFD2', '#5E2343', '#FFE7A3'
    b = R(-125, -116, 250, 116, mur, 2) + R(-125, -116, 250, 6, mur2)
    # toit mansardé et coupole
    b += D('M-128 -116L-112 -134H112L128 -116Z', toit)
    b += D('M-26 -134Q-26 -160 0 -164Q26 -160 26 -134Z', toit) + R(-3, -172, 6, 10, toit) + C(0, -174, 4, '#F2A9C6')
    # lucarnes
    b += ''.join(R(x, -131, 12, 12, vitre, 6) for x in (-96, -70, 58, 84))
    # étages : baies cintrées
    for y in (-104, -76):
        b += ''.join(R(x, y, 26, 22, vitre, 3) + R(x + 12, y, 2, 22, mur2) for x in (-112, -78, -44, 18, 52, 86))
    b += R(-14, -104, 28, 50, vitre, 3) + R(-1, -104, 2, 50, mur2)
    b += R(-125, -52, 250, 5, mur2)
    # rez-de-chaussée : vitrines et grande entrée
    b += ''.join(R(x, -42, 34, 34, '#FFD27A', 2) for x in (-112, -72, 38, 78))
    b += D('M-24 0V-30Q-24 -46 0 -46Q24 -46 24 -30V0Z', '#3A0A22')
    rideau = D('M-24 -22V-30Q-24 -46 0 -46Q24 -46 24 -30V-22Z', '#B8A3AF') + ''.join(L(f'M-23 {y}H23', '#8E7684', 1.4) for y in (-40, -34, -28, -24))
    b += rideau + R(-24, -23, 48, 3, '#7A6472')
    b += R(-125, -8, 250, 8, mur2)
    return b
SOL_F = '#8A3A5E'
fond_f = D('M0 146Q150 140 300 144T540 142V176H0Z', '#9E4570') + R(0, 150, 540, 26, SOL_F) + R(0, 150, 540, 3, '#B25C86')
reverbere = lambda x: L(f'M{x} 150V104', '#3A0A22', 3) + C(x, 101, 6, '#FFE7A3') + C(x, 101, 11, '#FFE7A3', 'opacity=".25"')
fond_f += reverbere(150) + reverbere(452)
S1 = Scene('r', fond=fond_f, sujet=grand_magasin(), x=300, y=151, s=0.82, haut=150, bas=SOL_F, entree='grandit', mystere='ombre', vie='fixe', vif=ETOILES, fixe=ETOILES_FIXE, eclat=(), cx=300, sol=150, ysol=745, z1=1.3)

# --- Monde : un avion de chasse au-dessus d'une forêt de sapins enneigée
def avion_chasse():
    """Avion de chasse sans marque ni arme, de profil, nez à droite, deux dérives, 150 de long, 46 de haut, petite traînée blanche derrière. Ancrage : centre du fuselage."""
    c, c2, c3 = '#6C8396', '#55697A', '#A9BCCB'
    b = L('M-150 2H-84', '#FFFFFF', 4, 'opacity=".75"') + L('M-190 2H-152', '#FFFFFF', 3, 'opacity=".4"')
    b += D('M-26 -4L-58 -30H-44L-6 -4Z', c2)                       # dérive arrière
    b += D('M-78 -2Q-60 -10 10 -8Q50 -8 74 0Q50 8 10 8Q-60 8 -78 4Z', c)   # fuselage
    b += D('M-64 -4L-80 -28H-66L-44 -4Z', c2)                       # dérive avant (seconde)
    b += D('M-30 4L-56 22H-40L4 4Z', c2)                            # aile
    b += D('M22 -7Q36 -16 50 -5Q36 -4 22 -4Z', '#2D4253')            # verrière
    b += R(-82, -3, 6, 6, '#3B4A57', 1)                             # tuyère
    b += L('M-40 0H40', c3, 1.6, 'opacity=".7"')
    return b
def sapin(x, y, s):
    return G(R(-3, -10, 6, 10, '#4A3A2A') + D('M0.0 -64L18 -34H9L22 -14H-22L-9 -34H-18Z', '#2F5D50') + D('M0.0 -64L8 -51L3 -50L0.0 -54L-3 -50L-8 -51Z', '#FFFFFF') + D('M-18 -14H18L12 -18H-12Z', '#FFFFFF', 'opacity=".8"'), x, y, s)
fond_m = D('M0 120Q120 104 260 114T540 106V176H0Z', '#DCEAF4') + D('M0 136Q180 126 360 134T540 128V176H0Z', '#F4F9FD')
fond_m += ''.join(sapin(x, y, s) for x, y, s in ((-40, 150, 0.8), (10, 146, 0.95), (60, 152, 0.75), (110, 150, 0.9), (165, 154, 0.7), (220, 152, 0.8), (290, 156, 0.68), (350, 152, 0.82), (400, 150, 0.95), (455, 154, 0.75), (505, 148, 0.9), (560, 152, 0.8), (600, 150, 0.85)))
fond_m += R(0, 156, 540, 20, '#F4F9FD')
S2 = Scene('b', fond=fond_m, sujet=avion_chasse(), x=300, y=62, s=0.9, haut=60, bas='#F4F9FD', entree='gauche', mystere='cache', vie='vole', ambiance='neige', eclat=(), cx=300, sol=150, ysol=740, z1=1.3)

# --- Le smile : une mosaïque de galets dégagée dans la terre, parmi les oliviers
def mosaique_galets():
    """Mosaïque de sol antique vue en légère perspective : cadre à méandres, fleur à quatre pétales et rinceaux au centre, petits galets, bord de terre, 240 de large, 62 de haut. Ancrage : sol (bord avant), milieu."""
    terre, cadre, fondm, galet = '#C9A46A', '#7A5A2E', '#F6EBD2', '#E2CFA6'
    b = D('M-130 0L-100 -62H100L130 0Z', terre)                     # fosse de fouille
    b += D('M-118 -4L-92 -56H92L118 -4Z', cadre)                    # bordure sombre
    b += D('M-110 -8L-86 -52H86L110 -8Z', fondm)                    # fond clair
    # méandre simplifié (créneaux) sur la bordure avant
    b += ''.join(L(f'M{x} -11V-17H{x+8}V-11', cadre, 2.2) for x in range(-100, 100, 16))
    b += ''.join(L(f'M{x*0.82:.1f} -45V-49H{(x+8)*0.82:.1f}V-45', cadre, 1.8) for x in range(-96, 96, 16))
    # rinceaux
    b += L('M-70 -30Q-50 -44 -30 -30T10 -30M-10 -30Q10 -16 30 -30T70 -30', '#8FA35A', 2.6)
    # fleur centrale
    b += ''.join(f'<ellipse cx="{dx}" cy="{-30+dy}" rx="{rx}" ry="{ry}" fill="#D9739F"/>' for dx, dy, rx, ry in ((0, -9, 7, 9), (0, 9, 7, 9), (-12, 0, 11, 6), (12, 0, 11, 6)))
    b += C(0, -30, 5, '#FFC93C')
    # quelques galets visibles
    b += ''.join(C(x, y, 1.6, galet) for x, y in ((-80, -22), (-60, -40), (-40, -18), (40, -20), (60, -40), (82, -24), (-20, -46), (24, -44)))
    # pinceau de fouille posé sur le bord
    b += G(R(-2, -22, 4, 22, '#B5651D', 2) + R(-4, -30, 8, 9, '#3D3400', 2), 122, -2, 1, 60)
    return b
fond_s = D('M0 132Q160 120 320 128T540 122V176H0Z', '#E3C77E') + D('M0 146Q200 140 540 144V176H0Z', '#D9B96A')
fond_s += B.placer(B.olivier(), 95, 140, 1.0) + B.placer(B.olivier(c="#8FA35A", c2="#A3B66C"), 490, 142, 0.85, miroir=True) + B.placer(B.cypres(), 530, 140, 0.8)
S3 = Scene('j', fond=fond_s, sujet=mosaique_galets(), x=300, y=170, s=1.3, haut=90, bas='#D9B96A', entree='grandit', mystere='ombre', vie='fixe', ambiance='poussiere', eclat=(), cx=300, sol=150, ysol=745, z1=1.3)

# === Correction après relecture (dessin France trop proche du 22/12, avion Monde lu comme une scène militaire, mosaïque superposée)

# France : gros plan sur la grande entrée cintrée, rideau de fer à moitié baissé, petite coupole au-dessus
def entree_magasin():
    """Grande entrée cintrée de grand magasin en gros plan : deux pilastres, arc de pierre, verrière en éventail allumée, rideau de fer à moitié baissé, lumière dorée dessous, deux vitrines sur les côtés, petite coupole au sommet, 300 de large, 168 de haut. Ancrage : sol, milieu."""
    pierre, pierre2, toit, vitre, nuit = '#F7DCE8', '#E9BFD2', '#5E2343', '#FFE7A3', '#3A0A22'
    b = R(-150, -128, 300, 128, pierre, 2) + R(-150, -128, 300, 8, pierre2)
    b += D('M-30 -128Q-30 -156 0 -160Q30 -156 30 -128Z', toit) + R(-3, -168, 6, 10, toit)
    # vitrines latérales
    b += R(-136, -96, 56, 84, '#FFD27A', 3) + R(80, -96, 56, 84, '#FFD27A', 3) + R(-136, -104, 56, 6, pierre2) + R(80, -104, 56, 6, pierre2)
    # pilastres
    b += R(-72, -120, 16, 120, pierre2) + R(56, -120, 16, 120, pierre2)
    # baie cintrée
    b += D('M-54 0V-70Q-54 -122 0 -122Q54 -122 54 -70V0Z', nuit)
    b += D('M-46 -70Q-46 -114 0 -114Q46 -114 46 -70Z', vitre) + ''.join(L(f'M0 -70L{46*math.cos(a):.1f} {-70-44*math.sin(a):.1f}', pierre2, 2) for a in (0.5, 1.05, 1.57, 2.09, 2.64))
    b += R(-46, -72, 92, 4, pierre2)
    # rideau de fer à moitié baissé, lumière dessous
    b += R(-46, -68, 92, 38, '#B8A3AF') + ''.join(L(f'M-45 {y}H45', '#8E7684', 1.4) for y in (-62, -55, -48, -41, -34)) + R(-46, -31, 92, 4, '#7A6472')
    b += R(-46, -27, 92, 27, '#FFD27A', 0, 'opacity=".85"')
    b += R(-150, -6, 300, 6, pierre2)
    return b
def entree_seule():
    """Grande entrée cintrée de grand magasin en gros plan, sans vitrines : pilastres, arc, verrière en éventail allumée, rideau de fer à moitié baissé, lumière dorée dessous, petite coupole au-dessus, 170 de large, 148 de haut. Ancrage : sol, milieu."""
    pierre, pierre2, toit, vitre, nuit = '#F7DCE8', '#E9BFD2', '#5E2343', '#FFE7A3', '#3A0A22'
    b = D('M-85 0V-80Q-85 -136 0 -136Q85 -136 85 -80V0Z', pierre) + R(-85, -6, 170, 6, pierre2)
    b += D('M-24 -134Q-24 -152 0 -154Q24 -152 24 -134Z', toit) + R(-2.5, -160, 5, 8, toit)
    b += R(-85, -84, 16, 84, pierre2) + R(69, -84, 16, 84, pierre2)
    b += D('M-62 0V-72Q-62 -124 0 -124Q62 -124 62 -72V0Z', nuit)
    b += D('M-54 -72Q-54 -116 0 -116Q54 -116 54 -72Z', vitre) + ''.join(L(f'M0 -72L{54*math.cos(a):.1f} {-72-44*math.sin(a):.1f}', pierre2, 2) for a in (0.5, 1.05, 1.57, 2.09, 2.64))
    b += R(-54, -74, 108, 4, pierre2)
    b += R(-54, -70, 108, 40, '#B8A3AF') + ''.join(L(f'M-53 {y}H53', '#8E7684', 1.4) for y in (-64, -57, -50, -43, -36)) + R(-54, -31, 108, 4, '#7A6472')
    b += R(-54, -27, 108, 27, '#FFD27A', 0, 'opacity=".85"')
    return b
import math
S1 = Scene('r', fond=fond_f.replace(reverbere(150), '').replace(reverbere(452), ''), sujet=entree_seule(), x=300, y=156, s=0.88, haut=162, bas=SOL_F, entree='grandit', mystere='ombre', vie='fixe', ambiance='neige', vif=ETOILES, fixe=ETOILES_FIXE, eclat=(), cx=300, sol=150, ysol=745, z1=1.3)

# Monde : une station radar sur une colline enneigée, quelques sapins, une fine traînée lointaine
def station_radar():
    """Station radar : dôme blanc sur une tour courte, petit bâtiment au pied, 120 de large, 120 de haut. Ancrage : sol, milieu."""
    b = R(-46, -26, 92, 26, '#DCE6EE', 2) + R(-46, -30, 92, 6, '#FFFFFF') + R(-30, -16, 14, 10, '#0B2E4A', 2) + R(10, -16, 22, 16, '#6C8396', 1)
    b += R(-27, -72, 54, 46, '#C7D5E0') + R(-27, -72, 54, 4, '#AFC1CF')
    b += D('M-40 -72Q-42 -118 0 -120Q42 -118 40 -72Z', '#FFFFFF') + D('M-40 -72Q-42 -118 0 -120Q-12 -110 -20 -72Z', '#EAF2F8')
    b += L('M-38 -86Q0 -80 38 -86M-30 -104Q0 -99 30 -104', '#D6E2EC', 1.6)
    return b
TRAINEE = L('M330 16L420 42', '#FFFFFF', 2, 'opacity=".55"')
fond_m2 = D('M0 122Q120 108 260 116T540 110V176H0Z', '#DCEAF4') + D('M120 150Q300 104 480 150Z', '#F4F9FD') + D('M0 140Q180 132 360 138T540 134V176H0Z', '#F4F9FD')
fond_m2 += ''.join(sapin(x, y, s) for x, y, s in ((40, 150, 0.85), (78, 154, 0.7), (470, 150, 0.9), (512, 154, 0.72), (560, 150, 0.8)))
fond_m2 += R(0, 158, 540, 18, '#F4F9FD')
TRAINEE_VIF = """(()=>{const p=cl(t/T1),o=0.65*(1-cl((t-T1)/0.8));return o<=0?'':`<path d="M-60 26L${(-60+p*700).toFixed(1)} ${(26+p*34).toFixed(1)}" stroke="#FFFFFF" stroke-width="2.4" stroke-linecap="round" fill="none" opacity="${o.toFixed(2)}"/>`})()"""
S2 = Scene('b', fond=fond_m2, sujet=station_radar(), x=300, y=132, s=0.95, haut=125, bas='#F4F9FD', entree='grandit', mystere='visible', vie='fixe', ambiance='neige', vif=TRAINEE_VIF, eclat=(), cx=300, sol=132, ysol=740, z1=1.3)

# Le smile : la moitié de la mosaïque encore sous la terre, fleur plus petite, sans pinceau
def mosaique_moitie():
    """Mosaïque de sol antique à moitié dégagée : cadre à méandres, rinceaux, fleur à quatre pétales, la moitié droite encore sous un tas de terre, 260 de large, 70 de haut. Ancrage : sol (bord avant), milieu."""
    terre, terre2, cadre, fondm, galet = '#C9A46A', '#B88F55', '#7A5A2E', '#F6EBD2', '#E2CFA6'
    b = D('M-130 0L-100 -62H100L130 0Z', terre)
    b += D('M-118 -4L-92 -56H92L118 -4Z', cadre) + D('M-110 -8L-86 -52H86L110 -8Z', fondm)
    b += ''.join(L(f'M{x} -11V-16H{x+8}V-11', cadre, 2.2) for x in range(-100, 100, 16))
    b += ''.join(L(f'M{x*0.82:.1f} -46V-49H{(x+8)*0.82:.1f}V-46', cadre, 1.8) for x in range(-96, 96, 16))
    b += L('M-76 -30Q-60 -40 -44 -30T-12 -30', '#8FA35A', 2.4)
    b += ''.join(f'<ellipse cx="{-30+dx}" cy="{-32+dy}" rx="{rx}" ry="{ry}" fill="#D9739F"/>' for dx, dy, rx, ry in ((0, -6, 5, 6.5), (0, 6, 5, 6.5), (-9, 0, 8, 4.5), (9, 0, 8, 4.5)))
    b += C(-30, -32, 3.6, '#FFC93C')
    b += ''.join(C(x, y, 1.6, galet) for x, y in ((-80, -22), (-62, -42), (-48, -20), (-6, -22), (-14, -44)))
    # la terre recouvre encore la moitié droite
    b += D('M10 -54Q46 -60 98 -56Q122 -32 132 0H4Q-2 -28 10 -54Z', terre2) + D('M20 -53Q52 -58 90 -55Q66 -50 40 -50Z', '#D4B27A')
    b += ''.join(C(x, y, r, '#A67E46') for x, y, r in ((40, -30, 3), (78, -20, 2.5), (96, -42, 2.2), (60, -44, 2)))
    return b
PAPILLON = """(()=>{const x=((t*42)%760)-110,y=52+12*Math.sin(t*2.6),a=(0.35+0.65*Math.abs(Math.sin(t*11))).toFixed(2);return `<g transform="translate(${x.toFixed(1)} ${y.toFixed(1)})"><ellipse cx="-5" cy="0" rx="6" ry="${(7*a).toFixed(1)}" fill="#D9739F"/><ellipse cx="5" cy="0" rx="6" ry="${(7*a).toFixed(1)}" fill="#D9739F"/><rect x="-1.2" y="-5" width="2.4" height="10" rx="1.2" fill="#3D3400"/></g>`})()"""
S3 = Scene('j', fond=fond_s, sujet=mosaique_moitie(), x=300, y=170, s=1.3, haut=95, bas='#D9B96A', entree='grandit', mystere='ombre', vie='fixe', ambiance='poussiere', vif=PAPILLON, eclat=(), cx=300, sol=150, ysol=745, z1=1.3)

# === Vidéos v2 (Simon, 26/12 vers 11 h : « faire un tout petit peu mieux sur les vidéos »). Les slides gardent S1 à S3 ;
# seules les scènes des vidéos changent : le rideau de fer descend pendant la vidéo, le radar tourne, le papillon passe dès l'ouverture.

def entree_cadre():
    """Comme entree_seule, mais le bas de la baie est vide (trou) : le rideau et la lumière sont dessinés dans `vif`, pour bouger."""
    pierre, pierre2, toit, vitre, nuit = '#F7DCE8', '#E9BFD2', '#5E2343', '#FFE7A3', '#3A0A22'
    b = '<path d="M-85 0V-80Q-85 -136 0 -136Q85 -136 85 -80V0Z M-62 0V-72H62V0Z" fill="%s" fill-rule="evenodd"/>' % pierre
    b += R(-85, -6, 23, 6, pierre2) + R(62, -6, 23, 6, pierre2)
    b += D('M-24 -134Q-24 -152 0 -154Q24 -152 24 -134Z', toit) + R(-2.5, -160, 5, 8, toit)
    b += R(-85, -84, 16, 84, pierre2) + R(69, -84, 16, 84, pierre2)
    b += D('M-62 -72Q-62 -124 0 -124Q62 -124 62 -72Z', nuit)
    b += D('M-54 -72Q-54 -116 0 -116Q54 -116 54 -72Z', vitre) + ''.join(L(f'M0.0 -72L{54*math.cos(a):.1f} {-72-44*math.sin(a):.1f}', pierre2, 2) for a in (0.5, 1.05, 1.57, 2.09, 2.64))
    b += R(-54, -74, 108, 4, pierre2)
    return b
# intérieur de la baie (repère du dessin : sujet posé en 300, 156, échelle 0,88) : le rideau part à moitié baissé et descend jusqu'à presque fermer
RIDEAU = """(()=>{const S=0.88,Y=(v)=>(156+v*S).toFixed(1),o=1;
const yb=-40+28*eio(cl(t/T3)),c=r?['#3A0A22','#FFD27A','#B8A3AF','#8E7684','#7A6472']:['#5E2343','#B25C86','#9E6A88','#7E4E6A','#6E4460'];
let s=`<g opacity="${o.toFixed(2)}"><rect x="245.4" y="${Y(-72)}" width="109.2" height="${(72*S).toFixed(1)}" fill="${c[0]}"/>`;
s+=`<rect x="252.5" y="${Y(yb)}" width="95" height="${(-yb*S).toFixed(1)}" fill="${c[1]}" opacity=".9"/>`;
s+=`<rect x="252.5" y="${Y(-70)}" width="95" height="${((yb+70)*S).toFixed(1)}" fill="${c[2]}"/>`;
for(let k=-64;k<yb-2;k+=7) s+=`<path d="M253.4 ${Y(k)}H346.6" stroke="${c[3]}" stroke-width="1.3"/>`;
s+=`<rect x="252.5" y="${Y(yb-4)}" width="95" height="${(4*S).toFixed(1)}" fill="${c[4]}"/></g>`;return s;})()"""
V1 = Scene('r', fond=fond_f.replace(reverbere(150), '').replace(reverbere(452), ''), sujet=entree_cadre(), x=300, y=156, s=0.88, haut=162, bas=SOL_F, entree='grandit', mystere='ombre', vie='fixe', ambiance='neige', vif=ETOILES + "+" + RIDEAU, eclat=(), cx=300, sol=150, ysol=745, z1=1.3)

# Monde : une antenne radar qui tourne à côté du dôme, et un feu qui clignote au sommet
RADAR_VIF = TRAINEE_VIF + """+(()=>{const w=(1.5+15*Math.abs(Math.cos(t*1.8))).toFixed(1),f=(t%1.2)<0.5?1:0.25;
return `<path d="M392 140V104" stroke="#6C8396" stroke-width="3" stroke-linecap="round"/><ellipse cx="392" cy="100" rx="${w}" ry="7" fill="#DCE6EE" stroke="#6C8396" stroke-width="1.6"/>`
+`<path d="M300 20V9" stroke="#6C8396" stroke-width="1.6"/><circle cx="300" cy="8" r="2.6" fill="#E5484D" opacity="${f}"/>`;})()"""
V2 = Scene('b', fond=fond_m2, sujet=station_radar(), x=300, y=132, s=0.95, haut=125, bas='#F4F9FD', entree='grandit', mystere='visible', vie='fixe', ambiance='neige', vif=RADAR_VIF, eclat=(), cx=300, sol=132, ysol=740, z1=1.3)

# Le smile : le papillon traverse l'écran dès l'ouverture
PAPILLON2 = PAPILLON.replace('((t*42)%760)-110', '((t*36+230)%760)-110')
V3 = Scene('j', fond=fond_s, sujet=mosaique_moitie(), x=300, y=170, s=1.3, haut=95, bas='#D9B96A', entree='grandit', mystere='ombre', vie='fixe', ambiance='poussiere', vif=PAPILLON2, eclat=(), cx=300, sol=150, ysol=745, z1=1.3)

SCENES = [V1, V2, V3]
def f1(n): return S1.image(n)
def f2(n): return S2.image(n)
def f3(n): return S3.image(n)
