"""Édition du 02/01/2027 : réveillon (une voiture de face dans une rue de nuit, une flamme qui monte de son capot,
un réverbère, un feu d'artifice au loin), Iran (une tour-porte de pierre claire devant des montagnes enneigées, deux traînées
blanches dans le ciel), chatons (une chatte sauvage tigrée assise en lisière de bois, deux chatons qui jouent près d'elle)."""
from dessins import *
from scenes import Scene
import banque as B

# ===================== France : la voiture qui brûle, nuit du Nouvel An =====================
q = P['r']
SOL_F = '#4A1232'
fond_f = R(0, 146, 540, 30, SOL_F) + R(0, 146, 540, 3, '#8E3A64')
ETOILES_F = ((214, 30), (262, 18), (356, 26), (396, 60), (230, 70))
ARTIFICE_POS = (206, 36)


def artifice(x, y, r, a=1.0):
    """Gerbe de feu d'artifice : 12 traits rayonnants et un petit cœur blanc."""
    import math
    b = ''
    for j in range(12):
        an = j * math.pi / 6
        x1, y1 = x + math.cos(an) * r * 0.45, y + math.sin(an) * r * 0.45
        x2, y2 = x + math.cos(an) * r, y + math.sin(an) * r
        b += L(f'M{x1:.1f} {y1:.1f}L{x2:.1f} {y2:.1f}', '#FFD23C' if j % 2 else '#FFE9F2', 2, f'opacity="{a:.2f}"')
    return b + C(x, y, 2.2, '#FFFFFF', f'opacity="{a:.2f}"')


def voiture(q):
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


X_F, Y_F, S_F = 290, 150, 1.0


def flamme(x, y, h=1.0, w=1.0):
    """Flamme orange et jaune qui monte du capot : base en (x, y)."""
    o = f'M{x-30*w:.1f} {y}Q{x-34*w:.1f} {y-26*h:.1f} {x-14*w:.1f} {y-40*h:.1f}Q{x-16*w:.1f} {y-24*h:.1f} {x-4*w:.1f} {y-20*h:.1f}Q{x-6*w:.1f} {y-46*h:.1f} {x+10*w:.1f} {y-62*h:.1f}Q{x+8*w:.1f} {y-38*h:.1f} {x+20*w:.1f} {y-30*h:.1f}Q{x+24*w:.1f} {y-42*h:.1f} {x+22*w:.1f} {y-50*h:.1f}Q{x+38*w:.1f} {y-28*h:.1f} {x+30*w:.1f} {y}Z'
    i = f'M{x-16*w:.1f} {y}Q{x-18*w:.1f} {y-16*h:.1f} {x-6*w:.1f} {y-24*h:.1f}Q{x-4*w:.1f} {y-12*h:.1f} {x+4*w:.1f} {y-10*h:.1f}Q{x+2*w:.1f} {y-28*h:.1f} {x+12*w:.1f} {y-36*h:.1f}Q{x+24*w:.1f} {y-18*h:.1f} {x+16*w:.1f} {y}Z'
    return D(o, '#F2773A') + D(i, '#FFD23C')


FLAMME_X, FLAMME_Y = X_F, Y_F - 42
LUEUR = D('M-42 -42Q-37 -64 -18 -65H18Q37 -64 42 -42Z', '#8A2A1E')
FUMEE_FIXE = C(FLAMME_X + 14, FLAMME_Y - 70, 11, '#C9A0B6', 'opacity=".6"') + C(FLAMME_X + 30, FLAMME_Y - 80, 13, '#C9A0B6', 'opacity=".45"') + C(FLAMME_X + 52, FLAMME_Y - 88, 15, '#C9A0B6', 'opacity=".3"')
FIXE_F = ''.join(C(x, y, 1.6, '#FFE9F2') for x, y in ETOILES_F) + artifice(*ARTIFICE_POS, 16, 0.85) + FUMEE_FIXE + G(LUEUR, X_F, Y_F) + flamme(FLAMME_X, FLAMME_Y, 1.15, 1.1)

