"""Édition du 17/12/2026 : chômage (chaise vide), libérés (barrière levée, car qui arrive), jaguars (sur la branche)."""
from dessins import *
from scenes import Scene, etendre as etendre_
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
# en vidéo seulement : des nuages passent, l'écran travaille puis s'éteint juste avant que la chaise arrive
S1.d['vif'] = ('``+[0,1,2,3].map(i=>{const x=((i*210+t*26)%840)-150,y=[10,34,-12,22][i];return `<g fill="#FFE9F2" opacity=".16"><rect x="${x}" y="${y}" width="96" height="14" rx="7"/><rect x="${x+22}" y="${y-9}" width="50" height="16" rx="8"/></g>`}).join("")+' + S1.d['vif']
    + '+(t<2.05?`<rect x="334" y="66" width="42" height="24" rx="2" fill="#FFD76A"/>`+[0,1,2,3].map(i=>`<rect x="338" y="${69.5+i*5}" width="${8+24*Math.abs(Math.sin(t*(2.2+i*.7)+i*2))}" height="2.4" rx="1.2" fill="#8A2F5C"/>`).join(""):"")')

# --- Monde : un poste-frontière sous la neige, la barrière se lève, un car arrive de face
k = P['b']['ink']
def sapin(x, y, s, c='#3F7F78'):
    return G(R(-4, -12, 8, 12, '#6B4A35') + D('M0.0 -84L24 -44H12L32 -10H-32L-12 -44H-24Z', c) + D('M0.0 -84L12 -64Q0 -58 -12 -64Z', '#fff'), x, y, s)
neige_sol = D('M0 122Q130 104 290 118T540 108V176H0Z', '#F4FAFF') + D('M0 140Q160 128 540 138V176H0Z', '#E3F1FC')
route = D('M282 116H318L1032 536H-432Z', '#8FA9C0')
bois = ''.join(sapin(x, y, s, c) for x, y, s, c in ((-150, 126, .8, '#5C9A93'), (-92, 130, 1, '#3F7F78'), (-30, 127, .8, '#5C9A93'), (150, 124, .56, '#5C9A93'), (182, 123, .7, '#3F7F78'), (222, 120, .5, '#5C9A93'), (440, 124, .78, '#3F7F78'), (492, 128, .9, '#5C9A93'), (556, 130, 1, '#3F7F78'), (620, 128, .85, '#5C9A93'), (690, 130, 1, '#3F7F78')))
car = (R(-34, -14, 16, 16, k, 4) + R(18, -14, 16, 16, k, 4) + R(-42, -92, 84, 84, '#2F7FB3', 11) + R(-42, -20, 84, 12, '#1F5F8B', 4) + R(-35, -80, 70, 40, k, 6) + R(-31, -76, 62, 32, '#BFE3F7', 4)
       + L('M0 -76V-44', k, 2.5) + R(-20, -90, 40, 6, '#FFF6D6', 2) + R(-49, -68, 7, 20, k, 3) + R(42, -68, 7, 20, k, 3) + C(-29, -28, 6.5, '#FFF8DC') + C(29, -28, 6.5, '#FFF8DC') + R(-12, -31, 24, 6, k, 3))
def barriere(angle):
    bras = ''.join(R(-146 + i * 24, -5, 12, 10, '#E2364C') for i in range(6))
    return f'<g transform="translate(404 110) rotate({angle})">' + R(-158, -5, 162, 10, '#fff', 4) + bras + '</g>' + R(394, 100, 22, 54, k, 4) + C(405, 110, 5, '#FFC93C')
