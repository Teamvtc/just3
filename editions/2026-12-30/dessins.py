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


# ===== v2 des vidéos (Simon, 30/12 vers 9 h 55) : « cigarette mal faite », « un petit truc sur l'argent (le prix qui augmente) »,
# « coffre moyennement fait », « éprouvettes à refaire (liquide le même dans chacune des trois et pile au niveau du truc qui les tient) ».

# France : vraie cigarette (filtre liège moucheté, bague dorée, papier, braise et cendre) posée dans l'encoche d'un cendrier ;
# à gauche, une pile de pièces qui grandit : une pièce tombe toutes les quelques secondes.
def table_cendrier_v2(q):
    """Table ronde de terrasse, cendrier à encoches et cigarette (le bout x 16 à 40 est un trou, dessiné dans `vif`) ; trou aussi pour la pile de pièces (x -62 à -38)."""
    pale, soft, mid, ink = q['pale'], q['soft'], q['mid'], q['ink']
    b = '<ellipse cx="0.0" cy="-2" rx="26" ry="5" fill="%s"/>' % ink + R(-4, -60, 8, 58, ink)
    b += D('M-66 -62A66 13 0 0 0 66 -62V-56A66 13 0 0 1 -66 -56Z', mid)
    import math
    def trou(x0, x1, y0, y1, n=12):
        """Trou dans le plateau : le rectangle (x0..x1, y0..y1) coupé par l'ellipse du plateau (sinon evenodd remplit ce qui dépasse)."""
        xs = [x0 + (x1 - x0) * i / n for i in range(n + 1)]
        h = lambda x: 13 * math.sqrt(max(0.0, 1 - (x / 66) ** 2))
        haut = [(x, max(y0, -62 - h(x))) for x in xs]
        bas = [(x, min(y1, -62 + h(x))) for x in reversed(xs)]
        return 'M' + 'L'.join(f'{x:.2f} {y:.2f}' for x, y in haut + bas) + 'Z'
    b += D('M-66 -62A66 13 0 1 0 66 -62A66 13 0 1 0 -66 -62Z ' + trou(16, 41, -79, -69) + ' ' + trou(-62, -38, -76, -55), pale, 'fill-rule="evenodd"')
    # cendrier : socle, rebord, cuvette, deux encoches
    b += '<ellipse cx="-6" cy="-64" rx="25" ry="7.5" fill="%s"/>' % mid + '<ellipse cx="-6" cy="-67" rx="25" ry="7.5" fill="%s"/>' % soft
    b += '<ellipse cx="-6" cy="-68" rx="18" ry="4.8" fill="%s"/>' % mid + '<ellipse cx="-6" cy="-67.4" rx="14" ry="3.2" fill="%s"/>' % ink
    b += R(13, -71, 6, 4, mid, 1) + R(-31, -71, 6, 4, mid, 1)
    # cigarette : filtre (liège moucheté), bague dorée, papier
    b += R(-30, -78, 17, 8, '#E39A3B', 1.4) + ''.join(C(x, y, 0.9, '#B8742A') for x, y in ((-27, -76), (-23, -73), (-19, -76.5), (-16, -72.5), (-25, -71.5), (-20, -74)))
    b += R(-13.5, -78, 2, 8, '#F2C14E') + R(-11.5, -78, 28, 8, '#FFFFFF') + L('M-11 -70.6H16', '#E6D9DF', 1.2)
    return b

