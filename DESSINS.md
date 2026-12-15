# Dessins d'ambiance (publiés à partir du 16/12/2026)

Demandé par Simon le 15/12 au soir : un dessin en haut de **chaque** slide d'info, sur Instagram, sur TikTok et dans la vidéo. Style validé : les maquettes du 12 au 15/12 (`essais/dessins/2026-12-*/maquette.jpg`), « C'est très bien comme ça ! C'est top ». Couverture et page de fin : inchangées, sans dessin.

## L'idée
Le dessin **plonge dans un thème ou intrigue**. Il n'explique pas la news et ne donne pas la réponse. Le but n'est pas qu'on devine le sujet.
- **Une scène, un symbole** : le tank et la neige suffisent (guerre, hiver) ; la basilique suffit (Barcelone) ; l'hélice suffit (génétique).
- **Rien d'explicatif** : pas de flèche, coche, tampon, interdiction, pause, étiquette, date, pourcentage ni phrase. S'il faut un texte pour comprendre, changer d'idée. Exceptions : une enseigne naturelle du décor (« Péage »), et rarement un seul chiffre qui intrigue (« 172 »).
- **Ce sont les détails qui gâchent** : dans le doute, enlever. Proportions crédibles (le verre et sa table).
- Le lien avec le titre doit être évident une fois le titre lu (contre-exemple : des oiseaux sur l'eau pour les billets, « ça n'a aucun sens »).
- Une faiblesse de temps en temps passe ; jamais à chaque édition, encore moins deux.
- **Sur mesure d'abord**, les modèles de `moteur/dessins.py` seulement en secours. Ne pas resservir le même dessin deux jours de suite.
- Animaux : petits, simples, dans un paysage.
- **Jamais** : personne réelle reconnaissable, logo, marque, personnage connu, œuvre ou visuel officiel recopié, scène choquante ou sanglante, symbole partisan. Pour un décès, une catastrophe ou une guerre : sobre, jamais moqueur. Attention aux lectures involontaires (une silhouette sombre seule parmi des blanches, un drapeau qui semble visé).

## Fabriquer
1. Écrire `editions/DATE/dessins.py` : `from dessins import *` en tête, puis une fonction `f(n)` par info qui renvoie `svg('r', b, n)` (France), `svg('b', b, n)` (Monde) ou `svg('j', b, n)` (Le smile). Aides : `R` rectangle, `C` cercle, `D` forme, `L` trait, `G` groupe (x, y, échelle, rotation), `T` texte. S'inspirer des 12 modèles.
2. Bandeau de 540 × 176. **Coin haut gauche vide sur 200 × 82** (ciel ou fond seulement : l'étiquette de la rubrique s'y pose), et rien d'important à droite de x = 400 pour y < 68. Objet principal entre x = 170 et x = 430. Sur TikTok et en vidéo, le ciel est prolongé vers le haut tout seul : ne rien couper net contre le bord haut.
3. `python3 moteur/dessins.py DATE f1 f2 f3` écrit `dessin-1.svg` à `dessin-3.svg` dans `editions/DATE/`. Pour prendre un modèle de secours, donner son nom à la place.
4. `rendre.py` et `reel.py` prennent ces dessins tout seuls. S'il en manque un, ou avec `--sans-dessin`, ils sortent le design sans dessin : c'est le dernier filet.

**Modèles de secours** : `censure` (vote, Assemblée ; le « 172 » est à remplacer ou à enlever) · `economies` (État, budget) · `peages` (route, transports) · `reseaux` (numérique) · `treves` (guerre, hiver) · `martin` (Canada) · `puigdemont` (Barcelone) · `billets` (euro, argent) · `gorgees` (hôpital) · `genetique` (science, santé) · `albatros` (mer, nature) · `energie` (énergie, climat). Ajouter ici les dessins qui plaisent à Simon.

## Les deux relecteurs (demandés par Simon)
Deux sous-agents indépendants, en parallèle des relecteurs faits et forme. Ils reçoivent leur grille, les slides Instagram 2 à 4 et TikTok 2 à 4 du jour, et les 4 maquettes étalons. Jamais nos intentions. Pour chaque dessin : note sur 10, `OK` ou `À REFAIRE`, raison en une phrase, correction la plus simple (enlever avant d'ajouter).

**Relecteur « idée »** : 1. ambiance juste ou qui intrigue ; 2. rien d'explicatif, sinon `À REFAIRE` ; 3. lien réel avec le titre ; 4. une seule idée, pas un rébus ; 5. aucun contresens, rien de choquant, de moqueur, de partisan ou de faux, ni personne réelle, logo ou visuel recopié : au moindre doute `À REFAIRE` ; 6. le smile reste léger.

**Relecteur « dessin »** : 1. rien de coupé, mal raccordé, flottant ou superposé ; l'étiquette de rubrique ne mord pas sur l'objet principal ; 2. proportions crédibles ; 3. composition équilibrée, lisible en une seconde sur un téléphone ; 4. formes nettes, peu de détails ; 5. même niveau que les maquettes étalons.

**Décision** : validé si les deux disent `OK` avec au moins 7. Sinon **une** correction, relue par celui qui a refusé. Encore refusé : modèle de secours qui colle au thème. Aucun ne colle : garder le dessin corrigé si le seul reproche est la finition ; si le reproche est un contresens ou un risque, publier toute l'édition sans dessin (`--sans-dessin`).

**Les dessins ne retardent jamais l'édition** : à 7 h 35, ce qui n'est pas validé passe en modèle de secours, ou l'édition sort sans dessin.