bar_js = '`<g transform="translate(404 110) rotate(${40*eio((t-2.02)/0.75)})">' + (R(-158, -5, 162, 10, '#fff', 4) + ''.join(R(-146 + i * 24, -5, 12, 10, '#E2364C') for i in range(6))) + '</g>' + R(394, 100, 22, 54, k, 4) + '`+`<circle cx="405" cy="110" r="5" fill="${t<2.2?(Math.sin(t*9)>0?\'#FF4D5E\':\'#7A2030\'):\'#7BE08A\'}"/>`'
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
OMB, CLAIR = '#DD8A2C', '#FBD9A0'          # pattes du fond, dessous des pattes
def patte(x, y, r, c, sens=0):
    """Une patte ronde, avec ses doigts marqués."""
    doigts = ''.join(L(f'M{dx} {2.2 - abs(dx) * .12:.1f}V7', ta, 1.5) for dx in (-3.8, 0.3, 4.4))
    return G(f'<ellipse cx="0" cy="0" rx="11.500" ry="8.600" fill="{c}"/>' + doigts, x, y, 1, r)
def taches(pts, r=1.9): return ''.join(C(x, y, r, ta) for x, y in pts)
def jaguar(queue=True):
    b = QUEUE if queue else ''
    # pattes du côté caché : l'avant s'allonge sur la branche, sous le menton
    b += D('M-30 -20Q-60 -16 -86 -12Q-92 -2 -84 1L-30 1Z', OMB) + patte(-87, -5.5, 0, OMB)
    # corps : dos souple, croupe ronde, ventre plus clair
    b += D('M-50 -8Q-54 -42 -18 -45Q8 -47 30 -44Q58 -47 72 -32Q82 -18 74 -2Q70 3 56 3H-36Q-48 3 -50 -8Z', or_)
    b += D('M-30 3Q-4 -7 34 3Z', CLAIR)
    b += ''.join(rosette(x, y, k_) for x, y, k_ in ((6, -31, 1), (23, -26, .95), (10, -15, .8), (25, -39, .7), (41, -37, .8), (-13, -38, .7), (57, -38, .65)))
    # patte arrière repliée : cuisse, puis pied posé sur la branche
    b += D('M34 3Q26 -14 38 -26Q52 -36 67 -27Q79 -17 73 -2Q70 3 60 3Z', or_) + L('M35 -3Q29 -16 39 -26Q47 -33 57 -32', OMB, 2.6) + patte(34, -1.5, 0, or_)
    b += ''.join(rosette(x, y, k_) for x, y, k_ in ((54, -19, .95), (66, -10, .65), (50, -5, .6)))
    # patte avant, côté visible : épaule, avant-bras qui pend devant la branche, poignet, patte
    b += D('M-38 -30Q-22 -40 -8 -27Q2 -14 -6 0Q-12 10 -12 22Q-12 31 -20 32Q-29 32 -29 22Q-29 8 -33 -2Q-40 -16 -38 -30Z', or_) + L('M-7 -26Q2 -14 -5 -1Q-9 6 -10.500 13', OMB, 2.6)
    b += patte(-20.5, 32, 0, or_) + rosette(-14, -19, .8) + taches(((-21, -4), (-13, -5), (-22, 6), (-16, 12), (-24, 17), (-17, 22)), 1.8)
    return b + G(tete, -52, -34, 1.08)
def feuille(x, y, s, r, c): return G(D('M0.0 0.0Q26 -20 66 0Q26 20 0 0Z', c) + L('M6 0H54', '#ffffff', 1.6, 'opacity=".35"'), x, y, s, r)
jungle = D('M0 128Q90 96 200 124T400 114T540 120V176H0Z', '#C6CF57') + D('M0 150Q140 128 300 148T540 142V176H0Z', f2c)
arbre = D('M470 -420Q480 60 452 176H548Q528 60 540 -420Z', '#8A5A34') + D('M500 108Q400 98 300 106Q200 112 150 104Q200 124 300 120Q400 116 500 136Z', '#8A5A34')
feuillage = ''.join(feuille(*a) for a in ((506, 30, 1.5, 150, f1c), (510, 20, 1.6, 196, f2c), (520, 46, 1.3, 20, f1c), (520, 14, 1.4, -18, f2c), (152, 106, .8, 190, f1c), (166, 110, .7, 130, f1c)))
vif3 = "`<g transform=\"translate(318 108)\">`+(t<2.4?`<g transform=\"rotate(${9*Math.sin(t*3.4)} 66 -20)\">QUEUE</g>`:'')+`</g>`".replace('QUEUE', QUEUE.replace('M66 -20Q88 -10 84 20', 'M76 -1Q86 4 84 20'))
S3 = Scene('j', fond=jungle + arbre + feuillage, sujet=jaguar(), x=318, y=108, s=1.0, haut=64, bas=f2c, entree='grandit', mystere='cache', vie='respire', vif=vif3, eclat=['#8DB548', '#6F9A3A', '#FFC93C'], cx=304, sol=152, ysol=720, z1=1.5)

