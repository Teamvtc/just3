"""Édition du 30/12/2026 : tabac (une table de terrasse la nuit, un cendrier et une cigarette qui fume), Google (un coffre-fort posé sur un nuage, porte entrouverte, des petits carrés lumineux qui s'en échappent), smile (une fiole de laboratoire qui bouillonne à côté d'un portoir à éprouvettes)."""
from dessins import *
from scenes import Scene
import banque as B

# --- France : la cigarette sur la table de terrasse
SOL_F = '#6A2A4A'
fond_f = D('M0 136Q150 126 300 132T540 128V176H0Z', '#9E4570') + R(0, 150, 540, 26, SOL_F) + R(0, 150, 540, 3, '#B25C86')
ETOILES = """[[200,24],[250,54],[470,72],[520,22],[130,112],[565,96],[-30,62],[24,126],[350,30]].map(([x,y],i)=>`<circle cx="${x}" cy="${y}" r="2.2" fill="#FFE9F2" opacity="${(0.35+0.45*Math.abs(Math.sin(t*1.4+i*1.7))).toFixed(2)}"/>`).join('')"""
ETOILES_FIXE = ''.join(C(x, y, 2.2, '#FFE9F2', 'opacity=".6"') for x, y in ((200, 24), (250, 54), (470, 72), (520, 22), (130, 112), (565, 96), (-30, 62), (24, 126), (350, 30)))


def table_cendrier(q):
    """Table ronde de terrasse (pied central), cendrier et cigarette posée sur le bord, 132 de large, 92 de haut. Ancrage : sol, milieu de la table."""
    pale, soft, mid, ink = q['pale'], q['soft'], q['mid'], q['ink']
    b = '<ellipse cx="0.0" cy="-2" rx="26" ry="5" fill="%s"/>' % ink + R(-4, -60, 8, 58, ink)                          # pied
    b += D('M-66 -62A66 13 0 0 0 66 -62V-56A66 13 0 0 1 -66 -56Z', mid)                                            # chant
    b += '<ellipse cx="0.0" cy="-62" rx="66" ry="13" fill="%s"/>' % pale                                            # plateau
    b += '<ellipse cx="-8" cy="-66" rx="22" ry="6.5" fill="%s"/>' % soft + '<ellipse cx="-8" cy="-67" rx="15" ry="4" fill="%s"/>' % mid   # cendrier
    b += R(-24, -76, 13, 7, '#E8A23A', 2) + R(-11, -76, 42, 7, '#FFFFFF', 1.5) + R(29, -76, 4, 7, '#9A9A9A', 1)       # cigarette (filtre, papier, cendre)
    # chaise bistrot à droite, dossier arrondi
    return b


X_F, Y_F, S_F = 292, 150, 1.5
TIPX, TIPY = X_F + 33 * S_F, Y_F - 72.5 * S_F
BRAISE = """(()=>{const a=0.55+0.45*Math.abs(Math.sin(t*2.1));return `<circle cx="%X%" cy="%Y%" r="5" fill="#FF6A3D" opacity="${(a*0.45).toFixed(2)}"/><circle cx="%X%" cy="%Y%" r="2.4" fill="#FF8A4D" opacity="${a.toFixed(2)}"/>`})()""".replace('%X%', f'{TIPX + 1:.1f}').replace('%Y%', f'{TIPY:.1f}')
FUMEE = """(()=>{let o='';for(let k=0;k<6;k++){const p=((t*0.28+k/6)%1);const x=%X%+p*26+Math.sin(t*1.6+k*1.9)*6*p;const y=%Y%-6-p*34;const r=2.5+p*6;o+=`<circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="${r.toFixed(1)}" fill="#FFE9F2" opacity="${(0.6*(1-p)).toFixed(2)}"/>`}return o})()""".replace('%X%', f'{TIPX + 2:.1f}').replace('%Y%', f'{TIPY:.1f}')
FUMEE_FIXE = ''.join(C(TIPX + 2 + dx, TIPY - 6 - dy, r, '#FFE9F2', f'opacity="{o}"') for dx, dy, r, o in ((2, 6, 3.2, .55), (7, 15, 4.4, .42), (12, 24, 5.6, .28)))
BRAISE_FIXE = C(TIPX + 1, TIPY, 5, '#FF6A3D', 'opacity=".4"') + C(TIPX + 1, TIPY, 2.4, '#FF8A4D')
S1 = Scene('r', fond=fond_f, sujet=table_cendrier(P['r']), x=X_F, y=Y_F, s=S_F, haut=92, bas=SOL_F, entree='grandit', mystere='ombre', vie='fixe',
           vif=ETOILES + '+' + FUMEE + '+' + BRAISE, fixe=ETOILES_FIXE + FUMEE_FIXE + BRAISE_FIXE, eclat=(), cx=300, sol=150, ysol=745, z1=1.35)