S1 = Scene('r', fond=fond_f, sujet=voiture(q), x=X_F, y=Y_F, s=S_F, haut=76, bas=SOL_F, entree='grandit', mystere='visible', vie='fixe',
           fixe=FIXE_F, eclat=(), cx=290, sol=148, ysol=760, z1=1.3)

# Vidéo : la flamme grandit peu à peu et danse, la fumée monte, les étoiles scintillent, le feu d'artifice éclate en boucle
ETOILES_VIF = """(()=>{let o='';const e=[%E%];e.forEach((p,k)=>{const a=0.45+0.55*Math.abs(Math.sin(t*2.1+k*1.7));o+=`<circle cx="${p[0]}" cy="${p[1]}" r="1.7" fill="#FFE9F2" opacity="${a.toFixed(2)}"/>`});return o})()""".replace('%E%', ','.join(f'[{x},{y}]' for x, y in ETOILES_F))
ARTIFICE_VIF = """(()=>{let o='';const B=[[206,36,0],[372,40,0.9],[236,80,1.6]];B.forEach((b,k)=>{const p=((t+b[2])%2.2)/2.2;if(p>0.7)return;const r=4+16*Math.sqrt(p/0.7);const a=Math.max(0,1-p/0.7);for(let j=0;j<12;j++){const an=j*Math.PI/6;o+=`<path d="M${(b[0]+Math.cos(an)*r*0.45).toFixed(1)} ${(b[1]+Math.sin(an)*r*0.45).toFixed(1)}L${(b[0]+Math.cos(an)*r).toFixed(1)} ${(b[1]+Math.sin(an)*r).toFixed(1)}" stroke="${j%2?'#FFD23C':'#FFE9F2'}" stroke-width="2" stroke-linecap="round" opacity="${a.toFixed(2)}"/>`}});return o})()"""
FUMEE_VIF = """(()=>{let o='';const g=Math.min(1,0.35+0.65*t/T2);for(let k=0;k<5;k++){const p=((t*0.45+k/5)%1);o+=`<circle cx="${(FX+12+p*56+5*Math.sin(t*2+k)).toFixed(1)}" cy="${(FY-64*g-p*34).toFixed(1)}" r="${(8+p*16).toFixed(1)}" fill="#C9A0B6" opacity="${(0.6*(1-p)*g).toFixed(2)}"/>`}return o})()""".replace('FX', str(FLAMME_X)).replace('FY', str(FLAMME_Y))
FLAMME_VIF = """(()=>{const g=Math.min(1,0.35+0.65*t/T2);const h=1.15*g*(1+0.12*Math.sin(t*9)+0.06*Math.sin(t*15));const w=1.1*(0.8+0.2*g)+0.04*Math.sin(t*11);const x=FX,y=FY;const P=(a,b)=>`${(x+a*w).toFixed(1)} ${(y-b*h).toFixed(1)}`;return `<path d="M${P(-30,0)}Q${P(-34,26)} ${P(-14,40)}Q${P(-16,24)} ${P(-4,20)}Q${P(-6,46)} ${P(10,62)}Q${P(8,38)} ${P(20,30)}Q${P(24,42)} ${P(22,50)}Q${P(38,28)} ${P(30,0)}Z" fill="#F2773A"/><path d="M${P(-16,0)}Q${P(-18,16)} ${P(-6,24)}Q${P(-4,12)} ${P(4,10)}Q${P(2,28)} ${P(12,36)}Q${P(24,18)} ${P(16,0)}Z" fill="#FFD23C"/>`})()""".replace('FX', str(FLAMME_X)).replace('FY', str(FLAMME_Y))
# la flamme est devant la voiture : on la pose dans `devant` pour le bandeau, et la vidéo la dessine par-dessus via une deuxième scène
S1.d['vif'] = ETOILES_VIF + '+' + ARTIFICE_VIF + '+' + FUMEE_VIF + '+`' + G(LUEUR, X_F, Y_F) + '`+' + FLAMME_VIF