# retouches pour la vidéo seulement, après la publication des slides (relecteur du 17/12) : sol prune moins sombre, feuille
# écartée du mot géant, herbe au pied de l'arbre
S1.d['fond'] = S1.d['fond'].replace('#4A1230', '#6B1D47'); S1.d['bas'] = '#8A2F5C'
S3.d['fond'] = S3.d['fond'].replace('translate(506 30)', 'translate(522 30)') + ''.join(D(f'M{x} 184L{x + dx} {184 - h}L{x + 9} 184Z', c) for x, dx, h, c in ((440, 0, 20, f2c), (449, 6, 26, f1c), (461, 3, 17, f2c), (474, 8, 23, f2c), (488, 2, 18, f1c), (501, 7, 25, f2c), (515, 3, 19, f2c), (528, 8, 24, f1c), (541, 4, 18, f2c)))

# ---- versions « vidéo » demandées par Simon le 17/12 au matin (les slides, déjà publiées, gardent S1 et S2)
import copy
def version_video(S, **k):
    V = copy.copy(S); V.d = dict(S.d, **k); return V

# Libérés : le car arrive au loin, s'arrête devant la barrière fermée, elle se lève à la fin, il passe
CAR_JS = """(()=>{const c=(x)=>Math.max(0,Math.min(1,x));
 const s=0.2+0.5*eo((t+0.35)/1.75)+0.3*eio((t-2.4)/0.75), roule=(t<1.4||(t>2.4&&t<3.2))?1:0.45;
 const y=116+44*s+0.9*s*roule*Math.sin(t*21), halo=0.22+0.1*Math.sin(t*5), ang=40*eio((t-1.8)/0.6);
 const bus=`<g transform="translate(300 ${y}) rotate(${0.6*roule*Math.sin(t*9)}) scale(${s})"><circle cx="-29" cy="-28" r="15" fill="#FFF8DC" opacity="${halo}"/><circle cx="29" cy="-28" r="15" fill="#FFF8DC" opacity="${halo}"/>CAR</g>`;
 const bar=`<g transform="translate(404 110) rotate(${ang})">BRAS</g>BORNE<circle cx="405" cy="110" r="5" fill="${t<1.75?(Math.sin(t*9)>0?'#FF4D5E':'#7A2030'):'#7BE08A'}"/>`;
 return t<2.42?bus+bar:bar+bus;})()"""
_bras = R(-158, -5, 162, 10, '#fff', 4) + ''.join(R(-146 + i * 24, -5, 12, 10, '#E2364C') for i in range(6))
S2V = version_video(S2, sujet='', vie='fixe', vif=CAR_JS.replace('CAR<', car + '<').replace('BRAS', _bras).replace('BORNE', R(394, 100, 22, 54, k, 4)))