# --- Monde : le coffre-fort sur un nuage
def coffre_ouvert(q):
    """Coffre-fort carré à porte entrouverte (charnières à gauche, porte vue de biais avec sa molette et sa poignée), sur quatre pieds courts ; l'intérieur est un trou (à éclairer derrière). 150 de large, 112 de haut. Ancrage : sol, milieu du coffre."""
    corps, corps2, ink, mid = '#2F5D80', '#244B69', q['ink'], q['mid']
    b = D('M-52 -112H52A6 6 0 0 1 58 -106V-12A6 6 0 0 1 52 -6H-52A6 6 0 0 1 -58 -12V-106A6 6 0 0 1 -52 -112Z M-44 -100V-18H44V-100Z', corps, 'fill-rule="evenodd"')
    b += R(-58, -24, 116, 4, corps2) + R(-50, -6, 12, 6, ink, 2) + R(38, -6, 12, 6, ink, 2)                           # socle, pieds
    b += D('M-44 -100L-92 -110V-6L-44 -18Z', '#3E78A3') + D('M-92 -110L-98 -108V-8L-92 -6Z', corps2)                    # porte ouverte
    b += C(-68, -60, 11, '#D6EEFF') + C(-68, -60, 7, mid) + L('M-68 -71V-66M-68 -54V-49M-79 -60H-74M-62 -60H-57', ink, 1.6)   # molette
    b += L('M-82 -36L-80 -24', '#D6EEFF', 3.2) + R(-46, -96, 4, 8, ink, 1) + R(-46, -30, 4, 8, ink, 1)                 # poignée, charnières
    return b


X_M, Y_M, S_M = 300, 148, 0.84
IX0, IY0, IW, IH = X_M - 44 * S_M, Y_M - 100 * S_M, 88 * S_M, 82 * S_M
INTERIEUR = f'<rect x="{IX0:.1f}" y="{IY0:.1f}" width="{IW:.1f}" height="{IH:.1f}" fill="#FFF6C9"/>' + \
    f'<rect x="{IX0:.1f}" y="{IY0 + IH * 0.55:.1f}" width="{IW:.1f}" height="3" fill="#E3C94F"/>'
