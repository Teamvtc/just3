"""Édition du 21/12/2026 : Israël (un avion se pose au-dessus des oliviers), OpenAI (deux robots sous une arche de mariage), coyote (il franchit une autoroute par un pont couvert d'herbe)."""
from dessins import *
from scenes import Scene
import json as _j

# --- France : un avion arrive au-dessus d'une colline d'oliviers et de maisons de pierre
def avion(train=1):
    """Avion de ligne sans marque, de profil, nez à droite, 190 de long. Ancrage : centre du fuselage."""
    b = D('M-86 -8L-104 -50H-84L-58 -10Z', '#FF7FA8') + D('M-80 -2L-106 -12H-92L-62 -4Z', '#F2A9C6')
    if train: b += R(12, 12, 4, 22, '#5B1738') + R(60, 10, 4, 21, '#5B1738') + C(8, 36, 6, '#3A0A22') + C(20, 36, 6, '#3A0A22') + C(62, 33, 5.4, '#3A0A22')
    b += D('M-98 -6Q-92 -15 -70 -16H56Q82 -15 94 1Q96 8 82 12Q70 16 48 16H-42Q-74 14 -98 -6Z', '#FFF6FA') + D('M-98 -6Q-20 9 94.500 3Q94 8.500 82 12Q70 16 48 16H-42Q-74 14 -98 -6Z', '#F2A9C6')
    b += D('M60 -9H72Q80 -6 84 -1H62Q60 -1 60 -4Z', '#7C2450') + ''.join(R(x, -8, 7, 8, '#7C2450', 3) for x in range(-62, 50, 14))
    b += R(-26, 15, 25, 11, '#C9487F', 5.5) + D('M12 5L-34 31H-50L-26 5Z', '#FFD9E6')
    return b
def olivier(x, y, s, c='#7E8F63', c2='#93A574'):
    """Olivier au tronc noueux. Ancrage : sol, milieu."""
    b = L('M-2 2Q4 -10 -3 -20Q-8 -28 -14 -33M-1 -18Q6 -26 13 -32', '#5B2A3E', 7) + ''.join(C(a, h, r, c) for a, h, r in ((-19, -36, 13), (18, -36, 13), (0, -42, 17))) + ''.join(C(a, h, r, c2) for a, h, r in ((-20, -41, 7.5), (4, -48, 9), (20, -41, 7)))
    return G(b, x, y, s)
def cypres(x, y, s): return G(R(-2.5, -8, 5, 9, '#5B2A3E') + D('M0.0 -70Q15 -32 10 -7H-10Q-15 -32 0 -70Z', '#5F7355'), x, y, s)
def maison(x, y, w, h, c='#F0C9B8', o='#D9A08F'):
    return R(x, y - h, w, h, c) + R(x - 2, y - h - 4, w + 4, 5, o, 1) + D(f'M{x+w/2-5} {y}V{y-13}Q{x+w/2} {y-20} {x+w/2+5} {y-13}V{y}Z', '#8A2F5C') + (R(x + 7, y - h + 9, 6, 9, '#8A2F5C', 3) if w > 34 else '')