# Chômage : une courbe hésite entre monter et descendre, puis monte (page 1) ; l'emploi, lui, descend (page 2). Rouge = mauvaise nouvelle
COURBES_JS = """(()=>{const c=(x)=>Math.max(0,Math.min(1,x)), q=eio((t-2.68)/0.5), xa=150+142*q, xb=436+104*q, ya=54-4*q, yb=140-8*q, K='#3A0A22', RO='#FF3B52', VE='#4FD68B', CR='#FFF3DC';
 const H=[[0,.56],[.07,.62],[.13,.52],[.2,.6],[.27,.48],[.33,.55],[.4,.46]], U=[[.4,.46],[.48,.36],[.55,.43],[.63,.26],[.7,.33],[.8,.12],[.86,.19],[1,0]], N=[[.4,.46],[.48,.56],[.55,.49],[.63,.67],[.7,.6],[.8,.83],[.86,.76],[1,1]];
 const E=[[0,0],[.1,.12],[.18,.05],[.32,.34],[.4,.26],[.55,.55],[.63,.47],[.79,.8],[.86,.72],[1,1]];
 const P=([u,v])=>[xa+(xb-xa)*u, ya+(yb-ya)*v];
 const tr=(pts,p,col,op,fl)=>{ if(op<=0.01||p<=0) return ''; const a=pts[0][0], lim=a+(pts[pts.length-1][0]-a)*p, o=[P(pts[0])]; let d=0;
  for(let i=1;i<pts.length;i++){ let z=pts[i]; const w=pts[i-1]; if(z[0]>lim){ const f=(lim-w[0])/(z[0]-w[0]); z=[lim,w[1]+(z[1]-w[1])*f]; } o.push(P(z)); if(z[0]>=lim) break; }
  const m=o[o.length-1], n=o[o.length-2]; d=Math.atan2(m[1]-n[1],m[0]-n[0])*180/Math.PI; const L='M'+o.map(z=>z[0].toFixed(1)+' '+z[1].toFixed(1)).join('L');
  const F=fl?`<path d="M-3 -10.500L15 0L-3 10.500Z" transform="translate(${m[0]} ${m[1]}) rotate(${d})" `:'';
  return `<g opacity="${op}" fill="none" stroke-linecap="round" stroke-linejoin="round"><path d="${L}" stroke="${K}" stroke-width="9.500"/>${F?F+`fill="${K}" stroke="${K}" stroke-width="5"/>`:''}<path d="${L}" stroke="${col}" stroke-width="5.200"/>${F?F+`fill="${col}" stroke="${col}" stroke-width="1"/>`:''}</g>`; };
 let s=''; for(let i=0;i<4;i++){ const y=ya+(yb-ya)*i/3; s+=`<path d="M${xa-6} ${y}H${xb+10}" stroke="#FFE9F2" stroke-width="1.4" opacity=".28"/>`; }
 const w=Math.sin((t-0.75)*5.2), nait=c(t/0.55), gagne=eo((t-2.35)/0.35), sort=1-c((t-7.1)/0.2);
 if(t<7.35){ const pu=t<2.35?nait*(0.72+0.2*w):0.72+0.2*Math.sin(1.6*5.2)+(0.28-0.2*Math.sin(1.6*5.2))*gagne+0.0;
  s+=tr(N,nait*(0.72-0.2*w),VE,(0.65-0.35*w)*(1-gagne),1);
  s+=tr(H,1,q>0.02?RO:CR,sort,0)+tr(U,pu,RO,(t<2.35?0.65+0.35*w:1)*sort,1);
  if(t>3){ const g=(t-3)/1.2%1, e=P(U[U.length-1]); s+=`<circle cx="${e[0]+4}" cy="${e[1]}" r="${8+16*g}" fill="none" stroke="${RO}" stroke-width="2.4" opacity="${0.6*(1-g)*sort}"/>`; } }
 if(t>7.3){ s+=tr(E,eo((t-7.3)/0.9),RO,1,1); if(t>8.2){ const g=(t-8.2)/1.2%1, e=P(E[E.length-1]); s+=`<circle cx="${e[0]+4}" cy="${e[1]}" r="${8+16*g}" fill="none" stroke="${RO}" stroke-width="2.4" opacity="${0.6*(1-g)}"/>`; } }
 return s;})()"""
