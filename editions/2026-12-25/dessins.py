"""Édition du 25/12/2026 : médicament contre le cancer du pancréas (une boîte de médicament à croix verte et des gélules, la nuit, sous la neige), Kinshasa (des maisons à toit de tôle dans l'eau montée, sous la pluie et les nuages), smile (un brin de gui qui pousse sur une branche d'hiver)."""
from dessins import *
from scenes import Scene

NUAGES = """[0,1].map(i=>{const x=((i*430+t*10)%860)-160,y=[24,48][i];return `<g fill="#fff" opacity=".7"><rect x="${x}" y="${y}" width="86" height="14" rx="7"/><rect x="${x+18}" y="${y-9}" width="44" height="18" rx="9"/></g>`}).join('')"""

# --- France : une boîte de médicament et des gélules, la nuit, sous la neige
def boite_medicament():
    """Boîte de médicament en carton, vue de trois quarts (face, côté, dessus), croix verte sur la face, bande rose, 112 de large, 122 de haut. Ancrage : sol, milieu."""
    b = D('M46 -110L66 -122V-12L46 0Z', '#E3B3C8') + D('M-46 -110L-26 -122H66L46 -110Z', '#FFE9F2')
    b += R(-46, -110, 92, 110, '#FFFFFF', 2) + R(-46, -36, 92, 12, '#D9739F') + R(-46, -18, 92, 4, '#F2A9C6')
    b += R(-7, -92, 14, 42, '#3FB37F', 2) + R(-21, -78, 42, 14, '#3FB37F', 2)
    return b
def gelule(x, y, r):
    """Gélule bicolore couchée, 30 de long."""
    return G(R(-15, -6, 30, 12, '#F2A9C6', 6) + R(0, -6, 15, 12, '#FFFFFF', 0) + R(0, -6, 15, 12, '#FFFFFF', 6) + R(-2, -6, 6, 12, '#FFFFFF'), x, y, 0.85, r)
def medicament():
    """Boîte de médicament et trois gélules posées au sol, 200 de large, 122 de haut. Ancrage : sol, milieu."""
    return boite_medicament() + gelule(-84, -6, -8) + gelule(-72, -17, 14) + gelule(92, -6, 6)
SOL_F = '#8A3A5E'
fond_f = D('M0 140Q150 130 300 136T540 132V176H0Z', '#9E4570') + R(0, 150, 540, 26, SOL_F) + R(0, 150, 540, 4, '#B25C86')
FLOCONS = ''.join(C(x, y, 2.4, '#FFE9F2', 'opacity=".8"') for x, y in ((190, 30), (230, 86), (420, 96), (470, 120), (360, 20), (130, 128), (520, 78), (250, 120), (-20, 110), (580, 130)))
S1 = Scene('r', fond=fond_f, sujet=medicament(), x=300, y=151, s=0.95, haut=128, bas=SOL_F, entree='grandit', mystere='ombre', vie='fixe', ambiance='neige', fixe=FLOCONS, eclat=(), cx=300, sol=150, ysol=745, z1=1.35)

# --- Monde : des maisons à toit de tôle dans l'eau montée, sous la pluie
def maisons_eau():
    """Deux maisons basses à toit de tôle ondulée (une grande, une petite derrière), 220 de large, 104 de haut. Ancrage : sol, milieu."""
    def maison(w, h, mur, toit):
        m = R(-w / 2, -h, w, h, mur, 2)
        m += D(f'M{-w/2-8} {-h}L0 {-h-26}L{w/2+8} {-h}Z', toit)
        m += ''.join(L(f'M{x} {-h-2}L{x*0.15:.1f} {-h-22}', '#5C7F99', 1.4, 'opacity=".6"') for x in range(int(-w / 2) + 6, int(w / 2), 12))
        m += R(w / 2 - 32, -h + 16, 20, 18, '#0B2E4A', 2) + (R(-w / 2 + 12, -h + 16, 20, 18, '#0B2E4A', 2) if w > 100 else '')
        return m
    b = G(maison(92, 74, '#B9CCDB', '#7895AB'), 60, -8)
    b += G(maison(124, 90, '#DCE8F1', '#8FA9BD'), -34, 0)
    return b