# des petits carrés lumineux sortent du coffre et s'envolent vers la droite
CARRES = """(()=>{let o='';for(let k=0;k<9;k++){const p=((t*0.2+k/9)%1);const x=%X%+p*170+Math.sin(k*2.3)*14;const y=%Y%-p*30+Math.sin(t*1.3+k)*5;const c=(k%3==0)?'#FFC93C':(k%3==1?'#FFFFFF':'#BFE6FF');const a=Math.min(1,p*6)*(1-p);o+=`<rect x="${x.toFixed(1)}" y="${y.toFixed(1)}" width="7" height="7" rx="1.5" fill="${c}" opacity="${a.toFixed(2)}"/>`}return o})()""".replace('%X%', f'{X_M:.1f}').replace('%Y%', f'{Y_M - 60:.1f}')
CARRES_FIXE = ''.join(R(X_M + dx, Y_M - 60 - dy, 7, 7, c, 1.5, f'opacity="{o}"') for dx, dy, c, o in ((34, 2, '#FFC93C', .95), (62, 8, '#FFFFFF', .85), (90, 4, '#BFE6FF', .75), (118, 14, '#FFC93C', .55)))
LUEUR = """(()=>{const a=0.85+0.15*Math.sin(t*2.4);return `<g opacity="${a.toFixed(2)}">%I%</g>`})()""".replace('%I%', INTERIEUR)
NUAGE = lambda x, y, s: G('<ellipse cx="0" cy="0" rx="26" ry="10" fill="#FFFFFF"/><ellipse cx="16" cy="-6" rx="16" ry="10" fill="#FFFFFF"/>', x, y, s)
NUAGES = """[[120,40,0.9],[470,96,0.7],[660,30,0.8]].map(([x,y,s],i)=>{const X=((x+t*6+700)%760)-110;return `<g transform="translate(${X.toFixed(1)} ${y}) scale(${s})"><ellipse cx="0" cy="0" rx="26" ry="10" fill="#FFFFFF"/><ellipse cx="16" cy="-6" rx="16" ry="10" fill="#FFFFFF"/></g>`}).join('')"""
NUAGES_FIXE = NUAGE(470, 96, 0.7)
# le grand nuage sur lequel le coffre est posé
fond_m = D('M0 150Q30 128 70 140Q100 118 150 134Q190 112 240 130Q290 110 340 130Q390 114 430 134Q480 118 510 138Q530 132 540 140V176H0Z', '#FFFFFF') + \
    D('M0 160Q60 150 130 158T270 156T410 158T540 154V176H0Z', '#E3F4FF')
S2 = Scene('b', fond=fond_m, sujet=coffre_ouvert(P['b']), x=X_M, y=Y_M, s=S_M, haut=114, bas='#E3F4FF', entree='grandit', mystere='ombre', vie='fixe',
           vif=NUAGES + '+' + LUEUR + '+' + CARRES, fixe=NUAGES_FIXE + INTERIEUR, eclat=(), cx=300, sol=150, ysol=740, z1=1.3)


# --- Le smile : la fiole qui bouillonne sur la paillasse
def fiole_portoir(q):
    """Fiole conique de laboratoire (erlenmeyer, verre clair, le liquide est un trou à remplir derrière) et portoir à trois éprouvettes colorées à droite, 190 de large, 116 de haut. Ancrage : sol, milieu de la fiole."""
    verre, ink = '#FFFFFF', q['ink']
    # verre : contour épais avec le liquide en trou
    b = D('M-12 -116H12V-112H8V-74L46 -8A6 6 0 0 1 41 0H-41A6 6 0 0 1 -46 -8L-8 -74V-112H-12Z M-36 -10H36L12 -48H-12Z', verre, 'fill-rule="evenodd" opacity=".95"')
    b += L('M-4 -104V-80', '#FFF6C9', 2.4)                                                                          # reflet
    # portoir à éprouvettes
    b += R(66, -46, 92, 8, ink, 2) + R(70, -8, 84, 8, ink, 2) + L('M72 -38V-8M152 -38V-8', ink, 3)
    for i, (x, c) in enumerate(((84, '#F2709C'), (110, '#3DBE8B'), (136, '#4FA9CF'))):
        b += R(x - 6, -84, 12, 68, '#FFFFFF', 6) + R(x - 4.5, -46 + i * 4, 9, 28 - i * 4, c, 4.5)
    return b