TOURS_G = [z for z in TOURS if z[0] < 100]
_sol = '#6B1D47'
S1V = version_video(S1, fond=etendre_(''.join(tour(x, w, y, '#5E1A40') for x, w, y in TOURS_G) + R(0, 150, 540, 26, _sol)), bas='#8A2F5C', x=238, x2=238,
                    vif=voy.replace(str(fen).replace(' ', ''), str([f_ for f_ in fen if f_[0] < 100]).replace(' ', '')) + '+' + COURBES_JS)
# Deuxième demande de Simon (17/12) : garder la scène du bureau, et seulement un petit signe discret (la version courbes est « ratée »)
import os as _os
ECRAN_JS = """(()=>{const c=(x)=>Math.max(0,Math.min(1,x)); const bas=t>7.25, P=bas?[[0,3],[6,5],[10,3.5],[17,9],[21,7.5],[28,14],[34,17]]:[[0,15],[6,13],[10,14.5],[17,9],[21,11],[28,4.5],[34,1.5]];
 const p=bas?eo((t-7.45)/1.1):eo((t+0.15)/2.3), lim=34*p, o=[P[0]]; for(let i=1;i<P.length;i++){ let z=P[i]; const w=P[i-1]; if(z[0]>lim){ const f=(lim-w[0])/(z[0]-w[0]); z=[lim,w[1]+(z[1]-w[1])*f]; } o.push(z); if(z[0]>=lim) break; }
 const m=o[o.length-1], b=1+0.35*Math.sin(t*5);
 return `<rect x="334" y="66" width="42" height="24" rx="2" fill="#FFE08A"/><g transform="translate(337.5 69)"><path d="M0.0 6H35M0.0 12H35" stroke="#E0A83A" stroke-width=".8" opacity=".6"/><path d="M${o.map(z=>z[0].toFixed(1)+' '+z[1].toFixed(1)).join('L')}" fill="none" stroke="#8A2F5C" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/><circle cx="${m[0]}" cy="${m[1]}" r="${2.6*b}" fill="#8A2F5C"/></g>`;})()"""
FOND_JS = """(()=>{const c=(x)=>Math.max(0,Math.min(1,x)); const bas=t>7.25, U=[[-60,118],[20,112],[60,117],[120,102],[160,108],[215,88],[250,95],[300,70],[335,76],[385,52],[412,57],[458,34]], P=bas?U.map(([x,y])=>[x,150-y]):U;
 const x1=bas?-60+518*eo((t-7.35)/1.2):140+318*eo((t+0.1)/2.2), o=[P[0]]; for(let i=1;i<P.length;i++){ let z=P[i]; const w=P[i-1]; if(z[0]>x1){ const f=(x1-w[0])/(z[0]-w[0]); z=[x1,w[1]+(z[1]-w[1])*f]; } o.push(z); if(z[0]>=x1) break; }
 const m=o[o.length-1], d='M'+o.map(z=>z[0].toFixed(1)+' '+z[1].toFixed(1)).join('L');
 return `<path d="${d}L${m[0].toFixed(1)} 152L-60 152Z" fill="#FFE9F2" opacity=".10"/><path d="${d}" fill="none" stroke="#FFE9F2" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" opacity=".55"/><circle cx="${m[0]}" cy="${m[1]}" r="${3.6+0.9*Math.sin(t*5)}" fill="#FFE9F2" opacity=".9"/>`;})()"""
_vif1 = S1.d['vif']; _ancien = _vif1[_vif1.rindex('+(t<2.05?'):]
S1A = version_video(S1, vif=_vif1.replace(_ancien, '+' + ECRAN_JS))                                   # A : la courbe sur l'écran du bureau
S1B = version_video(S1, vif=_vif1.replace('+' + voy, '+' + FOND_JS + '+' + voy, 1))                   # B : une ligne pâle, tout au fond
SCENES = [S1B if _os.environ.get('ESSAI') == 'B' else S1A, S2V, S3]
def f1(n): return S1.image(n)
def f2(n): return S2.image(n)
def f3(n): return S3.image(n)
