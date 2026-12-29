"""Édition du 29/12/2026 : paracétamol (une usine à toits en dents de scie, sa cheminée qui fume, des comprimés qui sortent sur un tapis roulant), Cuba (le phare du port de La Havane sur sa forteresse, au-dessus de la mer, son faisceau qui tourne), smile (une rangée de panneaux solaires au soleil, des reflets qui glissent sur les cellules)."""
from dessins import *
from scenes import Scene
import banque as B
from banque import melange

# --- France : l'usine de paracétamol
SOL_F = '#6A2A4A'
fond_f = D('M0 138Q150 128 300 134T540 130V176H0Z', '#9E4570') + R(0, 150, 540, 26, SOL_F) + R(0, 150, 540, 3, '#B25C86')
ETOILES = """[[200,22],[250,52],[470,70],[520,20],[130,112],[565,95],[-30,64],[20,124]].map(([x,y],i)=>`<circle cx="${x}" cy="${y}" r="2.2" fill="#FFE9F2" opacity="${(0.35+0.45*Math.abs(Math.sin(t*1.5+i*1.3))).toFixed(2)}"/>`).join('')"""
ETOILES_FIXE = ''.join(C(x, y, 2.2, '#FFE9F2', 'opacity=".6"') for x, y in ((200, 22), (250, 52), (470, 70), (520, 20), (130, 112), (565, 95), (-30, 64), (20, 124)))

def usine_dents(q):
    """Usine à toit en dents de scie (quatre dents, vitrages clairs), cheminée à droite, porte de quai à droite, 156 de large, 122 de haut. Ancrage : sol, milieu."""
    mur, mur2, vitre, fonce = '#FFE9F2', q['soft'], '#FFC93C', q['ink']
    b = R(52, -122, 16, 70, mur2) + R(50, -126, 20, 7, fonce, 2) + R(52, -104, 16, 5, q['mid'])          # cheminée
    b += R(-78, -58, 156, 58, mur)                                                                      # hall
    b += ''.join(D(f'M{x} -58V-82L{x + 39} -58Z', mur) + D(f'M{x + 1.5} -60V-78L{x + 8} -74V-60Z', vitre) for x in (-78, -39, 0, 39))
    b += ''.join(R(x, -44, 18, 14, mur2, 2) for x in (-66, -40, -14))                                   # fenêtres
    b += R(-78, -10, 156, 10, mur2) + R(40, -36, 30, 36, fonce, 2) + L('M44 -28H66M44 -20H66M44 -12H66', q['mid'], 1.6)   # socle et porte de quai
    return b

X_F, Y_F, S_F = 262, 150, 1.0
# tapis roulant qui sort de la porte de quai (x 302 à 332) jusqu'au bord, avec des comprimés blancs sécables
TAPIS = R(332, 132, 104, 6, '#3A0A22', 3) + L('M432 138V150', '#3A0A22', 3)
COMPRIMES = """(()=>{let o='';for(let k=0;k<5;k++){const x=318+((t*22+k*23.6)%118);if(x<336||x>432)continue;const a=Math.min(1,(432-x)/10);o+=`<ellipse cx="${x.toFixed(1)}" cy="127" rx="8" ry="4.6" fill="#FFFFFF" opacity="${a.toFixed(2)}"/><path d="M${(x-4).toFixed(1)} 127H${(x+4).toFixed(1)}" stroke="#F2A9C6" stroke-width="1.4" opacity="${a.toFixed(2)}"/>`}return o})()"""
COMPRIMES_FIXE = ''.join(f'<ellipse cx="{x}" cy="127" rx="8" ry="4.6" fill="#FFFFFF"/>' + L(f'M{x - 4} 127H{x + 4}', '#F2A9C6', 1.4) for x in (348, 372, 396, 420))
FUMEE = """(()=>{let o='';for(let k=0;k<5;k++){const p=((t*0.32+k/5)%1);const x=322+p*34+Math.sin(t*1.3+k)*3;const y=24-p*40;const r=7+p*13;o+=`<circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="${r.toFixed(1)}" fill="#FFE9F2" opacity="${(0.55*(1-p)).toFixed(2)}"/>`}return o})()"""
FUMEE_FIXE = C(326, 16, 8, '#FFE9F2', 'opacity=".5"')
S1 = Scene('r', fond=fond_f + TAPIS, sujet=usine_dents(P['r']), x=X_F, y=Y_F, s=S_F, haut=126, bas=SOL_F, entree='grandit', mystere='ombre', vie='fixe',
           vif=ETOILES + '+' + FUMEE + '+' + COMPRIMES, fixe=ETOILES_FIXE + FUMEE_FIXE + COMPRIMES_FIXE, eclat=(), cx=300, sol=150, ysol=745, z1=1.3)