PIECES = """(()=>{const F=(FIN||18.6);const X=(x)=>(%X0%+%S%*x);const Y=(y)=>(%Y0%+%S%*y);const S=%S%;
let o=`<ellipse cx="${X(0).toFixed(1)}" cy="${Y(-62).toFixed(1)}" rx="${(66*S).toFixed(1)}" ry="${(13*S).toFixed(1)}" fill="%PALE%"/>`;
const u=4*Math.min(t,F-0.01)/F;const n=3+Math.floor(u);const ph=u-Math.floor(u);
const piece=(cx,yb)=>`<rect x="${X(cx-9).toFixed(1)}" y="${Y(yb-3.6).toFixed(1)}" width="${(18*S).toFixed(1)}" height="${(3.6*S).toFixed(1)}" fill="#C9962E"/><ellipse cx="${X(cx).toFixed(1)}" cy="${Y(yb).toFixed(1)}" rx="${(9*S).toFixed(1)}" ry="${(2.6*S).toFixed(1)}" fill="#C9962E"/><ellipse cx="${X(cx).toFixed(1)}" cy="${Y(yb-3.6).toFixed(1)}" rx="${(9*S).toFixed(1)}" ry="${(2.6*S).toFixed(1)}" fill="#F2C14E"/><ellipse cx="${X(cx).toFixed(1)}" cy="${Y(yb-3.6).toFixed(1)}" rx="${(5.5*S).toFixed(1)}" ry="${(1.4*S).toFixed(1)}" fill="#FFE08A"/>`;
for(let k=0;k<n;k++){o+=piece(-50,-58-k*3.6)}
if(t<F-0.3){const p=Math.min(1,ph/0.35);const yb=-58-n*3.6;const y=yb-60*(1-p*p);if(p<1||ph<0.5){o+=piece(-50,y)}}
return o})()""".replace('%X0%', f'{X_F}').replace('%Y0%', f'{Y_F}').replace('%S%', f'{S_F}').replace('%PALE%', P['r']['pale']).replace('\n', '')
BRULE2 = """(()=>{const F=(FIN||18.6);const e=38-12*Math.min(1,t/F);const X=(x)=>(%X0%+%S%*x).toFixed(1);const Y=(y)=>(%Y0%+%S%*y).toFixed(1);const a=0.55+0.45*Math.abs(Math.sin(t*2.1));
let o=`<rect x="${X(16)}" y="${Y(-78)}" width="${(%S%*(e-16)).toFixed(1)}" height="${(%S%*8).toFixed(1)}" fill="#FFFFFF"/>`;
o+=`<path d="M${X(16)} ${Y(-70.6)}H${X(e)}" stroke="#E6D9DF" stroke-width="1.8"/>`;
o+=`<rect x="${X(e)}" y="${Y(-78)}" width="${(%S%*(40-e)).toFixed(1)}" height="${(%S%*8).toFixed(1)}" rx="${(%S%*2.5).toFixed(1)}" fill="#8E8A8C"/>`;
o+=`<path d="M${X(Math.min(e+3,38))} ${Y(-76)}H${X(Math.min(e+7,38.5))}M${X(Math.min(e+5,38))} ${Y(-73)}H${X(Math.min(e+9,38.5))}" stroke="#B9B4B6" stroke-width="1.6"/>`;
o+=`<rect x="${X(e-1)}" y="${Y(-78)}" width="${(%S%*2.6).toFixed(1)}" height="${(%S%*8).toFixed(1)}" fill="#FF6A3D" opacity="${a.toFixed(2)}"/><circle cx="${X(e)}" cy="${Y(-74)}" r="8" fill="#FF6A3D" opacity="${(a*0.3).toFixed(2)}"/>`;
for(let k=0;k<6;k++){const p=((t*0.28+k/6)%1);const x=%X0%+%S%*(e+2)+p*26+Math.sin(t*1.6+k*1.9)*6*p;const y=%Y0%+%S%*(-80)-p*34;const r=2.5+p*6;o+=`<circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="${r.toFixed(1)}" fill="#FFE9F2" opacity="${(0.6*(1-p)).toFixed(2)}"/>`}
return o})()""".replace('%X0%', f'{X_F}').replace('%Y0%', f'{Y_F}').replace('%S%', f'{S_F}').replace('\n', '')
W1 = Scene('r', fond=fond_f, sujet=table_cendrier_v2(P['r']), x=X_F, y=Y_F, s=S_F, haut=92, bas=SOL_F, entree='grandit', mystere='ombre', vie='fixe',
           vif=ETOILES + '+' + PIECES + '+' + BRULE2, fixe=ETOILES_FIXE, eclat=(), cx=300, sol=150, ysol=745, z1=1.35)


# Monde : coffre en volume (dessus et côté), cadre biseauté autour de l'ouverture, étagères, pieds ;
# la porte, épaisse, montre sa face intérieure (panneau, trois pênes), et s'ouvre peu à peu.
def coffre_v2(q):
    """Coffre-fort en volume, 140 de large, 132 de haut ; l'ouverture (x -44 à 44, y -104 à -24) est un trou éclairé dans `vif`, porte dans `vif`. Ancrage : sol, milieu de la face."""
    face, cote, dessus, biseau, ink = '#2F5D80', '#1F4563', '#4A86B0', '#3E78A3', q['ink']
    b = D('M-56 -116L-42 -126H70L56 -116Z', dessus) + D('M56 -116L70 -126V-20L56 -10Z', cote)
    b += D('M-50 -116H50A6 6 0 0 1 56 -110V-16A6 6 0 0 1 50 -10H-50A6 6 0 0 1 -56 -16V-110A6 6 0 0 1 -50 -116Z M-44 -104V-24H44V-104Z', face, 'fill-rule="evenodd"')
    b += D('M-50 -110H50V-16H-50Z M-44 -104V-24H44V-104Z', biseau, 'fill-rule="evenodd"')                      # cadre biseauté
    b += R(-48, -10, 16, 8, ink, 2) + R(32, -10, 16, 8, ink, 2) + D('M56 -10L70 -20V-14L62 -6Z', ink)          # pieds
    b += R(-59, -100, 5, 14, ink, 1.5) + R(-59, -40, 5, 14, ink, 1.5)                                          # charnières
    return b

