"""Édition du 01/01/2027 : vœux (le bureau des vœux, deux drapeaux, une pendule, la fenêtre de nuit),
avalanche (un village de montagne sous la neige, la coulée sur la pente), forêts (un cacaoyer et ses cabosses dans la forêt, un sac de café)."""
from dessins import *
from scenes import Scene

# ===================== France : le bureau des vœux =====================
q = P['r']
SOL_F = '#4A1232'
OR, OR2 = '#E8B64A', '#B98424'
fond_f = R(0, 146, 540, 30, SOL_F) + ''.join(R(x, 146, 2, 30, '#3A0A22') for x in range(-200, 760, 36)) + R(0, 146, 540, 3, '#8E3A64')
# fenêtre de nuit, cadre doré, rideaux
fond_f += R(236, 18, 108, 102, OR2, 3) + R(242, 24, 96, 96, '#2A0618') + R(288, 24, 4, 96, OR2) + R(242, 66, 96, 4, OR2)
fond_f += D('M222 12H254Q246 70 256 120H222Z', '#9E3A6A') + D('M358 12H326Q334 70 324 120H358Z', '#9E3A6A')
fond_f += L('M232 22Q238 80 234 118M348 22Q342 80 346 118', '#7C2450', 3) + R(214, 8, 152, 8, OR2, 2)
ETOILES_F = ((258, 36), (318, 44), (272, 82), (304, 58), (330, 80))


def drapeau_fr(k=0.0):
    """Drapeau tricolore pendu à gauche de sa hampe (bleu côté hampe), léger pli, 34 × 58, attache en (0, 0)."""
    w = 3 * k
    b = D(f'M0.0 0Q-6 {2-w} -11 {1+w}V{57+w}Q-6 {58-w} 0 56Z', '#2A4A9A')
    b += D(f'M-11 {1+w}Q-17 {0-w} -23 {2+w}V{58+w}Q-17 {56-w} -11 {57+w}Z', '#FFFFFF')
    b += D(f'M-23 {2+w}Q-29 {4-w} -34 {2}V{58}Q-29 {60-w} -23 {58+w}Z', '#D52B1E')
    return b


def drapeau_ue(k=0.0):
    """Drapeau européen pendu le long de sa hampe, 34 × 58, attache en (0, 0), vers la droite : bleu, cercle de 12 étoiles (points)."""
    import math
    w = 3 * k
    b = D(f'M0.0 0Q17 {6-w} 34 {2+w}V{58+w}Q17 {62-w} 0 56Z', '#2A4A9A')
    b += ''.join(C(round(17 + 10 * math.cos(a * math.pi / 6), 1), round(29 + 10 * math.sin(a * math.pi / 6), 1), 1.7, '#FFD23C') for a in range(12))
    return b


def hampe(x, top):
    return R(x - 2, top, 4, 146 - top, OR2) + C(x, top - 3, 4.5, OR) + R(x - 8, 142, 16, 5, OR2, 2)


HAMPES = hampe(212, 30) + hampe(362, 30)
fond_f += HAMPES
DRAPEAUX_FIXE = G(drapeau_fr(0.3), 210, 34) + G(drapeau_ue(0.3), 364, 34)


def bureau(q):
    """Bureau plat doré de palais, de face : plateau, ceinture à deux tiroirs, pieds galbés. 176 de large, 52 de haut. Ancrage : sol, milieu."""
    b = R(-88, -52, 176, 8, OR, 2) + R(-84, -44, 168, 18, '#6E1F44') + R(-84, -44, 168, 2, OR2)
    b += R(-74, -40, 64, 11, '#8E3A64', 2) + R(10, -40, 64, 11, '#8E3A64', 2) + C(-42, -34.5, 2.2, OR) + C(42, -34.5, 2.2, OR)
    for sg in (-1, 1):
        b += D(f'M{sg*84} -26Q{sg*72} -14 {sg*80} 0H{sg*74}Q{sg*66} -14 {sg*76} -26Z', '#6E1F44')
        b += C(sg * 78, 0, 3, OR)
    return b


X_F, Y_F, S_F = 290, 147, 1.0