X_S, Y_S, S_S = 272, 150, 1.0
LIQ = """(()=>{const h=0.5+0.5*Math.sin(t*1.1);const yt=%Y%-48+3*h;const w=Math.sin(t*3)*2.5;let o=`<path d="M%XL% %YB%H%XR%L%XT% ${yt.toFixed(1)}Q%X% ${(yt+w).toFixed(1)} ${(%X%-12).toFixed(1)} ${yt.toFixed(1)}Z" fill="#3DBE8B"/>`;for(let k=0;k<7;k++){const p=((t*0.5+k/7)%1);const x=%X%+Math.sin(k*2.1)*16*(1-p*0.6);const y=%Y%-12-p*36;o+=`<circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="${(1.6+k%3).toFixed(1)}" fill="#BFF2DA" opacity="${(0.9*(1-p)).toFixed(2)}"/>`}return o})()"""
LIQ = LIQ.replace('%YB%', f'{Y_S - 10:.1f}').replace('%XT%', f'{X_S + 12:.1f}').replace('%XL%', f'{X_S - 38:.1f}').replace('%XR%', f'{X_S + 38:.1f}').replace('%X%', f'{X_S:.1f}').replace('%Y%', f'{Y_S:.1f}')
BULLES = """(()=>{let o='';for(let k=0;k<6;k++){const p=((t*0.35+k/6)%1);const x=%X%+Math.sin(t*1.7+k*2.2)*8*p;const y=%Y%-118-p*60;const r=3+p*5;o+=`<circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="${r.toFixed(1)}" fill="#FFFFFF" opacity="${(0.75*(1-p)).toFixed(2)}"/>`}return o})()""".replace('%X%', f'{X_S:.1f}').replace('%Y%', f'{Y_S:.1f}')
LIQ_FIXE = D(f'M{X_S - 38} {Y_S - 10}H{X_S + 38}L{X_S + 12} {Y_S - 47}H{X_S - 12}Z', '#3DBE8B') + \
    ''.join(C(X_S + dx, Y_S - dy, r, '#BFF2DA', 'opacity=".85"') for dx, dy, r in ((-8, 22, 2.6), (6, 30, 1.8), (-2, 38, 2.2)))
BULLES_FIXE = ''.join(C(X_S + dx, Y_S - 118 - dy, r, '#FFFFFF', f'opacity="{o}"') for dx, dy, r, o in ((0, 6, 3.4, .7), (4, 17, 4.4, .5)))
SOLEIL = """(()=>{const y=100-8*Math.min(1,t/(T1||3.6));return `<circle cx="468" cy="${y.toFixed(1)}" r="30" fill="#FFC93C" opacity=".25"/><circle cx="468" cy="${y.toFixed(1)}" r="21" fill="#FFC93C"/>`})()"""
SOLEIL_FIXE = C(468, 92, 30, '#FFC93C', 'opacity=".25"') + C(468, 92, 21, '#FFC93C')
fond_s = R(0, 150, 540, 26, '#C99A5B') + R(0, 150, 540, 4, '#E0B673') + D('M0 128Q140 118 280 126T540 120V150H0Z', '#F3D873')
S3 = Scene('j', fond=fond_s, sujet=fiole_portoir(P['j']), x=X_S, y=Y_S, s=S_S, haut=118, bas='#C99A5B', entree='grandit', mystere='ombre', vie='fixe',
           vif=LIQ + '+' + BULLES, fixe=LIQ_FIXE + BULLES_FIXE, eclat=(), cx=300, sol=150, ysol=745, z1=1.3)

SCENES = [S1, S2, S3]
def f1(n): return S1.image(n)
def f2(n): return S2.image(n)
def f3(n): return S3.image(n)


