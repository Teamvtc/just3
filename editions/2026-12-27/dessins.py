"""Édition du 27/12/2026 : Alpine (une voiture électrique de sport garée le soir sous un réverbère, feux de détresse qui clignotent), Ebola (une tente médicale blanche dans les collines vertes, sous la pluie, la toile de l'entrée qui bat), smile (une part de pizza sur une assiette, qui fume, puis croquée)."""
from dessins import *
from scenes import Scene
import banque as B

ETOILES = """[[200,22],[250,52],[420,30],[470,60],[520,18],[140,110],[560,90],[-30,60],[30,120]].map(([x,y],i)=>`<circle cx="${x}" cy="${y}" r="2.2" fill="#FFE9F2" opacity="${(0.35+0.45*Math.abs(Math.sin(t*1.6+i*1.3))).toFixed(2)}"/>`).join('')"""
ETOILES_FIXE = ''.join(C(x, y, 2.2, '#FFE9F2', 'opacity=".6"') for x, y in ((200, 22), (250, 52), (420, 30), (470, 60), (520, 18), (140, 110), (560, 90), (-30, 60), (30, 120)))

# --- France : une voiture électrique de sport garée le soir, feux de détresse allumés
def voiture_sport():
    """Voiture de sport électrique, basse, profil fastback, sans marque, nez à droite, feux orange aux deux bouts, 214 de large, 68 de haut. Ancrage : sol sous les roues, milieu."""
    caisse, caisse2, vitre, pneu, jante = '#F7DCE8', '#E9BFD2', '#3A0A22', '#2A0718', '#B8A3AF'
    b = D('M-104 -16Q-106 -32 -88 -36L-60 -42Q-30 -60 4 -61Q38 -61 66 -44L94 -38Q108 -34 106 -16Z', caisse)
    b += D('M-50 -42Q-28 -54 0 -55V-42Z', vitre) + D('M8 -55Q36 -54 56 -42H8Z', vitre)
    b += R(-106, -24, 212, 10, caisse2, 5) + L('M-30 -30H40', caisse2, 1.6)
    b += R(-106, -34, 8, 6, '#FFB347', 2) + R(98, -34, 8, 6, '#FFB347', 2) + R(92, -38, 10, 4, '#FFF4D6', 2)
    b += ''.join(C(x, -14, 17, pneu) + C(x, -14, 8, jante) + C(x, -14, 2.5, pneu) for x in (-62, 64))
    return b
SOL_F = '#6A2A4A'
fond_f = D('M0 140Q150 134 300 138T540 136V176H0Z', '#9E4570') + R(0, 150, 540, 26, SOL_F) + R(0, 150, 540, 3, '#B25C86')
fond_f += B.placer(B.lampadaire(q=P['r']), 476, 151, 1.15)
# feux de détresse : un halo orange qui clignote derrière les deux feux (voiture posée en 300, 151, échelle 0,95)
DETRESSE = """(()=>{const on=Math.sin(t*Math.PI*2*1.4)>0?1:0;if(!on)return '';return [[193,119],[407,119]].map(([x,y])=>`<circle cx="${x}" cy="${y}" r="22" fill="#FFB347" opacity=".35"/><circle cx="${x}" cy="${y}" r="12" fill="#FFB347" opacity=".7"/><circle cx="${x}" cy="${y}" r="6" fill="#FFF1C9"/>`).join('')})()"""
DETRESSE_FIXE = ''.join(C(x, y, 10, '#FFB347', 'opacity=".4"') + C(x, y, 5.5, '#FFC970', 'opacity=".8"') for x, y in ((193, 119), (407, 119)))
S1 = Scene('r', fond=fond_f, sujet=voiture_sport(), x=300, y=151, s=1.05, haut=75, bas=SOL_F, entree='grandit', mystere='ombre', vie='fixe',
           vif=ETOILES + '+' + DETRESSE, fixe=ETOILES_FIXE + DETRESSE_FIXE, eclat=(), cx=300, sol=150, ysol=745, z1=1.3)

