"""Édition du 28/12/2026 : Mistral (une armoire de serveurs la nuit, ses voyants qui clignotent, un coup de vent qui passe), Trump et les puces (un porte-conteneurs qui traverse la mer), smile (un robot à six roues qui roule sur les dunes de Mars, au pied d'une montagne)."""
from dessins import *
from scenes import Scene
import banque as B

# --- France : une salle de serveurs vue du dehors, la nuit ; le vent souffle
ETOILES = """[[200,22],[250,52],[430,34],[470,70],[520,20],[130,112],[565,95],[-30,64],[20,124]].map(([x,y],i)=>`<circle cx="${x}" cy="${y}" r="2.2" fill="#FFE9F2" opacity="${(0.35+0.45*Math.abs(Math.sin(t*1.5+i*1.3))).toFixed(2)}"/>`).join('')"""
ETOILES_FIXE = ''.join(C(x, y, 2.2, '#FFE9F2', 'opacity=".6"') for x, y in ((200, 22), (250, 52), (430, 34), (470, 70), (520, 20), (130, 112), (565, 95), (-30, 64), (20, 124)))
SOL_F = '#6A2A4A'
fond_f = D('M0 140Q150 134 300 138T540 136V176H0Z', '#9E4570') + R(0, 150, 540, 26, SOL_F) + R(0, 150, 540, 3, '#B25C86')
fond_f += B.placer(B.baie_serveurs(q=P['r'], seed=11), 204, 151, 0.86) + B.placer(B.baie_serveurs(q=P['r'], seed=3), 396, 151, 0.86)
def baie_trouee(q):
    """Armoire de serveurs (62 de large, 124 de haut), comme B.baie_serveurs, mais les voyants sont des trous : ils sont dessinés derrière (vif ou fixe) pour clignoter. Ancrage : bas, milieu."""
    trous = ''.join(f'M{x - 2.4} {-115 + i * 16 + 5}a2.4 2.4 0 1 0 4.8 0a2.4 2.4 0 1 0 -4.8 0Z' for i in range(7) for x in (-17, -10))
    b = D(f'M-31 -119Q-31 -124 -26 -124H26Q31 -124 31 -119V0H-31Z {trous}', q['ink'], 'fill-rule="evenodd"')
    b += ''.join(D(f'M-24 {-115 + i * 16}h48v10h-48Z ' + ''.join(f'M{x - 2.4} {-115 + i * 16 + 5}a2.4 2.4 0 1 0 4.8 0a2.4 2.4 0 1 0 -4.8 0Z' for x in (-17, -10)), melange(q['ink'], q['mid'], .35), 'fill-rule="evenodd"') for i in range(7))
    return b
from banque import melange
# voyants : ceux de l'armoire centrale (posée en 300, 151, échelle 1,15) se voient par les trous ; ceux des deux autres (204 et 396, échelle 0,86) sont posés par-dessus
VOYANTS = """(()=>{const P=[[300,1.15,0],[204,0.86,3],[396,0.86,7]];let o='';for(const [X,S,k] of P){for(let i=0;i<7;i++){const y=151+S*(-115+i*16+5);for(const [dx,c,f] of [[-17,'#FFC93C',3.1],[-10,'#8CCBF2',2.3]]){const on=Math.sin(t*f+i*1.7+k+dx)>0.1;const x=X+S*dx;o+=`<circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="${(S*3.4).toFixed(1)}" fill="${on?c:'#5A2040'}"/>`+(on&&X==300?`<circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="9" fill="${c}" opacity=".25"/>`:'')}}}return o})()"""
VOYANTS_FIXE = ''.join(C(300 + 1.15 * dx, 151 + 1.15 * (-115 + i * 16 + 5), 3.6, c) for i in range(7) for dx, c in ((-17, '#FFC93C' if i % 3 else '#FFE9F2'), (-10, '#8CCBF2' if i % 2 else '#FFE9F2')))
S1 = Scene('r', fond=fond_f, sujet=baie_trouee(P['r']), x=300, y=151, s=1.15, haut=126, bas=SOL_F, entree='grandit', mystere='visible', vie='fixe',
           vif=ETOILES + '+' + VOYANTS, fixe=ETOILES_FIXE + VOYANTS_FIXE, eclat=(), cx=300, sol=150, ysol=745, z1=1.3)