# ===================== Monde : la tour-porte, les montagnes, deux traînées =====================
qb = P['b']
PIERRE, PIERRE2, PIERRE3 = '#EEE6D8', '#D3C6AE', '#B3A488'
MONTS_M = D('M0 128L60 104L120 84L180 96L240 70L300 58L350 74L410 62L470 86L540 100V176H0Z', '#A9C3D8')
MONTS_M += D('M222 76L240 70L300 58L350 74L330 76L300 68L270 76Z', '#FFFFFF') + D('M396 66L410 62L446 74L420 72Z', '#FFFFFF') + D('M104 90L120 84L150 90L128 92Z', '#FFFFFF')
VILLE_M = ''.join(R(x, 150 - h, w, h, '#C7D6E2') for x, w, h in ((40, 26, 18), (70, 18, 26), (92, 30, 14), (128, 20, 22), (150, 24, 16), (420, 22, 24), (446, 30, 14), (480, 20, 20), (504, 28, 16)))
SOL_M = '#D9CBB2'
fond_m = MONTS_M + VILLE_M + R(0, 148, 540, 28, SOL_M) + R(0, 148, 540, 3, '#C2B294')


def tour(q):
    """Tour-porte monumentale de pierre claire, de face, plus large que haute : deux pieds très évasés, grande arche en ogive,
    sommet resserré surmonté d'un bloc et d'une petite coupole. 150 de large sur 112 de haut. Ancrage : sol, milieu."""
    b = D('M-75 0Q-62 -30 -38 -58Q-22 -78 -18 -96H18Q22 -78 38 -58Q62 -30 75 0H46Q38 -32 0 -60Q-38 -32 -46 0Z', PIERRE)
    b += D('M-75 0Q-62 -30 -38 -58Q-22 -78 -18 -96H-8Q-12 -76 -28 -56Q-48 -30 -58 0Z', PIERRE2)
    b += D('M-34 0Q-28 -26 0 -46Q28 -26 34 0H26Q20 -22 0 -36Q-20 -22 -26 0Z', PIERRE3, 'opacity=".5"')
    b += L('M-60 -14Q-48 -40 -30 -62M60 -14Q48 -40 30 -62', PIERRE3, 1.6, 'opacity=".8"')
    b += R(-22, -106, 44, 12, PIERRE, 2) + R(-22, -106, 14, 12, PIERRE2, 2) + D('M-12 -106Q0 -118 12 -106Z', PIERRE2)
    b += ''.join(R(x, -103, 3, 6, PIERRE3, 1) for x in (-14, -7, 0, 7, 14))
    b += R(-80, -3, 160, 4, PIERRE3, 2)
    return b


X_M, Y_M, S_M = 296, 150, 1.0
TRAINEES_FIXE = '<g opacity=".9">' + C(200, 40, 11, '#FFFFFF') + C(214, 34, 14, '#FFFFFF') + C(230, 41, 10, '#FFFFFF') + R(190, 41, 50, 9, '#FFFFFF', 4) + '</g>'

S2 = Scene('b', fond=fond_m, sujet=tour(qb), x=X_M, y=Y_M, s=S_M, haut=120, bas=SOL_M, entree='grandit', mystere='ombre', vie='fixe',
           fixe=TRAINEES_FIXE, eclat=(), cx=296, sol=148, ysol=760, z1=1.2)

