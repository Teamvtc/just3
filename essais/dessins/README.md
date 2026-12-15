> **Remplacé le 15/12 au soir par `DESSINS.md` (à la racine)** : Simon a décidé de publier les dessins dès le 16/12, sans semaine d'essai. Ce dossier ne sert plus que pour les maquettes étalons.

# Dessins d'ambiance : essai à blanc (16 au 22 décembre 2026)

**Rien de tout ça n'est publié** tant que Simon n'a pas validé. Le moteur (`moteur/`) ne change pas.

## L'idée (Simon, 15/12)
Un bandeau dessiné en haut de chaque slide d'info. Il **plonge dans un thème ou intrigue** ; il n'explique pas la news et ne donne pas la réponse. Le but n'est pas qu'on devine le sujet.

- **Une scène, un symbole** : le tank et la neige suffisent (guerre, hiver) ; la basilique suffit (Barcelone) ; l'hélice d'ADN suffit (génétique).
- **Rien d'explicatif** : pas de flèche, coche, tampon, panneau d'interdiction, pause, étiquette, date, pourcentage ni phrase. Si un texte est nécessaire pour comprendre, changer d'idée. Exceptions : une enseigne naturelle du décor (« Péage », « Bloc opératoire ») et, rarement, un seul chiffre qui intrigue (« 172 »).
- **Ce sont les détails qui gâchent** : dans le doute, enlever. Proportions crédibles entre les objets (le verre et sa table).
- **Chaque info a son dessin**, tous les jours. Une faiblesse de temps en temps passe, jamais à chaque édition, encore moins deux.
- **Dessin sur mesure d'abord** ; les modèles de `outils.py` ne sont qu'un secours.
- Animaux : petite silhouette dans un paysage, pas de gros plan détaillé.
- Jamais : personne réelle reconnaissable, logo, marque, personnage connu, visuel officiel recopié, scène choquante, symbole qui prend parti. Attention aux lectures involontaires (une seule silhouette sombre parmi des blanches, drapeau qui semble visé…).

Version du 15/12 au soir validée par Simon : « C'est très bien comme ça ! C'est top ». Les 4 maquettes du 12 au 15/12 sont l'étalon. Chaque dessin passe devant deux relecteurs : voir RELECTEURS.md.

## Technique
- Bandeau de 540 × 176. Laisser libres les zones des pastilles : x < 160 et x > 400 pour y < 68 (un fond y passe, pas l'objet principal).
- Fond : `svg('r'|'b'|'j', dessin, n)` (rose foncé France, bleu Monde, jaune Le smile) ; formes simples, aplats, peu de contours. Vraies couleurs permises quand elles identifient (drapeau, pièces).
- Écrire les 3 fonctions dans `essais/dessins/DATE/dessins.py` (`from outils import *` en tête), puis `python3 essais/dessins/rendre_essai.py DATE f1 f2 f3`.

## Modèles de secours (`outils.py`)
`censure` (vote, Parlement français) · `economies` (État, budget) · `peages` (route, transports) · `reseaux` (numérique) · `treves` (guerre, hiver) · `martin` (Canada) · `puigdemont` (Barcelone, Espagne) · `billets` (euro, argent) · `gorgees` (hôpital) · `genetique` (science, santé) · `albatros` (mer, nature) · `energie` (énergie, climat)
À compléter au fil des jours quand un dessin plaît à Simon.
