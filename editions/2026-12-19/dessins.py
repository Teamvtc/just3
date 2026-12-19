"""Édition du 19/12/2026 : budget (une tirelire dans le froid), Japon (un navire gris passe au pied du mont Fuji), Bhoutan (une forteresse-monastère sort de la brume, drapeaux de prière au vent)."""
from dessins import *
from scenes import Scene

# --- France : une tirelire cochon dans la neige ; une pièce tombe dans la fente
q = P['r']
ro, ro2, ro3 = '#FFC9DB', '#F09DBD', '#D9709A'
XC = 296
def cochon():
    b = L('M-56 -58Q-72 -62 -70 -74Q-66 -82 -61 -74Q-60 -66 -74 -67', ro2, 4.5)
    b += ''.join(R(x, -24, 18, 24, ro3, 5) for x in (-24, 30)) + R(-42, -26, 19, 26, ro2, 5) + R(14, -26, 19, 26, ro2, 5)
    b += D('M-62 -54C-62 -82 -36 -94 -4 -94C34 -94 60 -80 62 -50C62 -24 34 -13 0 -13C-38 -13 -62 -26 -62 -54Z', ro)
    b += D('M-60 -44C-56 -24 -34 -13 0 -13C34 -13 58 -22 62 -46C48 -30 26 -26 0 -26C-28 -26 -50 -30 -60 -44Z', ro2)
    b += D('M30 -86Q34 -108 54 -110Q58 -94 46 -80Z', ro2) + D('M35 -87Q38 -101 50 -104Q52 -93 43 -83Z', ro3)
    b += R(60, -68, 20, 29, ro2, 9) + C(67, -58, 2.6, '#8A2F5C') + C(67, -49, 2.6, '#8A2F5C')
    b += G(f'<g transform="scale(1 {{CLIN}})">' + C(0, 0, 4.2, q['ink']) + C(-1.3, -1.4, 1.3, '#fff') + '</g>', 46, -64)
    b += L('M49 -39H57', '#8A2F5C', 2.4)
    b += '<ellipse cx="-6" cy="-91" rx="18" ry="3.4" fill="#8A2F5C"/>'
    b += D('M-58 -66Q-48 -90 -27 -93Q-25 -86 -31 -82Q-36 -78 -40 -81Q-44 -72 -49 -73Q-53 -66 -58 -66Z', '#FFFFFF')
    return b
PIECE = C(0, 0, 15, '#D99A1C') + C(0, 0, 13, '#FFC93C') + R(-2.2, -7, 4.4, 14, '#D99A1C', 2)
def sapin(x, s): return G(R(-3, -8, 6, 10, '#4E1634') + ''.join(D(f'M0.0 {-y - h}L{w} {-y}H{-w}Z', '#6B1D47') for y, h, w in ((6, 26, 19), (20, 24, 15), (34, 24, 11))) + D('M0.0 -58L6 -46Q0 -42 -6 -46Z', '#FFE9F2'), x, 150, s)
sol_f = D('M0 136Q130 112 280 130T540 118V176H0Z', '#9A3A69') + sapin(438, .86) + sapin(474, .62) + D('M0 148Q150 140 300 147T540 144V176H0Z', '#FFE9F2') + D('M0 163Q180 155 330 162T540 159V176H0Z', '#F2C4D6')
PIECE_JS = """(()=>{let s='';for(let j=0;j<40;j++){const a=(k)=>{const v=Math.sin((j+k)*127.1+31.7)*43758.5453;return v-Math.floor(v)},h=160,u=((a(50)*h+(20+14*a(1))*(t+9))%h),x=-60+660*a(9)+8*Math.sin(t*1.5+j);s+=`<circle cx="${x}" cy="${u-10}" r="${1.6+1.6*a(3)}" fill="#fff" opacity="${0.85*Math.min(1,Math.max(0,(u-22)/30))}"/>`}
 const g=eb((t-T1+1.5)/0.35), y=t<T1-1.5?12+32*eio(t/(T1-1.6)):44+(t<T1-1?0:2.2*Math.sin(t*2.3)), a=t>T1-1.5?2.2*Math.sin(t*2.1):9*Math.sin(t*3.4);
 s+=`<g transform="translate(290 ${y}) rotate(${a})">PIECE${t>T1-1.5?`<g transform="scale(${g})"><rect x="-20" y="-20" width="40" height="40" rx="8" fill="#CFEBFF" opacity=".62"/><rect x="-20" y="-20" width="40" height="40" rx="8" fill="none" stroke="#fff" stroke-width="2.6"/><path d="M-13 -4L-4 -13M-13 5L-9 1" stroke="#fff" stroke-width="3" stroke-linecap="round"/></g>`:''}</g>`; return s;})()""".replace('PIECE', PIECE)