INT2 = (lambda X0, Y0, S: f'<rect x="{X0 - 44 * S:.1f}" y="{Y0 - 104 * S:.1f}" width="{88 * S:.1f}" height="{80 * S:.1f}" fill="#FFF6C9"/>'
        f'<rect x="{X0 - 44 * S:.1f}" y="{Y0 - 66 * S:.1f}" width="{88 * S:.1f}" height="{3 * S:.1f}" fill="#E3C94F"/>'
        f'<rect x="{X0 - 30 * S:.1f}" y="{Y0 - 36 * S:.1f}" width="{30 * S:.1f}" height="{12 * S:.1f}" fill="#F2E3A0"/>'
        f'<rect x="{X0 - 28 * S:.1f}" y="{Y0 - 40 * S:.1f}" width="{26 * S:.1f}" height="{4 * S:.1f}" fill="#E8D27C"/>')(X_M, Y_M, S_M)
LUEUR2 = """(()=>{const a=0.85+0.15*Math.sin(t*2.4);return `<g opacity="${a.toFixed(2)}">%I%</g>`})()""".replace('%I%', INT2)
PORTE2 = """(()=>{const F=(FIN||21);const th=(96+34*Math.min(1,t/F)+3*Math.sin(t*2.2))*Math.PI/180;const c=-Math.cos(th),s=Math.sin(th);const X=(x)=>(%X0%+%S%*x).toFixed(1);const Y=(y)=>(%Y0%+%S%*y).toFixed(1);
const W=106,E=12;const xa=-56,xb=-56-W*c;const yt=-116-10*s*c*2,yb=-10+8*s*c*2;const xe=xb-E*s*0.5;
let o=`<path d="M${X(xa)} ${Y(-116)}L${X(xb)} ${Y(yt)}V${Y(yb)}L${X(xa)} ${Y(-10)}Z" fill="#3E78A3"/>`;
const m=(f,y0,y1)=>[xa+(xb-xa)*f,y0+(y1-y0)*f];const p1=m(0.14,-116,yt),p2=m(0.86,-116,yt),p3=m(0.86,-10,yb),p4=m(0.14,-10,yb);
o+=`<path d="M${X(p1[0])} ${Y(p1[1]+12)}L${X(p2[0])} ${Y(p2[1]+12)}L${X(p3[0])} ${Y(p3[1]-12)}L${X(p4[0])} ${Y(p4[1]-12)}Z" fill="#35698F"/>`;
o+=`<path d="M${X(xb)} ${Y(yt)}L${X(xe)} ${Y(yt+3)}V${Y(yb-3)}L${X(xb)} ${Y(yb)}Z" fill="#1F4563"/>`;
for(const f of [0.25,0.5,0.75]){const a=m(0.2,-116+(106*f),yt+(yb-yt)*f),b2=m(0.92,-116+(106*f),yt+(yb-yt)*f);o+=`<path d="M${X(a[0])} ${Y(a[1])}L${X(b2[0])} ${Y(b2[1])}" stroke="#C9D6E0" stroke-width="${(%S%*5).toFixed(1)}" stroke-linecap="round"/>`}
return o})()""".replace('%X0%', f'{X_M}').replace('%Y0%', f'{Y_M}').replace('%S%', f'{S_M}').replace('\n', '')
W2 = Scene('b', fond=fond_m, sujet=coffre_v2(P['b']), x=X_M, y=Y_M, s=S_M, haut=128, bas='#E3F4FF', entree='grandit', mystere='ombre', vie='fixe',
           vif=NUAGES + '+' + LUEUR2 + '+' + CARRES + '+' + PORTE2, fixe=NUAGES_FIXE + INT2, eclat=(), cx=300, sol=150, ysol=740, z1=1.3)


# Le smile : éprouvettes plus hautes, trois niveaux de liquide différents, tous nettement au-dessus du portoir.
def fiole_portoir_v2(q):
    """fiole_portoir sans les éprouvettes ; portoir plus bas (barre du haut à y -34), éprouvettes dessinées derrière, dans `vif`."""
    verre, ink = '#FFFFFF', q['ink']
    b = D('M-12 -116H12V-112H8V-74L46 -8A6 6 0 0 1 41 0H-41A6 6 0 0 1 -46 -8L-8 -74V-112H-12Z M-36 -10H36L12 -48H-12Z', verre, 'fill-rule="evenodd" opacity=".95"')
    b += L('M-4 -104V-80', '#FFF6C9', 2.4)
    b += R(66, -34, 92, 8, ink, 2) + R(70, -8, 84, 8, ink, 2) + L('M72 -26V-8M152 -26V-8', ink, 3)
    return b