# --- Monde : une tente médicale blanche dans les collines vertes, sous la pluie
def tente_medicale():
    """Grande tente blanche de centre de soins, toit à deux pans, piquets et cordes, entrée cintrée ouverte (trou), petite tente derrière à gauche, 250 de large, 92 de haut. Ancrage : sol, milieu."""
    toile, ombre, corde = '#FFFFFF', '#DCE6EE', '#8FA3B3'
    b = D('M-140 0V-26L-122 -48H-86L-68 -26V0Z', ombre) + D('M-140 -26L-122 -48H-86L-68 -26Z', '#C7D5E0')     # petite tente derrière
    corps = 'M-80 0V-48L-52 -86H52L80 -48V0Z M-20 0V-34Q-20 -50 0 -50Q20 -50 20 -34V0Z'
    b += D(corps, toile, 'fill-rule="evenodd"')
    b += D('M-80 -48L-52 -86H52L80 -48Z', ombre) + L('M-52 -86H52', '#C7D5E0', 2)
    b += L('M-80 -48H80', '#C7D5E0', 1.6) + L('M-94 0L-80 -48M94 0L80 -48', corde, 1.4)
    b += ''.join(R(x, -40, 18, 10, '#C7D5E0', 2) for x in (-62, 44))
    return b
def palmier_m(x, y, s, c='#2F6B4F'):
    return G(L('M0.0 0Q4 -26 0.0 -50', c, 4) + ''.join(L(f'M0.0 -50Q{dx * .5} {-62 + abs(dy) * .1} {dx} {dy - 50}', c, 4.2) for dx, dy in ((-20, 4), (20, 4), (-15, -9), (15, -9), (-9, 10), (9, 10))), x, y, s)
fond_m = D('M0 118Q130 96 270 112T540 100V176H0Z', '#9CCB8C') + D('M0 136Q180 122 360 132T540 126V176H0Z', '#7DB66E') + R(0, 150, 540, 26, '#6AA55C')
fond_m += palmier_m(70, 150, 1.0) + palmier_m(110, 152, 0.8) + palmier_m(490, 150, 0.95) + palmier_m(540, 152, 0.75)
# l'entrée : intérieur sombre et toile qui bat (tente posée en 300, 152, échelle 0,9)
TOILE = """(()=>{const a=(0.5+0.5*Math.sin(t*2.2)).toFixed(3);const w=(6+12*a).toFixed(1);return `<g transform="translate(300 152) scale(0.9)"><path d="M-20 0V-34Q-20 -50 0 -50Q20 -50 20 -34V0Z" fill="#0B2E4A"/><path d="M20 0V-34Q20 -46 ${(20-w*0.3).toFixed(1)} -48L${(20-w).toFixed(1)} 0Z" fill="#EAF2F8"/></g>`})()"""
TOILE_FIXE = G(D('M-20 0V-34Q-20 -50 0 -50Q20 -50 20 -34V0Z', '#0B2E4A') + D('M20 0V-34Q20 -46 16 -48L8 0Z', '#EAF2F8'), 300, 152, 0.9)
S2 = Scene('b', fond=fond_m, sujet=tente_medicale(), x=300, y=152, s=0.9, haut=95, bas='#6AA55C', entree='grandit', mystere='visible', vie='fixe', ambiance='pluie',
           vif=TOILE, fixe=TOILE_FIXE, eclat=(), cx=300, sol=150, ysol=740, z1=1.3)

# --- Le smile : une part de pizza sur une assiette, qui fume ; croquée à la révélation
def assiette_pizza(croquee=False):
    """Part de pizza (fromage, rondelles de tomate, basilic, croûte dorée) posée sur une assiette blanche vue de trois quarts, pointe à gauche ; croquee=True : une bouchée en moins à la pointe. 230 de large, 50 de haut. Ancrage : sol (dessous de l'assiette), milieu."""
    blanc, bord = '#FFFFFF', '#EFE6C8'
    b = '<ellipse cx="0" cy="-16" rx="112" ry="20" fill="#E3D49A"/>' + f'<ellipse cx="0" cy="-20" rx="112" ry="20" fill="{blanc}"/>' + f'<ellipse cx="0" cy="-20" rx="80" ry="12" fill="{bord}"/>'
    b += D('M-40 -31.1L66 -46Q78 -30 66 -12L-40 -25.3Q-33 -26.6 -40 -28.2Q-33 -29.8 -40 -31.1Z' if croquee else 'M-62 -28L66 -46Q78 -30 66 -12Z', '#FFD36B')
    b += D('M62 -48Q86 -30 62 -9Q72 -29 62 -48Z', '#C98A4B') + D('M62 -48Q80 -30 64 -11Q68 -30 62 -48Z', '#E0A45E')
    b += ''.join(f'<ellipse cx="{x}" cy="{y}" rx="7" ry="4.5" fill="#E2364C"/>' for x, y in ((-22, -30), (10, -34), (32, -22), (46, -38)))
    b += ''.join(f'<ellipse cx="{x}" cy="{y}" rx="4" ry="2.2" fill="#5E9E3A" transform="rotate(-20 {x} {y})"/>' for x, y in ((-2, -26), (24, -40), (52, -26)))
    return b