flocons = ''.join(C(x, y, r, '#fff', 'opacity=".9"') for x, y, r in ((176, 60, 2.4), (206, 100, 2), (228, 34, 2.6), (374, 52, 2), (404, 98, 2.6), (430, 78, 2), (120, 112, 2.4), (60, 104, 2), (500, 96, 2.4), (556, 80, 2), (470, 80, 2)))
S1 = Scene('r', fond=sol_f, sujet=cochon(), x=XC, y=158, s=1.0, haut=110, bas='#E3A6C0', vif=PIECE_JS, fixe=flocons + G(PIECE, 290, 56), entree='grandit', mystere='visible', vie='respire', eclat=[], cx=300, sol=152, ysol=730, z1=1.5)

# --- Monde : la mer, le mont Fuji, et un navire gris qui passe
fuji = D('M0 152Q190 134 268 36L283 33L300 36.500L317 33L332 36Q410 134 600 152V176H0Z', '#86AED1') + D('M268 36L283 33L300 36.500L317 33L332 36Q344 51 357 66L343 62L334 76L319 60L303 80L288 61L272 76L260 61L243 66Q256 51 268 36Z', '#FFFFFF')
fuji = G(fuji, -44, 0)
cote = D('M0 140Q60 128 130 144T250 156V160H0Z', '#6C9A86') + D('M540 136Q480 126 430 144T330 157V160H540Z', '#6C9A86')
g1, g2, g3, g4 = '#5B7891', '#48637B', '#7F9AB0', '#33495D'
def navire():
    """Navire militaire générique, proue à gauche, ligne de flottaison en 0."""
    b = D('M-96 -27L-40 -23H84L80 10H-74Z', g1) + D('M-79 1H82L80 10H-74Z', g4)
    b += R(-57, -34, 17, 11, g2, 3) + L('M-56 -30L-76 -34', g2, 3.4)
    b += D('M-30 -23L-24 -48H14L18 -23Z', g3) + R(-21, -43, 32, 5, g4, 1)
    b += D('M-14 -48L-10 -62H4L8 -48Z', g2) + L('M-3 -62V-84M-11 -74H5M-8 -80H2', g4, 2.8)
    b += D('M22 -23L25 -40H42L45 -23Z', g2) + D('M48 -23V-34H68V-23Z', g3)
    return b
NAV = navire()
NAV_JS = """(()=>{let s=[0,1,2].map(i=>{const x=((i*300+t*16)%900)-190,y=[26,44,62][i];return `<g fill="#fff" opacity=".65"><rect x="${x}" y="${y}" width="92" height="15" rx="7.5"/><rect x="${x+20}" y="${y-10}" width="48" height="19" rx="9.5"/></g>`}).join('');
 const x=t<T1-0.9?505-30*t:(()=>{const x0=505-30*(T1-0.9);return x0+(346-x0)*eo((t-T1+0.9)/2.2)})(), y=152+1.8*Math.sin(t*2.1), x2=x-5*Math.max(0,t-T1-0.8)*0.35;
 return s+`<g transform="translate(${x2} ${y}) rotate(${0.9*Math.sin(t*1.7)})">NAV</g>`;})()""".replace('NAV', NAV)
S2 = Scene('b', fond=fuji + cote, sujet='', x=300, y=154, vie='fixe', entree='grandit', mystere='cache', haut=10, bas='#2F86B3', ambiance='eau', vif=NAV_JS,
           fixe=G(NAV, 330, 152), eclat=[], cx=300, sol=152, ysol=730, z1=1.5)

# --- Le smile : une forteresse-monastère dans la montagne, drapeaux de prière au vent
monts = (D('M0 122L92 96L150 108L214 34L268 88L318 66L350 84L402 38L470 98L540 112V176H0Z', '#EBC777') + D('M214 34L191 63L203 60L213 71L225 58L239 59Z', '#FFFDF2') + D('M402 38L382 58L393 57L402 67L413 55L424 57Z', '#FFFDF2')
         + D('M0 130Q110 104 230 124T540 108V176H0Z', '#BFC65F') + D('M120 176Q190 134 262 130H350Q420 136 480 176Z', '#8FAE45') + D('M0 154Q150 142 300 152T540 146V176H0Z', '#7F9F38'))