def pendule_svg(angle_min=0.0, angle_h=0.0):
    """Petite pendule dorée posée sur le bureau (cadran blanc, aiguilles). Ancrage : base."""
    b = R(-16, -6, 32, 6, OR2, 2) + D('M-13 -6V-24Q-13 -38 0 -38Q13 -38 13 -24V-6Z', OR) + C(0, -23, 9, '#FFF6E0') + C(0, -40, 2.5, OR)
    b += f'<path d="M0.0 -23L0 -30" stroke="#3A0A22" stroke-width="2" stroke-linecap="round" transform="rotate({angle_h:.1f} 0 -23)"/>'
    b += f'<path d="M0.0 -23L0 -31.5" stroke="#3A0A22" stroke-width="1.3" stroke-linecap="round" transform="rotate({angle_min:.1f} 0 -23)"/>'
    return b


PX, PY = X_F - 46, Y_F - 52
PENDULE_FIXE = G(pendule_svg(0, 0), PX, PY)
ETOILES_FIXE = ''.join(C(x, y, 1.6, '#FFE9F2') for x, y in ETOILES_F)

S1 = Scene('r', fond=fond_f, sujet=bureau(q), x=X_F, y=Y_F, s=S_F, haut=54, bas=SOL_F, entree='grandit', mystere='visible', vie='fixe',
           fixe=ETOILES_FIXE + DRAPEAUX_FIXE + PENDULE_FIXE, eclat=(), cx=290, sol=146, ysol=760, z1=1.35)

# Vidéo : les drapeaux ondulent, les étoiles scintillent, les aiguilles de la pendule arrivent sur minuit à la révélation
ETOILES_VIF = """(()=>{let o='';const e=[%E%];e.forEach((p,k)=>{const a=0.45+0.55*Math.abs(Math.sin(t*2.2+k*1.7));o+=`<circle cx="${p[0]}" cy="${p[1]}" r="1.7" fill="#FFE9F2" opacity="${a.toFixed(2)}"/>`});return o})()""".replace('%E%', ','.join(f'[{x},{y}]' for x, y in ETOILES_F))
DR_FR = drapeau_fr(0).replace('"', "'")
DRAPEAUX_VIF = """(()=>{const k=Math.sin(t*2.4), k2=Math.sin(t*2.4+1.3);return `<g transform="translate(210 34) skewY(${(2.2*k).toFixed(2)})">FR_ICI</g><g transform="translate(364 34) skewY(${(-2.2*k2).toFixed(2)})">UE_ICI</g>`})()""".replace('FR_ICI', drapeau_fr(0.3)).replace('UE_ICI', drapeau_ue(0.3))
PENDULE_VIF = """(()=>{const p=Math.min(1,t/T1);const m=-60*(1-p)*(1-p)*1.0;const am=(-50*(1-eo(p)));const ah=(-4*(1-eo(p)));const f=(t>=T1&&t<T1+0.6)?(1-(t-T1)/0.6):0;return `<g transform="translate(%PX% %PY%)"><rect x="-16" y="-6" width="32" height="6" rx="2" fill="%OR2%"/><path d="M-13 -6V-24Q-13 -38 0 -38Q13 -38 13 -24V-6Z" fill="%OR%"/><circle cx="0" cy="-23" r="9" fill="#FFF6E0"/><circle cx="0" cy="-40" r="2.5" fill="%OR%"/><path d="M0.0 -23L0 -30" stroke="#3A0A22" stroke-width="2" stroke-linecap="round" transform="rotate(${ah.toFixed(1)} 0 -23)"/><path d="M0.0 -23L0 -31.5" stroke="#3A0A22" stroke-width="1.3" stroke-linecap="round" transform="rotate(${am.toFixed(1)} 0 -23)"/><circle cx="0" cy="-23" r="${(12+10*(1-f)).toFixed(1)}" fill="none" stroke="#FFE9F2" stroke-width="2" opacity="${(0.8*f).toFixed(2)}"/></g>`})()""".replace('%PX%', str(PX)).replace('%PY%', str(PY)).replace('%OR2%', OR2).replace('%OR%', OR)
S1.d['vif'] = ETOILES_VIF + '+' + DRAPEAUX_VIF + '+' + PENDULE_VIF

