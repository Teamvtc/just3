"""Édition du 17/12/2026 : chômage (chaise vide), libérés (barrière levée, car qui arrive), jaguars (sur la branche)."""
from dessins import *
from scenes import Scene
import math

# --- France : des bureaux le soir ; une chaise vide
q = P['r']
def tour(x, w, y, c): return R(x, y, w, 152 - y, c)
TOURS = [(-190, 62, 70), (-118, 54, 46), (-54, 70, 78), (26, 50, 58), (442, 52, 72), (504, 64, 52), (578, 56, 76), (644, 70, 48)]
ville = ''.join(tour(x, w, y, '#5E1A40') for x, w, y in TOURS)
sol_f = R(0, 150, 540, 26, '#4A1230')
fen = [[x + 9 + i * 13, y + 9 + j * 14] for x, w, y in TOURS for i in range(int((w - 8) // 13)) for j in range(int((138 - y) // 14))]
voy = """FEN.map((f,i)=>{const v=Math.sin(i*12.9898)*43758.5453,h=v-Math.floor(v); if(h<0.28) return ''; const fin=0.25+h*2.6; const on=h>0.93?1:1-cl((t-fin)/0.12); return `<rect x="${f[0]}" y="${f[1]}" width="7" height="8" rx="1" fill="${on>0.5?'#FFD76A':'#7C2C57'}"/>`}).join('')""".replace('FEN', str(fen).replace(' ', ''))
def alea_js(i):
    v = math.sin(i * 12.9898) * 43758.5453
    return v - math.floor(v)
fen_fixe = ''.join(R(f[0], f[1], 7, 8, '#FFD76A' if alea_js(i) > 0.80 else '#7C2C57', 1) for i, f in enumerate(fen) if alea_js(i) >= 0.28)
bureau = G(R(-62, -50, 124, 8, '#FFE9F2', 3) + R(-54, -42, 7, 42, '#F2A9C6') + R(47, -42, 7, 42, '#F2A9C6') + R(8, -42, 39, 24, '#E58AB0', 2) + R(23, -32, 9, 3, '#8A2F5C', 1.5)
           + R(-22, -90, 50, 32, q['ink'], 4) + R(-18, -86, 42, 24, '#6B1D47', 2) + R(0, -58, 6, 8, q['ink']) + R(-9, -52, 24, 3, q['ink'], 1.5), 352, 152)
chaise = (L('M0 -8V-34', q['ink'], 6) + L('M0 -12L-24 -5M0 -12L24 -5M0 -12V-5', q['ink'], 5) + C(-25, -4, 4.5, q['ink']) + C(25, -4, 4.5, q['ink']) + C(0, -4, 4.5, q['ink'])
          + R(-29, -44, 58, 12, '#FFC93C', 6) + L('M-24 -40Q-32 -48 -30 -62', q['ink'], 5) + G(R(-9, -50, 17, 52, '#FFC93C', 8), -31, -54, 1, -6) + L('M-4 -44V-60H14', q['ink'], 4.5))
S1 = Scene('r', fond=ville + sol_f + bureau, sujet=chaise, x=252, y=154, s=1.06, haut=112, bas='#4A1230', entree='gauche', mystere='cache', vie='balance', vif=voy, fixe=fen_fixe, eclat=[], cx=300, sol=152, ysol=690, z1=1.6)
# les fenêtres passent derrière le bureau : le bureau est redessiné au-dessus, dans `vif` et `fixe`
S1.d['vif'] = S1.d['vif'] + '+`' + bureau + '`'
S1.fixe += bureau

# --- Monde : un poste-frontière sous la neige, la barrière se lève, un car arrive de face
k = P['b']['ink']
def sapin(x, y, s, c='#3F7F78'):
    return G(R(-4, -12, 8, 12, '#6B4A35') + D('M0.0 -84L24 -44H12L32 -10H-32L-12 -44H-24Z', c) + D('M0.0 -84L12 -64Q0 -58 -12 -64Z', '#fff'), x, y, s)
neige_sol = D('M0 122Q130 104 290 118T540 108V176H0Z', '#F4FAFF') + D('M0 140Q160 128 540 138V176H0Z', '#E3F1FC')
route = D('M282 116H318L420 176H180Z', '#8FA9C0')
bois = ''.join(sapin(x, y, s, c) for x, y, s, c in ((-150, 126, .8, '#5C9A93'), (-92, 130, 1, '#3F7F78'), (-30, 127, .8, '#5C9A93'), (150, 124, .56, '#5C9A93'), (182, 123, .7, '#3F7F78'), (222, 120, .5, '#5C9A93'), (440, 124, .78, '#3F7F78'), (492, 128, .9, '#5C9A93'), (556, 130, 1, '#3F7F78'), (620, 128, .85, '#5C9A93'), (690, 130, 1, '#3F7F78')))
car = (R(-34, -14, 16, 16, k, 4) + R(18, -14, 16, 16, k, 4) + R(-42, -92, 84, 84, '#2F7FB3', 11) + R(-42, -20, 84, 12, '#1F5F8B', 4) + R(-35, -80, 70, 40, k, 6) + R(-31, -76, 62, 32, '#BFE3F7', 4)
       + L('M0 -76V-44', k, 2.5) + R(-20, -90, 40, 6, '#FFF6D6', 2) + R(-49, -68, 7, 20, k, 3) + R(42, -68, 7, 20, k, 3) + C(-29, -28, 6.5, '#FFF8DC') + C(29, -28, 6.5, '#FFF8DC') + R(-12, -31, 24, 6, k, 3))
def barriere(angle):
    bras = ''.join(R(-146 + i * 24, -5, 12, 10, '#E2364C') for i in range(6))
    return f'<g transform="translate(404 110) rotate({angle})">' + R(-158, -5, 162, 10, '#fff', 4) + bras + '</g>' + R(394, 100, 22, 54, k, 4) + C(405, 110, 5, '#FFC93C')
bar_js = '`<g transform="translate(404 110) rotate(${40*eio((t-1.9)/0.8)})">' + (R(-158, -5, 162, 10, '#fff', 4) + ''.join(R(-146 + i * 24, -5, 12, 10, '#E2364C') for i in range(6))) + '</g>' + R(394, 100, 22, 54, k, 4) + '`+`<circle cx="405" cy="110" r="5" fill="${t<2.2?(Math.sin(t*9)>0?\'#FF4D5E\':\'#7A2030\'):\'#7BE08A\'}"/>`'
S2 = Scene('b', fond=neige_sol + bois + route, sujet=car, x=300, y=160, s=1.0, haut=94, bas='#E3F1FC', entree='grandit', mystere='cache', vie='roule', ambiance='neige', vif=bar_js,
           fixe=barriere(40) + ''.join(C(x, y, r_, '#fff', 'opacity=".9"') for x, y, r_ in ((-12, 40, 2.4), (30, 118, 2), (180, 40, 2.6), (214, 84, 2), (250, 22, 2.4), (340, 30, 2.6), (372, 70, 2), (420, 26, 2.2), (470, 60, 2.6), (520, 30, 2), (560, 84, 2.4), (590, 40, 2.2))),
           eclat=[], cx=300, sol=152, ysol=690, z1=1.6)

# --- Le smile : un jaguar allongé sur une branche
f1c, f2c, or_, orc, ta = '#6F9A3A', '#8DB548', '#F0A23A', '#FFE3B0', '#4A2C14'
def rosette(x, y, s=1):
    return G(''.join(f'<path d="M0.0 -5.4A5.4 5.4 0 0 1 4.6 -2.8" transform="rotate({a})" fill="none" stroke="{ta}" stroke-width="2.6" stroke-linecap="round"/>' for a in (0, 95, 190, 280)) + C(0, 0, 1.3, ta), x, y, s)
QUEUE = L('M66 -20Q88 -10 84 20Q80 44 92 56', or_, 11) + L('M86 43Q84 50 92 56', ta, 11) + L('M85 12L80 11M84 28L79 27', ta, 3.4)
oeil = lambda x: f'<g transform="translate({x} 0) scale(1 {{CLIN}})">' + C(0, 0, 3.6, '#33241A') + C(1.1, -1.2, 1.1, '#fff') + '</g>'
tete = (C(-19, -17, 8.5, or_) + C(19, -17, 8.5, or_) + C(-19, -17, 4, ta) + C(19, -17, 4, ta) + D('M-27 0Q-27 -23 0 -23Q27 -23 27 0Q27 21 0 22Q-27 21 -27 0Z', or_)
        + f'<ellipse cx="0" cy="10" rx="15" ry="10.500" fill="{orc}"/>' + oeil(-11.5) + oeil(11.5) + D('M-5.500 3.500H5.500L0 9.500Z', ta) + L('M0.0 9.500V13M-7 14Q-3 17 0 13Q3 17 7 14', ta, 2)
        + ''.join(C(x, y, 1.9, ta) for x, y in ((-6, -14), (6, -14), (0, -18), (-13, -12), (13, -12), (-21, 5), (21, 5), (-19, 11), (19, 11))))
def jaguar(queue=True):
    b = QUEUE if queue else ''
    b += D('M-52 -2Q-60 -42 -18 -44Q10 -46 40 -44Q74 -42 74 -14Q74 2 58 2H-46Z', or_) + D('M34 2Q28 -28 54 -28Q74 -26 74 -6Q74 2 66 2Z', '#E5932B')
    b += ''.join(rosette(x, y, s) for x, y, s in ((-16, -32, 1), (2, -20, 1), (12, -35, .95), (-8, -10, .85), (28, -24, .9), (33, -38, .8), (52, -16, .95), (20, -8, .8), (62, -32, .7), (50, -35, .75)))
    b += R(-22, -8, 14, 30, '#E5932B', 7) + R(-22, 12, 14, 12, orc, 6) + R(-42, -8, 15, 40, or_, 7.5) + R(-40, 18, 15, 16, orc, 7) + R(44, -8, 34, 13, or_, 6.5)
    return b + G(tete, -50, -32, 1.08)
def feuille(x, y, s, r, c): return G(D('M0.0 0.0Q26 -20 66 0Q26 20 0 0Z', c) + L('M6 0H54', '#ffffff', 1.6, 'opacity=".35"'), x, y, s, r)
jungle = D('M0 128Q90 96 200 124T400 114T540 120V176H0Z', '#C6CF57') + D('M0 150Q140 128 300 148T540 142V176H0Z', f2c)
arbre = D('M470 -420Q480 60 452 176H548Q528 60 540 -420Z', '#8A5A34') + D('M500 108Q400 98 300 106Q200 112 150 104Q200 124 300 120Q400 116 500 136Z', '#8A5A34')
feuillage = ''.join(feuille(*a) for a in ((506, 30, 1.5, 150, f1c), (510, 20, 1.6, 196, f2c), (520, 46, 1.3, 20, f1c), (520, 14, 1.4, -18, f2c), (152, 106, .8, 190, f1c), (166, 110, .7, 130, f1c)))
vif3 = "`<g transform=\"translate(318 108)\">`+(t<2.4?`<g transform=\"rotate(${9*Math.sin(t*3.4)} 66 -20)\">QUEUE</g>`:'')+`</g>`".replace('QUEUE', QUEUE)
S3 = Scene('j', fond=jungle + arbre + feuillage, sujet=jaguar(), x=318, y=108, s=1.0, haut=64, bas=f2c, entree='grandit', mystere='cache', vie='respire', vif=vif3, eclat=['#8DB548', '#6F9A3A', '#FFC93C'], cx=310, sol=152, ysol=720, z1=1.55)

SCENES = [S1, S2, S3]
def f1(n): return S1.image(n)
def f2(n): return S2.image(n)
def f3(n): return S3.image(n)