# --- Monde : le phare du port de La Havane, sur sa forteresse
def phare_forteresse(q):
    """Phare de pierre sur une forteresse côtière posée sur un rocher (type château du Morro), lanterne vitrée, 190 de large, 150 de haut. Ancrage : ligne de l'eau, milieu (le rocher descend de 6 : dessiner l'eau par-dessus)."""
    roche, roche2, pierre, pierre2, fonce = '#7C8C99', '#5E6E7B', '#F2E6CF', '#D9C7A6', q['ink']
    b = D('M-96 6L-86 -14L-60 -24L-20 -30L30 -30L70 -24L94 -10L98 6Z', roche) + D('M-96 6L-80 -6L-40 -12L10 -10L60 -14L98 6Z', roche2)
    b += D('M-70 -26L-66 -56H48L54 -26Z', pierre) + R(-66, -62, 114, 6, pierre2)                          # remparts
    b += ''.join(R(x, -70, 9, 8, pierre2) for x in range(-66, 10, 17))                                    # créneaux
    b += ''.join(R(x, -46, 5, 9, fonce, 2) for x in (-50, -26, -2, 22))                                   # meurtrières
    b += D('M14 -62L20 -128H36L42 -62Z', pierre) + D('M30 -62L33 -128H36L42 -62Z', pierre2)               # tour
    b += R(16, -134, 24, 6, fonce, 1) + R(19, -150, 18, 16, '#FFF6C9') + L('M19 -142H37M28 -150V-134', fonce, 1.4)   # galerie, lanterne
    b += D('M17 -150L28 -160L39 -150Z', fonce)
    return b

X_M, Y_M, S_M = 300, 150, 0.82
LX, LY = X_M + 28 * S_M, Y_M - 142 * S_M     # centre de la lanterne
FAISCEAU = """(()=>{const a=t*0.9;const c=Math.cos(a);const L=132*Math.abs(c)+18;const s=Math.sign(c)||1;const op=0.18+0.32*Math.abs(c);return `<path d="M%LX% %LY%L${(%LX%+s*L).toFixed(1)} ${(%LY%-14).toFixed(1)}L${(%LX%+s*L).toFixed(1)} ${(%LY%+14).toFixed(1)}Z" fill="#FFF6C9" opacity="${op.toFixed(2)}"/>`})()""".replace('%LX%', f'{LX:.1f}').replace('%LY%', f'{LY:.1f}')
FAISCEAU_FIXE = D(f'M{LX:.1f} {LY:.1f}L{LX - 120:.1f} {LY - 12:.1f}L{LX - 120:.1f} {LY + 12:.1f}Z', '#FFF6C9', 'opacity=".45"')
NUAGES = """[[110,44,1],[420,86,0.8],[640,30,0.9]].map(([x,y,s],i)=>{const X=((x+t*5+700)%760)-110;return `<g transform="translate(${X.toFixed(1)} ${y}) scale(${s})"><ellipse cx="0" cy="0" rx="26" ry="10" fill="#FFFFFF"/><ellipse cx="16" cy="-6" rx="16" ry="10" fill="#FFFFFF"/></g>`}).join('')"""
NUAGES_FIXE = G('<ellipse cx="0" cy="0" rx="26" ry="10" fill="#FFFFFF"/><ellipse cx="16" cy="-6" rx="16" ry="10" fill="#FFFFFF"/>', 470, 96, 0.8)
fond_m = D('M0 140Q120 132 240 138T540 134V150H0Z', '#9FCFEA') + D('M-200 150L-200 126Q-60 122 60 128Q160 134 230 138L262 150Z', '#7C8C99') + D('M-200 150L-200 140Q-40 136 120 142Q200 146 262 150Z', '#5E6E7B')
S2 = Scene('b', fond=fond_m, sujet=phare_forteresse(P['b']), x=X_M, y=Y_M, s=S_M, haut=162, bas='#4FA9CF', entree='grandit', mystere='ombre', vie='fixe', ambiance='eau',
           vif=FAISCEAU, fixe=FAISCEAU_FIXE, eclat=(), cx=300, sol=150, ysol=740, z1=1.25)


