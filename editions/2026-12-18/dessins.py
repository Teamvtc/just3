"""Édition du 18/12/2026 : victimes (la porte du palais de justice s'ouvre), TikTok (un téléphone machine à sous), musaraigne (minuscule à côté d'une pomme de pin)."""
from dessins import *
from scenes import Scene

# --- France : un palais de justice au crépuscule ; la grande porte s'ouvre et la lumière sort
q = P['r']
PX = 300
def lampadaire(x): return L(f'M{x} 152V106', q['ink'], 4) + R(x - 9, 148, 18, 5, q['ink'], 2) + C(x, 99, 15, '#FFD76A', 'opacity=".22"') + C(x, 99, 7, '#FFE9B0')
collines_f = D('M0 132Q120 104 270 126T540 112V176H0Z', '#7A2A56') + R(0, 150, 540, 26, '#6B1D47')
emblème = G(L('M0.0 -11V9M-13 -6H13M-13 -6L-18 4M-13 -6L-8 4M13 -6L8 4M13 -6L18 4', '#B54A7C', 2.2) + D('M-20 4H-6Q-13 12 -20 4Z', '#B54A7C') + D('M6 4H20Q13 12 6 4Z', '#B54A7C') + R(-6, 8, 12, 2.6, '#B54A7C', 1), 0, -99)
palais = G(R(-112, -78, 224, 64, '#C9628F') + R(-118, -86, 236, 10, '#FFE9F2', 2) + D('M-122 -86L0 -130L122 -86Z', '#FFE9F2') + D('M-92 -90L0 -122L92 -90Z', '#F8D3E1') + emblème
           + R(-120, -14, 240, 6, '#FFE9F2', 1) + R(-130, -8, 260, 6, '#F2C4D6', 1) + R(-140, -2, 280, 6, '#E3A6C0', 1) + R(-24, -70, 48, 56, q['ink'], 2), PX, 150)
cols = ''.join(G(R(-7.5, -76, 15, 5, '#FFE9F2', 1) + R(-5.5, -72, 11, 56, '#FFF3F8') + R(1.5, -72, 4, 56, '#F2C4D6') + R(-7.5, -18, 15, 4, '#FFE9F2', 1), PX + x, 150) for x in (-101, -74, -47, 47, 74, 101))
def porte(o):
    """La porte ouverte à o (0 à 1), vue de face : lumière, deux battants, lueur sur les marches."""
    w = 22 * (1 - .68 * o); e = 5 * o
    return (R(PX - 22, 82, 44, 54, '#FFD76A') + D(f'M{PX - 22 * o:.1f} 136H{PX + 22 * o:.1f}L{PX + 22 * o + 34 * o:.1f} 176H{PX - 22 * o - 34 * o:.1f}Z', '#FFD76A', 'opacity=".62"')
            + D(f'M{PX - 22} 82L{PX - 22 + w:.1f} {82 - e:.1f}V{136 + e:.1f}L{PX - 22} 136Z', '#8A2F5C') + D(f'M{PX + 22} 82L{PX + 22 - w:.1f} {82 - e:.1f}V{136 + e:.1f}L{PX + 22} 136Z', '#8A2F5C')
            + C(PX - 22 + w * .78, 110, 1.8, '#FFC93C') + C(PX + 22 - w * .78, 110, 1.8, '#FFC93C'))
PORTE_JS = """(()=>{const o=Math.min(1,0.05+0.13*eio((t+0.1)/0.7)+0.14*eio((t-0.95)/0.6)+0.70*eio((t-1.95)/0.75)), w=22*(1-.68*o), e=5*o, X=300, f=0.62+0.06*Math.sin(t*3.1), b=176+60*o;
 let s=[0,1,2,3].map(i=>{const x=((i*215+t*20)%860)-170,y=[6,-26,24,-60][i];return `<g fill="#FFE9F2" opacity=".14"><rect x="${x}" y="${y}" width="104" height="14" rx="7"/><rect x="${x+24}" y="${y-9}" width="52" height="16" rx="8"/></g>`}).join('')+`FOND`;
 s+=`<rect x="278" y="82" width="44" height="54" fill="#FFD76A"/><path d="M${X-22*o} 136H${X+22*o}L${X+22*o+(b-136)*.85*o} ${b}H${X-22*o-(b-136)*.85*o}Z" fill="#FFD76A" opacity="${f}"/>`
 +`<path d="M278 82L${278+w} ${82-e}V${136+e}L278 136Z" fill="#8A2F5C"/><path d="M322 82L${322-w} ${82-e}V${136+e}L322 136Z" fill="#8A2F5C"/><circle cx="${278+w*.78}" cy="110" r="1.8" fill="#FFC93C"/><circle cx="${322-w*.78}" cy="110" r="1.8" fill="#FFC93C"/>COLS`;
 for(let i=0;i<9;i++){const v=Math.sin(i*12.9898)*43758.5453,h=v-Math.floor(v),u=(t*(.16+.1*h)+h)%1; s+=`<circle cx="${300+(h-.5)*(40+90*u)*o}" cy="${128-70*u+i*3}" r="${1.1+1.1*h}" fill="#FFE9B0" opacity="${.85*o*Math.sin(Math.PI*u)}"/>`}
 return s;})()""".replace('FOND', palais).replace('COLS', cols)