bl, ombre_, br, orr, orr2, bois = '#FFFDF5', '#EADFC6', '#A8442E', '#F2A516', '#C97F12', '#5F3B20'
def toit(w, y, h=13): return D(f'M{-w} {y}Q{-w * .5:.1f} {y - 3} {-w * .42:.1f} {y - h}H{w * .42:.1f}Q{w * .5:.1f} {y - 3} {w} {y}L{w - 4} {y + 4}H{-w + 4}Z', orr) + R(-w + 4, y + 3, 2 * w - 8, 3, orr2, 1)
def fen(x, y, w=7, h=11): return R(x - w / 2 - 1.5, y - 1.5, w + 3, h + 3, br, 1) + R(x - w / 2, y, w, h, bois, 1)
def dzong():
    """Forteresse-monastère de l'Himalaya : murs blancs inclinés, bandeau rouge, toits dorés. Ancrage : base, milieu."""
    b = D('M-82 0L-76 -46H76L82 0Z', bl) + D('M40 0V-46H76L82 0Z', ombre_) + R(-76.5, -46, 153, 10, br) + toit(88, -50)
    b += ''.join(fen(x, -28) for x in (-62, -42, 42, 62))
    b += D('M-32 0L-27 -78H27L32 0Z', bl) + D('M14 0V-78H27L32 0Z', ombre_) + R(-27.5, -78, 55, 11, br) + toit(39, -82, 12)
    b += R(-13, -102, 26, 10, br) + toit(21, -104, 11) + L('M0.0 -114V-123', orr, 3) + C(0, -116, 3, orr)
    b += ''.join(fen(x, -60) for x in (-13, 0, 13)) + ''.join(fen(x, -38) for x in (-13, 13)) + R(-8.5, -21, 17, 21, br, 2) + R(-5.5, -18, 11, 18, bois, 1)
    return b
COUL = ['#3F8FC4', '#FFFFFF', '#E2523C', '#4FA25A', '#F7B719']
CORDES = ((341, 66, 446, 118, 16, 9), (271, 66, 168, 124, 16, 9))
def cordes(t=0):
    s = ''
    for x0, y0, x1, y1, cr, n in CORDES:
        mx, my = (x0 + x1) / 2, (y0 + y1) / 2 + cr
        s += L(f'M{x0} {y0}Q{mx} {my} {x1} {y1}', '#7A5A2B', 1.3)
        for i in range(n):
            u = (i + .8) / (n + .6); x = (1 - u) ** 2 * x0 + 2 * u * (1 - u) * mx + u * u * x1; y = (1 - u) ** 2 * y0 + 2 * u * (1 - u) * my + u * u * y1
            s += D(f'M{x - 4:.1f} {y - .5:.1f}H{x + 4:.1f}L{x + 5.5:.1f} {y + 10:.1f}H{x - 2.5:.1f}Z', COUL[i % 5])
    return s
mats = L('M446 152V116M168 154V122', bois, 3.4)
DZ = G(dzong(), 306, 142, .92)
BRUME = '<g><rect x="-70" y="-14" width="140" height="28" rx="14"/><rect x="-44" y="-30" width="70" height="38" rx="19"/><rect x="0" y="-24" width="48" height="30" rx="15"/></g>'
VIF3 = ("""(()=>{const vu=Math.min(1,4*eio((t-T1+1.7)/1.5)); let s=`DZ`+`<g opacity="${vu}">MATS`; const C=['#3F8FC4','#FFFFFF','#E2523C','#4FA25A','#F7B719'];
 for(const [x0,y0,x1,y1,cr,n] of [[341,66,446,118,16,9],[271,66,168,124,16,9]]){const mx=(x0+x1)/2, my=(y0+y1)/2+cr+3*Math.sin(t*1.7); s+=`<path d="M${x0} ${y0}Q${mx} ${my} ${x1} ${y1}" fill="none" stroke="#7A5A2B" stroke-width="1.3"/>`;
  for(let i=0;i<n;i++){const u=(i+.8)/(n+.6),x=(1-u)**2*x0+2*u*(1-u)*mx+u*u*x1,y=(1-u)**2*y0+2*u*(1-u)*my+u*u*y1,w=2.2+3*Math.sin(t*6+i*.9); s+=`<path d="M${x-4} ${y-.5}H${x+4}L${x+4+w} ${y+10}H${x-4+w}Z" fill="${C[i%5]}"/>`}}
 s+='</g>'; const o=eio((t-T1+1.7)/1.5); for(const [x,y,k,d] of [[230,122,1.25,-1],[384,120,1.3,1],[300,92,1.2,-1],[340,62,1.05,1],[262,58,1,-1],[306,130,1.35,1],[306,34,0.8,-1]]){const a=Math.max(0,1-Math.max(0,(o-.45)/.55)); if(a>0) s+=`<g transform="translate(${x+d*(6*Math.sin(t*1.3+x)+5*t+260*o)} ${y+2*Math.sin(t*1.9+y)}) scale(${k})" opacity="${a}" fill="${k>1.22?'#FFFDF5':'#FFF1C9'}">BRUME</g>`}
 return s;})()""").replace('DZ', DZ).replace('MATS', mats).replace('BRUME', BRUME)