VILLE = ''.join(maison(*m) for m in ((-40, 132, 40, 32), (4, 130, 30, 24)))
SOL_F = '#8A3A5E'
fond_f = D('M0 124Q120 104 280 116T540 108V176H0Z', '#B4557F') + D('M0 136Q160 122 320 130T540 124V176H0Z', '#A0476F')
ARB = [(-20, 156, .9, 0), (44, 152, .74, 1), (104, 154, .86, 0), (166, 150, .62, 0), (430, 150, .66, 0), (482, 155, .92, 0), (532, 152, .72, 1), (580, 156, .9, 0)]
arb = lambda a: cypres(*a[:3]) if a[3] else olivier(*a[:3])
sol_f = D('M0 150Q200 142 540 148V176H0Z', SOL_F)
AV = avion()
fixe_f = VILLE + ''.join(map(arb, ARB)) + G(AV, 300, 76, .98, -5)
VIF1 = """(()=>{const A=ARB_, L=900, d=(t<T1?70*t:70*T1+70*(1-Math.exp(-(t-T1)*0.9))/0.9+30*(t-T1));
 let s=`<g transform="translate(${-d*0.10} 0)">VILLE2_</g>`; const m=(x,p)=>((x-p+200)%L+L)%L-200;
 for(let j=0;j<3;j++){const x=m(120+j*300,d*0.35+t*9),y=[26,14,38][j]; s+=`<g fill="#FFE9F2" opacity=".28"><rect x="${x}" y="${y}" width="84" height="12" rx="6"/><rect x="${x+20}" y="${y-8}" width="42" height="16" rx="8"/></g>`}
 A.forEach(([x,g])=>{s+=`<g transform="translate(${m(x,d)} 0)">${g}</g>`});
 const u=eio((t+0.4)/(T1+0.4)), y=48+7*u+2.4*Math.sin(t*2.1), x=300-150*(1-eo((t+1.1)/2.2))-26*(1-u)+30*eio((t-T1-0.3)/0.5), r=1-6*u+1.2*Math.sin(t*1.7), on=(t*1.4%1)<0.35?1:0;
 s+=`<g transform="translate(${x} ${y}) rotate(${r}) scale(.98)">AV_<circle cx="-94" cy="-50" r="4.4" fill="#FFC93C" opacity="${on}"/><circle cx="-94" cy="-50" r="9" fill="#FFC93C" opacity="${0.3*on}"/></g>`;
 return s;})()""".replace('ARB_', _j.dumps([[x, arb((0,) + a[1:]) if False else G(arb(a), -a[0], 0)] for a in ARB for x in [a[0]]])).replace('VILLE2_', '').replace('AV_', AV)
S1 = Scene('r', fond=fond_f, sujet='', x=300, y=152, vie='fixe', entree='grandit', mystere='cache', haut=10, devant=sol_f, bas=SOL_F, vif=VIF1, fixe=fixe_f, eclat=[], cx=300, sol=152, ysol=745, z1=1.42)

# --- Monde : deux robots sous une arche de fleurs
def robot(c, c2, voile):
    """Petit robot de face, 84 de haut ; {O} : échelle des yeux. Avec un voile et un bouquet, ou un nœud papillon. Ancrage : sol, milieu."""
    v = (D('M-26 -76Q-48 -34 -42 -3H42Q48 -34 26 -76Z', '#FFFFFF') if voile else '')
    b = v + R(-15, -10, 11, 11, '#0B2E4A', 3) + R(4, -10, 11, 11, '#0B2E4A', 3) + L('M-19 -33Q-28 -26 -20 -18M19 -33Q28 -26 20 -18' if not voile else 'M-19 -33Q-26 -22 -7 -22M19 -33Q26 -22 7 -22', c2, 6.5)
    b += R(-20, -40, 40, 32, c, 8) + R(-5, -46, 10, 8, c2, 2) + R(-26, -78, 52, 35, c, 11) + R(-20, -72, 40, 23, '#0B2E4A', 7)
    b += ''.join(f'<g transform="translate({x} -61) scale(1 OEIL)">{C(0, 0, 4, "#8FE3FF")}</g>' for x in (-9, 9)) + L('M-4.500 -54.500Q0 -51.500 4.500 -54.500', '#8FE3FF', 1.9)
    if voile:
        b += D('M-27 -73Q-20 -89 0 -89Q20 -89 27 -73Q0 -83 -27 -73Z', '#FFFFFF') + ''.join(C(x, y, 4, k) for x, y, k in ((-15, -81, '#FF7FA8'), (0, -84.5, '#FFC93C'), (15, -81, '#FF7FA8')))
        b += D('M-6 -20L0 -6L6 -20Z', '#4FA88F') + ''.join(C(x, y, 4.6, k) for x, y, k in ((-6, -23, '#FF7FA8'), (6, -23, '#FF7FA8'), (0, -28, '#FFC93C'), (0, -20, '#FFFFFF')))
    else:
        b += L('M0.0 -78V-87', c2, 3) + C(0, -89, 4, '#FFC93C') + D('M-11 -39L11 -27V-39L-11 -27Z', '#E8544F') + C(0, -33, 2.8, '#B93A36')
    return b