# ===================== Monde : la coulée qui descend vers un chalet =====================
qb = P['b']
NEIGE_B = '#F6FBFF'
# ciel couvert (voile gris sur le ciel de la rubrique), grande pente qui descend de la droite vers la gauche
fond_m = ''
fond_m += D('M60 150L180 118L300 70L400 30L470 8L640 0V176H60Z', '#D7E3EC') + D('M0 152Q120 140 240 146T540 142V176H0Z', '#E6EEF5')
SAPINS = ''.join(G(D('M0.0 0L-9 0L-2 -8L-7 -8L0 -20L7 -8L2 -8L9 0Z', '#3F5A6B') + R(-1.5, 0, 3, 4, '#3F5A6B'), x, y, k) for x, y, k in ((150, 126, 0.9), (172, 120, 0.8), (120, 134, 0.7)))
fond_m += SAPINS
PTS_COULEE = [(428, 40), (416, 50), (404, 56), (386, 68), (372, 74), (352, 88), (336, 94), (318, 106), (300, 112), (282, 124), (262, 130), (250, 140), (270, 146), (296, 142), (322, 147), (348, 141), (374, 146), (400, 139), (408, 124), (420, 110), (416, 96), (430, 82), (428, 68), (440, 54)]
COULEE_D = 'M' + 'L'.join(f'{x} {y}' for x, y in PTS_COULEE) + 'Z'
COULEE = D(COULEE_D, '#FFFFFF')
BOULES_F = ((258, 138, 13), (286, 134, 16), (318, 137, 14), (350, 134, 15), (380, 137, 13), (402, 132, 10))
BOULES = ''.join(C(x, y, r, '#FFFFFF') for x, y, r in BOULES_F)


def chalet(q):
    """Petit chalet de montagne en bois, toit à deux pans chargé de neige, une fenêtre éteinte. 70 de large, 66 de haut. Ancrage : sol, milieu."""
    b = R(-28, -40, 56, 40, '#8A5A3C') + R(-28, -40, 56, 3, '#6B4430') + R(-8, -28, 16, 14, '#3E5466') + R(-1, -28, 2, 14, '#8A5A3C')
    b += D('M-36 -40L0 -64L36 -40Z', '#4E6A80')
    b += D('M-38 -39Q-40 -44 -33 -46L-2 -66Q0 -68 2 -66L33 -46Q40 -44 38 -39Q32 -42 28 -44L0 -60L-28 -44Q-32 -42 -38 -39Z', NEIGE_B)
    return b


X_M, Y_M, S_M = 214, 150, 1.0
DEVANT_M = D('M0 150Q80 144 160 148Q200 138 236 150Q300 140 380 146Q460 140 540 146V176H0Z', NEIGE_B) + L('M120 158Q180 150 240 156M320 156Q380 150 430 158', '#D3E3F0', 2.2)
FLOCONS_FIXE = ''.join(C(x, y, r, '#FFFFFF', 'opacity=".95"') for x, y, r in ((190, 30, 2.4), (420, 100, 2), (210, 96, 1.8), (330, 24, 2.2), (500, 120, 2.2), (170, 70, 1.8), (380, 130, 1.8), (120, 104, 2), (250, 56, 2.2), (460, 86, 1.6)))

S2 = Scene('b', fond=fond_m, sujet=chalet(qb), x=X_M, y=Y_M, s=S_M, haut=68, devant=DEVANT_M, bas=NEIGE_B, entree='grandit', mystere='visible',
           vie='fixe', ambiance='neige', fixe=COULEE + BOULES + FLOCONS_FIXE, eclat=(), cx=300, sol=146, ysol=760, z1=1.35)
# Vidéo : la coulée descend la pente pendant l'ouverture et s'arrête au bord du chalet à la révélation ; la poudreuse se dissipe ensuite
COULEE_VIF = """(()=>{const p=eo(Math.min(1,t/(T1-0.2)));const P=[%P%];const X0=434,Y0=46;const d='M'+P.map(q=>(X0+(q[0]-X0)*p).toFixed(1)+' '+(Y0+(q[1]-Y0)*p).toFixed(1)).join('L')+'Z';let o=`<path d="${d}" fill="#FFFFFF"/>`;const fx=X0+(318-X0)*p, fy=Y0+(140-Y0)*p;const a=t<T1?0.9:Math.max(0,0.9*(1-(t-T1)/(T2-T1)));for(let j=0;j<8;j++){const an=j*0.8+t*1.6;const g=(t>T1?(t-T1)*4:0);o+=`<circle cx="${(fx+(j-3.5)*(4+18*p)+Math.cos(an)*4).toFixed(1)}" cy="${(fy-4-Math.abs(Math.sin(an))*8-g).toFixed(1)}" r="${(10+5*p+4*Math.sin(an*1.3)+g*0.6).toFixed(1)}" fill="#FFFFFF" opacity="${a.toFixed(2)}"/>`}return o})()""".replace('%P%', ','.join(f'[{x},{y}]' for x, y in PTS_COULEE))
S2.d['vif'] = COULEE_VIF