S1 = Scene('r', fond=collines_f + lampadaire(146) + lampadaire(454), sujet='', x=300, y=152, vie='fixe', entree='grandit', mystere='cache', haut=10, bas='#8A2F5C', vif=PORTE_JS, fixe=palais + porte(1) + cols, eclat=[], cx=300, sol=152, ysol=740, z1=1.5)

# --- Monde : un téléphone qui est aussi une machine à sous ; les images défilent sans fin
k = P['b']['ink']
COEUR = D('M0.0 9C-16 -2 -11 -13 -4.500 -11.500Q-1 -10.500 0 -7Q1 -10.500 4.500 -11.500C11 -13 16 -2 0 9Z', '#E2364C')
LECT = R(-11, -9, 22, 18, '#2F7FB3', 5) + D('M-3.500 -5L5 0L-3.500 5Z', '#fff')
ETOILE = D('M0.0 -11L3.200 -3.800L11 -3.200L5 2L7 9.500L0 5.300L-7 9.500L-5 2L-11 -3.200L-3.200 -3.800Z', '#FFC93C')
SYMB = [COEUR, LECT, ETOILE]
TX, TY = 296, 154          # milieu du bas du téléphone
XR = (-27, 0, 27)          # les 3 rouleaux
corps = G(R(-52, -134, 104, 134, k, 15) + R(-45, -126, 90, 118, '#BFE3F7', 9) + ''.join(R(x - 12.5, -126, 25, 118, '#fff') for x in XR), TX, TY)
dessus = G(D('M-52 -119Q-52 -134 -37 -134H37Q52 -134 52 -119V-8H45V-117Q45 -126 36 -126H-36Q-45 -126 -45 -117V-8H-52Z', k) + R(-52, -13, 104, 13, k, 6) + R(-14, -130.5, 28, 5, '#2B5878', 2.5)
           + R(-49, -84, 98, 33, 'none', 6, 'stroke="#FFC93C" stroke-width="4"'), TX, TY)
def levier(a): return G(G(L('M0.0 0V-50', '#6E8CA5', 6) + C(0, -54, 10, '#E2364C') + C(-3, -57, 3, '#fff', 'opacity=".6"'), 68, -52, 1, a) + R(50, -60, 24, 17, k, 5), TX, TY)
def rouleaux(pos):
    return '<clipPath id="ecr"><rect x="251" y="28" width="90" height="118" rx="9"/></clipPath><g clip-path="url(#ecr)">' + ''.join(G(SYMB[(j + dec) % 3], TX + x, TY - 67.5 + j * 35 + pos, 1) for x, dec in zip(XR, (0, 0, 0)) for j in (-2, -1, 0, 1, 2)) + '</g>'
amp = [(x, y) for x, y in ((-40, 12), (2, 25), (44, 33), (86, 36), (128, 34), (170, 27), (212, 16), (388, 16), (430, 27), (472, 34), (514, 36), (556, 31), (598, 22))]
sol_b = D('M0 124Q130 100 290 118T540 106V176H0Z', '#A9D3EC') + R(0, 148, 540, 28, '#2F7FB3') + R(0, 148, 540, 5, '#6AAFD9')
ROUL_JS = """(()=>{const c=(x)=>Math.max(0,Math.min(1,x)), S=[`S0`,`S1`,`S2`], dep=[-0.3,3.6,7.5,11.2], X=[269,296,323];
 const fin=(u)=>1-Math.pow(1-c(u),2.4); let a=0; dep.forEach(d=>{const u=(t-d)/0.75; if(u>0&&u<1) a=78*Math.sin(Math.PI*Math.pow(u,0.7));});
 let s=[0,1,2,3].map(i=>{const x=((i*225+t*24)%900)-190,y=[16,2,32,48][i];return `<g fill="#fff" opacity=".6"><rect x="${x}" y="${y}" width="92" height="15" rx="7.5"/><rect x="${x+20}" y="${y-10}" width="48" height="19" rx="9.5"/></g>`}).join('');
 s+=`<ellipse cx="296" cy="155" rx="74" ry="6" fill="#0B2E4A" opacity=".25"/>LEV0${a}LEV1CORPS<clipPath id="ecr"><rect x="251" y="28" width="90" height="118" rx="9"/></clipPath><g clip-path="url(#ecr)">`;
 X.forEach((x,i)=>{let p=0; dep.forEach((d,n)=>{p+=(15+3*i+(n%2)*(n===1?i:-i))*fin((t-d)/(1.9+0.42*i))}); const v=(p%3), b=Math.floor(v), f=v-b;
  for(let j=-3;j<=2;j++){const m=(((j-b)%3)+3)%3; s+=`<g transform="translate(${x} ${86.5+(j+f)*35})">${S[m]}</g>`}});
 s+='</g>DESSUS'; const on=t>2.35&&t<3.5; if(on){const g=0.5+0.5*Math.sin(t*22); s+=`<rect x="247" y="70" width="98" height="33" rx="6" fill="none" stroke="#fff" stroke-width="4" opacity="${0.75*g}"/>`;}
 return s;})()""".replace('S0', SYMB[0]).replace('S1', SYMB[1]).replace('S2', SYMB[2]).replace('CORPS', corps).replace('DESSUS', dessus)
