# Tests A/B — JUST 3 (compte Actu)

Décidé avec Simon le 10/12/2026. Le matin, l'étape 5.5 de PROCEDURE.md lit la ligne du jour dans le calendrier ci-dessous et l'applique sans improviser. Le dimanche, l'étape 10 remplit le tableau des résultats.

## Règles

- **Un seul paramètre change à la fois.** Pendant un test, tout le reste est figé (mise en page, rythme, couleurs, légende, heure de publication).
- Une seule vidéo par jour, la même sur Instagram et TikTok.
- **Calendrier écrit à l'avance**, en alternance A / B : sur 14 jours, chaque jour de la semaine voit les deux variantes une fois (le vendredi 11 est A, le vendredi 18 est B…). On ne choisit jamais la variante selon l'actu du jour.
- **Durée : 14 jours par test** (7 vidéos par variante). Pas de conclusion avant.
- **Mesures, toujours au même âge : 72 h après publication.** Chaque matin, l'édition relève la vidéo publiée 3 jours plus tôt (PROCEDURE.md, étape 8.2 bis) avec Buffer `list_posts` et `includeMetrics: true` : TikTok — vues, durée moyenne de visionnage (s), partages (Buffer les fournit, vérifié le 10/12) ; Instagram — ce que Buffer fournit (le 10/12, rien encore pour Instagram : Simon peut noter vues et partages depuis les statistiques de l'appli s'il le souhaite). Abonnés gagnés notés chaque dimanche.
- **Lecture** : le calendrier forme **7 paires** (le même jour de la semaine, une fois en A, une fois en B). Critère principal : la durée moyenne de visionnage TikTok (la vidéo dure 27,6 s). Une variante gagne si elle remporte **au moins 6 paires sur 7**, que sa **médiane** est au moins 10 % au-dessus de l'autre, et qu'elle n'est pas plus de 10 % derrière en vues et en partages (médianes). Sinon, c'est une égalité : on garde celle que Simon préfère. (6 paires sur 7 par hasard : environ 1 chance sur 8.)
- **Honnêteté** : avec un petit compte et une vidéo par jour, le sujet du jour pèse plus que la musique. Seules les grosses différences se verront. C'est une indication, pas une preuve.

## Mise en page : décidée sans test

Le 10/12 au soir, Simon a choisi **tout à gauche** (`--aligne gauche`) pour de bon : le lecteur indépendant et Claude la préféraient nettement (16/20 contre 12 et 13), et un test de mise en page aurait peu de chances de montrer une différence. La page de fin reste toujours centrée. Ce paramètre est figé pendant tous les tests de musique.

## Test 1 — musiques : essai 3 contre essai 2 (du 11/12 au 24/12)

Fixe : `--aligne gauche`, sans bruitages, tout le reste identique.
A = `musiques/essai-3.mp3` (prompt v2, « Morning Light », acoustique, plus d'accords ; choix de Simon pour démarrer le 11/12) ; B = `musiques/essai-2.mp3` (premier prompt, « Morning Briefing », plus électronique).
Ce premier test compare deux morceaux, pas deux familles : il donne une direction (plutôt électro ou plutôt acoustique) en attendant les familles de Simon.

| Date | Jour | Variante | Option |
|---|---|---|---|
| 2026-12-11 | vendredi | A | `--musique musiques/essai-3.mp3` |
| 2026-12-12 | samedi | B | `--musique musiques/essai-2.mp3` |
| 2026-12-13 | dimanche | A | `--musique musiques/essai-3.mp3` |
| 2026-12-14 | lundi | B | `--musique musiques/essai-2.mp3` |
| 2026-12-15 | mardi | A | `--musique musiques/essai-3.mp3` |
| 2026-12-16 | mercredi | B | `--musique musiques/essai-2.mp3` |
| 2026-12-17 | jeudi | A | `--musique musiques/essai-3.mp3` |
| 2026-12-18 | vendredi | B | `--musique musiques/essai-2.mp3` |
| 2026-12-19 | samedi | A | `--musique musiques/essai-3.mp3` |
| 2026-12-20 | dimanche | B | `--musique musiques/essai-2.mp3` |
| 2026-12-21 | lundi | A | `--musique musiques/essai-3.mp3` |
| 2026-12-22 | mardi | B | `--musique musiques/essai-2.mp3` |
| 2026-12-23 | mercredi | A | `--musique musiques/essai-3.mp3` |
| 2026-12-24 | jeudi | B | `--musique musiques/essai-2.mp3` |

Résultat possible le 27/12 (chiffres à 72 h de la vidéo du 24). Du 25/12 jusqu'au test suivant : la musique que Simon choisit, à défaut `musiques/essai-3.mp3` (hors test).

## Tests suivants — familles de musiques (au plus tôt le lendemain du jour où Simon valide le résultat du test 1, et quand les morceaux sont prêts)

Fixe : `--aligne gauche`, sans bruitages.
- Simon fait environ 10 morceaux avec Suno, **100 BPM, 4/4**, 27 à 30 s, regroupés en 3 ou 4 **familles** (exemples : guitare ensoleillée, café jazz, piano doux, pop légère).
- On compare des **familles**, pas des morceaux (un morceau joué une ou deux fois ne prouve rien) : 2 familles par bloc de 14 jours, en alternance A / B, avec les morceaux en rotation dans chaque famille. La famille gagnante affronte ensuite la suivante.
- Fichiers : `musiques/<famille>-<n>.mp3` (ex. `guitare-1.mp3`). Simon les envoie dans la conversation ; Claude les range dans le dépôt.
- Calendrier à écrire ici quand les morceaux sont là.

## Résultats (rempli le dimanche)

| Date | Variante | TikTok vues | TikTok durée moy. (s) | TikTok partages | Instagram vues | Instagram partages | Remarque |
|---|---|---|---|---|---|---|---|