# ===== Vidéos du soir : mêmes scènes, avec une partie du sujet qui bouge (relecteur vidéo, 30/12). Les slides gardent S1 à S3.
# France : la cigarette se consume peu à peu (la braise recule, la cendre s'allonge). Le bout de la cigarette est percé dans le plateau.
def table_cendrier_v(q):
    """Comme table_cendrier, mais le bout de la cigarette (x 15 à 34) est un trou dans le plateau, dessiné derrière dans `vif`."""
    pale, soft, mid, ink = q['pale'], q['soft'], q['mid'], q['ink']
    b = '<ellipse cx="0.0" cy="-2" rx="26" ry="5" fill="%s"/>' % ink + R(-4, -60, 8, 58, ink)
    b += D('M-66 -62A66 13 0 0 0 66 -62V-56A66 13 0 0 1 -66 -56Z', mid)
    b += D('M-66 -62A66 13 0 1 0 66 -62A66 13 0 1 0 -66 -62Z M15 -76.5H35V-68.5H15Z', pale, 'fill-rule="evenodd"')
    b += '<ellipse cx="-8" cy="-66" rx="22" ry="6.5" fill="%s"/>' % soft + '<ellipse cx="-8" cy="-67" rx="15" ry="4" fill="%s"/>' % mid
    b += R(-24, -76, 13, 7, '#E8A23A', 2) + R(-11, -76, 27, 7, '#FFFFFF', 1.5)
    return b

_X = lambda x: f'{X_F + S_F * x:.1f}'
_Y = lambda y: f'{Y_F + S_F * y:.1f}'
BRULE = """(()=>{const F=(FIN||18.6);const e=33-11*Math.min(1,t/F);const X=(x)=>(%X0%+%S%*x).toFixed(1);const a=0.55+0.45*Math.abs(Math.sin(t*2.1));
let o=`<rect x="${X(15)}" y="%YT%" width="${(%S%*(e-15)).toFixed(1)}" height="%H%" fill="#FFFFFF"/>`;
o+=`<rect x="${X(e)}" y="%YT%" width="${(%S%*(33.5-e)).toFixed(1)}" height="%H%" rx="2" fill="#9A9A9A"/>`;
o+=`<circle cx="${X(e)}" cy="%YC%" r="7" fill="#FF6A3D" opacity="${(a*0.45).toFixed(2)}"/><circle cx="${X(e)}" cy="%YC%" r="3.4" fill="#FF8A4D" opacity="${a.toFixed(2)}"/>`;
for(let k=0;k<6;k++){const p=((t*0.28+k/6)%1);const x=%X0%+%S%*e+2+p*26+Math.sin(t*1.6+k*1.9)*6*p;const y=%YC%-6-p*34;const r=2.5+p*6;o+=`<circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="${r.toFixed(1)}" fill="#FFE9F2" opacity="${(0.6*(1-p)).toFixed(2)}"/>`}
return o})()""".replace('%X0%', f'{X_F}').replace('%S%', f'{S_F}').replace('%YT%', _Y(-76)).replace('%H%', f'{7 * S_F:.1f}').replace('%YC%', _Y(-72.5)).replace('\n', '')
V1 = Scene('r', fond=fond_f, sujet=table_cendrier_v(P['r']), x=X_F, y=Y_F, s=S_F, haut=92, bas=SOL_F, entree='grandit', mystere='ombre', vie='fixe',
           vif=ETOILES + '+' + BRULE, fixe=ETOILES_FIXE, eclat=(), cx=300, sol=150, ysol=745, z1=1.35)

# Monde : la porte du coffre s'ouvre peu à peu, en battant légèrement.
def coffre_sans_porte(q):
    """coffre_ouvert sans sa porte (dessinée dans `vif`)."""
    corps, corps2, ink = '#2F5D80', '#244B69', q['ink']
    b = D('M-52 -112H52A6 6 0 0 1 58 -106V-12A6 6 0 0 1 52 -6H-52A6 6 0 0 1 -58 -12V-106A6 6 0 0 1 -52 -112Z M-44 -100V-18H44V-100Z', corps, 'fill-rule="evenodd"')
    b += R(-58, -24, 116, 4, corps2) + R(-50, -6, 12, 6, ink, 2) + R(38, -6, 12, 6, ink, 2)
    b += R(-46, -96, 4, 8, ink, 1) + R(-46, -30, 4, 8, ink, 1)
    return b