# Vidéo : les traînées se dessinent peu à peu dans le ciel puis s'effilochent, un nuage passe, la lumière baisse légèrement
TRAINEES_VIF = """(()=>{let o='';const T=[[[560,96],[470,44],[380,34],0.0,3],[[590,118],[520,80],[456,70],1.4,2.4]];T.forEach((q,k)=>{const d=q[3];const p=Math.max(0,Math.min(1,(t-d)/2.2));if(p<=0)return;const B=(a,b,c,s)=>[(1-s)*(1-s)*a[0]+2*(1-s)*s*b[0]+s*s*c[0],(1-s)*(1-s)*a[1]+2*(1-s)*s*b[1]+s*s*c[1]];let pts=[];for(let i=0;i<=24;i++){pts.push(B(q[0],q[1],q[2],p*i/24))}const f=Math.max(0.25,1-Math.max(0,t-d-2.2)/6);o+=`<path d="M${pts.map(v=>v[0].toFixed(1)+' '+v[1].toFixed(1)).join('L')}" fill="none" stroke="#FFFFFF" stroke-width="${q[4]}" stroke-linecap="round" opacity="${(0.85*f).toFixed(2)}"/>`;const e=pts[pts.length-1];});return o})()"""
NUAGE_VIF = """(()=>{const x=-80+((t*9)%760);return `<g opacity=".85"><circle cx="${x}" cy="36" r="12" fill="#FFFFFF"/><circle cx="${x+16}" cy="30" r="15" fill="#FFFFFF"/><circle cx="${x+34}" cy="37" r="11" fill="#FFFFFF"/><rect x="${x-10}" y="37" width="52" height="10" rx="5" fill="#FFFFFF"/></g>`})()"""
OISEAUX_VIF = """(()=>{let o='';for(let k=0;k<3;k++){const x=120+((t*22+k*34)%420),y=54+k*9+3*Math.sin(t*3+k);const a=5*Math.sin(t*9+k);o+=`<path d="M${(x-6).toFixed(1)} ${(y-a*0.4).toFixed(1)}Q${(x-3).toFixed(1)} ${(y-3).toFixed(1)} ${x.toFixed(1)} ${y.toFixed(1)}Q${(x+3).toFixed(1)} ${(y-3).toFixed(1)} ${(x+6).toFixed(1)} ${(y-a*0.4).toFixed(1)}" stroke="#5A7A92" stroke-width="1.6" fill="none" stroke-linecap="round"/>`}return o})()"""
NUAGE2_VIF = NUAGE_VIF.replace('-80+((t*9)%760)', '120+((t*6)%600)').replace('cy="36"', 'cy="42"').replace('cy="30"', 'cy="36"').replace('cy="37"', 'cy="43"').replace('y="37"', 'y="43"')
S2.d['vif'] = NUAGE_VIF + '+' + NUAGE2_VIF + '+' + OISEAUX_VIF

# ===================== Le smile : la chatte sauvage et ses deux chatons =====================
qj = P['j']
HERBE, HERBE2 = '#8DB047', '#6F9436'
FUT = '#6B4A2E'
fond_s = D('M0 124Q90 112 180 120T360 116T540 122V176H0Z', '#B9CF7A') + D('M0 150Q120 140 270 146T540 142V176H0Z', HERBE) + R(0, 152, 540, 24, HERBE)
# un seul grand arbre, à droite, dont le houppier sort du cadre ; une souche à gauche
fond_s += D('M452 152Q458 126 456 106L472 106Q470 126 480 152Z', FUT)
fond_s += C(500, 96, 26, '#6FA444') + C(464, 100, 30, '#5E8F3A') + C(506, 112, 24, '#4E7D30') + C(436, 110, 22, '#6FA444')

POIL, POIL2, RAYURE, VENTRE = '#A68B64', '#8A6F4C', '#4E3B28', '#D9C7A4'


