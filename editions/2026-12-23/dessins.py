"""Édition du 23/12/2026 : gazole (deux cuves de stockage, le soir, au bord d'une route), puces (une puce électronique posée sur une carte de circuits), smile (un grand arbre dans une rue, sous un ciel clair)."""
from dessins import *
from scenes import Scene
import banque as B

NUAGES = """[0,1].map(i=>{const x=((i*430+t*14)%860)-160,y=[22,46][i];return `<g fill="#fff" opacity=".7"><rect x="${x}" y="${y}" width="86" height="14" rx="7"/><rect x="${x+18}" y="${y-9}" width="44" height="18" rx="9"/></g>`}).join('')"""

# --- France : deux grosses cuves de stockage de gazole, le soir, au bord d'une route
def cuves():
    """Deux cuves de stockage cylindriques (une grande, une petite) reliées par un tuyau, avec une échelle, 230 de large, 104 de haut. Ancrage : sol, milieu."""
    def cuve(x, w, h, c, c2):
        b = R(x - w / 2, -h, w, h, c, 4) + D(f'M{x - w/2} {-h + 4}Q{x} {-h - 14} {x + w/2} {-h + 4}Z', c2)
        b += R(x - w / 2, -h * 0.62, w, 5, c2) + R(x - w / 2, -h * 0.3, w, 5, c2)
        return b
    b = cuve(-44, 130, 96, '#FFE9F2', '#E9C6D6') + cuve(76, 84, 64, '#F7D6E4', '#E3B3C8')
    b += L('M24 -20H34', '#B54A7C', 7) + ''.join(R(-114, y, 14, 3, '#B54A7C') for y in range(-88, 0, 12)) + R(-116, -96, 3, 96, '#B54A7C') + R(-101, -96, 3, 96, '#B54A7C')
    return b
SOL_F = '#8A3A5E'
fond_f = D('M0 128Q140 116 300 124T540 118V176H0Z', '#B4557F') + R(0, 150, 540, 26, SOL_F) + L('M-60 164H600', '#C9739B', 3, 'stroke-dasharray="26 22"')
CAMION = """(()=>{const x=((t*70+330)%900)-200;return `<g transform="translate(${x} 0)"><rect x="0" y="134" width="64" height="20" rx="9" fill="#F2A9C6"/><rect x="66" y="132" width="24" height="22" rx="4" fill="#E5679A"/><rect x="72" y="136" width="12" height="8" rx="2" fill="#FFE9F2"/><circle cx="16" cy="156" r="6" fill="#3A0A22"/><circle cx="50" cy="156" r="6" fill="#3A0A22"/><circle cx="78" cy="156" r="6" fill="#3A0A22"/></g>`})()"""
S1 = Scene('r', fond=fond_f, sujet=cuves(), x=300, y=151, s=1.0, haut=108, bas=SOL_F, entree='grandit', mystere='ombre', vie='fixe', vif=NUAGES + '+' + CAMION, eclat=('#FFFFFF', '#FFC93C'), cx=300, sol=150, ysol=745, z1=1.4)

# --- Monde : une puce électronique posée sur une carte de circuits
def puce():
    """Puce électronique de face, pattes au sol, 130 de large, 56 de haut. Ancrage : sol, milieu."""
    b = ''.join(R(x, -10, 6, 10, '#C9D6E0', 1) for x in range(-56, 60, 14))
    b += R(-64, -56, 128, 48, '#16324A', 6) + R(-64, -56, 128, 8, '#244A69', 6)
    b += C(-50, -42, 4, '#0B2E4A') + R(-26, -46, 52, 28, '#2C5677', 4) + R(-18, -40, 36, 16, '#6AAFD9', 3)
    return b
PCB = '#2F7D5B'
fond_m = R(0, 118, 540, 58, PCB) + R(0, 118, 540, 4, '#3E9A72')
fond_m += L('M-60 138H120V160H200M380 160H460V136H600M-60 168H90M470 170H600M150 132H230M370 132H440', '#7FD1A8', 2.5)
fond_m += ''.join(C(x, y, 3.5, '#FFC93C') for x, y in ((120, 138), (200, 160), (380, 160), (460, 136), (230, 132), (370, 132)))
TRACES = """[0,1,2].map(i=>{const k=((t*0.35+i/3)%1),pts=[[-60,138],[120,138],[120,160],[200,160]],q=[[600,136],[460,136],[460,160],[380,160]],P=i%2?q:pts,L=P.length-1,s=k*L,j=Math.min(L-1,Math.floor(s)),f=s-j,x=P[j][0]+(P[j+1][0]-P[j][0])*f,y=P[j][1]+(P[j+1][1]-P[j][1])*f;return `<circle cx="${x}" cy="${y}" r="4" fill="#FFF6C9"/>`}).join('')"""
S2 = Scene('b', fond=fond_m, sujet=puce(), x=300, y=150, s=1.3, haut=76, bas=PCB, entree='tombe', mystere='ombre', vie='fixe', vif=TRACES, eclat=('#FFFFFF', '#6AAFD9'), cx=300, sol=150, ysol=735, z1=1.4)

# --- Le smile : un grand arbre dans une rue, sous un ciel clair
def arbre_rond():
    """Grand arbre de ville au feuillage rond, 120 de large, 128 de haut. Ancrage : sol, milieu."""
    b = D('M-7 0L-5 -54Q-16 -64 -26 -66L-24 -72Q-12 -70 -4 -62V-70H4V-60Q12 -72 24 -74L26 -68Q14 -64 6 -54L8 0Z', '#8C6A3A')
    b += C(-32, -82, 30, '#7FA83A') + C(30, -84, 30, '#7FA83A') + C(0, -100, 34, '#8FBF45') + C(-14, -78, 22, '#9CCB52') + C(18, -76, 20, '#8FBF45')
    b += C(-8, -108, 9, '#B4DA6E') + C(22, -96, 6, '#B4DA6E')
    return b
fond_s = B.placer(B.ville(c='#FBEBC4', hmin=24, hmax=52), 0, 135) + R(0, 134, 540, 42, '#C9B89A') + R(0, 134, 540, 6, '#E8DCC4') + R(0, 156, 540, 20, '#A99878')
S3 = Scene('j', fond=fond_s, sujet=arbre_rond(), x=300, y=142, s=0.85, s_image=0.85, haut=134, bas='#A99878', entree='grandit', mystere='ombre', vie='balance', vif=NUAGES, eclat=('#FFFFFF', '#8FBF45'), cx=300, sol=140, ysol=735, z1=1.35)

SCENES = [S1, S2, S3]
def f1(n): return S1.image(n)
def f2(n): return S2.image(n)
def f3(n): return S3.image(n)
