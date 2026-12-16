"""Exemple de référence : les 3 scènes de l'édition du 16/12/2026 (piratage, voitures, loutres)."""
from dessins import *
from scenes import Scene
import random

# --- France : des serveurs attaqués (voyants rouges), puis un cadenas tombe et tout passe au vert
q = P['r']
def baie(x):
    return R(x, 28, 62, 124, q['ink'], 5) + ''.join(R(x + 7, 37 + i * 16, 48, 10, '#5B1A3C', 2.5) for i in range(7))
serveurs = R(0, 150, 540, 26, '#6B1D47') + ''.join(baie(x) for x in (167, 235, 303, 371, 439))
# la baie de gauche s'efface dans le bandeau : l'étiquette de la rubrique s'y pose
voyants = ("""`<g opacity="${1-cl((t-2.6)/0.35)}">BAIE</g>`+""".replace('BAIE', baie(99)) + """[99,167,235,303,371,439].map((x,a)=>[0,1,2,3,4,5,6].map(i=>[0,1,2].map(j=>{
 const v=Math.sin((a*7+i*3+j)*12.9)*43758.5, h=v-Math.floor(v), on=Math.sin(t*(5+7*h)+h*20)>-0.25, rouge=h<0.5+0.35*cl(t/1.6);
 if(a===0&&t>2.8) return ''; const c=r&&t>2.7+0.04*a?(h<.7?'#7BE08A':'#FFE9F2'):(rouge?'#FF4D5E':'#FFE9F2');
 return `<circle cx="${x+15+j*9}" cy="${42+i*16}" r="2.6" fill="${c}" opacity="${on?1:.18}"/>`}).join('')).join('')).join('')
 +(r?'':`<rect x="-200" y="-400" width="960" height="900" fill="#FF2D46" opacity="${0.10+0.10*Math.sin(t*9)}"/>`)""")
cadenas = L('M-29 -58V-82A29 29 0 0 1 29 -82V-58', '#FFE9F2', 11) + R(-48, -64, 96, 70, '#FFC93C', 11) + C(0, -35, 9, q['ink']) + D('M-5 -33H5L8 -12H-8Z', q['ink'])
S1 = Scene('r', fond=serveurs, sujet=cadenas, x=300, y=152, s=1.0, haut=112, bas='#8A2F5C', entree='tombe', mystere='cache', vie='balance', vif=voyants, fixe=''.join(C(x + 15 + j * 9, 42 + i * 16, 2.4, random.Random(x * 9 + i * 5 + j).choice(['#FF4D5E', '#7BE08A', '#FFE9F2'])) for x in (167, 235, 303, 371, 439) for i in range(7) for j in range(3)), eclat=['#FFC93C', '#FFE9F2'], cx=292, sol=152, ysol=700)

# --- Monde : une voiture roule, puis s'arrête devant la pompe
k = P['b']['ink']
campagne = D('M0 122Q110 92 280 110T540 96V176H0Z', '#9CCBA6') + D('M0 140Q200 124 540 136V176H0Z', '#7FB58A') + R(0, 152, 540, 24, '#3F5566')
pompe = G(R(-25, -84, 50, 84, '#fff', 6) + R(-25, -84, 50, 12, P['b']['mid'], 6) + R(-17, -64, 34, 22, k, 3) + R(-30, -5, 60, 8, k, 3) + L('M25 -18H33Q42 -18 42 -28V-52L30 -60', k, 4.5) + R(24, -66, 12, 12, k, 3), 404, 150)
roue = lambda x: C(x, -11, 15, k) + C(x, -11, 6.5, '#D6EEFF')
voiture = (D('M-74 -18Q-76 -36 -56 -39L-38 -41Q-20 -66 4 -66H24Q44 -66 58 -41Q78 -38 78 -18Z', '#E2364C') + D('M-26 -41Q-13 -58 2 -58H8V-41Z', '#EFF8FF') + D('M14 -41V-58H24Q36 -58 46 -41Z', '#EFF8FF')
           + R(-76, -24, 156, 12, '#B5202F', 5) + C(-70, -29, 4, '#FFC93C') + roue(-42) + roue(46))