_lev = levier('@@').split('@@')
ROUL_JS = ROUL_JS.replace('LEV0', _lev[0]).replace('LEV1', _lev[1])
nuages_b = ''.join(f'<g fill="#fff" opacity=".6"><rect x="{x}" y="{y}" width="92" height="15" rx="7.5"/><rect x="{x + 20}" y="{y - 10}" width="48" height="19" rx="9.5"/></g>' for x, y in ((424, 82),))
S2 = Scene('b', fond=sol_b, sujet='', x=300, y=154, vie='fixe', entree='grandit', mystere='cache', haut=10, bas='#256A98', vif=ROUL_JS,
           fixe=nuages_b + f'<ellipse cx="{TX}" cy="155" rx="74" ry="6" fill="#0B2E4A" opacity=".25"/>' + levier(26) + corps + rouleaux(0) + dessus, eclat=[], cx=304, sol=152, ysol=742, z1=1.5)

# --- Le smile : une musaraigne minuscule, plus petite que la pomme de pin
gr, gr2, ve, ro, kk = '#8B6F5A', '#6F5646', '#DCC7AE', '#F0A79A', '#2E221B'
def pied(x, c, l=15):
    """Un petit pied posé, tourné vers l'avant (à gauche), avec ses doigts."""
    return D(f'M{x + 4} 2Q{x + 5} 7 {x + 1} 7H{x - l + 2}Q{x - l - 2} 6.500 {x - l} 4Q{x - 6} 2 {x - 3} 0Z', c) + ''.join(L(f'M{x - l + d} 4.500V7', '#B8665C', 1.1) for d in (2.5, 5.5))
def patte_av(c, p, x): return pied(x, p) + D(f'M{x - 9} -14Q{x + 2} -22 {x + 11} -12Q{x + 8} -2 {x + 5} 4H{x - 4}Q{x - 4} -4 {x - 9} -14Z', c)
def patte_ar(c, p, x): return pied(x, p, 19) + D(f'M{x - 18} -14Q{x - 14} -34 {x + 4} -32Q{x + 17} -27 {x + 13} -10Q{x + 10} 0 {x + 5} 4H{x - 5}Q{x - 6} -3 {x - 18} -14Z', c)
def musaraigne():
    b = L('M50 -14Q68 -8 75 -22Q80 -36 73 -46', gr2, 4.4)
    b += patte_av(gr2, '#D98C80', -14) + patte_ar(gr2, '#D98C80', 24)
    b += D('M56 -14Q58 -50 12 -54Q-18 -56 -36 -42Q-54 -34 -84 -19Q-90 -14 -84 -11Q-62 -5 -42 -5Q-10 4 34 2Q54 0 56 -14Z', gr)
    b += D('M-82 -11Q-62 -5 -42 -5Q-10 4 34 2Q40 2 42 -6Q20 -13 -16 -12Q-50 -12 -82 -11Z', ve)
    b += patte_ar(gr, ro, 38) + L('M20 -14Q24 -34 42 -32', gr2, 2.2, 'opacity=".6"') + patte_av(gr, ro, -32) + L('M-41 -14Q-38 -5 -36 2', gr2, 2, 'opacity=".6"')
    b += C(-17, -45, 8.6, gr2) + C(-18, -44, 4.8, ro)
    b += G(f'<g transform="scale(1 {{CLIN}})">' + C(0, 0, 3.8, kk) + C(-1.2, -1.3, 1.2, '#fff') + '</g>', -44, -28)
    return b + C(-86, -15, 4.6, ro) + L('M-70 -17L-61 -22M-70 -14.500L-59 -15', gr2, 1.4)
