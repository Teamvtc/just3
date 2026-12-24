"""Édition du 24/12/2026 : présidentielle avancée (une urne transparente sur une table, entre deux arbres en fleurs de printemps), Clint Eastwood (une caméra de cinéma sur trépied, tournée vers l'horizon dans un désert de l'Ouest, soleil bas), smile (une fusée rattrapée par les bras de sa tour de lancement, au bord de la mer)."""
from dessins import *
from scenes import Scene
import banque as B

NUAGES = """[0,1].map(i=>{const x=((i*430+t*10)%860)-160,y=[24,48][i];return `<g fill="#fff" opacity=".7"><rect x="${x}" y="${y}" width="86" height="14" rx="7"/><rect x="${x+18}" y="${y-9}" width="44" height="18" rx="9"/></g>`}).join('')"""

# --- France : une urne transparente sur une table, au printemps
def urne_table():
    """Urne de vote transparente (cadre clair, fente, quelques enveloppes) posée sur une petite table, 148 de large, 154 de haut. Ancrage : sol, milieu."""
    b = R(-64, -40, 7, 40, '#E3B3C8') + R(57, -40, 7, 40, '#E3B3C8') + R(-74, -48, 148, 9, '#F7D6E4', 3)
    b += R(-40, -146, 80, 98, '#FFFFFF', 3, 'fill-opacity=".4"')
    env = lambda x, y, r: G(R(-14, -9, 28, 18, '#F2A9C6', 2) + D('M-14 -9L0 1L14 -9Z', '#E58AB0'), x, y, 1, r)
    b += env(-20, -60, -8) + env(12, -59, 10) + env(-4, -72, -3) + env(20, -78, 18)
    b += L('M-40 -49V-146H40V-49', '#FFFFFF', 5) + R(-47, -156, 94, 11, '#FFFFFF', 3) + R(-17, -153, 34, 4, '#7C2450', 2)
    return b
def arbre_fleurs(x, s=1.0):
    """Arbre de printemps en fleurs (tronc et boules roses), pour le décor."""
    t = D('M-6 0L-4 -40Q-14 -48 -22 -50L-20 -55Q-10 -53 -3 -46V-56H3V-46Q11 -56 20 -58L22 -53Q12 -49 5 -40L7 0Z', '#5A1E3C')
    t += C(-24, -64, 22, '#F2A9C6') + C(22, -66, 22, '#F2A9C6') + C(0, -80, 26, '#F7C3D8') + C(-10, -60, 16, '#FFE9F2') + C(14, -58, 14, '#F7C3D8')
    return G(t, x, 150, s)
SOL_F = '#8A3A5E'
fond_f = D('M0 132Q150 120 300 128T540 124V176H0Z', '#A84A75') + arbre_fleurs(410, 0.74) + R(0, 150, 540, 26, SOL_F)
PETALES = """[0,1,2,3,4,5,6,7,8].map(i=>{const k=((t*0.11+i/9)%1),x=((i*79+t*16)%720)-90,y=k*190-12;return `<ellipse cx="${x}" cy="${y}" rx="4.2" ry="2.4" fill="#FFE9F2" opacity=".85" transform="rotate(${(t*50+i*40)%360} ${x} ${y})"/>`}).join('')"""
ENVELOPPE = """(()=>{if(t>T1-0.1) return '';const k=eio((t-0.5)/2.2),y=-14+k*42,o=t<2.75?1:Math.max(0,1-(t-2.75)/0.3);return `<g opacity="${o}" transform="translate(300 ${y})"><rect x="-12" y="-8" width="24" height="16" rx="2" fill="#FFE9F2"/><path d="M-12 -8L0 1L12 -8Z" fill="#F2A9C6"/></g>`})()"""
FIXE_F = ''.join(G(f'<ellipse cx="0" cy="0" rx="4.2" ry="2.4" fill="#FFE9F2" opacity=".85"/>', x, y, 1, r) for x, y, r in ((190, 104, 30), (150, 128, 60)))
S1 = Scene('r', fond=fond_f, sujet=urne_table(), x=300, y=151, s=0.86, haut=158, bas=SOL_F, entree='grandit', mystere='ombre', vie='fixe', vif=PETALES + '+' + ENVELOPPE, fixe=FIXE_F, eclat=(), cx=300, sol=150, ysol=745, z1=1.3)