TUBES2 = """[[84,'#F2709C',0,-80],[110,'#3DBE8B',1,-58],[136,'#4FA9CF',2,-70]].map(([x,c,i,h])=>{const d=-8*Math.max(0,Math.sin(t*2.4-i*1.3));const X=%X0%+x;const Y=%Y0%+d;const w=1.2*Math.sin(t*3+i);
return `<rect x="${(X-6.5).toFixed(1)}" y="${(Y-100).toFixed(1)}" width="13" height="90" rx="6.5" fill="#FFFFFF"/><rect x="${(X-8).toFixed(1)}" y="${(Y-102).toFixed(1)}" width="16" height="4" rx="2" fill="#FFFFFF"/>`
+`<path d="M${(X-4.8).toFixed(1)} ${(Y+h).toFixed(1)}Q${X.toFixed(1)} ${(Y+h+2+w).toFixed(1)} ${(X+4.8).toFixed(1)} ${(Y+h).toFixed(1)}V${(Y-16).toFixed(1)}A4.8 4.8 0 0 1 ${(X-4.8).toFixed(1)} ${(Y-16).toFixed(1)}Z" fill="${c}"/>`
+`<path d="M${(X-2.6).toFixed(1)} ${(Y-94).toFixed(1)}V${(Y-60).toFixed(1)}" stroke="#FFFBE6" stroke-width="1.6" stroke-linecap="round" opacity=".8"/>`}).join('')""".replace('%X0%', f'{X_S}').replace('%Y0%', f'{Y_S}').replace('\n', '')
W3 = Scene('j', fond=fond_s, sujet=fiole_portoir_v2(P['j']), x=X_S, y=Y_S, s=S_S, haut=118, bas='#C99A5B', entree='grandit', mystere='ombre', vie='fixe',
           vif=LIQ + '+' + BULLES + '+' + TUBES2, fixe=LIQ_FIXE + BULLES_FIXE, eclat=(), cx=300, sol=150, ysol=745, z1=1.3)

SCENES = [W1, W2, W3]


# ===== v3 (Simon, 30/12 vers 10 h 15) : « le coffre est toujours mal fait avec la porte, on comprend pas très bien que c'est un coffre-fort »,
# « fermé, avec la grosse molette » ; « la cigarette est extrêmement mal faite, au pire fais un paquet de cigarettes » ; « la table aussi », « les pièces aussi ».

# France : un paquet de cigarettes neutre (brun olive, panneau blanc) posé sur un comptoir, couvercle ouvert ; une cigarette remonte peu à peu ;
# à droite, une pile de pièces bicolores (anneau argent, cœur doré, tranche striée) qui grandit.
SOL_F3 = '#5A2240'
fond_f3 = D('M0 132Q150 122 300 128T540 124V176H0Z', '#9E4570') + R(0, 146, 540, 30, SOL_F3) + R(0, 142, 540, 6, '#E7B9CF') + R(0, 148, 540, 2, '#B25C86')

def paquet_face(q):
    """Paquet de cigarettes vu de trois quarts, sans couvercle (couvercle et cigarettes dans `vif`, derrière le bord du haut) : face 66 × 92, côté 14. Ancrage : sol, milieu de la face."""
    face, cote, bande, panneau, ink = '#5E5142', '#463B2F', '#6F6151', '#F4EFE8', q['ink']
    b = D('M33 0L47 -7V-99L33 -92Z', cote)
    b += R(-33, -92, 66, 92, face, 2)
    b += R(-33, -92, 66, 16, bande, 2) + L('M-33 -76H33', '#4A3F33', 1.4)          # haut du paquet (partie du couvercle restée en façade)
    b += R(-25, -64, 50, 40, panneau, 2) + R(-25, -64, 50, 6, '#E2DACE', 2)       # panneau clair, sans texte
    return b