fond_s = D('M0 120Q160 112 320 118T540 114V176H0Z', '#FFE9A6') + R(0, 140, 540, 36, '#E8A85C') + R(0, 140, 540, 4, '#F2C07F')
fond_s += ''.join(L(f'M{x} 152L{x+30} 176', '#D6924A', 2, 'opacity=".5"') for x in (20, 140, 380, 500))
# la vapeur qui monte au-dessus de la part (assiette posée en 300, 156, échelle 1)
VAPEUR = """[0,1,2].map(i=>{const p=((t*0.45+i/3)%1),y=104-44*p,o=(0.75*Math.sin(Math.PI*p)).toFixed(2),x=278+i*20;return `<path d="M${x} ${y.toFixed(1)}q-7 -8 0 -16t0 -16" fill="none" stroke="#FFFFFF" stroke-width="3.2" stroke-linecap="round" opacity="${o}"/>`}).join('')"""
VAPEUR_FIXE = ''.join(L(f'M{x} {y}q-7 -8 0 -16t0 -16', '#FFFFFF', 3.2, 'opacity=".6"') for x, y in ((278, 92), (298, 84), (318, 96)))
S3 = Scene('j', fond=fond_s, sujet=assiette_pizza(), sujet2=assiette_pizza(True), x=300, y=158, s=1.25, haut=70, bas='#E8A85C', entree='grandit', mystere='visible', vie='fixe',
           vif=VAPEUR, fixe=VAPEUR_FIXE, eclat=(), cx=300, sol=150, ysol=745, z1=1.3)

SCENES = [S1, S2, S3]
def f1(n): return S1.image(n)
def f2(n): return S2.image(n)
def f3(n): return S3.image(n)

# === Correction après relecture (Monde : on lisait une maison blanche, trop proche des 25 et 26/12)
def tente_tunnel():
    """Tente de soins en tunnel, vue de face : grande arche blanche à arceaux, entrée cintrée ouverte (trou), deux piquets, 200 de large, 96 de haut. Ancrage : sol, milieu."""
    toile, ombre, arc = '#FFFFFF', '#E3ECF3', '#C7D5E0'
    b = D('M-104 0Q-104 -60 -60 -84Q0 -110 60 -84Q104 -60 104 0Z', ombre)
    corps = 'M-92 0Q-92 -56 -52 -78Q0 -100 52 -78Q92 -56 92 0Z M-22 0V-36Q-22 -54 0 -54Q22 -54 22 -36V0Z'
    b += D(corps, toile, 'fill-rule="evenodd"')
    b += L('M-62 -2Q-62 -50 -30 -70M62 -2Q62 -50 30 -70', arc, 2.2) + L('M-36 -86Q0 -98 36 -86', arc, 2.2)
    b += L('M-112 0L-98 -20M112 0L98 -20', '#8FA3B3', 1.6)
    return b
fond_m3 = D('M0 118Q130 96 270 112T540 100V176H0Z', '#9CCB8C') + D('M0 136Q180 122 360 132T540 126V176H0Z', '#7DB66E') + R(0, 150, 540, 26, '#6AA55C')
fond_m3 += palmier_m(80, 150, 0.95) + palmier_m(118, 152, 0.75)
TOILE2 = TOILE.replace('translate(300 152) scale(0.9)', 'translate(300 152) scale(0.95)').replace('M-20 0V-34Q-20 -50 0 -50Q20 -50 20 -34V0Z', 'M-22 0V-36Q-22 -54 0 -54Q22 -54 22 -36V0Z').replace('M20 0V-34Q20 -46', 'M22 0V-36Q22 -50').replace('(20-w*0.3)', '(22-w*0.3)').replace(' -48L', ' -52L').replace('(20-w)', '(22-w)')
TOILE2_FIXE = G(D('M-22 0V-36Q-22 -54 0 -54Q22 -54 22 -36V0Z', '#0B2E4A') + D('M22 0V-36Q22 -50 18 -52L10 0Z', '#EAF2F8'), 300, 152, 0.95)
S2 = Scene('b', fond=fond_m3, sujet=tente_tunnel(), x=300, y=152, s=0.95, haut=105, bas='#6AA55C', entree='grandit', mystere='visible', vie='fixe', ambiance='pluie',
           vif=TOILE2, fixe=TOILE2_FIXE, eclat=(), cx=300, sol=150, ysol=740, z1=1.3)
SCENES = [S1, S2, S3]
def f2(n): return S2.image(n)