def chatte():
    """Chatte sauvage assise de face : tête ronde à oreilles pointues sur un cou, poitrail clair, deux pattes avant bien visibles,
    cuisses de part et d'autre, grosse queue annelée à bout noir qui entoure les pattes. 96 de large sur 104 de haut. Ancrage : sol, milieu."""
    b = C(-26, -16, 16, POIL2) + C(26, -16, 16, POIL2)                                                        # cuisses
    b += D('M-30 -4Q-38 -34 -22 -56Q-12 -66 0 -66Q12 -66 22 -56Q38 -34 30 -4Z', POIL)                        # corps
    b += ''.join(L(f'M{sg*x} {y}q{sg*5} 3 {sg*4} 9', RAYURE, 2.4) for sg in (-1, 1) for x, y in ((14, -54), (18, -42), (20, -30)))
    b += D('M-12 -62Q0 -54 12 -62Q15 -36 7 -8H-7Q-15 -36 -12 -62Z', VENTRE)                                  # poitrail
    for x in (-15, 4):                                                                                          # pattes avant
        b += R(x, -40, 11, 38, POIL, 5) + L(f'M{x+2} -30h7M{x+2} -22h7', RAYURE, 1.6, 'opacity=".7"') + R(x - 1, -7, 13, 8, '#C9B38C', 4)
        b += L(f'M{x+3.5} -2v-4M{x+7.5} -2v-4', '#8A6F4C', 1)
    # queue : part de la cuisse droite, court au sol devant les pattes, anneaux et bout noir
    b += L('M36 -8Q44 4 20 4H-22', POIL2, 11)
    b += ''.join(R(x, -1, 4, 10, RAYURE, 1) for x in (22, 10, -2, -12))
    b += D('M-22 -1.5Q-34 -1 -36 4Q-34 9 -22 9.5Z', '#2A1E12')
    # tête
    hx, hy = 0, -82
    b += D(f'M{hx-22} {hy-8}L{hx-19} {hy-32}L{hx-5} {hy-18}Z', POIL2) + D(f'M{hx+5} {hy-18}L{hx+19} {hy-32}L{hx+22} {hy-8}Z', POIL2)
    b += D(f'M{hx-19} {hy-12}L{hx-17} {hy-26}L{hx-9} {hy-17}Z', '#E8B9A0') + D(f'M{hx+9} {hy-17}L{hx+17} {hy-26}L{hx+19} {hy-12}Z', '#E8B9A0')
    b += D(f'M{hx-24} {hy}Q{hx-26} {hy-20} {hx} {hy-22}Q{hx+26} {hy-20} {hx+24} {hy}Q{hx+20} {hy+16} {hx} {hy+18}Q{hx-20} {hy+16} {hx-24} {hy}Z', POIL)
    b += L(f'M{hx-6} {hy-20}l2 7M{hx:.1f} {hy-21}v8M{hx+6} {hy-20}l-2 7', RAYURE, 2.2) + L(f'M{hx-24} {hy+2}l6 -1M{hx+24} {hy+2}l-6 -1', RAYURE, 2)
    b += D(f'M{hx-10} {hy+6}Q{hx} {hy+2} {hx+10} {hy+6}Q{hx+8} {hy+16} {hx} {hy+16}Q{hx-8} {hy+16} {hx-10} {hy+6}Z', VENTRE)
    b += D(f'M{hx-3} {hy+5}H{hx+3}L{hx} {hy+9}Z', '#B5706A')
    b += L(f'M{hx:.1f} {hy+9}v3M{hx:.1f} {hy+12}q-3 2 -5 0M{hx:.1f} {hy+12}q3 2 5 0', '#4E3B28', 1.2)
    for sg in (-1, 1):
        b += f'<g transform="translate({hx+sg*9} {hy-4}) scale(1 {{CLIN}})"><ellipse cx="0" cy="0" rx="5" ry="4.2" fill="#C9C23A"/><ellipse cx="{{REG}}" cy="0" rx="1.5" ry="3.6" fill="#1E1608"/></g>'
    b += L(f'M{hx-12} {hy+8}h-10M{hx-12} {hy+11}l-9 2M{hx+12} {hy+8}h10M{hx+12} {hy+11}l9 2', '#FFF6E0', 0.9, 'opacity=".8"')
    return b


def chaton(joue=False):
    """Chaton tigré de profil tourné vers la droite, 40 × 34 ; `joue` : pattes avant levées. Ancrage : sol, milieu."""
    b = D('M-16 -8Q-24 -14 -22 -24', POIL2) + L('M-14 -10Q-24 -14 -22 -26', POIL2, 4.5)                        # queue dressée
    b += D('M-16 0Q-20 -14 -8 -18H8Q16 -16 14 0Z', POIL)                                                        # corps
    b += L('M-8 -17q2 5 0 10M0 -18q2 5 0 10', RAYURE, 2)
    if joue:
        b += L('M8 -12q8 -6 12 -14M4 -10q8 -2 12 -8', POIL2, 3.6)
    else:
        b += R(4, -4, 5, 4, POIL2, 2) + R(10, -4, 5, 4, POIL2, 2)
    b += R(-14, -4, 5, 4, POIL2, 2)
    b += D('M6 -30L8 -40L14 -32Z', POIL2) + D('M14 -32L20 -40L22 -30Z', POIL2)                                 # oreilles
    b += C(14, -24, 10, POIL) + D('M14 -22Q20 -22 22 -20Q20 -16 14 -17Z', VENTRE) + C(21.5, -21, 1.4, '#B5706A')
    b += L('M10 -33l1 4M14 -34v4', RAYURE, 1.6)
    b += '<g transform="translate(16 -26) scale(1 {CLIN})"><ellipse cx="0" cy="0" rx="2.4" ry="2.2" fill="#1E1608"/><circle cx="0.7" cy="-0.8" r="0.7" fill="#fff"/></g>'
    return b


