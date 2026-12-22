"""Édition du 22/12/2026 : soldes (une boutique sous la neige, des sacs de courses), Corée du Nord (un lanceur de missile dans la neige, pointé vers le ciel), smile (un soutien-gorge qui sèche sur un fil, au soleil)."""
from dessins import *
from scenes import Scene
import banque as B

# --- France : une boutique sous la neige, des sacs de courses posés devant
def boutique():
    """Petit immeuble avec boutique au rez-de-chaussée (store rayé, vêtements en vitrine), 260 de large, 136 de haut. Ancrage : sol, milieu."""
    b = R(-130, -136, 260, 136, '#FFE9F2') + R(-136, -140, 272, 8, '#B54A7C', 2)
    b += ''.join(R(x, -122, 34, 36, '#7C2450', 3) + R(x - 4, -88, 42, 5, '#B54A7C', 1) + L(f'M{x+17} -122V-86', '#FFE9F2', 2) for x in (-104, -17, 70))
    b += ''.join(C(x, -91, 4.5, '#5FA878') + C(x + 9, -92, 4, '#E5679A') + C(x + 18, -91, 4.5, '#5FA878') for x in (-102, -15, 72))
    b += R(-130, -80, 260, 6, '#B54A7C')
    b += ''.join(D(f'M{x} -74h26v22q-13 9 -26 0Z', '#E5679A' if i % 2 == 0 else '#FFFFFF') for i, x in enumerate(range(-130, 130, 26)))
    b += R(-116, -48, 88, 48, '#5B1738', 3) + R(28, -48, 88, 48, '#5B1738', 3) + R(-16, -50, 32, 50, '#3A0A22', 2) + C(9, -24, 2, '#F2A9C6')
    b += L('M-108 -40H-36', '#F2A9C6', 2.5) + D('M-94 -38l-7 5v28h24v-28l-7 -5q-5 4 -10 0Z', '#FFC93C') + D('M-66 -38l-11 7 4 7 5-3v22h18v-22l5 3 4-7-11-7q-7 4 -14 0Z', '#E8544F')
    b += L('M36 -40H108', '#F2A9C6', 2.5) + D('M54 -38q7 4 14 0l9 9-4 6-5-4v23h-14v-23l-5 4-4-6Z', '#8FD3C1') + D('M88 -38l-6 6v26h20v-26l-6 -6q-4 4 -8 0Z', '#FFFFFF')
    return b
SOL_F = '#8A3A5E'
fond_f = D('M0 132Q140 120 300 128T540 122V176H0Z', '#B4557F') + R(0, 152, 540, 24, SOL_F)
S1 = Scene('r', fond=fond_f, fixe=B.neige(seed=5, n=46, evite=(160, 440, 10), zone=(170, 590, 6, 150)), sujet=boutique(), x=300, y=153, haut=140, bas=SOL_F, entree='grandit', mystere='ombre', vie='fixe', ambiance='neige', eclat=('#FFFFFF', '#FFC93C'), cx=300, sol=152, ysol=745, z1=1.4)

# --- Monde : un lanceur de missile dans la neige, pointé vers le ciel, au pied des montagnes
mont = D('M0 120L70 70L130 108L210 52L300 116L380 60L460 112L540 74V176H0Z', '#B9D3E6') + D('M190 66L210 52L232 68L220 64L210 72L200 64Z', '#FFFFFF') + D('M364 72L380 60L398 74L388 70L380 78L372 70Z', '#FFFFFF')
sol_m = D('M0 140Q160 130 300 136T540 132V176H0Z', '#EFF8FF') + D('M0 158Q200 150 540 156V176H0Z', '#D6EEFF')
def lanceur():
    """Camion lanceur de profil, missile dressé vers le ciel, 170 de long. Ancrage : sol, milieu."""
    b = ''.join(C(x, -10, 10, '#0B2E4A') + C(x, -10, 4, '#6AAFD9') for x in (-58, -32, 26, 52))
    b += R(-80, -34, 174, 18, '#2F5D45', 3) + D('M58 -34V-60H78Q86 -60 88 -50L92 -34Z', '#2F5D45') + R(68, -56, 14, 12, '#9DD3F0', 2)
    b += D('M-52 -36L-40 -36L18 -118L6 -124Z', '#4C7A5E')
    b += G(D('M-7 0V-92Q-7 -104 0 -112Q7 -104 7 -92V0Z', '#F4F7FA') + R(-7, -70, 14, 5, '#9DB3C2'), -30, -40, 1, 33)
    return b