RA, RB = robot('#F7B719', '#D99A1C', False), robot('#EFF8FF', '#9DB3C2', True)
import math
def arche():
    b = L('M206 152V88C206 38 248 16 300 16S394 38 394 88V152', '#FFFFFF', 7)
    pts = [(206, 122 - 17 * i) for i in range(2)] + [(300 + 94 * math.cos(math.pi - math.pi * i / 10), 88 - 72 * math.sin(math.pi * i / 10)) for i in range(11)] + [(394, 105 + 17 * i) for i in range(2)]
    for i, (x, y) in enumerate(pts): b += C(round(x, 1), round(y, 1), 9.5, '#5FA878')
    for i, (x, y) in enumerate(pts): b += C(round(x + (3 if i % 2 else -3), 1), round(y + (2 if i % 3 else -3), 1), 5.6, ['#FF7FA8', '#FFFFFF', '#FFC93C'][i % 3])
    return b
ARCHE = arche()
fond_m = D('M0 126Q140 108 300 118T540 110V176H0Z', '#9CCBA6') + D('M0 142Q170 132 320 138T540 134V176H0Z', '#7FB58A') + ARCHE + R(196, 150, 208, 9, '#EFF8FF', 2)
def banc(x, y): return R(x - 24, y - 15, 48, 5, '#FFFFFF', 2) + R(x - 20, y - 11, 4, 12, '#CFE0EC') + R(x + 16, y - 11, 4, 12, '#CFE0EC')
fixe_m = G(RA.replace('OEIL', '1'), 266, 151, .92) + G(RB.replace('OEIL', '1'), 334, 151, .92)
VIF2 = """(()=>{let s=[0,1].map(i=>{const x=((i*420+t*16)%860)-160,y=[34,58][i];return `<g fill="#fff" opacity=".6"><rect x="${x}" y="${y}" width="92" height="15" rx="7.500"/><rect x="${x+20}" y="${y-10}" width="48" height="19" rx="9.500"/></g>`}).join('');
 const av=eio((t+0.1)/(T1*0.86)), mar=t<T1*0.84?1:0, dz=0, cl_=((t+1.1)%2.4)<0.12?0.12:1, o=Math.max(0.1,cl_*(1-dz));
 const xa=228+38*av, xb=372-38*av, sa=mar*Math.abs(Math.sin(t*7))*5, sb=mar*Math.abs(Math.sin(t*7+1.2))*5, j=t>T1&&dz===0?5*Math.abs(Math.sin((t-T1)*3.4)):0, ra=mar*5*Math.sin(t*7)+7*dz, rb=mar*5*Math.sin(t*7+1.2)-7*dz;
 s+=`ARCHE_`;
 const K=['#FF7FA8','#FFC93C','#FFFFFF','#E8544F'];
 for(let i=0;i<26;i++){const t0=t<T1?-9:T1+(i%13)*0.22, u=(t-T1-(i*0.37)%2.6); if(t>T1&&u>0&&t<T3+0.3){const w=(u%2.6), x=196+((i*53)%210)+8*Math.sin(w*4+i), y=4+58*w; s+=`<rect x="${x}" y="${y}" width="5" height="5" rx="1" fill="${K[i%4]}" transform="rotate(${w*200+i*30} ${x+2.5} ${y+2.5})" opacity="${cl((150-y)/20)}"/>`}}
 if(t<T1) for(let i=0;i<7;i++){const w=((t*0.42+i/7)%1), x=214+i*28+9*Math.sin(t*2+i), y=14+128*w; s+=`<ellipse cx="${x}" cy="${y}" rx="3.600" ry="2.200" fill="${K[i%3]}" transform="rotate(${t*90+i*50} ${x} ${y})" opacity="${cl(w*8)*cl((1-w)*6)}"/>`}
 s+=`<g transform="translate(${xa} ${151-sa-j}) rotate(${ra+(mar?0:2.2*Math.sin(t*2.3))}) scale(.92)">${`RA_`.replaceAll('OEIL',o)}</g><g transform="translate(${xb} ${151-sb-j}) rotate(${rb+(mar?0:2.2*Math.sin(t*2.3+0.8))}) scale(.92)">${`RB_`.replaceAll('OEIL',o)}</g>`;
 return s;})()""".replace('ARCHE_', ARCHE + R(196, 150, 208, 9, '#EFF8FF', 2)).replace('RA_', RA).replace('RB_', RB)