# --- Le smile : une rangée de panneaux solaires au soleil
X_S, Y_S, S_S = 300, 152, 0.82
def _cellules():
    """Cellules des trois panneaux, en coordonnées du sujet : liste de (indice 0 à 8 de gauche à droite, polygone)."""
    out = []
    for k, dx in enumerate((-110, 0, 110)):
        BL, BR, TL = (dx - 48, -30), (dx + 40, -30), (dx - 34, -70)
        pt = lambda u, v: (BL[0] + u * (BR[0] - BL[0]) + v * (TL[0] - BL[0]), BL[1] + v * (TL[1] - BL[1]))
        for i in range(3):
            for j in range(2):
                u0, u1, v0, v1 = i / 3 + .025, (i + 1) / 3 - .025, j / 2 + .05, (j + 1) / 2 - .05
                out.append((k * 3 + i, [pt(u0, v0), pt(u1, v0), pt(u1, v1), pt(u0, v1)]))
    return out
CELL = _cellules()
poly = lambda pts: 'M' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in pts) + 'Z'

def rangee_panneaux(q, trous=True):
    """Rangée de trois panneaux solaires inclinés (cadre blanc, six cellules chacun, pieds), 330 de large, 72 de haut. Avec trous=True, les cellules sont des trous (à dessiner derrière). Ancrage : sol, milieu."""
    b = ''
    for k, dx in enumerate((-110, 0, 110)):
        cadre = f'M{dx - 52} -28L{dx - 37} -72H{dx + 58}L{dx + 43} -28Z'
        if trous:
            cadre += ' ' + ' '.join(poly(p) for i, p in CELL if i // 3 == k)
        b += D(cadre, '#FFFFFF', 'fill-rule="evenodd"' if trous else '')
        if not trous:
            b += ''.join(D(poly(p), '#1F4E79') for i, p in CELL if i // 3 == k)
        b += L(f'M{dx - 30} -28V0M{dx + 24} -28V0M{dx - 30} -14H{dx + 24}', q['ink'], 3.2)
    return b

CELL_ABS = [[i, [[X_S + S_S * x, Y_S + S_S * y] for x, y in p]] for i, p in CELL]
import json as _json
REFLETS = """(()=>{const C=%C%;const pos=((t*0.22)%1.5)-0.25;let o='';for(const [i,p] of C){const u=(i+0.5)/9;const g=Math.exp(-((u-pos)*(u-pos))/0.012);const r=Math.round(31+(196-31)*g),gg=Math.round(78+(230-78)*g),b=Math.round(121+(250-121)*g);o+=`<path d="M${p.map(a=>a[0].toFixed(1)+' '+a[1].toFixed(1)).join('L')}Z" fill="rgb(${r},${gg},${b})"/>`}return o})()""".replace('%C%', _json.dumps(CELL_ABS))
REFLETS_FIXE = ''.join(D('M' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in p) + 'Z', '#1F4E79') for i, p in CELL_ABS)
SOLEIL = """(()=>{const y=58-10*Math.min(1,t/(T1||3.6));return `<circle cx="360" cy="${y.toFixed(1)}" r="32" fill="#FFC93C" opacity=".25"/><circle cx="360" cy="${y.toFixed(1)}" r="23" fill="#FFC93C"/>`})()"""
SOLEIL_FIXE = C(360, 50, 32, '#FFC93C', 'opacity=".25"') + C(360, 50, 23, '#FFC93C')
fond_s = D('M0 132Q140 118 280 128T540 122V176H0Z', '#C9C25A') + R(0, 150, 540, 26, '#8FA63A') + D('M0 150Q140 144 280 150T540 148V176H0Z', '#8FA63A')
S3 = Scene('j', fond=fond_s, sujet=rangee_panneaux(P['j']), x=X_S, y=Y_S, s=S_S, haut=76, bas='#8FA63A', entree='grandit', mystere='ombre', vie='fixe',
           vif=SOLEIL + '+' + REFLETS, fixe=SOLEIL_FIXE + REFLETS_FIXE, eclat=(), cx=300, sol=150, ysol=745, z1=1.3)

SCENES = [S1, S2, S3]
def f1(n): return S1.image(n)
def f2(n): return S2.image(n)
def f3(n): return S3.image(n)