X_S, Y_S, S_S = 312, 153, 0.98
def mini(miroir=False):
    c = chatte().replace('{CLIN}', '1').replace('{REG}', '0')
    return f'<g transform="scale({-1 if miroir else 1} 1)">{c}</g>'


CHATONS_FIXE = G(mini(True), 234, 154, 0.5) + G(mini(False), 392, 154, 0.46, 6)
S3 = Scene('j', fond=fond_s, sujet=chatte(), x=X_S, y=Y_S, s=S_S, haut=118, bas=HERBE, entree='grandit', mystere='ombre', vie='respire',
           fixe=CHATONS_FIXE, eclat=(), cx=300, sol=150, ysol=760, z1=1.3)

# Vidéo : les deux chatons jouent (l'un bondit, l'autre tape un papillon), un papillon volette, la queue de la mère bat
CHATON_A = mini(True).replace('"', "'")
CHATON_B = mini(False).replace('"', "'")
CHATONS_VIF = """(()=>{const e=eo(Math.max(0,Math.min(1,(t-T1)/0.45)));if(e<=0)return '';const b=Math.abs(Math.sin(t*2.6));const y1=154-12*b*e;const x2=392+5*Math.sin(t*1.6);const r2=6+7*Math.sin(t*3.2);return `<g transform="translate(234 ${y1.toFixed(1)}) scale(${(0.5*e).toFixed(3)})">CA</g><g transform="translate(${x2.toFixed(1)} 154) rotate(${r2.toFixed(1)}) scale(${(0.46*e).toFixed(3)})">CB</g>`})()""".replace('CA', CHATON_A).replace('CB', CHATON_B)
PAPILLON_VIF = """(()=>{const x=300+40*Math.sin(t*0.9),y=100+12*Math.sin(t*1.7);const a=Math.abs(Math.sin(t*12));return `<g transform="translate(${x.toFixed(1)} ${y.toFixed(1)})"><ellipse cx="-5" cy="-2" rx="${(6*a+1).toFixed(1)}" ry="5" fill="#F2773A"/><ellipse cx="5" cy="-2" rx="${(6*a+1).toFixed(1)}" ry="5" fill="#F2773A"/><rect x="-1" y="-6" width="2" height="9" rx="1" fill="#3D3400"/></g>`})()"""
S3.d['vif'] = CHATONS_VIF + '+' + PAPILLON_VIF

SCENES = [S1, S2, S3]


# ===================== Vidéos v2 (Simon, 2/01, 15 h 20) : slides déjà publiées inchangées =====================
import copy
from scenes import etendre