# Tente vue de trois quarts (pignon triangulaire devant, pan du toit sur le côté) : se lit comme une tente, pas comme une maison
def tente_toile():
    """Grande tente de toile vue de trois quarts : pignon triangulaire blanc avec une entrée ouverte (trou), long pan de toit sur le côté, cordes et piquets, 260 de large, 84 de haut. Ancrage : sol, milieu."""
    toile, pan, pan2, corde = '#FFFFFF', '#E3ECF3', '#C7D5E0', '#8FA3B3'
    b = D('M-62 -82L84 -82L118 0L-12 0Z', pan) + L('M-62 -82H84', pan2, 2.4) + L('M-2 -82L30 0M40 -82L74 0', pan2, 1.6)
    b += D('M-112 0L-62 -82L-12 0Z M-48 0L-62 -38L-76 0Z', toile, 'fill-rule="evenodd"')
    b += L('M-62 -82L-134 0M84 -82L140 0', corde, 1.4) + L('M-136 0V-6M142 0V-6', corde, 2.4)
    return b
TOILE3 = """(()=>{const a=0.5+0.5*Math.sin(t*3.4);const x=(-74+26*a).toFixed(1);return `<g transform="translate(300 152)"><path d="M-48 0L-62 -38L-76 0Z" fill="#0B2E4A"/><path d="M-62 -38L-48 0L${x} 0Z" fill="#EAF2F8"/></g>`})()"""
TOILE3_FIXE = G(D('M-48 0L-62 -38L-76 0Z', '#0B2E4A') + D('M-62 -38L-48 0L-56 0Z', '#EAF2F8'), 300, 152, 1)
S2 = Scene('b', fond=fond_m3, sujet=tente_toile(), x=300, y=152, s=1.0, haut=90, bas='#6AA55C', entree='grandit', mystere='visible', vie='fixe', ambiance='pluie',
           vif=TOILE3, fixe=TOILE3_FIXE, eclat=(), cx=300, sol=150, ysol=740, z1=1.3)
SCENES = [S1, S2, S3]
def f2(n): return S2.image(n)

# === Vidéo du smile, v2 (Simon, 27/12, 11 h 40 : « la pizza c'est un peu nul et en plus elle est mal faite »)
# Un coquillage Saint-Jacques sur le sable, entrouvert, qui s'ouvre grand à la révélation sur une perle. Les slides gardent leur dessin.
def coquille_bas():
    """Valve inférieure d'une coquille Saint-Jacques vue de face (le bol), côtes en éventail, 170 de large, 30 de haut. Ancrage : sol, milieu (la charnière est en 0, -6)."""
    c, c2, c3 = '#F6B8CF', '#E792B3', '#FFE3EE'
    b = D('M-84 -8Q-72 22 0 24Q72 22 84 -8Q42 2 0 2Q-42 2 -84 -8Z', c)
    b += ''.join(L(f'M{x*0.9:.1f} 2Q{x:.1f} 14 {x*0.86:.1f} 22', c2, 1.8) for x in (-60, -36, -12, 12, 36, 60))
    b += L('M-84 -8Q-42 2 0 2Q42 2 84 -8', c3, 2.4)
    return b
