# Tests A/B — JUST 3 (compte Actu)

Décidé avec Simon le 10/12/2026. Le matin, l'étape 5.5 de PROCEDURE.md lit la ligne du jour dans le calendrier ci-dessous et l'applique sans improviser. Le dimanche, l'étape 10 remplit le tableau des résultats.

## Règles

- **Un seul paramètre change à la fois.** Pendant un test, tout le reste est figé (musique, rythme, couleurs, légende, heure de publication).
- Une seule vidéo par jour, la même sur Instagram et TikTok.
- **Calendrier écrit à l'avance**, en alternance A / B : sur 14 jours, chaque jour de la semaine voit les deux variantes une fois (le vendredi 11 est A, le vendredi 18 est B…). On ne choisit jamais la variante selon l'actu du jour.
- **Durée : 14 jours par test** (7 vidéos par variante). Pas de conclusion avant.
- **Mesures**, relevées le dimanche (au moins 48 h après publication) avec Buffer `list_posts` et `includeMetrics: true` : TikTok — vues, durée moyenne de visionnage (s), partages ; Instagram — ce que Buffer fournit (le 10/12, Buffer ne renvoyait encore rien pour Instagram : Simon peut noter vues et partages depuis les statistiques de l'appli s'il le souhaite). Abonnés gagnés notés chaque dimanche.
- **Lecture** : on compare les **médianes** (pas les moyennes : une seule vidéo qui marche très fort fausserait tout). Critère principal : la durée moyenne de visionnage (la vidéo dure 27,6 s). Une variante gagne si sa médiane est au moins 10 % au-dessus **et** si elle n'est pas derrière sur les vues et les partages. Sinon, c'est une égalité : on garde celle que Simon préfère.
- **Honnêteté** : avec un petit compte et une vidéo par jour, le sujet du jour pèse plus que la mise en page. Seules les grosses différences se verront. C'est une indication, pas une preuve.

## Test 1 — mise en page (du 11/12 au 24/12)

Fixe : musique `musiques/essai-2.mp3`, sans bruitages ; écran de fin toujours centré.
A = tout à gauche (`--aligne gauche`) ; B = tout centré (`--aligne centre`).
(Variante C = titre centré, texte à gauche, `--aligne phrase` : seulement si Simon veut l'ajouter ; le test passe alors à 21 jours en rotation A, B, C.)

| Date | Jour | Variante | Option |
|---|---|---|---|
| 2026-12-11 | vendredi | A | `--aligne gauche` |
| 2026-12-12 | samedi | B | `--aligne centre` |
| 2026-12-13 | dimanche | A | `--aligne gauche` |
| 2026-12-14 | lundi | B | `--aligne centre` |
| 2026-12-15 | mardi | A | `--aligne gauche` |
| 2026-12-16 | mercredi | B | `--aligne centre` |
| 2026-12-17 | jeudi | A | `--aligne gauche` |
| 2026-12-18 | vendredi | B | `--aligne centre` |
| 2026-12-19 | samedi | A | `--aligne gauche` |
| 2026-12-20 | dimanche | B | `--aligne centre` |
| 2026-12-21 | lundi | A | `--aligne gauche` |
| 2026-12-22 | mardi | B | `--aligne centre` |
| 2026-12-23 | mercredi | A | `--aligne gauche` |
| 2026-12-24 | jeudi | B | `--aligne centre` |

Après le 24/12 et tant que le test 2 n'est pas écrit : la variante gagnante (ou, en cas d'égalité, celle que Simon préfère ; à défaut `--aligne gauche`).

## Test 2 — musiques (à partir du 25/12, quand les morceaux sont prêts)

Fixe : la mise en page gagnante du test 1, sans bruitages.
- Simon fait environ 10 morceaux avec Suno, **100 BPM, 4/4**, 27 à 30 s, regroupés en 3 ou 4 **familles** (exemples : guitare ensoleillée, café jazz, piano doux, pop légère).
- On compare des **familles**, pas des morceaux (un morceau joué une ou deux fois ne prouve rien) : 2 familles par bloc de 14 jours, en alternance A / B comme au test 1, avec les morceaux en rotation dans chaque famille. La famille gagnante affronte ensuite la suivante.
- Fichiers : `musiques/<famille>-<n>.mp3` (ex. `guitare-1.mp3`). Simon les envoie dans la conversation ; Claude les range dans le dépôt.
- Calendrier à écrire ici quand les morceaux sont là.

## Résultats (rempli le dimanche)

| Date | Variante | TikTok vues | TikTok durée moy. (s) | TikTok partages | Instagram vues | Instagram partages | Remarque |
|---|---|---|---|---|---|---|---|