X_F3, Y_F3, S_F3 = 270, 146, 1.0
PAQ = """(()=>{const F=(FIN||18.6);const X=(x)=>(%X0%+%S%*x).toFixed(1);const Y=(y)=>(%Y0%+%S%*y).toFixed(1);
let o=`<path d="M${X(-33)} ${Y(-92)}L${X(-28)} ${Y(-128)}H${X(46)}L${X(47)} ${Y(-99)}L${X(33)} ${Y(-92)}Z" fill="#5E5142"/>`;
o+=`<path d="M${X(-30)} ${Y(-94)}L${X(-26)} ${Y(-124)}H${X(42)}L${X(43)} ${Y(-98)}Z" fill="#EFE6D6"/>`;
o+=`<path d="M${X(-33)} ${Y(-92)}L${X(-29)} ${Y(-98)}H${X(43)}L${X(47)} ${Y(-99)}L${X(33)} ${Y(-92)}Z" fill="#D9B45A"/>`;
const u=Math.min(1,t/F);
[[-21,0],[-7,1],[7,0],[21,0]].forEach(([x,m],i)=>{const top=-104-(m?26*u:0)-(i%2)*1.5;
o+=`<rect x="${X(x-6.5)}" y="${Y(top)}" width="${(%S%*13).toFixed(1)}" height="${(%S%*(-92-top+20)).toFixed(1)}" rx="${(%S%*3).toFixed(1)}" fill="${m?'#FFFFFF':'#E39A3B'}"/>`;
o+=`<rect x="${X(x-6.5)}" y="${Y(top)}" width="${(%S%*13).toFixed(1)}" height="${(%S%*12).toFixed(1)}" rx="${(%S%*3).toFixed(1)}" fill="#E39A3B"/>`;
o+=`<ellipse cx="${X(x)}" cy="${Y(top+2.6)}" rx="${(%S%*6.5).toFixed(1)}" ry="${(%S%*2.6).toFixed(1)}" fill="#F3C27A"/><ellipse cx="${X(x)}" cy="${Y(top+2.6)}" rx="${(%S%*4.4).toFixed(1)}" ry="${(%S%*1.6).toFixed(1)}" fill="#FBE3B8"/><circle cx="${X(x-2.5)}" cy="${Y(top+7)}" r="${(%S%*1).toFixed(1)}" fill="#B8742A"/><circle cx="${X(x+2.5)}" cy="${Y(top+10)}" r="${(%S%*1).toFixed(1)}" fill="#B8742A"/>`;
if(m)o+=`<rect x="${X(x-6.5)}" y="${Y(top+12)}" width="${(%S%*13).toFixed(1)}" height="${(%S%*2).toFixed(1)}" fill="#F2C14E"/>`;});
return o})()""".replace('%X0%', f'{X_F3}').replace('%Y0%', f'{Y_F3}').replace('%S%', f'{S_F3}').replace('\n', '')
PIECES3 = """(()=>{const F=(FIN||18.6);const cx0=%X0%+%S%*88,y0=%Y0%;const S=%S%;const R=19*S,RY=5.6*S,H=4*S;
const piece=(y,dx)=>{const cx=cx0+dx;let p=`<rect x="${(cx-R).toFixed(1)}" y="${(y-H).toFixed(1)}" width="${(2*R).toFixed(1)}" height="${H.toFixed(1)}" fill="#B3B9C0"/><ellipse cx="${cx.toFixed(1)}" cy="${y.toFixed(1)}" rx="${R.toFixed(1)}" ry="${RY.toFixed(1)}" fill="#B3B9C0"/>`;
for(let k=-14;k<=14;k+=3)p+=`<path d="M${(cx+k*S).toFixed(1)} ${(y-H+Math.sqrt(Math.max(0,1-(k*S/R)**2))*RY).toFixed(1)}v${(H*0.9).toFixed(1)}" stroke="#949BA3" stroke-width="0.9"/>`;
p+=`<path d="M${(cx-R).toFixed(1)} ${y.toFixed(1)}A${R.toFixed(1)} ${RY.toFixed(1)} 0 0 0 ${(cx+R).toFixed(1)} ${y.toFixed(1)}" fill="none" stroke="#7E858D" stroke-width="1"/>`;
p+=`<ellipse cx="${cx.toFixed(1)}" cy="${(y-H).toFixed(1)}" rx="${R.toFixed(1)}" ry="${RY.toFixed(1)}" fill="#DCDFE3"/><ellipse cx="${cx.toFixed(1)}" cy="${(y-H).toFixed(1)}" rx="${(R*0.62).toFixed(1)}" ry="${(RY*0.62).toFixed(1)}" fill="#E5B44A"/><ellipse cx="${(cx-1.5*S).toFixed(1)}" cy="${(y-H-0.6*S).toFixed(1)}" rx="${(R*0.3).toFixed(1)}" ry="${(RY*0.25).toFixed(1)}" fill="#F7D98A"/>`;return p};
const J=[0,0.8,-0.6,0.5,-0.4,0.7,-0.5,0.3];
const u=4*Math.min(t,F-0.01)/F;const n=2+Math.floor(u);const ph=u-Math.floor(u);let o='';
for(let k=0;k<n;k++)o+=piece(y0-k*H,J[k]*S);
if(t<F-0.4){const p=Math.min(1,ph/0.3);const yt=y0-n*H;let y=yt-70*S*(1-p*p);if(p>=1){const b=(ph-0.3)/0.15;if(b<1)y=yt-5*S*Math.sin(Math.PI*b);}o+=piece(y,J[n%8]*S);}
return o})()""".replace('%X0%', f'{X_F3}').replace('%Y0%', f'{Y_F3}').replace('%S%', f'{S_F3}').replace('\n', '')
F3 = Scene('r', fond=fond_f3, sujet=paquet_face(P['r']), x=X_F3, y=Y_F3, s=S_F3, haut=130, bas=SOL_F3, entree='grandit', mystere='ombre', vie='fixe',
           vif=ETOILES + '+' + PAQ + '+' + PIECES3, fixe=ETOILES_FIXE, eclat=(), cx=300, sol=146, ysol=745, z1=1.3)