OUVRE = """(()=>{const ouv=t<T1?0.16+0.08*cl(t/T1)+0.03*Math.sin(t*9):(0.24+0.76*eb((t-T1)/0.5))*(1+0.025*Math.sin(t*2.2));const o=Math.max(0.05,ouv);
const cotes=[-62,-40,-20,0,20,40,62].map(a=>{const r=a*Math.PI/180;return `<path d="M0 -6L${(86*Math.sin(r)).toFixed(1)} ${(-6-82*Math.cos(r)).toFixed(1)}" stroke="#E792B3" stroke-width="2" fill="none" stroke-linecap="round"/>`}).join('');
const bord=[...Array(9)].map((_,i)=>{const a=(-70+i*17.5)*Math.PI/180;return `<circle cx="${(84*Math.sin(a)).toFixed(1)}" cy="${(-6-80*Math.cos(a)).toFixed(1)}" r="8.5" fill="#F6B8CF"/>`}).join('');
const pr=cl((ouv-0.3)/0.5),lu=t<T1?0:Math.max(0,1-(t-T1)/0.9);
const perle=pr<=0?'':`<circle cx="0" cy="-17" r="${(30*pr).toFixed(1)}" fill="#FFF6C9" opacity="${(0.35+0.25*Math.sin(t*3)).toFixed(2)}"/><circle cx="0" cy="-17" r="${(12*pr).toFixed(1)}" fill="#FFFFFF"/><circle cx="-4" cy="-21" r="${(3.4*pr).toFixed(1)}" fill="#FFF6C9"/>`;
const eclat=lu<=0?'':[0,1,2,3,4,5].map(i=>{const a=i*1.05+0.4,d=24+40*(1-lu);return `<circle cx="${(d*Math.cos(a)).toFixed(1)}" cy="${(-17-d*Math.sin(a)).toFixed(1)}" r="${(3*lu).toFixed(1)}" fill="#FFFFFF"/>`}).join('');
return `<g transform="translate(300 152) scale(1.35)"><g transform="translate(0 -6) scale(1 ${o.toFixed(3)}) translate(0 6)"><path d="M-84 -6Q-84 -60 -40 -80Q0 -94 40 -80Q84 -60 84 -6Z" fill="#F6B8CF"/>${bord}<path d="M-84 -6Q-84 -60 -40 -80Q0 -94 40 -80Q84 -60 84 -6Z" fill="#F6B8CF"/>${cotes}<path d="M-18 -6L-12 -18H12L18 -6Z" fill="#E792B3"/></g>${perle}${eclat}</g>`})()"""
VAGUES = """[0,1,2].map(i=>{const x=((t*18+i*230)%760)-110;return `<path d="M${x.toFixed(1)} ${124+i*4}q12 -5 24 0t24 0" stroke="#FFFFFF" stroke-width="2.4" fill="none" stroke-linecap="round" opacity=".7"/>`}).join('')"""
def etoile_mer(x, y, s, c='#F29A5B'):
    return G(D('M0.0 -12L3.5 -4L12 -3.7L5.6 2L7.4 10L0.0 5.8L-7.4 10L-5.6 2L-12 -3.7L-3.5 -4Z', c) + C(0, 0, 1.6, '#F7C08F'), x, y, s)
fond_p = R(0, 108, 540, 26, '#8FD3E8') + R(0, 108, 540, 3, '#B9E6F2') + D('M0 132Q140 126 300 130T540 128V176H0Z', '#F2D492') + R(0, 150, 540, 26, '#EBC77C')
fond_p += etoile_mer(458, 160, 1.1) + ''.join(C(x, y, r, '#DDB46A') for x, y, r in ((150, 162, 3), (170, 158, 2), (420, 166, 2.4)))
V3 = Scene('j', fond=fond_p, sujet=coquille_bas(), x=300, y=152, s=1.35, haut=45, bas='#EBC77C', entree='grandit', mystere='visible', vie='fixe',
           vif=VAGUES + '+' + OUVRE, eclat=(), cx=300, sol=150, ysol=745, z1=1.3)
SCENES = [S1, S2, V3]

# === Vidéo du smile, v3 (Simon, 27/12, vers 12 h : « aucun rapport le coquillage... remet une pizza, mais mieux faite »)
# Une pizza entière sur sa planche, sur une nappe à carreaux ; une part se soulève avec des fils de fromage, puis une bouchée y est prise.
import math as _m
PCX, PCY, PRX, PRY = 300, 132, 118, 34          # centre et rayons de la pizza (repère du bandeau)
A0, A1 = 12, 72                                  # la part manquante : de 20° à 62° (devant, à droite)
def _pt(a, k=1.0):
    r = _m.radians(a); return (PCX + PRX * k * _m.cos(r), PCY + PRY * k * _m.sin(r))
def _arc(k, a0, a1, n=8):
    return ' '.join(f'L{_pt(a0 + (a1 - a0) * i / n, k)[0]:.1f} {_pt(a0 + (a1 - a0) * i / n, k)[1]:.1f}' for i in range(n + 1))