S2 = Scene('b', fond=fond_m, sujet='', x=300, y=152, vie='fixe', entree='grandit', mystere='cache', haut=10, bas='#7FB58A', vif=VIF2, fixe=fixe_m, eclat=[], cx=300, sol=152, ysol=735, z1=1.5)

# --- Le smile : un coyote traverse l'autoroute sur un pont couvert d'herbe
def coyote(pattes='{P}'):
    """Coyote de profil, tête à droite, 122 de long, 76 de haut. Pattes à part (coy_patte). Ancrage : sol, milieu."""
    g, g2, cr, k = '#B98A55', '#94683B', '#F6E3C3', '#2E2017'
    b = D('M-40 -46Q-62 -44 -70 -22Q-74 -8 -66 -5Q-57 -8 -54 -20Q-50 -32 -36 -36Z', g2) + D('M-70 -20Q-74 -8 -66 -5Q-60 -7 -57 -14Z', k)
    b += D('M-46 -38Q-44 -51 -24 -51Q0 -48 18 -54Q28 -58 36 -52L38 -36Q32 -22 12 -22Q-10 -24 -26 -21Q-44 -22 -46 -38Z', g) + D('M-40 -44Q-32 -51 -20 -50Q0 -47 18 -53Q8 -42 -10 -41Q-28 -40 -40 -44Z', g2) + D('M10 -22Q-6 -23 -18 -21.500Q-2 -27 10 -26Z', cr)
    h = D('M28 -68L24 -86L41 -74Z', g2) + D('M40 -72L45 -89L54 -69Z', g) + D('M44 -73L46.500 -83L51 -70.500Z', cr)
    h += D('M12 -46Q22 -70 40 -74Q55 -75 60 -63L80 -54.500Q84 -51 80 -47Q68 -42 57 -44Q50 -36 40 -28Q20 -28 12 -46Z', g) + D('M80 -54.500Q84 -51 80 -47Q68 -42 57 -44Q48 -36 39 -31Q33 -35 38 -45Q48 -54 62 -53.500Z', cr)
    h += C(80.500, -52.500, 3.3, k) + f'<g transform="translate(56 -61) scale(1 {{CLIN}})">{C(0, 0, 2.9, k)}{C(1, -1, 1, "#fff")}</g>' + L('M77 -46.500Q69 -45 62 -48', k, 1.5)
    return b + G(h, -4, 3)
def patte(c, arriere):
    """Une patte : hanche en (0, 0), pied à 26 sous elle."""
    return (D('M-10 -9Q-13 6 -5.500 12L-7 29H1.500L4 13Q13 3 9 -9Z', c) if arriere else D('M-7 -9L-3.500 29H4L7.500 -9Z', c)) + (D('M-8 32Q-8 26.500 -2.500 26.500Q6 26.500 6 32Z', c) if arriere else D('M-5 32Q-5 26.500 1 26.500Q9.500 26.500 9.500 32Z', c))