# ===================== Le smile : le cacaoyer dans la forêt =====================
qj = P['j']
V1_, V2_, V3_ = '#2F6B3A', '#3E8A47', '#5BAA52'
fond_s = D('M0 150Q150 140 300 146T540 142V176H0Z', '#6E8E2C')
# grands arbres de la forêt au fond (à droite et derrière), buissons bas à gauche
for x, h, r, c in ((470, 40, 30, V2_), (540, 44, 34, V1_), (610, 46, 30, V2_), (-10, 30, 24, V1_), (60, 22, 20, V3_)):
    fond_s += R(x - 4, 146 - h, 8, h, '#6B4A2A') + C(x, 146 - h, r, c) + C(x - r * 0.6, 146 - h + r * 0.4, r * 0.7, c) + C(x + r * 0.6, 146 - h + r * 0.35, r * 0.65, c)
fond_s += D('M0 152Q150 144 300 150T540 146V176H0Z', '#7FA33A')


def sac_cafe():
    """Sac de toile ouvert rempli de grains de café, col roulé. 64 de large, 58 de haut. Ancrage : sol, milieu."""
    b = D('M-30 0Q-36 -26 -26 -46H26Q36 -26 30 0Z', '#C9A46A') + D('M-28 -44Q0 -54 28 -44Q30 -36 26 -34Q0 -42 -26 -34Q-30 -36 -28 -44Z', '#A8834C')
    b += L('M-14 -8L-10 -30M12 -6L8 -28', '#A8834C', 2)
    b += ''.join(f'<ellipse cx="{x}" cy="{y}" rx="4.2" ry="2.9" fill="#5A2E14" transform="rotate({r} {x} {y})"/>' for x, y, r in ((-16, -46, 20), (-7, -49, -15), (3, -50, 30), (13, -48, -10), (20, -45, 25), (-10, -44, 40), (8, -45, 0)))
    return b




def cacaoyer(q):
    """Cacaoyer : tronc tordu, deux grosses branches, grandes feuilles allongées. 170 de large, 140 de haut. Ancrage : sol, pied du tronc."""
    brun, brun2 = '#6B4A2A', '#4E331C'
    b = D('M-8 0Q-12 -40 -6 -70Q-30 -96 -52 -104L-46 -110Q-22 -100 -2 -82Q8 -104 30 -116L36 -110Q14 -96 8 -72Q12 -40 9 0Z', brun)
    b += L('M-2 -10Q-5 -40 0 -64', brun2, 2)
    # feuillage : grandes feuilles allongées en bouquets
    for cx, cy, s in ((-52, -112, 1.0), (34, -120, 1.05), (-10, -128, 0.95), (62, -104, 0.8), (-78, -98, 0.75)):
        for a in (-70, -35, 0, 35, 70, 110, 145):
            b += f'<ellipse cx="{cx}" cy="{cy - 20*s}" rx="{7*s:.1f}" ry="{22*s:.1f}" fill="{V1_ if a % 2 else V2_}" transform="rotate({a} {cx} {cy})"/>'
        b += C(cx, cy, 10 * s, V3_)
    return b


X_S, Y_S, S_S = 290, 150, 0.84
# cabosses : suspendues au tronc et aux branches, sur les côtés (pas derrière le tronc)
CABOSSES = ((-11, -34, 12), (12, -50, -12), (-10, -64, 14), (-30, -92, 22), (26, -96, -20))