def pizza_entiere():
    """Pizza vue de trois quarts sur une planche ronde, part manquante devant à droite (la planche se voit dans le trou) : croûte dorée, fromage, rondelles de tomate, basilic. Repère du bandeau (absolu)."""
    b = f'<ellipse cx="{PCX}" cy="{PCY + 8}" rx="{PRX + 20}" ry="{PRY + 9}" fill="#9C6232"/><ellipse cx="{PCX}" cy="{PCY + 4}" rx="{PRX + 20}" ry="{PRY + 9}" fill="#C98A4B"/>'
    b += R(PCX - PRX - 74, PCY - 1, 60, 12, '#C98A4B', 6)                          # manche de la planche
    b += f'<ellipse cx="{PCX}" cy="{PCY + 3}" rx="{PRX}" ry="{PRY}" fill="#B9773A"/><ellipse cx="{PCX}" cy="{PCY}" rx="{PRX}" ry="{PRY}" fill="#E7A457"/>'
    b += f'<ellipse cx="{PCX}" cy="{PCY - 1}" rx="{PRX - 13}" ry="{PRY - 6}" fill="#E8553E"/><ellipse cx="{PCX}" cy="{PCY - 1}" rx="{PRX - 17}" ry="{PRY - 8}" fill="#FFD36B"/>'
    b += ''.join(f'<ellipse cx="{x}" cy="{y}" rx="11" ry="4.2" fill="#D93A3A"/><ellipse cx="{x - 2}" cy="{y - 1}" rx="4" ry="1.4" fill="#F07A6A"/>' for x, y in ((232, 126), (270, 116), (318, 112), (350, 124), (250, 142), (196, 134)))
    b += ''.join(f'<ellipse cx="{x}" cy="{y}" rx="6" ry="2.6" fill="#4E9A3A" transform="rotate({r} {x} {y})"/>' for x, y, r in ((292, 124, -20), (226, 116, 25), (338, 108, 10), (212, 140, -30)))
    # la part manquante : on voit la planche
    b += D(f'M{PCX} {PCY} ' + _arc(1.0, A0, A1)[1:] + 'Z', '#C98A4B') + L(f'M{PCX} {PCY} ' + _arc(1.0, A0, A1)[1:] + 'Z', '#B9773A', 1.4)
    return b
def nappe():
    """Nappe à carreaux rouges et blancs vue en légère perspective, du bas du bandeau jusqu'à y = 122."""
    b = R(0, 122, 540, 54, '#FFF4EC')
    for j, (y0, y1) in enumerate(((122, 134), (134, 149), (149, 176))):
        for i in range(-3, 15):
            if (i + j) % 2 == 0:
                x0 = 300 + (i * 50 - 300) * (1 + j * 0.18); x1 = 300 + ((i + 1) * 50 - 300) * (1 + j * 0.18)
                b += f'<rect x="{x0:.1f}" y="{y0}" width="{x1 - x0:.1f}" height="{y1 - y0}" fill="#F08A8A" opacity=".85"/>'
    return b
# la part, ses fils de fromage et la bouchée (dessinés dans vif, au-dessus de la pizza du décor)
PART = """(()=>{const c=(a,k)=>{const r=a*Math.PI/180;return [300+118*k*Math.cos(r),132+34*k*Math.sin(r)]};
const lev=t<T1?eo(t/T1)*0.75:0.75+0.25*eb((t-T1)/0.5), dx=22*lev, dy=-52*lev+2.5*Math.sin(t*2.4)*(t>T1?1:0.4), mord=t>T1+2.6;
const P=(a,k)=>{const p=c(a,k);return [p[0]+dx,p[1]+dy]};
const arc=(k,a0,a1)=>[...Array(9)].map((_,i)=>P(a0+(a1-a0)*i/8,k)).map(p=>`L${p[0].toFixed(1)} ${p[1].toFixed(1)}`).join('');
const tip=mord?[P(12,0.30),P(72,0.30)]:null;
let pain=mord?`M${P(12,0.34)[0].toFixed(1)} ${P(12,0.34)[1].toFixed(1)}`+arc(1,12,72).replace(/^L/,'L')+`L${P(72,0.34)[0].toFixed(1)} ${P(72,0.34)[1].toFixed(1)}Q${P(57,0.46)[0].toFixed(1)} ${P(57,0.46)[1].toFixed(1)} ${P(42,0.33)[0].toFixed(1)} ${P(42,0.33)[1].toFixed(1)}Q${P(27,0.46)[0].toFixed(1)} ${P(27,0.46)[1].toFixed(1)} ${P(12,0.34)[0].toFixed(1)} ${P(12,0.34)[1].toFixed(1)}Z`
 :`M${(300+dx).toFixed(1)} ${(132+dy).toFixed(1)}`+arc(1,12,72)+'Z';
const fils=t>T1+1.4?'':[[12,0.45],[12,0.75],[72,0.5],[72,0.8],[42,0.95]].map(([a,k],i)=>{const q=c(a,k),p=P(a,k),e=(3.2*(1-0.55*lev)*(t>T1+0.9?Math.max(0,1-(t-T1-0.9)/0.5):1)).toFixed(2);return e<=0?'':`<path d="M${q[0].toFixed(1)} ${q[1].toFixed(1)}Q${((q[0]+p[0])/2+3).toFixed(1)} ${((q[1]+p[1])/2+6).toFixed(1)} ${p[0].toFixed(1)} ${p[1].toFixed(1)}" stroke="#FFE08A" stroke-width="${e}" fill="none" stroke-linecap="round"/>`}).join('');
const ombre=`<ellipse cx="${(c(42,0.6)[0]+dx*0.3).toFixed(1)}" cy="${(c(42,0.6)[1]+3).toFixed(1)}" rx="${(34-10*lev).toFixed(1)}" ry="6" fill="#7A4A22" opacity="${(0.25*lev).toFixed(2)}"/>`;
const croute=`<path d="M${P(12,0.89)[0].toFixed(1)} ${P(12,0.89)[1].toFixed(1)}`+arc(1,12,72)+[...Array(9)].map((_,i)=>P(72-(60)*i/8,0.89)).map(p=>`L${p[0].toFixed(1)} ${p[1].toFixed(1)}`).join('')+`Z" fill="#E7A457"/>`;
const garn=[[30,0.62],[56,0.7]].map(([a,k])=>{const p=P(a,k);return `<ellipse cx="${p[0].toFixed(1)}" cy="${p[1].toFixed(1)}" rx="8" ry="3.4" fill="#D93A3A"/>`}).join('')+(()=>{const p=P(44,0.48);return `<ellipse cx="${p[0].toFixed(1)}" cy="${p[1].toFixed(1)}" rx="5" ry="2.2" fill="#4E9A3A"/>`})();
const vap=[0,1,2].map(i=>{const u=((t*0.5+i/3)%1),x=262+i*22,y=104-40*u;return `<path d="M${x} ${y.toFixed(1)}q-6 -7 0 -14t0 -14" stroke="#FFFFFF" stroke-width="3" fill="none" stroke-linecap="round" opacity="${(0.7*Math.sin(Math.PI*u)).toFixed(2)}"/>`}).join('');
return ombre+fils+`<path d="${pain}" transform="translate(0 5)" fill="#C98A4B"/><path d="${pain}" fill="#FFD36B" stroke="#E8553E" stroke-width="1.6" stroke-linejoin="round"/>`+croute+garn+vap})()"""
TABLE = R(0, 122, 540, 54, '#E9A15B') + R(0, 122, 540, 3, '#F3BD7E')
V3 = Scene('j', fond=TABLE + pizza_entiere(), sujet=R(-1, -1, 2, 1, '#FFFFFF', 0, 'opacity="0"'), x=300, y=150, s=1.0, haut=10, bas='#E9A15B', entree='grandit', mystere='visible', vie='fixe',
           vif=PART, eclat=(), cx=300, sol=150, ysol=745, z1=1.6)