PORTE = """(()=>{const F=(FIN||21);const w=14+30*Math.min(1,t/F)+3*Math.sin(t*2.2);const k=w/48;const X=(x)=>(%X0%+%S%*x).toFixed(1);const Y=(y)=>(%Y0%+%S%*y).toFixed(1);
const xa=-58,xb=-58-w;const yt=-112-8*k,yb=-6+6*k;
let o=`<path d="M${X(xa)} ${Y(-112)}L${X(xb)} ${Y(yt)}V${Y(yb)}L${X(xa)} ${Y(-6)}Z" fill="#3E78A3"/>`;
o+=`<path d="M${X(xb)} ${Y(yt)}L${X(xb-6*k)} ${Y(yt+2)}V${Y(yb-2)}L${X(xb)} ${Y(yb)}Z" fill="#244B69"/>`;
const cx=-58-w*0.5;o+=`<ellipse cx="${X(cx)}" cy="${Y(-60)}" rx="${(%S%*11*k).toFixed(1)}" ry="${(%S%*11).toFixed(1)}" fill="#D6EEFF"/><ellipse cx="${X(cx)}" cy="${Y(-60)}" rx="${(%S%*7*k).toFixed(1)}" ry="${(%S%*7).toFixed(1)}" fill="#2F7FB3"/>`;
return o})()""".replace('%X0%', f'{X_M}').replace('%Y0%', f'{Y_M}').replace('%S%', f'{S_M}').replace('\n', '')
V2 = Scene('b', fond=fond_m, sujet=coffre_sans_porte(P['b']), x=X_M, y=Y_M, s=S_M, haut=114, bas='#E3F4FF', entree='grandit', mystere='ombre', vie='fixe',
           vif=NUAGES + '+' + LUEUR + '+' + CARRES + '+' + PORTE, fixe=NUAGES_FIXE + INTERIEUR, eclat=(), cx=300, sol=150, ysol=740, z1=1.3)

# Le smile : les trois éprouvettes montent et descendent tour à tour dans leur portoir.
def fiole_portoir_v(q):
    """fiole_portoir sans les éprouvettes (dessinées derrière le portoir, dans `vif`)."""
    verre, ink = '#FFFFFF', q['ink']
    b = D('M-12 -116H12V-112H8V-74L46 -8A6 6 0 0 1 41 0H-41A6 6 0 0 1 -46 -8L-8 -74V-112H-12Z M-36 -10H36L12 -48H-12Z', verre, 'fill-rule="evenodd" opacity=".95"')
    b += L('M-4 -104V-80', '#FFF6C9', 2.4)
    b += R(66, -46, 92, 8, ink, 2) + R(70, -8, 84, 8, ink, 2) + L('M72 -38V-8M152 -38V-8', ink, 3)
    return b

TUBES = """[[84,'#F2709C',0],[110,'#3DBE8B',1],[136,'#4FA9CF',2]].map(([x,c,i])=>{const d=-9*Math.max(0,Math.sin(t*2.4-i*1.3));const X=%X0%+x;const Y=%Y0%+d;return `<rect x="${(X-6).toFixed(1)}" y="${(Y-84).toFixed(1)}" width="12" height="68" rx="6" fill="#FFFFFF"/><rect x="${(X-4.5).toFixed(1)}" y="${(Y-46+i*4).toFixed(1)}" width="9" height="${28-i*4}" rx="4.5" fill="${c}"/>`}).join('')""".replace('%X0%', f'{X_S}').replace('%Y0%', f'{Y_S}')
V3 = Scene('j', fond=fond_s, sujet=fiole_portoir_v(P['j']), x=X_S, y=Y_S, s=S_S, haut=118, bas='#C99A5B', entree='grandit', mystere='ombre', vie='fixe',
           vif=LIQ + '+' + BULLES + '+' + TUBES, fixe=LIQ_FIXE + BULLES_FIXE, eclat=(), cx=300, sol=150, ysol=745, z1=1.3)

SCENES = [V1, V2, V3]