# Monde : coffre-fort FERMÉ, en volume, avec sa grosse molette à chiffres qui tourne et son volant à trois branches ;
# un filet de lumière sort de la fente de la porte, et des petits carrés lumineux s'en échappent.
def coffre_ferme(q):
    """Coffre-fort fermé en volume (dessus, côté, porte en relief, charnières, pieds), trous pour la molette (-12, -62, r 21), le volant (28, -62, r 15) et la fente de la porte (x 47 à 49), dessinés dans `vif`. 126 de large, 126 de haut. Ancrage : sol, milieu de la face."""
    face, cote, dessus, porte, ink = '#2F5D80', '#1F4563', '#4A86B0', '#3E78A3', q['ink']
    circ = lambda cx, cy, r: f'M{cx - r} {cy}A{r} {r} 0 1 0 {cx + r} {cy}A{r} {r} 0 1 0 {cx - r} {cy}Z'
    b = D('M-56 -116L-44 -126H68L56 -116Z', dessus) + D('M56 -116L68 -126V-20L56 -10Z', cote)
    b += D('M-50 -116H50A6 6 0 0 1 56 -110V-16A6 6 0 0 1 50 -10H-50A6 6 0 0 1 -56 -16V-110A6 6 0 0 1 -50 -116Z M47 -106H49V-20H47Z ' + circ(-12, -62, 21) + ' ' + circ(28, -62, 15), face, 'fill-rule="evenodd"')
    b += D('M-44 -106H47V-20H-44Z ' + circ(-12, -62, 21) + ' ' + circ(28, -62, 15), porte, 'fill-rule="evenodd"')
    b += L('M-44 -106H47', '#5B97C2', 2) + L('M-44 -106V-20', '#5B97C2', 2)                                      # arête éclairée de la porte
    b += D('M-12 -88L-16 -94H-8Z', '#FFFFFF')                                                                     # repère de la molette
    b += R(-60, -98, 6, 16, ink, 2) + R(-60, -44, 6, 16, ink, 2)                                                  # charnières
    b += R(-48, -10, 16, 8, ink, 2) + R(32, -10, 16, 8, ink, 2) + D('M56 -10L68 -20V-14L62 -6Z', ink)              # pieds
    return b

MOLETTE = """(()=>{const X=%X0%,Y=%Y0%,S=%S%;const a=60*Math.sin(t*0.9)+25*Math.sin(t*2.3);const b=t*25;
const mx=X-12*S,my=Y-62*S,vx=X+28*S,vy=Y-62*S;
let o=`<rect x="${(X+46*S).toFixed(1)}" y="${(Y-107*S).toFixed(1)}" width="${(4*S).toFixed(1)}" height="${(88*S).toFixed(1)}" fill="#FFE27A" opacity="${(0.75+0.25*Math.sin(t*3)).toFixed(2)}"/>`;
o+=`<circle cx="${mx}" cy="${my}" r="${(21*S).toFixed(1)}" fill="#1F4563"/><g transform="translate(${mx} ${my}) rotate(${a.toFixed(1)})"><circle r="${(18.5*S).toFixed(1)}" fill="#D6E3EC"/>`;
for(let k=0;k<24;k++){const L=k%6==0?6:3;o+=`<path d="M0 ${(-18*S).toFixed(1)}v${(L*S).toFixed(1)}" stroke="#2F5D80" stroke-width="${k%6==0?1.8:1}" transform="rotate(${k*15})"/>`}
o+=`<circle r="${(9*S).toFixed(1)}" fill="#9DB4C6"/><circle r="${(5*S).toFixed(1)}" fill="#5C7A90"/><path d="M0 ${(-9*S).toFixed(1)}V${(-4*S).toFixed(1)}" stroke="#FFFFFF" stroke-width="1.8"/></g>`;
o+=`<circle cx="${vx}" cy="${vy}" r="${(15*S).toFixed(1)}" fill="#1F4563"/><g transform="translate(${vx} ${vy}) rotate(${b.toFixed(1)})">`;
for(let k=0;k<3;k++){o+=`<g transform="rotate(${k*120})"><path d="M0 0V${(-11*S).toFixed(1)}" stroke="#C9D6E0" stroke-width="${(3.4*S).toFixed(1)}" stroke-linecap="round"/><circle cy="${(-12*S).toFixed(1)}" r="${(2.8*S).toFixed(1)}" fill="#E8EEF2"/></g>`}
o+=`<circle r="${(4.5*S).toFixed(1)}" fill="#C9D6E0"/></g>`;return o})()""".replace('%X0%', f'{X_M}').replace('%Y0%', f'{Y_M}').replace('%S%', f'{S_M}').replace('\n', '')
CARRES3 = """(()=>{let o='';for(let k=0;k<9;k++){const p=((t*0.2+k/9)%1);const x=%X%+p*150+Math.sin(k*2.3)*6;const y=%Y%-p*30+Math.sin(t*1.3+k)*5;const c=(k%3==0)?'#FFC93C':(k%3==1?'#FFFFFF':'#BFE6FF');const a=Math.min(1,p*6)*(1-p);o+=`<rect x="${x.toFixed(1)}" y="${y.toFixed(1)}" width="6" height="6" rx="1.5" fill="${c}" opacity="${a.toFixed(2)}"/>`}return o})()""".replace('%X%', f'{X_M + 58 * S_M:.1f}').replace('%Y%', f'{Y_M - 70 * S_M:.1f}')
M3 = Scene('b', fond=fond_m, sujet=coffre_ferme(P['b']), x=X_M, y=Y_M, s=S_M, haut=128, bas='#E3F4FF', entree='grandit', mystere='ombre', vie='fixe',
           vif=NUAGES + '+' + MOLETTE + '+' + CARRES3, fixe=NUAGES_FIXE, eclat=(), cx=300, sol=150, ysol=740, z1=1.3)