S3 = Scene('j', fond=monts, sujet='', x=306, y=142, vie='fixe', entree='grandit', mystere='cache', haut=10, bas='#7F9F38', vif=VIF3, fixe=DZ + mats + cordes(), eclat=[], cx=292, sol=152, ysol=740, z1=1.5)

# retouches pour la vidéo seulement, après la publication (demande de Simon, 19/12) : un vrai groin, et la pièce tombe de plus haut
GROIN_AV = R(60, -68, 20, 29, ro2, 9) + C(67, -58, 2.6, '#8A2F5C') + C(67, -49, 2.6, '#8A2F5C')
BOUCHE_AV = L('M49 -39H57', '#8A2F5C', 2.4)
def groin():
    b = D('M46 -75C56 -75 64 -72 75 -69V-41C67 -35 58 -30 44 -25Z', ro) + D('M40 -32Q62 -35 75 -46V-41C67 -35 58 -29 40 -22Z', ro2)
    b += '<ellipse cx="75" cy="-55" rx="10" ry="15.5" fill="' + ro2 + '"/><ellipse cx="76.500" cy="-55" rx="8" ry="13" fill="#F9BCD2"/>'
    return b + ''.join(f'<ellipse cx="{x}" cy="-55" rx="1.9" ry="4" fill="#8A2F5C"/>' for x in (73.5, 79.5))
assert GROIN_AV in S1.d['sujet'] and BOUCHE_AV in S1.d['sujet']
S1.d['sujet'] = S1.d['sujet'].replace(GROIN_AV, groin()).replace(BOUCHE_AV, L('M51 -36.500L60 -37.500', '#8A2F5C', 2.2))
_i, _j = S1.d['vif'].index(' const g=eb('), S1.d['vif'].index('return s;})()')
S1.d['vif'] = S1.d['vif'][:_i] + """ const TC=1.35, TG=TC+0.62, HAUT=-21, BAS=48, k=t-TG;   /* TC : la pièce tombe ; TG : elle gèle au ras de la fente */
 const y=t<TC?HAUT+2*Math.sin(t*4):(k<0?HAUT+(BAS-HAUT)*Math.pow((t-TC)/(TG-TC),2):43+5*Math.exp(-k*5)*Math.cos(k*17)+1.3*Math.sin(t*2.3)), a=k>0?10*Math.exp(-k*4)*Math.sin(k*19)+2*Math.sin(t*2.1):9*Math.sin(t*3.4)*(t<TC?1:1-(t-TC)/(TG-TC));
 s+=`<g transform="translate(290 ${y}) rotate(${a})">PIECE${k>0?`<g transform="scale(${0.55+0.45*eb(k/0.22)})"><rect x="-20" y="-20" width="40" height="40" rx="8" fill="#CFEBFF" opacity=".62"/><rect x="-20" y="-20" width="40" height="40" rx="8" fill="none" stroke="#fff" stroke-width="2.6"/><path d="M-13 -4L-4 -13M-13 5L-9 1" stroke="#fff" stroke-width="3" stroke-linecap="round"/></g>`:''}</g>`;
 if(k>0&&k<0.45) for(let j=0;j<8;j++){const w=Math.PI*(0.04+0.92*j/7), d=22+34*eo(k/0.45); s+=`<circle cx="${290+d*Math.cos(w)}" cy="${46-d*Math.sin(w)*0.75}" r="${2.6*(1-k/0.45)+0.6}" fill="#CFEBFF"/>`;}
 """.replace('PIECE', PIECE) + S1.d['vif'][_j:]
S1.d['ysol'] = 768

SCENES = [S1, S2, S3]
def f1(n): return S1.image(n)
def f2(n): return S2.image(n).replace('M210 174q12 -5 24 0t24 0', '')   # vague coupée par le bord du bandeau
def f3(n): return S3.image(n)
