"""JUST 3 : une scène par info, dessinée une seule fois et utilisée deux fois :
- `image(n)` : le bandeau fixe des slides (comme une fonction de dessins.py) ;
- la vidéo « une seule info » (moteur/solo.py), où le décor vit et où le sujet entre en scène.

Dans editions/DATE/dessins.py :
    from dessins import *
    from scenes import Scene
    S1 = Scene('r', fond=…, sujet=…, x=300, y=158, …)      # France ('r'), Monde ('b'), Le smile ('j')
    S2 = …; S3 = …
    SCENES = [S1, S2, S3]
    def f1(n): return S1.image(n)                          # puis f2 et f3
puis `python3 moteur/dessins.py DATE f1 f2 f3`, comme d'habitude.

Repère : celui de DESSINS.md (x de -60 à 600, y de 0 à 176). Voir VIDEOS.md pour les réglages."""
import re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dessins as D_

CIELS = {'r': ('#7C2450', '#E58AB0'), 'b': ('#8CCBF2', '#E3F4FF'), 'j': ('#FFE27A', '#FFF6C9')}
ENTREES = ('surgit', 'gauche', 'droite', 'tombe', 'grandit')
MYSTERES = ('cache', 'ombre', 'visible')
VIES = ('respire', 'flotte', 'roule', 'balance', 'vole', 'fixe')
AMBIANCES = ('', 'eau', 'route', 'neige', 'pluie', 'poussiere', 'etincelles')


def etendre(b):
    """Prolonge les décors écrits de x = 0 à x = 540 (sols, collines, rectangles) bien au-delà du cadre."""
    b = re.sub(r'd="M0 (-?\d+)', r'd="M-200 \1L0 \1', b)
    b = re.sub(r'540 (-?\d+)V', r'540 \1L760 \1V', b)
    b = b.replace('H540', 'H760').replace('V176H0Z', 'V176H-200Z')
    return re.sub(r'<rect x="0" y="([\d.]+)" width="540"', r'<rect x="-200" y="\1" width="960"', b)


class Scene:
    """p        : 'r', 'b' ou 'j' (rubrique).
    fond     : SVG du décor, derrière le sujet.
    sujet    : SVG du sujet, dessiné autour de (0, 0), posé au sol au milieu (comme les éléments de la banque).
               {CLIN} (échelle verticale des yeux) et {REG} (regard, en px) y sont remplacés à chaque image.
    x, y, s  : où poser le sujet, et son échelle.        x2 : où il revient à la deuxième page (défaut : x).
    haut     : hauteur du sujet une fois posé, en unités du dessin (pour le cacher entièrement).
    devant   : SVG qui passe devant le sujet (herbe, muret…). Avec ambiance='eau', l'eau est dessinée toute seule.
    bas      : couleur du sol sous le dessin (le sol est prolongé jusqu'en bas de l'écran en ouverture).
    entree   : surgit (de dessous ; il faut de l'eau ou un `devant`), gauche, droite, tombe, grandit.
    mystere  : cache (absent en ouverture ; avec surgit, il jette un regard), ombre (silhouette), visible.
    regard   : avec surgit et cache, part du sujet qui dépasse pendant l'ouverture (0 = rien).
    sujet2   : variante du sujet pour la fin de la première page (la loutre revient avec un poisson).
    vie      : petit mouvement continu du sujet : respire, flotte, roule, balance, vole, fixe.
    ambiance : eau, route, neige, pluie, poussiere, etincelles, ou ''.
    vif      : expression JavaScript qui renvoie du SVG animé, entre le fond et le sujet. Elle reçoit t (secondes),
               r (0 avant la révélation, 1 après), cl, eo, eio, eb (courbes).
    fixe     : version immobile de ce que `vif` ajoute (soleil, arbre…), pour le bandeau des slides.
    eclat    : couleurs des gouttes ou des confettis quand le sujet apparaît ; () pour rien.
    cx, sol  : point du dessin qui reste au centre, et ligne de sol.   ysol : sa hauteur à l'écran en ouverture.
    z1, z2   : grossissement en ouverture et dans le bandeau."""
    def __init__(self, p, fond, sujet, x=300, y=158, s=1.0, x2=None, haut=110, devant='', bas='#8FA63A', entree='grandit', mystere='cache',
                 regard=0.0, sujet2='', vie='respire', ambiance='', vif='', eclat=('#FFFFFF',), fixe='', cx=300, sol=152, ysol=690, z1=1.55, z2=0.86, s_image=None):
        assert p in CIELS, p
        assert entree in ENTREES, entree
        assert mystere in MYSTERES, mystere
        assert vie in VIES, vie
        assert ambiance in AMBIANCES, ambiance
        assert entree != 'surgit' or ambiance == 'eau' or devant, 'surgit : il faut de l’eau ou un `devant` pour cacher le sujet'
        self.p, self.s_image, self.fixe = p, s_image or s, etendre(fixe)
        self.d = dict(fond=etendre(fond), sujet=sujet, sujet2=sujet2, devant=etendre(devant), x=x, y=y, s=s, x2=x if x2 is None else x2, haut=haut, bas=bas,
                      entree=entree, mystere=mystere, regard=regard, vie=vie, amb=ambiance, vif=vif, eclat=list(eclat), cx=cx, sol=sol, ysol=ysol, z1=z1, z2=z2, ciel=CIELS[p])

    def image(self, n):
        d = self.d
        suj = d['sujet'].replace('{CLIN}', '1').replace('{REG}', '0')
        b = d['fond'] + self.fixe + D_.G(suj, d['x'], d['y'], self.s_image)
        if d['amb'] == 'eau':
            y = d['sol']
            b += D_.R(-60, y, 660, 176 - y, '#4FA9CF') + D_.L(f'M60 {y+14}q14 -5 28 0t28 0M210 {y+22}q12 -5 24 0t24 0M420 {y+12}q14 -5 28 0t28 0', '#fff', 2.6, 'opacity=".7"')
        return D_.svg(self.p, b + d['devant'], n)