# France : une voiture moins plate (volumes, ombres, bas de caisse, jantes) et une rue autour (voitures garées, poubelle qui fume, barrière, toits au loin)
def voiture2():
    """Voiture calcinée de face, en volume : capot bombé, ailes, montants inclinés, pare-brise ouvert sur le feu, jantes, ombre au sol. 170 × 80. Ancrage : sol sous les roues."""
    k, haut, cote, bas_, suie = '#1A0610', '#7E5A6C', '#5A3A4A', '#3A1E2C', '#2A1220'
    b = f'<ellipse cx="0" cy="1" rx="92" ry="6" fill="#1A0610" opacity=".55"/>'
    b += R(-72, -20, 28, 20, k, 6) + R(44, -20, 28, 20, k, 6) + R(-68, -8, 20, 3, '#3A2030', 1) + R(48, -8, 20, 3, '#3A2030', 1)   # pneus et bande de roulement
    corps = D('M-58 -44Q-52 -74 -26 -78H26Q52 -74 58 -44L48 -46Q44 -68 24 -70H-24Q-44 -68 -48 -46Z', haut)                               # toit et montants (épaisseur)
    corps += D('M-84 -20Q-86 -40 -70 -46H70Q86 -40 84 -20V-10Q84 -4 76 -4H-76Q-84 -4 -84 -10Z', cote)                                     # caisse
    corps += D('M-70 -46Q-40 -54 0 -54Q40 -54 70 -46L62 -36Q30 -42 0 -42Q-30 -42 -62 -36Z', haut)                                         # capot bombé
    corps += L('M-20 -52Q-24 -44 -26 -38M20 -52Q24 -44 26 -38', '#9A7488', 1.6, 'opacity=".7"')                                              # nervures du capot
    corps += D('M-84 -20Q-86 -40 -70 -46L-62 -36Q-74 -32 -76 -20Z', '#4A2C3C') + D('M84 -20Q86 -40 70 -46L62 -36Q74 -32 76 -20Z', '#4A2C3C')   # ailes dans l'ombre
    corps += D('M-74 -34L-50 -36Q-46 -28 -52 -26L-74 -26Q-78 -30 -74 -34Z', '#2A1220') + D('M74 -34L50 -36Q46 -28 52 -26L74 -26Q78 -30 74 -34Z', '#2A1220')   # phares crevés
    corps += D('M-70 -32L-56 -33L-58 -29L-70 -29Z', '#6A4A5A', 'opacity=".8"') + D('M70 -32L56 -33L58 -29L70 -29Z', '#6A4A5A', 'opacity=".8"')
    corps += R(-30, -34, 60, 12, bas_, 4) + ''.join(R(-26 + 11 * i, -31, 6, 6, k, 1) for i in range(5))                                   # calandre
    corps += R(-86, -18, 172, 9, bas_, 4) + R(-16, -17, 32, 7, '#8A6A78', 2) + R(-80, -15, 12, 4, '#1A0610', 2) + R(68, -15, 12, 4, '#1A0610', 2)   # pare-chocs, plaque, antibrouillards
    corps += D('M-58 -44L-68 -48L-74 -44L-66 -40Z', cote) + D('M58 -44L68 -48L74 -44L66 -40Z', cote)                                        # rétroviseurs
    corps += D('M-60 -46Q-36 -52 -14 -46L-26 -40Q-44 -44 -60 -40Z', suie, 'opacity=".7"') + D('M14 -46Q40 -52 64 -44L58 -38Q40 -44 24 -40Z', suie, 'opacity=".7"')   # suie
    b += G(corps, 0, -6)
    return b


def garee(c, c2):
    """Voiture garée vue de trois quarts arrière, intacte, 96 × 46. Ancrage : sol sous les roues."""
    b = '<ellipse cx="0" cy="1" rx="52" ry="4" fill="#1A0610" opacity=".5"/>' + R(-42, -12, 16, 12, '#1A0610', 4) + R(26, -12, 16, 12, '#1A0610', 4)
    b += D('M-30 -28Q-24 -46 -8 -46H14Q28 -46 34 -28Z', c) + D('M-22 -30Q-18 -41 -8 -41H12Q22 -41 26 -30Z', '#3A0A22')
    b += R(-48, -30, 96, 22, c, 8) + R(-48, -16, 96, 8, c2, 4) + R(-44, -26, 12, 6, '#E2364C', 2) + R(32, -26, 12, 6, '#E2364C', 2)
    return b


def poubelle():
    """Poubelle de rue à roulettes, couvercle entrouvert, 30 × 44. Ancrage : sol."""
    return R(-14, -36, 28, 34, '#3E5A3E', 3) + D('M-17 -36L17 -36L15 -42L-15 -42Z', '#2E462E') + C(-9, -2, 3, '#1A0610') + C(9, -2, 3, '#1A0610') + L('M-8 -30V-8M0 -30V-8M8 -30V-8', '#2E462E', 1.6)


TOITS = D('M-60 146V118H-10V106H30V122H70V112H120V146Z', '#6E2A4E', 'opacity=".55"') + D('M430 146V114H470V102H510V118H560V108H620V146Z', '#6E2A4E', 'opacity=".55"')
BARRIERE = ''.join(R(x, 120, 4, 28, '#C98AA8', 1) for x in range(96, 176, 16)) + R(92, 124, 88, 4, '#C98AA8', 2) + R(92, 136, 88, 4, '#C98AA8', 2)
DECOR_F = TOITS + BARRIERE + G(garee('#B54A7C', '#8E3A64'), 454, 150, 1.0) + G(poubelle(), 166, 150, 1.0) + B.placer(B.lampadaire(q), 520, 147, 1.35)