# --- Monde : une caméra de cinéma sur trépied dans un désert de l'Ouest, tournée vers l'horizon
def camera_trepied():
    """Caméra de cinéma à deux bobines sur un trépied, objectif tourné vers la droite, 80 de large, 114 de haut. Ancrage : sol, milieu."""
    b = L('M0 -58L-28 0M0 -58L28 0M0 -58L3 0', '#8C6A3A', 4.5) + R(-8, -62, 16, 6, '#0B2E4A', 2)
    b += C(-16, -98, 14, '#0B2E4A') + C(12, -98, 14, '#0B2E4A') + C(-16, -98, 4, '#6AAFD9') + C(12, -98, 4, '#6AAFD9')
    b += R(-30, -88, 54, 28, '#0B2E4A', 4) + D('M24 -84L40 -90V-58L24 -64Z', '#244A69') + R(-24, -82, 14, 5, '#2F7FB3', 2)
    return b
SOL_M = '#D9B27C'
fond_m = D('M380 140V108H410L418 96H470L478 108H520V140Z', '#C98B5E') + D('M0 140V118H40L46 110H90L96 118H130V140Z', '#D79C6C')
fond_m += D('M0 138Q170 130 300 136T540 134V176H0Z', '#E4C08C') + R(0, 148, 540, 28, SOL_M)
fond_m += G(R(-6, -58, 12, 58, '#5E8B5A', 6) + R(-22, -40, 8, 22, '#5E8B5A', 4) + R(-22, -22, 18, 7, '#5E8B5A', 3) + R(14, -48, 8, 22, '#5E8B5A', 4) + R(4, -30, 18, 7, '#5E8B5A', 3), 150, 150, 0.95)
fond_m += L('M-40 162H40M230 168H330M470 160H560', '#C49A63', 2.5)
S2 = Scene('b', fond=fond_m, sujet=camera_trepied(), x=290, y=152, s=0.95, haut=120, bas=SOL_M, entree='grandit', mystere='ombre', vie='fixe', vif=NUAGES, eclat=(), cx=300, sol=150, ysol=740, z1=1.35)

# --- Le smile : une fusée rattrapée par les bras de sa tour, au bord de la mer
def fusee_starship():
    """Grande fusée argentée à nez arrondi, avec deux paires d'ailerons, 44 de large, 130 de haut. Ancrage : bas, milieu."""
    b = D('M-16 0V-104Q-16 -130 0 -132Q16 -130 16 -104V0Z', '#F4F1E6') + R(-16, -60, 32, 5, '#D8D2BE')
    b += D('M-16 -112L-26 -100V-90L-16 -96Z', '#6B6450') + D('M16 -112L26 -100V-90L16 -96Z', '#6B6450')
    b += D('M-16 -20L-28 -6V2L-16 -4Z', '#6B6450') + D('M16 -20L28 -6V2L16 -4Z', '#6B6450') + R(-12, -2, 24, 4, '#8A836A', 2)
    return b
TOUR = '#5A5440'
tour = R(206, 22, 34, 128, TOUR, 2) + ''.join(L(f'M209 {y}L237 {y+16}M237 {y}L209 {y+16}', '#8A836A', 1.8) for y in range(28, 140, 18)) + R(200, 16, 46, 8, TOUR, 2)
fond_s = R(0, 128, 540, 22, '#7FC4D8') + L('M40 136h26M150 140h20M420 134h30M520 140h22', '#fff', 2, 'opacity=".7"') + tour + R(0, 148, 540, 28, '#C9B89A') + R(0, 148, 540, 5, '#E8DCC4') + R(186, 142, 74, 8, '#A99878', 2)
VAPEUR = """[0,1,2,3,4,5].map(i=>{if(t>T1+0.4) return '';const k=((t*0.9+i/6)%1),x=300+(i%2?1:-1)*(6+k*26),y=108+k*20,o=(1-k)*0.8*(t<T1?1:Math.max(0,1-(t-T1)/0.4));return `<circle cx="${x}" cy="${y}" r="${4+k*9}" fill="#fff" opacity="${o.toFixed(2)}"/>`}).join('')"""
bras = R(238, 62, 96, 8, TOUR, 3) + R(238, 80, 96, 8, TOUR, 3) + R(328, 58, 8, 34, TOUR, 3)
S3 = Scene('j', fond=fond_s, sujet=fusee_starship(), x=300, y=104, s=0.65, haut=134, devant=bras, bas='#C9B89A', entree='grandit', mystere='ombre', vie='fixe', vif=NUAGES + '+' + VAPEUR, eclat=(), cx=300, sol=148, ysol=735, z1=1.3)

SCENES = [S1, S2, S3]
def f1(n): return S1.image(n)
def f2(n): return S2.image(n)
def f3(n): return S3.image(n)