# --- Monde : un porte-conteneurs sur la mer
def porte_conteneurs():
    """Porte-conteneurs générique, sans nom ni drapeau, proue à droite, chargé de conteneurs de couleurs, château à l'arrière (gauche), 230 de large, 74 de haut. Ancrage : ligne de flottaison, milieu (la coque descend de 10 : dessiner l'eau par-dessus)."""
    coque, coque2, chateau, vitre = '#0B2E4A', '#2F7FB3', '#FFFFFF', '#0B2E4A'
    b = D('M-115 -22H104L118 -30L108 10H-104Z', coque) + R(-112, -22, 220, 5, coque2)
    b += R(-104, -58, 30, 36, chateau) + R(-100, -66, 22, 8, chateau) + R(-100, -52, 22, 5, vitre) + R(-90, -76, 4, 10, '#D6EEFF')
    cols = ['#E2364C', '#FFC93C', '#6AAFD9', '#F28C38', '#5E9E3A', '#FFFFFF']
    k = 0
    for i, x in enumerate(range(-66, 96, 24)):
        h = 3 if i % 3 else 2
        for j in range(h):
            b += R(x, -34 - j * 12, 22, 11, cols[k % len(cols)], 1.5) + L(f'M{x + 7} {-33 - j * 12}V{-24 - j * 12}M{x + 14} {-33 - j * 12}V{-24 - j * 12}', '#00000022', 1)
            k += 5
    return b
fond_m = D('M0 132Q120 120 250 128T540 124V150H0Z', '#9FCFEA') + D('M380 136Q440 126 500 132T600 130V150H380Z', '#7DB4D6')
NUAGES = """[[90,40,1],[330,30,0.8],[600,56,0.9]].map(([x,y,s],i)=>{const X=((x+t*6+700)%760)-110;return `<g transform="translate(${X.toFixed(1)} ${y}) scale(${s})"><ellipse cx="0" cy="0" rx="26" ry="10" fill="#FFFFFF"/><ellipse cx="16" cy="-6" rx="16" ry="10" fill="#FFFFFF"/></g>`}).join('')"""
NUAGES_FIXE = ''.join(G(f'<ellipse cx="0" cy="0" rx="26" ry="10" fill="#FFFFFF"/><ellipse cx="16" cy="-6" rx="16" ry="10" fill="#FFFFFF"/>', x, y, s) for x, y, s in ((250, 34, 0.9),))
S2 = Scene('b', fond=fond_m, sujet=porte_conteneurs(), x=300, y=155, s=0.95, haut=80, bas='#4FA9CF', entree='gauche', mystere='ombre', vie='flotte', ambiance='eau',
           vif=NUAGES, fixe=NUAGES_FIXE, eclat=(), cx=300, sol=150, ysol=740, z1=1.3)


# --- Le smile : un robot à six roues sur les dunes de Mars
def robot_martien():
    """Robot d'exploration générique à six roues, caisse blanche, mât avec une tête-caméra à l'avant (droite), petit bras replié, 150 de large, 104 de haut. Ancrage : sol sous les roues, milieu."""
    blanc, gris, fonce, roue = '#FFFFFF', '#D8D2C4', '#4A3A22', '#3D3400'
    b = L('M-56 -12L-30 -34L-4 -12M-30 -34H24L50 -12M-30 -34V-32M24 -34V-32', gris, 4)    # suspension : une jambe par roue
    b += ''.join(C(x, -12, 12, roue) + C(x, -12, 5, gris) for x in (-56, -4, 50))
    b += R(-62, -52, 116, 22, blanc, 4) + R(-62, -34, 116, 5, gris) + R(-74, -50, 16, 18, gris, 3)   # caisse et bloc arrière
    b += L('M40 -52V-92', gris, 4) + R(28, -104, 30, 14, blanc, 3) + R(48, -100, 7, 6, fonce, 1.5) + C(36, -97, 2.4, fonce)  # mât et tête
    return b
SABLE, SABLE2 = '#E59A5C', '#CF7F45'
fond_s = D('M330 128L392 82Q420 66 450 84L520 128Z', '#EBB07A') + D('M440 128L486 100Q504 92 520 102L580 128Z', '#E0A06A')
fond_s += D('M0 134Q140 120 280 130T540 126V176H0Z', SABLE) + R(0, 150, 540, 26, SABLE2) + D('M0 150Q120 142 240 150T540 148V176H0Z', SABLE2)
fond_s += C(110, 160, 5, '#B86B38') + C(470, 158, 4, '#B86B38')
TRACES = """(()=>{const L=Math.min(1,0.25+0.75*(t/(FIN||20)));const x0=300-250*L;return `<path d="M${x0.toFixed(1)} 152H246" stroke="#B86B38" stroke-width="3" stroke-dasharray="5 4" opacity=".55"/><path d="M${(x0+6).toFixed(1)} 158H250" stroke="#B86B38" stroke-width="3" stroke-dasharray="5 4" opacity=".45"/>`})()"""
TRACES_FIXE = L('M90 152H246', '#B86B38', 3, 'stroke-dasharray="5 4" opacity=".55"') + L('M96 158H250', '#B86B38', 3, 'stroke-dasharray="5 4" opacity=".45"')
S3 = Scene('j', fond=fond_s, sujet=robot_martien(), x=300, y=152, s=1.0, haut=106, bas=SABLE2, entree='gauche', mystere='ombre', vie='roule', ambiance='poussiere',
           vif=TRACES, fixe=TRACES_FIXE, eclat=(), cx=300, sol=150, ysol=745, z1=1.3)

SCENES = [S1, S2, S3]
def f1(n): return S1.image(n)
def f2(n): return S2.image(n)
def f3(n): return S3.image(n)