SOL_M = '#5E8FAF'
palmier = G(L('M0 0Q4 -40 -2 -78', '#5E7A52', 7) + ''.join(L(f'M-2 -78Q{dx*0.5} {-88+dy*0.3} {dx} {-78+dy}', '#5E8B5A', 6) for dx, dy in ((-34, 6), (-26, -16), (30, 4), (24, -18), (2, -26))), 455, 112, 0.66)
PLUIE_FIXE = ''.join(L(f'M{x} {y}l-5 12', '#FFFFFF', 1.6, 'opacity=".55"') for x, y in ((190, 20), (240, 44), (300, 14), (350, 36), (420, 80), (520, 56), (130, 108), (205, 92), (560, 96), (-20, 100), (90, 120)))
NUEES = ''.join(G(R(-60, -10, 120, 20, '#B7C7D3', 10) + R(-34, -26, 60, 30, '#B7C7D3', 15) + R(4, -20, 40, 24, '#B7C7D3', 12), x, y, sc) for x, y, sc in ((330, 22, 0.9), (450, 92, 0.8), (40, 104, 0.8), (570, 34, 1.0)))
fond_m = NUEES + D('M0 104Q130 94 260 100T540 96V176H0Z', '#93B2C8') + PLUIE_FIXE + D('M0 112Q200 106 540 110V176H0Z', '#7FA8C2')
# l'eau monte devant les maisons (passe devant le sujet)
eau_m = R(0, 100, 540, 76, '#5A87A6', 0, 'opacity=".95"') + L('M60 116q14 -5 28 0t28 0M210 142q12 -5 24 0t24 0M380 114q14 -5 28 0t28 0M480 150q12 -5 24 0t24 0', '#EFF8FF', 2.4, 'opacity=".7"')
S2 = Scene('b', fond=fond_m, sujet=maisons_eau(), x=290, y=150, s=0.95, haut=110, devant=eau_m, bas=SOL_M, entree='grandit', mystere='ombre', vie='fixe', ambiance='pluie', eclat=(), cx=300, sol=100, ysol=740, z1=1.35)

# --- Le smile : un brin de gui qui pousse sur une branche d'hiver
import math
def brin_gui():
    """Brin de gui en gros plan : tiges en Y qui se divisent deux fois, feuilles allongées par paires au bout, baies blanches aux fourches, 170 de large, 170 de haut. Ancrage : base de la tige, milieu."""
    tige = '#7A8F3A'
    seg = [((0.0, 0), (0.0, -30)), ((0.0, -30), (-34, -64)), ((0.0, -30), (34, -64)), ((-34, -64), (-64, -92)), ((-34, -64), (-30, -110)), ((34, -64), (30, -110)), ((34, -64), (64, -92))]
    b = ''.join(L(f'M{a[0]} {a[1]}L{c[0]} {c[1]}', tige, 7) for a, c in seg)
    for (x0, y0), (x, y) in seg[3:]:
        ang = math.degrees(math.atan2(y - y0, x - x0)) + 90
        for dv, col in ((-24, '#8DAA45'), (24, '#A3BE58')):
            a2 = math.radians(ang - 90 + dv)
            cx, cy = x + 21 * math.cos(a2), y + 21 * math.sin(a2)
            b += f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="9" ry="23" fill="{col}" transform="rotate({ang + dv:.1f} {cx:.1f} {cy:.1f})"/>'
    for (x, y) in ((0.0, -30), (-34, -64), (34, -64)):
        b += C(x - 6, y + 3, 7, '#FFFFFF') + C(x + 6, y + 4, 7, '#FFFFFF') + C(x, y - 5, 6.5, '#FFFBE6') + C(x - 6, y + 3, 1.6, '#B59A1E') + C(x + 6, y + 4, 1.6, '#B59A1E')
    return b
BOIS = '#6B5A3A'
branche = D('M0 150Q160 140 300 136T540 120V136Q420 140 300 148T0 166Z', BOIS)
fond_s = D('M0 150Q200 142 540 146V176H0Z', '#FBEFC2') + branche
S3 = Scene('j', fond=fond_s, sujet=brin_gui(), x=300, y=144, s=0.82, haut=140, bas='#FBEFC2', entree='grandit', mystere='ombre', vie='balance', vif=NUAGES, eclat=(), cx=300, sol=142, ysol=740, z1=1.25)

SCENES = [S1, S2, S3]
def f1(n): return S1.image(n)
def f2(n): return S2.image(n)
def f3(n): return S3.image(n)
