"""Édition du 20/12/2026 : manifestations (un mégaphone se lève au-dessus de la foule), ONU (un pupitre vide devant des drapeaux, le vent emporte les feuilles), Tahoe (un ours derrière un buisson, au bord d'un lac de montagne)."""
from dessins import *
from scenes import Scene
import banque as B

# --- France : une foule de dos, des pancartes, un mégaphone qui se lève
q = P['r']
CORPS, CORPS2 = '#9A3A69', '#B9527F'
def tete(x, y, s, corps, bonnet, revers):
    """Personnage de dos, en bonnet : épaules et tête. Ancrage : bas des épaules, milieu."""
    b = D('M-25 60V2Q-25 -13 -9 -16H9Q25 -13 25 2V60Z', corps) + C(0, -27, 13, '#E9B59A') + D('M-14.5 -25Q-15 -44 0 -44Q15 -44 14.500 -25Z', bonnet) + R(-16, -29, 32, 8, revers, 4) + C(0, -45, 4.6, revers)
    return G(b, x, y, s)
def pancarte(w, h, long, c='#FFE9F2'):
    """Pancarte à gribouillis. Ancrage : bas du manche, milieu."""
    b = R(-2.2, -long, 4.4, long, '#D9A066', 2) + R(-w / 2, -long - h + 6, w, h, c, 4)
    y0 = -long - h + 6
    return b + L(f'M{-w/2+8} {y0+h*.34:.1f}q4 -5 8 0t8 0t8 0' + ('t8 0' if w > 46 else ''), '#C9487F', 3.2) + L(f'M{-w/2+8} {y0+h*.68:.1f}H{w/2-12}', '#C9487F', 3.2)
def megaphone():
    """Mégaphone jaune tenu par un bras levé, pavillon vers la droite. Ancrage : bas de la manche, milieu."""
    b = D('M-16 90L-10 -22H10L16 90Z', '#FFE9F2') + R(-11.5, -28, 23, 9, '#F2A9C6', 4) + R(-6, -44, 12, 19, '#E9B59A', 6)
    m = R(-7, -2, 9, 22, '#D99A1C', 4) + D('M-24 -13H-2L36 -31V23L-2 9H-24Q-30 9 -30 3V-7Q-30 -13 -24 -13Z', '#FFC93C') + D('M-2 -2L36 4V23L-2 9H-24Q-30 9 -30 3V-2Z', '#E9AD22')
    m += '<ellipse cx="36" cy="-4" rx="8" ry="27" fill="#FFF3D1"/><ellipse cx="37.500" cy="-4" rx="5" ry="20" fill="#D99A1C"/>' + C(37, -4, 5, '#8A2F5C') + R(-35, -9, 8, 14, '#8A2F5C', 3)
    m += R(-9, 1, 13, 5, '#E9B59A', 2.5) + R(-9, 7, 12, 5, '#E9B59A', 2.5)
    return b + G(m, 1, -46, 1, -14)