PT = [(-34, -26, 1, '#94683B', .5), (26, -26, 0, '#94683B', 2.6), (-27, -26, 1, '#B98A55', 3.6), (18, -26, 0, '#B98A55', 5.7)]
def coy_fixe():
    ang = (12, -13, -9, 9)
    return ''.join(G(patte(c, a), x, y, 1, r) for (x, y, a, c, _), r in zip(PT[:2], ang)) + coyote().replace('{CLIN}', '1') + ''.join(G(patte(c, a), x, y, 1, r) for (x, y, a, c, _), r in zip(PT[2:], ang[2:]))
def buis(x, y, s, c='#6C8F2F', c2='#8FB040'): return G(C(-12, -8, 10, c) + C(12, -8, 10, c) + C(0, -13, 13, c) + R(-20, -8, 40, 9, c, 4) + C(-5, -16, 5, c2) + C(10, -12, 4, c2), x, y, s)
def auto(c, face):
    """Petite voiture de face (phares) ou de dos (feux rouges), 44 de large, 36 de haut. Ancrage : sol, milieu."""
    b = R(-18, -9, 8, 10, '#2E2A1A', 2) + R(10, -9, 8, 10, '#2E2A1A', 2) + D('M-15 -20L-11 -34Q-10 -36 -7 -36H7Q10 -36 11 -34L15 -20Z', c) + D('M-11.500 -20L-8.500 -31H8.500L11.500 -20Z', '#CFE8F2') + R(-21, -21, 42, 16, c, 5)
    return b + ''.join(R(x, -17, 8, 5, '#FFF3C4' if face else '#C8201E', 2) for x in (-18, 10)) + R(-7, -12, 14, 4, '#2E2A1A', 1, 'opacity=".55"')