SCENES = [S1, S2, V3]

# === Vidéo du smile, v4 (Simon, 27/12, vers 12 h 20 : « fais plutôt une illustration qui représente l'Italie et la médecine »)
# Turin au lever du soleil : les Alpes, la Mole Antonelliana, et devant un hôpital qui s'éveille (fenêtres qui s'allument une à une,
# drapeau italien qui flotte sur le toit). Les slides gardent leur dessin.
HX, HY = 342, 150                                   # pied de l'hôpital (repère du bandeau)
FEN = [(x, y) for y in (-56, -38) for x in (-88, -68, -48, 34, 54, 74)] + [(-8, -78), (12, -78), (-8, -58), (12, -58), (-8, -38), (12, -38)] + [(x, -20) for x in (-88, -68, -48, 34, 54, 74)]
def hopital():
    """Hôpital moderne de face : bâtiment bas de 200 de large, tour centrale plus haute avec une enseigne bleue « H », fenêtres en trous (à remplir derrière), entrée vitrée sous un auvent. 200 de large, 104 de haut. Ancrage : sol, milieu."""
    mur, mur2, cadre = '#FFFFFF', '#EEF2F6', '#C9D3DE'
    trous = ''.join(f'M{x} {y}h14v11h-14Z' for x, y in FEN)
    corps = f'M-100 0V-70H-26V-96H26V-70H100V0Z {trous}'
    b = D(corps, mur, 'fill-rule="evenodd"') + R(-100, -70, 200, 4, mur2) + R(-26, -96, 52, 4, mur2)
    b += L('M-26 -70V0M26 -70V0', cadre, 1.4)
    b += R(-13, -92, 26, 12, '#2F7FB3', 3) + L('M-6 -89V-83M6 -89V-83M-6 -86H6', '#FFFFFF', 2.2)       # enseigne « H »
    b += R(-24, -12, 48, 12, '#9FC6E0') + L('M-12 -12V0M0 -12V0M12 -12V0', '#7FAFCF', 1.2) + R(-30, -16, 60, 5, '#2F7FB3', 2)   # entrée et auvent
    return b