SCENES = [F3, M3, W3]


# ===== v4 (Simon, 30/12 vers 11 h 45) : « le coffre de Gemini, il faudrait qu'il s'entrouvre légèrement à la fin, ou vers le milieu » ;
# « les pièces tombent trop lentement, elles flottent dans l'air ».
# France : mêmes paquet et pièces, mais chaque pièce tombe de haut en 0,35 s (accélération), avec un petit rebond.
PIECES4 = PIECES3.replace(
    "if(t<F-0.4){const p=Math.min(1,ph/0.3);const yt=y0-n*H;let y=yt-70*S*(1-p*p);if(p>=1){const b=(ph-0.3)/0.15;if(b<1)y=yt-5*S*Math.sin(Math.PI*b);}o+=piece(y,J[n%8]*S);}",
    "{const P=F/4;const tau=ph*P-(P-0.55);const yt=y0-n*H;if(tau>0&&t<F-0.6){let y;if(tau<0.35){const p=tau/0.35;y=yt-170*S*(1-p*p);}else{const b=(tau-0.35)/0.14;y=b<1?yt-4*S*Math.sin(Math.PI*b):yt;}o+=piece(y,J[n%8]*S);}}")
assert PIECES4 != PIECES3
F4 = Scene('r', fond=fond_f3, sujet=paquet_face(P['r']), x=X_F3, y=Y_F3, s=S_F3, haut=130, bas=SOL_F3, entree='grandit', mystere='ombre', vie='fixe',
           vif=ETOILES + '+' + PAQ + '+' + PIECES4, fixe=ETOILES_FIXE, eclat=(), cx=300, sol=146, ysol=745, z1=1.3)

# Monde : la porte entière est un trou dans le coffre ; elle est dessinée dans `vif` (molette et volant compris)
# et s'entrouvre d'environ 35° juste après le début de la deuxième page, sur la lumière de l'intérieur.
def coffre_ferme_v4(q):
    """coffre_ferme, mais avec toute la porte (x -44 à 47, y -106 à -20) en trou, dessinée dans `vif`."""
    face, cote, dessus, ink = '#2F5D80', '#1F4563', '#4A86B0', q['ink']
    b = D('M-56 -116L-44 -126H68L56 -116Z', dessus) + D('M56 -116L68 -126V-20L56 -10Z', cote)
    b += D('M-50 -116H50A6 6 0 0 1 56 -110V-16A6 6 0 0 1 50 -10H-50A6 6 0 0 1 -56 -16V-110A6 6 0 0 1 -50 -116Z M-44 -106H49V-20H-44Z', face, 'fill-rule="evenodd"')
    b += R(-60, -98, 6, 16, ink, 2) + R(-60, -44, 6, 16, ink, 2)
    b += R(-48, -10, 16, 8, ink, 2) + R(32, -10, 16, 8, ink, 2) + D('M56 -10L68 -20V-14L62 -6Z', ink)
    return b