LANCEUR = lanceur()
S2 = Scene('b', fond=mont + sol_m, fixe=B.neige(seed=9, n=50, evite=(190, 420, 10), zone=(170, 590, 6, 150)), sujet=LANCEUR, x=300, y=154, haut=150, bas='#D6EEFF', entree='droite', mystere='ombre', vie='fixe', ambiance='neige', eclat=(), cx=300, sol=152, ysol=735, z1=1.3)

# --- Le smile : un soutien-gorge et du linge qui sèchent sur un fil, au soleil
coll = C(482, 100, 20, '#FFC93C') + D('M0 128Q130 108 280 122T540 112V176H0Z', '#A9BF52') + D('M0 150Q170 132 330 148T540 140V176H0Z', '#8FA63A')
fil = R(176, 56, 5, 100, '#8C6A3A', 2) + R(424, 56, 5, 100, '#8C6A3A', 2) + L('M178 62Q302 84 426 62', '#FFFFFF', 2)
def fleurs():
    import math
    f = lambda x, y, c: L(f'M{x} {y}v12', '#5F7326', 2.2) + ''.join(C(round(x + 4.5 * math.cos(t), 1), round(y + 4.5 * math.sin(t), 1), 3.2, c) for t in [k * 1.2566 for k in range(5)]) + C(x, y, 2.4, '#FFC93C')
    return ''.join(f(x, y, c) for x, y, c in ((-20, 148, '#FFFFFF'), (60, 152, '#E5679A'), (140, 146, '#FFFFFF'), (470, 150, '#E5679A'), (520, 144, '#FFFFFF'), (580, 150, '#E5679A')))
def pince(x, y): return R(x - 2, y - 6, 4, 10, '#B59A1E', 1)
def soutien(c='#F7CFDC', c2='#E9AFC3'):
    """Soutien-gorge simple suspendu, 70 de large. Ancrage : milieu du haut."""
    b = L('M-34 2Q-30 30 -8 34M34 2Q30 30 8 34', c2, 3) + D('M-30 8Q-30 34 -12 36Q0 36 0 22Q0 8 -14 6Z', c) + D('M30 8Q30 34 12 36Q0 36 0 22Q0 8 14 6Z', c)
    b += L('M-24 8L-28 0M24 8L28 0', c2, 2.5)
    return b + pince(-28, 0) + pince(28, 0)
def serviette(c, w=34, h=44): return D(f'M{-w/2} 0H{w/2}V{h}H{-w/2}Z', c) + R(-w / 2, h - 7, w, 3, '#FFFFFF') + pince(-w / 2 + 5, 0) + pince(w / 2 - 5, 0)
linge = G(serviette('#8FD3C1'), 222, 71)
NUAGES = """[0,1].map(i=>{const x=((i*430+t*14)%860)-160,y=[22,46][i];return `<g fill="#fff" opacity=".7"><rect x="${x}" y="${y}" width="86" height="14" rx="7"/><rect x="${x+18}" y="${y-9}" width="44" height="18" rx="9"/></g>`}).join('')"""
S3 = Scene('j', fond=coll + fleurs() + fil + linge, sujet=soutien(), x=318, y=75, s=1.4, haut=56, bas='#8FA63A', entree='grandit', mystere='cache', vie='balance', vif=NUAGES, eclat=('#FFFFFF', '#E5679A'), cx=300, sol=152, ysol=735, z1=1.4)

SCENES = [S1, S2, S3]
def f1(n): return S1.image(n)
def f2(n): return S2.image(n)
def f3(n): return S3.image(n)