V1 = copy.deepcopy(S1)
V1.d['fond'] = etendre(fond_f + DECOR_F)
V1.d['sujet'] = voiture2()
V1.d['haut'] = 88
FLAMME_VIF2 = FLAMME_VIF.replace('const g=Math.min(1,0.35+0.65*t/T2)', 'const g=Math.min(1,0.7+0.3*t/T2)').replace('const h=1.15*g', 'const h=2.3*g').replace('const w=1.1*', 'const w=1.35*').replace('y=%d' % FLAMME_Y, 'y=%d' % (Y_F - 56))
POUB_FUMEE = """(()=>{let o='';for(let k=0;k<3;k++){const p=((t*0.5+k/3)%1);o+=`<circle cx="${(168+p*14+3*Math.sin(t*2+k)).toFixed(1)}" cy="${(110-p*40).toFixed(1)}" r="${(4+p*8).toFixed(1)}" fill="#C9A0B6" opacity="${(0.55*(1-p)).toFixed(2)}"/>`}return o})()"""
LUEUR2 = G(D('M-48 -46Q-44 -68 -24 -70H24Q44 -68 48 -46Z', '#8A2A1E'), 0, -6)
V1.d['vif'] = ETOILES_VIF + '+' + ARTIFICE_VIF + '+' + POUB_FUMEE + '+' + FUMEE_VIF + '+`' + G(LUEUR2, X_F, Y_F) + '`+' + FLAMME_VIF2
# le pare-brise de voiture2 est ouvert : on perce le toit pour voir la lueur et la flamme


# Monde : un drapeau américain et un drapeau israélien, de part et d'autre de la tour
def drapeau_us():
    """Drapeau des États-Unis, 48 × 26 (13 bandes, canton bleu étoilé), hampe à droite. Attache en (0, 0)."""
    b = ''.join(R(-48, i * 2, 48, 2, '#B22234' if i % 2 == 0 else '#FFFFFF') for i in range(13))
    b += R(-20, 0, 20, 14, '#3C3B6E') + ''.join(C(-17 + 4 * a, 2.5 + 3 * c, 0.7, '#FFFFFF') for a in range(5) for c in range(4))
    return b


def drapeau_il():
    """Drapeau d'Israël, 48 × 34 : fond blanc, deux bandes bleues, étoile de David au centre, hampe à gauche. Attache en (0, 0)."""
    bl = '#0038B8'
    b = R(0, 0, 48, 34, '#FFFFFF') + R(0, 4, 48, 5, bl) + R(0, 25, 48, 5, bl)
    b += L('M24 11L29.2 20H18.8ZM24 23L18.8 14H29.2Z', bl, 1.6)
    return b


def hampe_m(x, top):
    return R(x - 1.5, top, 3, 148 - top, '#8A8A8A') + C(x, top - 2, 3, '#C9C9C9')


HAMPES_M = hampe_m(196, 78) + hampe_m(398, 78)
V2 = copy.deepcopy(S2)
V2.d['fond'] = V2.d['fond'] + HAMPES_M
DR_US = drapeau_us().replace('"', "'"); DR_IL = drapeau_il().replace('"', "'")
DRAPEAUX_M = """(()=>{const k=Math.sin(t*2.6), k2=Math.sin(t*2.6+1.1);return `<g transform="translate(195 80) skewY(${(-4*k).toFixed(2)}) scale(${(1-0.06*Math.abs(k)).toFixed(3)} 1)">US_ICI</g><g transform="translate(399 80) skewY(${(4*k2).toFixed(2)}) scale(${(1-0.06*Math.abs(k2)).toFixed(3)} 1)">IL_ICI</g>`})()""".replace('US_ICI', DR_US).replace('IL_ICI', DR_IL)
V2.d['vif'] = S2.d['vif'] + '+' + DRAPEAUX_M

SCENES = [V1, V2, S3]


def f1(n): return S1.image(n)
def f2(n): return S2.image(n)
def f3(n): return S3.image(n)