decor = """(()=>{const p=t<2.4?190*t:190*2.4+38*(1-Math.exp(-(t-2.4)*5)); let s='';
 for(let j=0;j<9;j++){const x=-220+((j*130+p)%1170+1170)%1170; s+=`<g transform="translate(${x} 150)"><rect x="-3" y="-34" width="6" height="34" fill="#7A5A3A"/><circle cx="0" cy="-48" r="${19+(j%3)*3}" fill="${j%2?'#5E9C6C':'#74B080'}"/></g>`}
 for(let j=0;j<6;j++){const u=(t*1.3+j/6)%1; s+=`<circle cx="${352+30*u}" cy="${146-26*u}" r="${3+7*u}" fill="#fff" opacity="${0.55*(1-u)}"/>`}
 return s+`<g transform="translate(${(1-eo((t-1.9)/0.75))*-560} 0)">POMPE</g>`})()""".replace('POMPE', pompe.replace('`', ''))
S2 = Scene('b', fond=campagne, sujet=voiture, x=262, y=158, s=1.12, haut=80, bas='#3F5566', entree='droite', mystere='visible', vie='roule', ambiance='route', vif=decor, fixe=pompe, eclat=[], sol=152, ysol=672, z1=1.6)

# --- Le smile : une loutre jette un regard, puis surgit
br, br2, cl_, kk = '#7A4E2D', '#5F3B20', '#E9CFA6', '#33241A'
oeil = lambda x: f'<g transform="translate({x} -23.5) translate({{REG}} 0) scale(1 {{CLIN}})">' + C(0, 0, 3.3, kk) + C(1, -1.1, 1, '#fff') + '</g>'
def loutre(poisson=False):
    b = D('M-30 -2C-35 20 -47 38 -52 95H52C47 38 35 20 30 -2Z', br) + D('M-15 12Q-25 45 -26 95H26Q25 45 15 12Z', cl_)
    b += C(-31, -21, 5.6, br) + C(31, -21, 5.6, br) + C(-31.5, -21.3, 2.6, br2) + C(31.5, -21.3, 2.6, br2)
    b += D('M-33 10Q-39 3 -38 -6Q-37 -32 0 -33Q37 -32 38 -6Q39 3 33 10Q18 20 0 20Q-18 20 -33 10Z', br)
    b += f'<ellipse cx="0" cy="-3.5" rx="24" ry="12.5" fill="{cl_}"/><ellipse cx="0" cy="-11" rx="8" ry="4.6" fill="{kk}"/><ellipse cx="-2" cy="-12.6" rx="2.2" ry="1" fill="#fff" opacity=".5"/>' + oeil(-19) + oeil(19)
    b += L('M0 -6V-2M-7 0Q-3 4 0 -2Q3 4 7 0', kk, 1.8) + L('M-22 -5L-47 -9M-22 -1L-47 0M22 -5L47 -9M22 -1L47 0', kk, 1.3, 'opacity=".8"')
    if poisson: b += G(D('M-20 0Q-8 -10 12 -2L23 -8V8L12 2Q-8 10 -20 0Z', '#E98A4B') + C(-12, -1.5, 1.6, kk) + L('M-4 -4.5Q0 0 -4 4.5', '#B9602A', 1.4), 2, 5, 1, 4)
    return b
berge = D('M0 96Q110 66 250 94T540 82V176H0Z', '#A9BF52') + D('M0 110Q160 92 330 109T540 99V176H0Z', '#8FA63A') + R(0, 114, 540, 12, '#8CCDE6')
soleil = """`<circle cx="416" cy="76" r="${34+1.8*Math.sin(t*2.6)}" fill="#FFC93C" opacity=".25"/><circle cx="416" cy="76" r="22" fill="#FFC93C"/>`
 +[[150,20,0],[166,32,1.2],[438,24,2.1]].map(([x,h,k])=>{const b=2.4*Math.sin(t*1.9+k);return `<path d="M${x} 126Q${x} ${126-h/2} ${x+b} ${126-h}" fill="none" stroke="#5F7326" stroke-width="3" stroke-linecap="round"/><rect x="${x+b-3.6}" y="${126-h-17}" width="7.2" height="20" rx="3.6" fill="#7A4E2D"/>`}).join('')"""
S3 = Scene('j', fond=berge, vif=soleil, fixe=C(416, 76, 34, '#FFC93C', 'opacity=".25"') + C(416, 76, 22, '#FFC93C'), sujet=loutre(), sujet2=loutre(True), x=336, x2=311, y=97, s=1.5, haut=48, regard=0.36, bas='#2F86B3', entree='surgit', mystere='cache', vie='flotte', ambiance='eau',
           eclat=['#BFE6F5', '#EAF7FD'], cx=300, sol=118, ysol=608, z1=1.7, z2=1.42, s_image=1.0)

SCENES = [S1, S2, S3]
def f1(n): return S1.image(n)
def f2(n): return S2.image(n)
def f3(n): return S3.image(n)