ARR = [(-30, 136, .62), (8, 138, .62), (48, 135, .62), (90, 138, .62), (134, 135, .62), (176, 138, .62), (214, 135, .62), (256, 138, .62), (344, 138, .62), (386, 135, .62), (428, 138, .62), (470, 135, .62), (512, 138, .62), (552, 135, .62), (590, 138, .62)]
AVT = [(-44, 158), (6, 160), (58, 157), (110, 160), (164, 158), (216, 160), (268, 157), (334, 160), (388, 157), (440, 160), (492, 158), (544, 160), (594, 157)]
BON = ['#FFC93C', '#FFE9F2', '#F2A9C6', '#FF7FA8', '#FFD9E6', '#8FD0C8']
arr = [tete(x, y, s, CORPS2, BON[(i * 5 + 2) % 6], '#FFF6FA' if (i * 5 + 2) % 6 not in (1, 4) else '#FF7FA8') for i, (x, y, s) in enumerate(ARR)]
avt = [tete(x, y, .95, CORPS, BON[(i * 4 + i // 3) % 6], '#FFF6FA' if (i * 4 + i // 3) % 6 not in (1, 4) else '#FF7FA8') for i, (x, y) in enumerate(AVT)]
PAN = [(190, 172, pancarte(54, 36, 86), -4), (242, 172, pancarte(42, 28, 60, '#FFD9E6'), 2), (414, 172, pancarte(54, 34, 72), 4)]
avt[7] = tete(334, 160, .95, CORPS, '#8FD0C8', '#FFF6FA')   # bonnet vert d'eau devant le mégaphone jaune (relecteur vidéo)
MEG = megaphone()
ONDES = L('M0.0 -13Q8 0 0 13', '#FFE9F2', 4)
fixe_f = ''.join(arr) + ''.join(G(p, x, y, 1, r) for x, y, p, r in PAN) + G(MEG, 306, 128) + G(ONDES, 358, 73, 1, -14) + ''.join(avt)
import json as _j
# vidéo seulement : un troisième rang tout devant pendant l'ouverture (il cache le bas du bras et des manches)
DEV = [tete(x, 208 + (i % 2) * 3, 1.12, '#8A2F5C', BON[(i * 5 + 1) % 6], '#FFF6FA' if (i * 5 + 1) % 6 not in (1, 4) else '#FF7FA8') for i, x in enumerate((-64, -4, 58, 120, 184, 244, 306, 362, 418, 480, 542, 604, 664))]
VIF1 = """(()=>{const A=ARR_,V=AVT_,P=PAN_; let s='';
 A.forEach((g,i)=>{s+=`<g transform="translate(0 ${2.2*Math.sin(t*4.2+i*1.7)})">${g}</g>`});
 P.forEach(([x,y,g,a],i)=>{const u=eb((t+0.5-0.28*i)/0.5); s+=`<g transform="translate(${x+(i===0?10*eio((t-T1-0.3)/0.5):0)} ${y+60*(1-u)+3*Math.sin(t*3.8+i*2.1)}) rotate(${a+4*Math.sin(t*2.6+i*1.3)})">${g}</g>`});
 const k=t<T1-0.15?0.30+0.10*Math.sin(t*3):0, m=t<T1-0.15?k*eo(t/1.2):k+(1-k)*eb((t-T1+0.15)/0.45), y=128+95*(1-m), a=t<T1?0:3*Math.sin(t*5.2);
 if(t>T1+0.2) for(let j=0;j<3;j++){const w=((t*1.1+j/3)%1); s+=`<path d="M${358+46*w} ${72-13*w-(10+20*w)}q${8+9*w} ${10+20*w} 0 ${2*(10+20*w)}" fill="none" stroke="#FFE9F2" stroke-width="4.2" stroke-linecap="round" opacity="${0.95*(1-w)*cl(w*6)}"/>`}
 s+=`<g transform="translate(306 ${y}) rotate(${a})">MEG_</g>`;
 V.forEach((g,i)=>{s+=`<g transform="translate(0 ${2.6*Math.sin(t*4.2+i*2.3+1)})">${g}</g>`});
 return `<g transform="translate(${32*eio((t-T1-0.3)/0.5)} 0)">${s}</g><rect x="-300" y="184" width="1200" height="700" fill="CORPS_"/>`+(t<T1+0.8?`<g opacity="${1-eio((t-T1-0.15)/0.45)}"><rect x="-300" y="262" width="1200" height="640" fill="#8A2F5C"/>${DEV_.map((g,i)=>`<g transform="translate(0 ${3*Math.sin(t*4.2+i*1.9)})">${g}</g>`).join('')}</g>`:'');})()""".replace('CORPS_', CORPS).replace('DEV_', _j.dumps(DEV)).replace('ARR_', _j.dumps(arr)).replace('AVT_', _j.dumps(avt)).replace('PAN_', _j.dumps([[x, y, p, r] for x, y, p, r in PAN])).replace('MEG_', MEG)
S1 = Scene('r', fond=D('M0 124Q140 112 300 120T540 114V176H0Z', '#A84474'), sujet='', x=300, y=152, vie='fixe', entree='grandit', mystere='cache', haut=10, bas=CORPS, vif=VIF1, fixe=fixe_f, eclat=[], cx=306, sol=152, ysol=740, z1=1.5)

# --- Monde : un pupitre vide devant une rangée de drapeaux, le vent emporte les feuilles
k = P['b']['ink']
COULD = ['#F7B719', '#2F7FB3', '#FFFFFF', '#E8744F', '#4FA88F', '#FFFFFF', '#F7B719', '#2F7FB3', '#E8744F', '#4FA88F']
XD = [168, 200, 232, 346, 376, 406]
HD = [104] * 6
def drap(x, h, c, t=0):
    y = 140 - h
    return L(f'M{x} 139V{y}', '#7A93A8', 2.6) + C(x, y - 1, 2.6, '#F7B719') + D(f'M{x+1} {y+2}q7 -4 13 0t13 0v18q-6 4 -13 0t-13 0Z', c)
def pupitre():
    """Pupitre d'orateur vide, avec deux micros. Ancrage : sol, milieu."""
    b = R(-34, -7, 68, 8, '#0B2E4A', 2) + D('M-23 -6L-28 -58H28L23 -6Z', '#2F7FB3') + D('M6 -6L8 -58H28L23 -6Z', '#256A97') + D('M-38 -58L-33 -71H33L38 -58Z', '#0B2E4A')
    b += C(0, -33, 10.5, '#8CCBF2') + L('M-12 -70Q-12 -84 -17 -93M12 -70Q12 -84 17 -93', '#33495D', 3) + G(R(-4, -8, 8, 14, '#33495D', 4), -18, -96, 1, -22) + G(R(-4, -8, 8, 14, '#33495D', 4), 18, -96, 1, 22)
    return b
FEU = D('M-9 -12H9V12H-9Z', '#FFFFFF') + L('M-5 -6H5M-5 -1H5M-5 4H2', '#9DB3C2', 1.7)
sol_m = D('M0 130Q130 112 300 124T760 110V176H0Z', '#9CCBA6') + R(0, 140, 540, 36, '#7FB58A') + R(144, 138, 312, 17, '#EFF8FF', 2) + R(126, 155, 348, 21, '#CFE0EC', 2)
PUP = pupitre()
fixe_m = ''.join(drap(x, h, c) for x, h, c in zip(XD, HD, COULD)) + G(PUP, 300, 149)
VIF2 = """(()=>{const X=XD_,H=HD_,K=COULD_, f=1+0.9*eio((t-T1+1.6)/1.5); let s=[0,1,2].map(i=>{const x=((i*300+t*24)%900)-190,y=[30,50,20][i];return `<g fill="#fff" opacity=".6"><rect x="${x}" y="${y}" width="92" height="15" rx="7.5"/><rect x="${x+20}" y="${y-10}" width="48" height="19" rx="9.5"/></g>`}).join('');
 const nu=s; s=''; X.forEach((x,i)=>{const y=140-H[i], h=(u)=>2.6*f*0.75*Math.sin(t*6.5-u*3.1+i*0.9)*u; let d=`M${x+1} ${y+2}`, e=''; for(let j=1;j<=8;j++){const u=j/8; d+=`L${x+1+26*u} ${y+2+h(u)*1.4}`; e=`L${x+1+26*u} ${y+20+h(u)*1.4}`+e}
  s+=`<path d="M${x} 140V${y}" stroke="#7A93A8" stroke-width="2.6" stroke-linecap="round"/><circle cx="${x}" cy="${y-1}" r="2.6" fill="#F7B719"/><path d="${d}${e}L${x+1} ${y+20}Z" fill="${K[i]}"/>`});
 s+=`<g transform="translate(300 149)">PUP_</g>`;
 for(let j=0;j<6;j++){const t0=j<5?(j===0?1.0:j===1?1.9:T1-1.1+0.24*j):1e9, u=t-t0, x0=300+(j%3-1)*9, y0=74-j*1.1;
  if(u<0) s+=`<g transform="translate(${x0} ${y0-2}) rotate(${(j%3-1)*7+(2+5*eio((t-T1+2.2)/1.2))*Math.sin(t*(7+j))}) scale(.95 .62)">FEU_</g>`;
  else if(u<2.6) s+=`<g transform="translate(${x0+95*u+34*u*u} ${y0-118*u+34*u*u+9*Math.sin(u*5+j)}) rotate(${160*u+j*40}) scale(${0.95} ${0.95*(0.55+0.45*Math.abs(Math.cos(u*4+j)))})">FEU_</g>`;}
 return nu+`<g transform="translate(${22*eio((t-T1-0.3)/0.5)} 0)">${s}</g>`;})()""".replace('XD_', str(XD)).replace('HD_', str(HD)).replace('COULD_', str(COULD)).replace('PUP_', PUP).replace('FEU_', FEU)
S2 = Scene('b', fond=sol_m, sujet='', x=300, y=152, vie='fixe', entree='grandit', mystere='cache', haut=10, bas='#CFE0EC', vif=VIF2, fixe=fixe_m, eclat=[], cx=300, sol=152, ysol=730, z1=1.6)

# --- Le smile : lac de montagne, sapins, et un ours derrière un buisson ; des plans de villas en pointillé s'effacent (vidéo)
monts = (D('M0 104L70 72L128 100L196 46L262 92L326 62L372 88L436 50L500 94L548 70L620 100L680 66L760 96V176H0Z', '#C9B98A') + D('M196 46L176 62L187 60L196 68L206 59L219 62Z', '#FFFDF2') + D('M436 50L420 60L429 60L437 68L445 59L453 62Z', '#FFFDF2')
         + D('M0 116Q120 98 270 108T540 100V176H0Z', '#A9BF52') + D('M0 122Q60 113 170 116T400 113T540 117V136Q380 144 260 137T0 141Z', '#5DB4DA') + L('M120 124h26M214 129h34M352 124h24', '#EAF7FD', 2.4) + D('M0 138Q150 128 300 136T540 131V176H0Z', '#8FA63A'))
def sap(x, y, s, c): return G(R(-3, -9, 6, 10, '#6B4A2B') + ''.join(D(f'M0.0 {-a - h}L{w} {-a}H{-w}Z', c) for a, h, w in ((6, 28, 20), (21, 26, 16), (36, 26, 12))), x, y, s)
SAP = [(176, 148, 1.15, '#3F7A4E'), (212, 143, .82, '#5B9A5E'), (404, 144, .92, '#5B9A5E'), (440, 149, 1.2, '#3F7A4E'), (484, 144, .85, '#5B9A5E'), (528, 150, 1.25, '#3F7A4E'), (60, 146, .8, '#5B9A5E'), (18, 150, 1.0, '#3F7A4E'), (-30, 147, .9, '#5B9A5E'), (574, 146, .9, '#5B9A5E')]
br, br2, cl_, kk = '#7A5236', '#5C3B25', '#DDB98C', '#2E2017'
oeil = lambda x: f'<g transform="translate({x} -72) translate({{REG}} 0) scale(1 {{CLIN}})">' + C(0, 0, 3.5, kk) + C(1.1, -1.2, 1.1, '#fff') + '</g>'
def ours():
    """Ours brun assis, de face, 96 de haut. Ancrage : sol, milieu."""
    b = D('M-40 4C-46 -30 -32 -54 0 -54C32 -54 46 -30 40 4Z', br) + D('M-22 4C-25 -22 -16 -39 0 -39C16 -39 25 -22 22 4Z', '#936746')
    b += ''.join(C(s * 24, -90, 10, br) + C(s * 24, -89.5, 5.4, cl_) for s in (-1, 1))
    b += D('M-34 -68C-34 -88 -20 -97 0 -97C20 -97 34 -88 34 -68C34 -52 20 -43 0 -43C-20 -43 -34 -52 -34 -68Z', br)
    b += f'<ellipse cx="0" cy="-59" rx="16" ry="12" fill="{cl_}"/><ellipse cx="0" cy="-65" rx="6.4" ry="4.4" fill="{kk}"/><ellipse cx="-1.8" cy="-66.400" rx="1.900" ry="1" fill="#fff" opacity=".5"/>' + oeil(-15) + oeil(15)
    b += L('M0 -61V-57M-6.500 -56Q-3 -51.500 0 -56.500Q3 -51.500 6.500 -56', kk, 1.9)
    return b
def buisson():
    b = ''.join(C(x, y, r, '#6C8F2F') for x, y, r in ((246, 152, 16), (268, 146, 18), (296, 150, 18), (322, 145, 19), (348, 151, 17))) + R(234, 152, 128, 24, '#6C8F2F', 8)
    b += ''.join(C(x, y, 3, '#E2523C') for x, y in ((250, 150), (274, 143), (302, 154), (328, 144), (350, 156)))
    return b + D('M0 162Q160 153 320 160T540 156V176H0Z', '#7F9F38') + '<rect x="-300" y="170" width="1200" height="700" fill="#7F9F38"/>'
VILLA = '<path d="M-32 0V-27L0 -50L32 -27V0ZM-8 0V-18H8V0" fill="#FFFDF2" fill-opacity=".86" stroke="#9A7B3F" stroke-width="3" stroke-dasharray="6 4.500" stroke-linejoin="round" stroke-dashoffset="DSO"/>'
VIF3 = """(()=>{const S=SAP_; let s=`<circle cx="330" cy="46" r="${30+1.6*Math.sin(t*2.4)}" fill="#FFC93C" opacity=".25"/><circle cx="330" cy="46" r="19" fill="#FFC93C"/>`; s=MONTS_+s.replace(/^/,''); 
 for(let j=0;j<4;j++){const x=((j*170+t*14)%700)-80; s+=`<path d="M${x} ${123+j*3.4}q8 -4 16 0t16 0" fill="none" stroke="#EAF7FD" stroke-width="2.2" stroke-linecap="round" opacity=".8"/>`}
 S.forEach(([x,g],i)=>{const u=eb((t-T1+0.1-0.06*i)/0.45), w=1.6*Math.sin(t*1.8+i); if(u>0) s+=`<g transform="translate(${x} 150) rotate(${w}) scale(1 ${u}) translate(${-x} -150)">${g}</g>`});
 if(t<T1+0.3) [[120,156,1.0],[192,154,.86],[404,154,.9],[478,156,1.0]].forEach(([x,y,k],i)=>{const a=eo((t+0.35-0.12*i)/0.4), o=eio((t-T1+0.45-0.07*i)/0.3); s+=`<g transform="translate(${x} ${y-1.5*Math.sin(t*2.2+i)}) scale(${k*(1+0.25*o)})" opacity="${a*(1-o)}">${`VILLA_`.replace('DSO',-t*16)}</g>`});
 return s;})()"""
soleil = C(330, 46, 30, '#FFC93C', 'opacity=".25"') + C(330, 46, 19, '#FFC93C')
VIF3 = VIF3.replace('SAP_', _j.dumps([[x, sap(x, y, s, c)] for x, y, s, c in SAP])).replace('VILLA_', VILLA).replace("s=MONTS_+s.replace(/^/,''); ", '')
VIF3 = VIF3.replace('let s=`<circle cx="330" cy="46" r="${30+1.6*Math.sin(t*2.4)}" fill="#FFC93C" opacity=".25"/><circle cx="330" cy="46" r="19" fill="#FFC93C"/>`;', "let s='';")
S3 = Scene('j', fond=monts, sujet=ours(), x=298, y=160, s=1.0, haut=102, regard=.74, devant=buisson(), bas='#7F9F38', entree='surgit', mystere='cache', vie='respire', vif=VIF3, fixe=''.join(sap(*a) for a in SAP), eclat=['#8FA63A', '#C5D86A'], cx=298, sol=152, ysol=720, z1=1.55)

SCENES = [S1, S2, S3]
def f1(n): return S1.image(n)
def f2(n): return S2.image(n)
def f3(n): return S3.image(n)