PORTE4 = """(()=>{const X0=%X0%,Y0=%Y0%,S=%S%;const k=Math.min(1,Math.max(0,(t-(T2||9.6)-0.3)/1.3));const e=k*k*(3-2*k);const th=(40*e+(k>=1?1.5*Math.sin((t-(T2||9.6))*1.7):0))*Math.PI/180;const c=Math.cos(th),s=Math.sin(th);
const a=60*Math.sin(t*0.9)+25*Math.sin(t*2.3);const b=t*25;
let o=`<rect x="${(X0-44*S).toFixed(1)}" y="${(Y0-106*S).toFixed(1)}" width="${(93*S).toFixed(1)}" height="${(86*S).toFixed(1)}" fill="#FFF6C9"/>`;
o+=`<rect x="${(X0-44*S).toFixed(1)}" y="${(Y0-66*S).toFixed(1)}" width="${(93*S).toFixed(1)}" height="${(3*S).toFixed(1)}" fill="#E3C94F"/><rect x="${(X0+8*S).toFixed(1)}" y="${(Y0-34*S).toFixed(1)}" width="${(30*S).toFixed(1)}" height="${(14*S).toFixed(1)}" fill="#F2E3A0"/>`;
if(e<0.05)o+=`<rect x="${(X0+46*S).toFixed(1)}" y="${(Y0-107*S).toFixed(1)}" width="${(4*S).toFixed(1)}" height="${(88*S).toFixed(1)}" fill="#FFE27A" opacity="${(0.75+0.25*Math.sin(t*3)).toFixed(2)}"/>`;
o+=`<g transform="translate(${(X0-44*S).toFixed(1)} ${Y0}) scale(${(S*c).toFixed(4)} ${S})">`;
o+=`<rect x="0" y="-106" width="91" height="86" fill="#3E78A3"/><path d="M0 -106H91M0 -106V-20" stroke="#5B97C2" stroke-width="2" fill="none"/><path d="M32 -88L28 -94H36Z" fill="#FFFFFF"/>`;
o+=`<circle cx="32" cy="-62" r="21" fill="#1F4563"/><g transform="translate(32 -62) rotate(${a.toFixed(1)})"><circle r="18.5" fill="#D6E3EC"/>`;
for(let i=0;i<24;i++){const L=i%6==0?6:3;o+=`<path d="M0 -18v${L}" stroke="#2F5D80" stroke-width="${i%6==0?1.8:1}" transform="rotate(${i*15})"/>`}
o+=`<circle r="9" fill="#9DB4C6"/><circle r="5" fill="#5C7A90"/><path d="M0 -9V-4" stroke="#FFFFFF" stroke-width="1.8"/></g>`;
o+=`<circle cx="72" cy="-62" r="15" fill="#1F4563"/><g transform="translate(72 -62) rotate(${b.toFixed(1)})">`;
for(let i=0;i<3;i++){o+=`<g transform="rotate(${i*120})"><path d="M0 0V-11" stroke="#C9D6E0" stroke-width="3.4" stroke-linecap="round"/><circle cy="-12" r="2.8" fill="#E8EEF2"/></g>`}
o+=`<circle r="4.5" fill="#C9D6E0"/></g></g>`;
if(e>0.02){const xf=X0+S*(-44+91*c);o+=`<rect x="${xf.toFixed(1)}" y="${(Y0-106*S).toFixed(1)}" width="${(S*10*s).toFixed(1)}" height="${(86*S).toFixed(1)}" fill="#1F4563"/>`;}
return o})()""".replace('%X0%', f'{X_M}').replace('%Y0%', f'{Y_M}').replace('%S%', f'{S_M}').replace('\n', '')
CARRES4 = """(()=>{const k=Math.min(1,Math.max(0,(t-(T2||9.6)-0.6)/1.2));let o='';const n=4+Math.round(8*k);for(let j=0;j<n;j++){const p=((t*0.22+j/n)%1);const x=%X%+p*150+Math.sin(j*2.3)*6;const y=%Y%-p*34+Math.sin(t*1.3+j)*5+(j%3)*8;const c=(j%3==0)?'#FFC93C':(j%3==1?'#FFFFFF':'#BFE6FF');const a=Math.min(1,p*6)*(1-p);o+=`<rect x="${x.toFixed(1)}" y="${y.toFixed(1)}" width="6" height="6" rx="1.5" fill="${c}" opacity="${a.toFixed(2)}"/>`}return o})()""".replace('%X%', f'{X_M + 50 * S_M:.1f}').replace('%Y%', f'{Y_M - 74 * S_M:.1f}')
M4 = Scene('b', fond=fond_m, sujet=coffre_ferme_v4(P['b']), x=X_M, y=Y_M, s=S_M, haut=128, bas='#E3F4FF', entree='grandit', mystere='ombre', vie='fixe',
           vif=NUAGES + '+' + PORTE4 + '+' + CARRES4, fixe=NUAGES_FIXE, eclat=(), cx=300, sol=150, ysol=740, z1=1.3)

SCENES = [F4, M4, W3]