Y = 108
collines = D('M0 74Q70 48 150 66T300 58T430 62T540 50V176H0Z', '#E6CF6C') + D('M0 92Q120 74 260 88T540 78V176H0Z', '#C5C95A') + '<g>' + C(228, 36, 26, '#FFC93C', 'opacity=".25"') + C(228, 36, 16, '#FFC93C') + '</g>'
XV, YV = 300, 98                                     # point de fuite de la route, caché derrière le pont
def pers(voie, y): k = (y - YV) / 78; return XV + voie * 58 * k, k
route = R(0, Y + 14, 540, 800, '#A9A54A') + D(f'M{XV - 43} 116L{XV - 1900} 900H{XV + 1900}L{XV + 43} 116Z', '#5A6068') + D(f'M{XV - 2} 116L{XV - 44} 900H{XV + 44}L{XV + 2} 116Z', '#FFF6C9')
herbe = D(f'M0 {Y}Q140 {Y-7} 300 {Y-2}T540 {Y-3}V{Y+14}H0Z', '#8FA63A') + R(0, Y + 7, 540, 9, '#D8CBA0') + R(0, Y + 14, 540, 3, '#B5A671')
piles = ''.join(R(x, Y + 15, 20, 70, '#D8CBA0') + R(x + 13, Y + 15, 7, 70, '#B5A671') for x in (-150, 60, 520, 730))
BUI = buis(118, Y - 1, .95) + buis(36, Y + 1, .95) + buis(432, Y, .8) + buis(492, Y - 1, 1.15) + buis(566, Y, .9) + buis(-26, Y, .9)
AUT = [[auto(c, True), auto(c, False)] for c in ('#E2523C', '#FFFFFF', '#2F7FB3', '#F7B719', '#5FA878')]
S_C = .86
def pose(c, face, voie, y): x, k = pers(voie, y); return G(AUT[c][0 if face else 1], x, y, k)
fixe_s = pose(0, 1, -1.45, 166) + pose(2, 0, .62, 168) + piles + herbe + BUI + G(coy_fixe(), 296, Y - 4, S_C)
VIF3 = """(()=>{let s=''; const A=AUT_, PT=PT_;
 s+=[-2.5,-1.9,-1.3,-.71,.71,1.3,1.9,2.5].map(v=>`<path d="M${300+v*58*0.24} 116L${300+v*58*10.3-2-Math.abs(v)*2} 900H${300+v*58*10.3+2+Math.abs(v)*2}Z" fill="#fff" opacity=".35"/>`).join(''); const V=[]; [-2.8,-2.2,-1.6,-1,-.42,.42,1,1.6,2.2,2.8].forEach((v,l)=>{for(let i=0;i<2;i++){const f=l<5, w=(((t*(0.27+0.05*((l*3)%4))+i/2+l*0.37)%1)+1)%1, p=f?w:1-w, k=0.26*Math.pow(16,p); V.push([98+78*k,300+v*58*k,k,A[(i*2+l)%5][f?0:1]])}});
 V.sort((a,b)=>a[0]-b[0]).forEach(([y,x,k,g])=>{s+=`<g transform="translate(${x} ${y}) scale(${(0.8-0.2*eio((t-T1-0.3)/0.5))*k})">${g}</g>`});
 s+=`PILES_`;
 const nu=t<T1-0.2, reg=eb((t-0.2)/0.4), z=t<T1-0.2?126:126+170*eio((t-T1+0.2)/1.15)+30*eio((t-T1-0.3)/0.5), fin=t>T1+1.05&&t<T2, arr=t>=T2+0.1;
 const marche=(t>=T1-0.2&&t<T1+0.95)||(t>T2+0.2&&t<T2+1.6), dx=t>T2+0.2?34*eio((t-T2-0.2)/1.4):0, v=marche?1:0, x=z+dx, k=(t%2.300)<0.110?0.12:1;
 const pat=(p)=>{const a=v?24*Math.sin(t*13+p[4]):[12,-13,-9,9][PT.indexOf(p)]*0.6; return `<g transform="translate(${p[0]} ${p[1]}) rotate(${a})">${p[5]}</g>`};
 const cache=nu?`translate(${126+3*Math.sin(t*1.7)} ${Y_+22-19*reg-3.5*Math.sin(t*2.300)})`:`translate(${x} ${Y_-4-(v?1.8*Math.abs(Math.sin(t*13)):0)}) rotate(${v?1.2*Math.sin(t*13):1.1*Math.sin(t*2.2)}) scale(1 ${v?1:1+0.014*Math.sin(t*3.4)})`;
 s+=`<g transform="${cache} scale(SC_)">${nu?'':pat(PT[0])+pat(PT[1])}${`LEBUSTE`.replace('{CLIN}',k)}${nu?'':pat(PT[2])+pat(PT[3])}</g>`;
 s+=`HERBE_`; const gb=2.35-1.25*eio((t-T1-0.3)/0.5); s+=`<g transform="translate(170 ${Y_+1}) scale(${gb} ${gb*(1+0.02*Math.sin(t*3))})">GROSB_</g>`; return s;})()"""
VIF3 = (VIF3.replace('AUT_', _j.dumps(AUT)).replace('PT_', _j.dumps([[*p[:2], p[2], p[3], p[4], patte(p[3], p[2])] for p in PT])).replace('PILES_', piles).replace('Y_', str(Y)).replace('SC_', str(S_C)).replace('LEBUSTE', coyote()).replace('HERBE_', herbe + BUI.replace(buis(118, Y - 1, .95), '')).replace('GROSB_', buis(0, 0, 1)))
S3 = Scene('j', fond=collines + route, sujet='', x=296, y=152, vie='fixe', entree='grandit', mystere='cache', haut=10, bas='#A9A54A', vif=VIF3, fixe=fixe_s, eclat=[], cx=296, sol=152, ysol=735, z1=1.5)

SCENES = [S1, S2, S3]
def f1(n): return S1.image(n)
def f2(n): return S2.image(n)
def f3(n): return S3.image(n)