def cabosse(x, y, r, c):
    return f'<g transform="translate({x} {y}) rotate({r})"><path d="M0.0 -2Q-8 6 -7 18Q-5 30 0 32Q5 30 7 18Q8 6 0 -2Z" fill="{c}"/><path d="M-3 2V28M3 2V28" stroke="#00000022" stroke-width="1.4"/><path d="M0.0 -5V0" stroke="#4E331C" stroke-width="2"/></g>'


CAB_FIXE = G(''.join(cabosse(x, y, r, c) for (x, y, r), c in zip(CABOSSES, ('#E8A23A', '#D9822B', '#C9C24A', '#E8A23A', '#E0B84A'))), X_S, Y_S, S_S)
PAPILLON_FIXE = G(D('M0.0 0Q-10 -12 -14 -2Q-10 6 0 0Q10 6 14 -2Q10 -12 0 0Z', '#FFFFFF') + L('M0.0 -3V4', '#3D3400', 1.6), 352, 56, 0.9, -12)
S3 = Scene('j', fond=fond_s, sujet=cacaoyer(qj), x=X_S, y=Y_S, s=S_S, haut=140, bas='#7FA33A', entree='grandit', mystere='visible', vie='balance',
           fixe=CAB_FIXE, eclat=(), cx=290, sol=148, ysol=770, z1=1.2)
# Vidéo : les cabosses mûrissent (du vert au doré) une à une ; un papillon blanc traverse la forêt ; les feuilles du fond bougent peu
CAB_VIF = """(()=>{const L=[%L%];const v=[[232,162,58],[217,130,43],[201,194,74],[232,162,58],[224,184,74]];let o='';L.forEach((c,k)=>{const d=0.6+k*0.5;const m=Math.max(0,Math.min(1,(t-d)/1.6));const g=[90,150,60], w=v[k];const col=`rgb(${Math.round(g[0]+(w[0]-g[0])*m)},${Math.round(g[1]+(w[1]-g[1])*m)},${Math.round(g[2]+(w[2]-g[2])*m)})`;const sw=2.5*Math.sin(t*1.6+k);o+=`<g transform="translate(%X% %Y%) scale(%S%)"><g transform="translate(${c[0]} ${c[1]}) rotate(${(c[2]+sw).toFixed(1)})"><path d="M0.0 -2Q-8 6 -7 18Q-5 30 0 32Q5 30 7 18Q8 6 0 -2Z" fill="${col}"/><path d="M-3 2V28M3 2V28" stroke="#00000022" stroke-width="1.4"/><path d="M0.0 -5V0" stroke="#4E331C" stroke-width="2"/></g></g>`});return o})()""".replace('%L%', ','.join(f'[{x},{y},{r}]' for x, y, r in CABOSSES)).replace('%X%', str(X_S)).replace('%Y%', str(Y_S)).replace('%S%', str(S_S))
PAPILLON_VIF = """(()=>{const p=(t*0.09)%1;const x=-40+p*680, y=70+Math.sin(t*1.7)*18;const a=Math.abs(Math.sin(t*14));return `<g transform="translate(${x.toFixed(1)} ${y.toFixed(1)}) rotate(-10)"><g transform="scale(${(0.35+0.65*a).toFixed(2)} 1)"><path d="M0.0 0Q-10 -12 -14 -2Q-10 6 0 0Q10 6 14 -2Q10 -12 0 0Z" fill="#FFFFFF"/></g><path d="M0.0 -3V4" stroke="#3D3400" stroke-width="1.6"/></g>`})()"""
S3.d['vif'] = CAB_VIF

SCENES = [S1, S2, S3]
def f1(n): return S1.image(n)
def f2(n): return S2.image(n)
def f3(n): return S3.image(n)