def pomme_de_pin():
    b = D('M0.0 -98C34 -92 44 -44 36 -14Q28 4 0 4Q-28 4 -36 -14C-44 -44 -34 -92 0 -98Z', '#7A4A2B')
    for i, (y, w) in enumerate(((-8, 30), (-24, 37), (-40, 37), (-56, 33), (-71, 25), (-85, 14))):
        n = max(1, round(w / 9)); pas = 2 * w / n
        b += ''.join(D(f'M{-w + j * pas:.1f} {y - 8}Q{-w + (j + .5) * pas:.1f} {y + 13} {-w + (j + 1) * pas:.1f} {y - 8}Q{-w + (j + .5) * pas:.1f} {y - 15} {-w + j * pas:.1f} {y - 8}Z', '#B57A45' if (i + j) % 2 else '#A06A3A') for j in range(n))
    return b
monts = (D('M0 124L96 74L150 104L226 40L300 98L372 52L452 104L540 66V176H0Z', '#CDBB6E') + D('M226 40L203 60L216 58L226 68L238 59L250 59Z', '#FFFDF2') + D('M372 52L352 65L364 64L373 73L384 64L393 66Z', '#FFFDF2')
         + D('M0 138Q120 106 290 124T540 112V176H0Z', '#B4C254'))
def marguerite(x, h): return L(f'M{x} 160V{150 - h}', '#5F7326', 3) + G(''.join(f'<ellipse cx="0" cy="-8" rx="3.600" ry="6.500" fill="#fff" transform="rotate({a})"/>' for a in range(0, 360, 45)) + C(0, 0, 4.6, '#F2A516'), x, 150 - h)
touffes = ''.join(D(f'M{x} 152L{x + dx} {152 - h}L{x + 9} 152Z', c) for x, dx, h, c in ((168, -3, 22, '#6F8F2E'), (177, 4, 28, '#7FA236'), (187, 8, 18, '#6F8F2E'), (446, 0, 24, '#7FA236'), (455, 7, 30, '#6F8F2E'), (466, 8, 18, '#7FA236')))
devant3 = D('M-400 900V160Q-60 140 150 146Q300 136 450 146Q660 140 1000 160V900Z', '#8FB03C') + touffes
VIF3 = """(()=>{let s=[0,1,2].map(i=>{const x=((i*290+t*18)%870)-180,y=[10,-2,20][i];return `<g fill="#fff" opacity=".55"><rect x="${x}" y="${y}" width="92" height="15" rx="7.5"/><rect x="${x+20}" y="${y-10}" width="48" height="19" rx="9.5"/></g>`}).join('');
 const p=PETALES; [].forEach(([x,h,k])=>{const b=3*Math.sin(t*1.8+k); s+=`<path d="M${x} 160Q${x} ${150-h/2} ${x+b} ${150-h}" fill="none" stroke="#5F7326" stroke-width="3" stroke-linecap="round"/><g transform="translate(${x+b} ${150-h}) rotate(${b*3})">${p}</g>`});
 const tr=(t>0.3&&t<2.6)?1.6*Math.sin(t*26)*(Math.sin(t*3)>0?1:.2):0; s+=`<g transform="translate(408 150) rotate(${8+tr}) scale(.94)">POMME</g>`; return s;})()""".replace('PETALES', '`' + ''.join(f'<ellipse cx="0" cy="-8" rx="3.6" ry="6.5" fill="#fff" transform="rotate({a})"/>' for a in range(0, 360, 45)) + C(0, 0, 4.6, '#F2A516') + '`').replace('POMME', pomme_de_pin())
S3 = Scene('j', fond=monts, sujet=musaraigne(), x=284, y=133, s=1.0, haut=64, regard=0.5, devant=devant3, bas='#8FB03C', entree='surgit', mystere='cache', vie='respire', vif=VIF3,
           fixe=G(pomme_de_pin(), 408, 150, .94, 8), eclat=['#7FA236', '#FFC93C', '#FFFFFF'], cx=300, sol=152, ysol=720, z1=1.5)

# retouches pour la vidéo seulement, après l'envoi des slides (relecteur du 18/12) : palais écarté de l'étiquette, pas de
# confetti blanc (il ressemblait à une larme), une petite tige à la pomme de pin
S1.d.update(cx=290, z2=0.76)
S3.d['eclat'] = ['#7FA236', '#FFC93C']
S3.d['vif'] = S3.d['vif'].replace('scale(.94)">', 'scale(.94)">' + L('M0.0 -94Q1 -104 7 -108', '#5F3B20', 7))

SCENES = [S1, S2, S3]
def f1(n): return S1.image(n)
def f2(n): return S2.image(n)
def f3(n): return S3.image(n)
