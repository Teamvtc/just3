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
2. Zone de dessin : x de 0 à 540, y de 0 à 176 ; le bandeau montre aussi 60 de plus de chaque côté (x de -60 à 600), à remplir avec le décor seulement. Les sols et collines écrits `M0 y … T540 y V176H0Z` et les rectangles de largeur 540 sont prolongés tout seuls. À l'écran, le bandeau fait 540 × 144 (affiné le 15/12 : Simon trouvait qu'il prenait trop de place). **Coin haut gauche vide sur 160 × 90** (ciel ou fond seulement : l'étiquette de la rubrique s'y pose), et rien d'important à droite de x = 400 pour y < 68. Objet principal entre x = 170 et x = 430. Sur TikTok et en vidéo, le ciel est prolongé vers le haut tout seul : ne rien couper net contre le bord haut.
3. `python3 moteur/dessins.py DATE f1 f2 f3` écrit `dessin-1.svg` à `dessin-3.svg` dans `editions/DATE/`, et les mêmes en `dessin-1.jpg` à `dessin-3.jpg` (1620 × 432) pour le site (voir SITE.md). Pour prendre un modèle de secours, donner son nom à la place.
4. `rendre.py` et `reel.py` prennent ces dessins tout seuls. Vérifier `"dessins": true` dans le résultat : s'il en manque un, ils sortent le design sans dessin, **qu'on ne publie jamais** (Simon, 15/12).

**Modèles de secours** : `censure` (vote, Assemblée ; le « 172 » est à remplacer ou à enlever) · `economies` (État, budget) · `peages` (route, transports) · `reseaux` (numérique) · `treves` (guerre, hiver) · `martin` (Canada) · `puigdemont` (Barcelone) · `billets` (euro, argent) · `gorgees` (hôpital) · `genetique` (science, santé) · `albatros` (mer, nature) · `energie` (énergie, climat). Ajouter ici les dessins qui plaisent à Simon.

**Modèles neutres, pour n'importe quel sujet** : `france` (village, mairie, drapeau) · `monde` (globe) · `sourire` (lever de soleil fleuri). Grâce à eux, il y a toujours un dessin. Pour un décès ou un drame, ne pas prendre `sourire`.

## Les deux relecteurs (demandés par Simon)
Deux sous-agents indépendants, en parallèle des relecteurs faits et forme. Ils reçoivent leur grille, les slides Instagram 2 à 4 et TikTok 2 à 4 du jour, et les 4 maquettes étalons. Jamais nos intentions. Pour chaque dessin : note sur 10, `OK` ou `À REFAIRE`, raison en une phrase, correction la plus simple (enlever avant d'ajouter).

**Relecteur « idée »** : 1. ambiance juste ou qui intrigue ; 2. rien d'explicatif, sinon `À REFAIRE` ; 3. lien réel avec le titre ; 4. une seule idée, pas un rébus ; 5. aucun contresens, rien de choquant, de moqueur, de partisan ou de faux, ni personne réelle, logo ou visuel recopié : au moindre doute `À REFAIRE` ; 6. le smile reste léger.

**Relecteur « dessin »** : 1. rien de coupé, mal raccordé, flottant ou superposé ; l'étiquette de rubrique ne mord pas sur l'objet principal ; 2. proportions crédibles ; 3. composition équilibrée, lisible en une seconde sur un téléphone ; 4. formes nettes, peu de détails ; 5. même niveau que les maquettes étalons.

**Décision** : validé si les deux disent `OK` avec au moins 7. Sinon **une** correction, relue par celui qui a refusé. Encore refusé : modèle de secours qui colle au thème. Aucun ne colle : modèle neutre de la rubrique.

**Jamais d'édition sans dessin** (Simon, 15/12 au soir : « si à 7 h 35 ça coince, ne fais pas partir l'édition sans dessin. On peut prendre un peu de marge. Si ça sort à 8 h 05 ou 8 h 10, c'est pas la fin du monde »). Si un dessin n'est pas validé à 7 h 45 : programmer les carrousels à **8 h 10** au lieu de 8 h et finir proprement. À 8 h 00, ce qui n'est toujours pas validé passe en modèle (du thème, sinon neutre), ce qui prend une minute.
