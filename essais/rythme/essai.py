"""Essai (19/12/2026, idée de Simon) : durée de chaque page selon le nombre de signes, et musique prolongée. Ne modifie pas le moteur.
python3 essais/rythme/essai.py DOSSIER_DE_SORTIE"""
import sys, os, math, json, numpy as np
R0 = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')); sys.path.insert(0, R0 + '/moteur')
import reel, solo, just3
SIGNES_S, PAS = 15, 1.2                       # 15 signes par seconde, arrondi à la demi-mesure au-dessus
def page(n, mini): return max(mini, math.ceil(round(n / SIGNES_S / PAS, 3)) * PAS)
def rythme(i, x):
    t1 = 3.6; t2 = t1 + page(len(i['word']) + len(i['s']), 6.0); t3 = t2 + page(len(x['mot2']) + len(x['texte2']), 4.8)
    return tuple(round(t, 3) for t in (t1, t2, t3, t3 + 3.0))
# Prolonger un morceau : à un moment calé sur la mesure, on revient 2 ou 4 mesures en arrière, par un fondu de 60 ms
BOUCLES = {'essai-3.mp3': (10.2, 2), 'a-fresh-start.mp3': (13.8, 4), 'morning-fingerpicks.mp3': (15.0, 2), 'sunny-morning-pick-2.mp3': (13.8, 4), 'sunny-cafe-groove.mp3': (17.4, 4), 'essai-2.mp3': (10.2, 2)}
lire0 = reel.lire_musique
def lire(chemin, *a, **k):
    x, info = lire0(chemin, *a, **k); f = os.path.basename(chemin); SR = reel.SR
    i0 = -(json.load(open(R0 + '/musiques/calages-solo.json'))[f] + 1.2); t, nb = BOUCLES[f]
    s, J, m = int((i0 + t) * SR), int(nb * 2.4 * SR), x.mean(1); w = int(.12 * SR); ref = m[s - w:s + w]
    d = max(range(-int(.03 * SR), int(.03 * SR), 8), key=lambda d: float(np.dot(ref, m[s - J + d - w:s - J + d + w])) / (1e-9 + np.linalg.norm(m[s - J + d - w:s - J + d + w])))
    r = s - J + d; n = int(.06 * SR); u = np.linspace(0, np.pi / 2, n)[:, None]
    info = dict(info, boucle=f'{nb} mesures à {t} s, raccord {d / SR * 1000:.0f} ms')
    return np.concatenate([x[:s], x[s:s + n] * np.cos(u) + x[r:r + n] * np.sin(u), x[r + n:]]), info
if __name__ == '__main__':
    reel.lire_musique = lire; solo.rythme = rythme; solo.REPO = os.path.abspath(sys.argv[1]); charger0 = solo.charger
    def charger(d):
        dos, e, v, sc = charger0(d); i = e['infos'][1]
        i['s'] = "Le Japon veut 382 milliards d'euros pour sa défense en cinq ans, soit 54 % de plus qu'avant."
        return dos, e, v, sc
    solo.charger = charger; just3.installer_polices()
    print(json.dumps(solo.fabriquer('2026-12-19', 1), ensure_ascii=False, indent=1))
    for nom, f in solo.MUSIQUES: print(nom, lire(R0 + '/musiques/' + f)[1].get('boucle'))
