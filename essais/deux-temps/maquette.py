"""Maquette (19/12/2026, idée de Simon) : l'explication en deux temps sur les slides du carrousel. Ne modifie pas le moteur.
Archive : adopté le jour même, c'est maintenant dans moteur/just3.py (`detail`) ; utiliser moteur/rendre.py.
python3 essais/deux-temps/maquette.py essais/deux-temps/2026-12-19/actu.json"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'moteur'))
import just3 as J, rendre
def patch(f0, corps, titre, centre):
    def f(e, a, k, size, Y0, f=1.0):
        h = f0(e, a, k, size, Y0, f); i = e['infos'][k]; fg = J.C[k][1]
        fin = h.index(J.fr(i['d'])); deb = h.rindex('<div', 0, fin)
        bloc = (f'<div style="display: flex; flex-direction: column; gap: {11 if not centre else 12}px; margin-top: 10px; align-items: {"center" if centre else "flex-start"}">'
                f'<div style="font-family: {J.AN}; font-size: {titre * f:.1f}px; text-transform: uppercase; background: color-mix(in srgb, {fg} 13%, transparent); padding: .2em 10px .2em; margin-left: {0 if centre else -2}px"><div style="{J.TRIM}">{J.fr(i["q"])}</div></div>'
                f'<div style="font-size: {corps * f:.1f}px; line-height: 1.42; opacity: 0.82; text-wrap: pretty">')
        return h[:deb] + bloc + h[fin:].replace('</div>', '</div></div>', 1)
    return f
J.ig_info_dessin = patch(J.ig_info_dessin, 17.5, 27, False)
J.tt_info_dessin = patch(J.tt_info_dessin, 19, 29, True)
sys.exit(rendre.main(sys.argv[1]))