def mole():
    """Mole Antonelliana de Turin en silhouette claire : base carrée à colonnes, haute coupole effilée, lanterne et longue flèche, 52 de large, 150 de haut. Ancrage : sol, milieu."""
    c, c2 = '#E9E1C6', '#D4C9A6'
    b = R(-26, -46, 52, 46, c) + ''.join(L(f'M{x} -40V-6', c2, 2) for x in (-18, -9, 0, 9, 18)) + R(-28, -50, 56, 5, c2)
    b += D('M-24 -50Q-22 -86 -6 -104Q0 -110 6 -104Q22 -86 24 -50Z', c) + L('M-12 -52Q-10 -84 0 -102M12 -52Q10 -84 0 -102', c2, 1.4)
    b += R(-5, -120, 10, 14, c) + L('M0.0 -120V-150', c2, 2.4)
    return b
SOLEIL_ALPES = """(()=>{const u=t<T1?eo(t/T1):1,ys=112-66*u,o=(0.5+0.5*u).toFixed(2);
const sol=`<circle cx="478" cy="${ys.toFixed(1)}" r="${(34+6*Math.sin(t*1.8)).toFixed(1)}" fill="#FFF3B0" opacity="${(0.45*u).toFixed(2)}"/><circle cx="478" cy="${ys.toFixed(1)}" r="20" fill="#FFF6C9" opacity="${o}"/>`;
const alpes=`<path d="M-200 112L-120 82L-60 104L10 70L70 100L130 76L190 104L250 66L320 98L380 74L440 102L500 72L560 100L640 80L760 110V176H-200Z" fill="#C9D3E6"/><path d="M-200 112L-120 82L-60 104L10 70L70 100L130 76L190 104L250 66L320 98L380 74L440 102L500 72L560 100L640 80L760 110V176H-200Z" fill="#B6C2DA" opacity=".35" transform="translate(0 6)"/><path d="M-120 82l-14 6l8 2l6-5l6 4l8-2ZM10 70l-14 8l8 1l6-5l6 5l8-2ZM130 76l-12 7l6 1l6-4l6 4l6-1ZM250 66l-15 9l8 1l7-6l7 6l8-2ZM380 74l-12 7l6 1l6-4l6 4l6-1ZM500 72l-13 8l7 1l6-5l6 5l7-2Z" fill="#FFFFFF"/>`;
return sol+alpes})()"""
VILLE = """''"""
MOLE_FIXE = ''
import json as _json
FENETRES = "(()=>{const L=" + _json.dumps(FEN) + ";return `<g transform=\"translate(342 150)\">`+L.map(([x,y],i)=>{const on=t>0.3+((i*7)%18)*0.17*(T1/3.6);return `<rect x=\"${x}\" y=\"${y}\" width=\"14\" height=\"11\" fill=\"${on?'#FFD76A':'#9DB2C8'}\"/>`}).join('')+`</g>`})()"
DRAPEAU = """(()=>{const px=356,py=24,w=(k)=>3*Math.sin(t*5-k*1.4);const bande=(x0,c)=>`<path d="M${px+x0} ${(py+w(x0/10)).toFixed(1)}L${px+x0+10} ${(py+w((x0+10)/10)).toFixed(1)}L${px+x0+10} ${(py+20+w((x0+10)/10)).toFixed(1)}L${px+x0} ${(py+20+w(x0/10)).toFixed(1)}Z" fill="${c}"/>`;
return `<path d="M${px} ${py-4}V${py+32}" stroke="#8C99A6" stroke-width="2.4" stroke-linecap="round"/>`+bande(0,'#3A9B4A')+bande(10,'#FFFFFF')+bande(20,'#D93A3A')})()"""
fond_t = R(0, 132, 540, 44, '#E7D08A') + R(0, 132, 540, 3, '#F2DFA2') + R(0, 146, 540, 30, '#D9BE72')
arbre_t = lambda x, y, s: G(R(-2.5, -14, 5, 14, '#8A6A3A') + C(0, -22, 13, '#8FB04E') + C(-8, -16, 8, '#7FA043') + C(8, -17, 8, '#9CBC58'), x, y, s)
V4_VIF = SOLEIL_ALPES + "+`" + G(mole(), 196, 150, 0.95).replace('`', '') + "`+" + DRAPEAU + "+" + FENETRES
V3 = Scene('j', fond=fond_t, sujet=hopital(), devant=arbre_t(222, 152, 1.1) + arbre_t(470, 152, 1.0), x=HX, y=HY, s=1.0, haut=104, bas='#D9BE72', entree='grandit', mystere='visible', vie='fixe',
           vif=V4_VIF, eclat=(), cx=300, sol=150, ysol=745, z1=1.35)
SCENES = [S1, S2, V3]