# ===== Vidéos : scènes V1 à V3 (après le relecteur des vidéos ; les slides gardent S1 à S3) =====
import copy
from scenes import etendre
# France : le micro du discours posé sur le bureau, qui « parle » après la révélation ; feu d'artifice dans la fenêtre à minuit ;
# drapeaux qui ondulent franchement, rideaux qui bougent
V1 = copy.deepcopy(S1)
MICRO_X, MICRO_Y = X_F + 44, Y_F - 52
MICRO_VIF = """(()=>{const e=eo(Math.max(0,Math.min(1,(t-T1+0.2)/0.5)));let o=`<g transform="translate(MX MY) scale(${(0.2+0.8*e).toFixed(2)})"><rect x="-9" y="-4" width="18" height="4" rx="2" fill="#B98424"/><path d="M0 -4Q-2 -14 4 -22" stroke="#B98424" stroke-width="2.5" fill="none" stroke-linecap="round"/><rect x="0" y="-36" width="10" height="16" rx="5" fill="#3A0A22" transform="rotate(20 5 -28)"/></g>`;if(t>T1+0.4){for(let k=0;k<3;k++){const p=((t*1.1+k/3)%1);o+=`<path d="M${(MX+12+p*16).toFixed(1)} ${(MY-40-p*4).toFixed(1)}q${(6+p*6).toFixed(1)} ${(8+p*5).toFixed(1)} 0 ${(16+p*10).toFixed(1)}" stroke="#FFE9F2" stroke-width="2.2" fill="none" stroke-linecap="round" opacity="${(0.9*(1-p)).toFixed(2)}"/>`}}return o})()""".replace('MX', str(MICRO_X)).replace('MY', str(MICRO_Y))
ARTIFICE_F = """(()=>{if(t<T1-0.1)return '';let o='';const B=[[266,48,0],[318,40,0.7],[296,92,1.4]];B.forEach((b,k)=>{const p=((t-T1+b[2]+0.1)%2.1)/2.1;if(p<0||p>0.75)return;const r=3+15*Math.sqrt(p);const a=Math.max(0,1-p/0.75);for(let j=0;j<10;j++){const an=j*Math.PI/5;o+=`<circle cx="${(b[0]+Math.cos(an)*r).toFixed(1)}" cy="${(b[1]+Math.sin(an)*r).toFixed(1)}" r="1.9" fill="${k%2?'#FFD23C':'#F2A9C6'}" opacity="${a.toFixed(2)}"/>`}});return o})()"""
DRAPEAUX_VIF2 = DRAPEAUX_VIF.replace('skewY(${(2.2*k).toFixed(2)})', 'skewY(${(6*k).toFixed(2)}) scale(${(1-0.08*Math.abs(k)).toFixed(3)} 1)').replace('skewY(${(-2.2*k2).toFixed(2)})', 'skewY(${(-6*k2).toFixed(2)}) scale(${(1-0.08*Math.abs(k2)).toFixed(3)} 1)')
V1.d['vif'] = ETOILES_VIF + '+' + ARTIFICE_F + '+' + DRAPEAUX_VIF2 + '+' + PENDULE_VIF + '+' + MICRO_VIF

# Monde : montagne plus sombre avec un sommet, deux maisons du village au fond à gauche, la coulée descend jusqu'à la révélation
V2 = copy.deepcopy(S2)
MONT_V = D('M60 150L170 112L260 80L330 46L390 22L420 14L452 26L520 40L640 30V176H60Z', '#A9BCCB') + D('M390 22L420 14L452 26L436 30L420 24L404 32Z', '#FFFFFF')
MAISONS_V = ''.join(G(R(-16, -22, 32, 22, '#7A4E34') + D('M-21 -22L0 -36L21 -22Z', '#4E6A80') + D('M-23 -21L0 -38L23 -21Q14 -26 0 -32Q-14 -26 -23 -21Z', NEIGE_B) + R(-5, -15, 10, 8, '#3E5466'), x, 148, k) for x, k in ((120, 0.8), (160, 0.9)))
V2.d['fond'] = etendre(MONT_V) + V2.d['fond'] + MAISONS_V
V2.d['vif'] = COULEE_VIF.replace('t/(T1-0.2)', 't/T1').replace('fill="#FFFFFF"/>`;const fx', 'fill="#FFFFFF" stroke="#C3D4E2" stroke-width="2"/>`;const fx')

# Le smile : une vraie lisière de forêt derrière le cacaoyer
V3 = copy.deepcopy(S3)
FORET_V = ''.join(C(x, 118 + (k % 3) * 6, 26 + (k % 2) * 6, (V1_, V2_, V3_)[k % 3]) for k, x in enumerate(range(-40, 660, 34))) + R(0, 118, 540, 30, V1_)
V3.d['fond'] = etendre(FORET_V) + V3.d['fond']

SCENES = [V1, V2, V3]
