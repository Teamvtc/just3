# Tests A/B — JUST 3 (compte Actu)

Décidé avec Simon le 10/12/2026. Le matin, l'étape 5.5 de PROCEDURE.md lit la ligne du jour dans le calendrier ci-dessous et l'applique sans improviser. Le dimanche, l'étape 10 remplit le tableau des résultats.

## Règles

- **Un seul paramètre change à la fois.** Pendant un test, tout le reste est figé (mise en page, rythme, couleurs, légende, heure de publication).
- Une seule vidéo par jour, la même sur Instagram et TikTok.
- **Calendrier écrit à l'avance**. On ne choisit jamais la variante selon l'actu du jour.
- **Mesures, toujours au même âge : 72 h après publication.** Chaque matin, l'édition relève la vidéo publiée 3 jours plus tôt (PROCEDURE.md, étape 8.2 bis) avec Buffer `list_posts` et `includeMetrics: true` : TikTok — vues, durée moyenne de visionnage (s), partages (Buffer les fournit, vérifié le 10/12) ; Instagram — ce que Buffer fournit (le 10/12, rien encore pour Instagram : Simon peut noter vues et partages depuis les statistiques de l'appli s'il le souhaite). Abonnés gagnés notés chaque dimanche.
- Pour comparer deux variantes seulement (test A / B) : alternance sur 14 jours, 7 paires par jour de la semaine ; une variante gagne si elle remporte au moins 6 paires sur 7, avec une médiane au moins 10 % au-dessus.
- **Honnêteté** : avec un petit compte et une vidéo par jour, le sujet du jour pèse plus que la musique. Seules les grosses différences se verront. C'est une indication, pas une preuve.

## Mise en page : décidée sans test

Le 10/12 au soir, Simon a choisi **tout à gauche** (`--aligne gauche`) pour de bon : le lecteur indépendant et Claude la préféraient nettement (16/20 contre 12 et 13), et un test de mise en page aurait peu de chances de montrer une différence. La page de fin reste toujours centrée. Ce paramètre est figé pendant tous les tests de musique.

## Test en cours — 6 musiques en rotation (du 11/12/2026 au 15/01/2027)

Décidé avec Simon le 10/12 au soir : on compare les **6 morceaux séparément** (pas de familles pour l'instant), assez longtemps pour comparer ce qui est comparable. Ensuite, Simon refera des morceaux proches de ceux qui marchent et écartera ceux qui font fuir.

Fixe pendant tout le test : `--aligne gauche`, sans bruitages, tout le reste identique. Seule la musique change.

**Principe** : le calendrier est fait de **6 cycles de 6 jours**. Dans chaque cycle, chaque morceau passe **une fois**, dans un ordre différent à chaque cycle (carré latin : chaque morceau passe une fois à chaque place du cycle, et sur au moins 4 jours de la semaine différents). Au total, chaque morceau passe 6 fois.

**Lecture** :
- Dans chaque cycle, on **classe** les 6 vidéos de 1 à 6 sur la durée moyenne de visionnage TikTok à 72 h (en cas d'égalité : les vues). Classer à l'intérieur d'un cycle neutralise la croissance du compte : une vidéo de janvier n'est comparée qu'à des vidéos de la même semaine.
- **Point d'étape après le cycle 3** (chiffres complets le 31/12) : un morceau classé **dernier dans les 3 cycles** est retiré. Par pur hasard, il y a environ 3 % de risque qu'un des 6 morceaux soit dans ce cas : le risque d'écarter à tort un bon morceau est faible.
- **Fin après le cycle 6** (chiffres complets le 18/01) : rang moyen de chaque morceau sur les 6 cycles, plus vues et partages en médiane. Un morceau dans les 2 premiers d'**au moins 5 cycles sur 6** est un vrai « bon morceau » ; dans les 2 derniers d'au moins 5 cycles sur 6, un vrai « mauvais » (par hasard, environ 1 chance sur 10 qu'un des 6 morceaux reçoive une de ces étiquettes). Avec 4 cycles sur 6, on parle seulement de « tendance ». Le reste est au milieu : on ne peut pas départager.
- À tout moment, Simon peut retirer un morceau (commentaires négatifs sur la musique, « bad buzz »). Les jours d'un morceau retiré, on publie avec `musiques/essai-2.mp3` (Morning Briefing, hors test, jamais classé) et on classe les 5 morceaux restants dans chaque cycle ; le calendrier n'est pas réécrit.
- **Honnêteté** : 6 passages par morceau, ça ne détecte que les grosses différences. Le sujet du jour pèse beaucoup ; c'est pour ça qu'on classe dans chaque cycle et qu'on attend 6 cycles.

| Date | Jour | Cycle | Morceau | Option |
|---|---|---|---|---|
| 2026-12-11 | vendredi | 1 | Morning Light | `--musique musiques/essai-3.mp3` |
| 2026-12-12 | samedi | 1 | A Fresh Start | `--musique musiques/a-fresh-start.mp3` |
| 2026-12-13 | dimanche | 1 | Sunny Café Groove | `--musique musiques/sunny-cafe-groove.mp3` |
| 2026-12-14 | lundi | 1 | Morning Fingerpicks | `--musique musiques/morning-fingerpicks.mp3` |
| 2026-12-15 | mardi | 1 | Sunny Morning Pick 2 | `--musique musiques/sunny-morning-pick-2.mp3` |
| 2026-12-16 | mercredi | 1 | Sunny Morning Pick | `--musique musiques/sunny-morning-pick.mp3` |
| 2026-12-17 | jeudi | 2 | Morning Fingerpicks | `--musique musiques/morning-fingerpicks.mp3` |
| 2026-12-18 | vendredi | 2 | Sunny Morning Pick | `--musique musiques/sunny-morning-pick.mp3` |
| 2026-12-19 | samedi | 2 | A Fresh Start | `--musique musiques/a-fresh-start.mp3` |
| 2026-12-20 | dimanche | 2 | Sunny Morning Pick 2 | `--musique musiques/sunny-morning-pick-2.mp3` |
| 2026-12-21 | lundi | 2 | Morning Light | `--musique musiques/essai-3.mp3` |
| 2026-12-22 | mardi | 2 | Sunny Café Groove | `--musique musiques/sunny-cafe-groove.mp3` |
| 2026-12-23 | mercredi | 3 | Sunny Morning Pick 2 | `--musique musiques/sunny-morning-pick-2.mp3` |
| 2026-12-24 | jeudi | 3 | Sunny Café Groove | `--musique musiques/sunny-cafe-groove.mp3` |
| 2026-12-25 | vendredi | 3 | Sunny Morning Pick | `--musique musiques/sunny-morning-pick.mp3` |
| 2026-12-26 | samedi | 3 | Morning Light | `--musique musiques/essai-3.mp3` |
| 2026-12-27 | dimanche | 3 | Morning Fingerpicks | `--musique musiques/morning-fingerpicks.mp3` |
| 2026-12-28 | lundi | 3 | A Fresh Start | `--musique musiques/a-fresh-start.mp3` |
| 2026-12-29 | mardi | 4 | Sunny Café Groove | `--musique musiques/sunny-cafe-groove.mp3` |
| 2026-12-30 | mercredi | 4 | Morning Light | `--musique musiques/essai-3.mp3` |
| 2026-12-31 | jeudi | 4 | Sunny Morning Pick 2 | `--musique musiques/sunny-morning-pick-2.mp3` |
| 2027-01-01 | vendredi | 4 | A Fresh Start | `--musique musiques/a-fresh-start.mp3` |
| 2027-01-02 | samedi | 4 | Sunny Morning Pick | `--musique musiques/sunny-morning-pick.mp3` |
| 2027-01-03 | dimanche | 4 | Morning Fingerpicks | `--musique musiques/morning-fingerpicks.mp3` |
| 2027-01-04 | lundi | 5 | A Fresh Start | `--musique musiques/a-fresh-start.mp3` |
| 2027-01-05 | mardi | 5 | Morning Fingerpicks | `--musique musiques/morning-fingerpicks.mp3` |
| 2027-01-06 | mercredi | 5 | Morning Light | `--musique musiques/essai-3.mp3` |
| 2027-01-07 | jeudi | 5 | Sunny Morning Pick | `--musique musiques/sunny-morning-pick.mp3` |
| 2027-01-08 | vendredi | 5 | Sunny Café Groove | `--musique musiques/sunny-cafe-groove.mp3` |
| 2027-01-09 | samedi | 5 | Sunny Morning Pick 2 | `--musique musiques/sunny-morning-pick-2.mp3` |
| 2027-01-10 | dimanche | 6 | Sunny Morning Pick | `--musique musiques/sunny-morning-pick.mp3` |
| 2027-01-11 | lundi | 6 | Sunny Morning Pick 2 | `--musique musiques/sunny-morning-pick-2.mp3` |
| 2027-01-12 | mardi | 6 | Morning Fingerpicks | `--musique musiques/morning-fingerpicks.mp3` |
| 2027-01-13 | mercredi | 6 | Sunny Café Groove | `--musique musiques/sunny-cafe-groove.mp3` |
| 2027-01-14 | jeudi | 6 | A Fresh Start | `--musique musiques/a-fresh-start.mp3` |
| 2027-01-15 | vendredi | 6 | Morning Light | `--musique musiques/essai-3.mp3` |

Après le 15/01 et en attendant la décision de Simon : `--musique musiques/essai-3.mp3` (Morning Light).

## Morceaux en test

| Morceau (titre Suno) | Fichier | Tempo d'origine | Remarques |
|---|---|---|---|
| Morning Light | `essai-3.mp3` | 100 bpm | Calé à −0,59 s ; démarre pile sur un temps. |
| A Fresh Start | `a-fresh-start.mp3` | 99,5 bpm (remis à 100) | Changement de partie sur le début du Smile ; fin coupée en fondu. |
| Morning Fingerpicks | `morning-fingerpicks.mp3` | 97 bpm (accéléré de 3 %) | Dernière partie sur « Tu es à jour » ; beaucoup de basses. |
| Sunny Morning Pick | `sunny-morning-pick.mp3` | 96 bpm (accéléré de 4,2 %) | Calé à −0,13 s : démarre sans silence, dernière partie sur l'écran de fin ; fin très douce (environ 1 s de silence avant la boucle) ; beaucoup de basses. |
| Sunny Morning Pick 2 | `sunny-morning-pick-2.mp3` | 96 bpm (accéléré de 4,2 %) | Peu de changements sur les coupes ; très chargé en basses. |
| Sunny Café Groove | `sunny-cafe-groove.mp3` | 95 bpm (accéléré de 5,3 %) | Grand changement de partie sur l'info Monde ; le fichier s'arrête net vers 26,8 s : fondu ajouté, puis environ 0,8 s de silence ; beaucoup de basses. |

## Résultats (rempli le dimanche)

| Date | Morceau | TikTok vues | TikTok durée moy. (s) | TikTok partages | Instagram vues | Instagram partages | Remarque |
|---|---|---|---|---|---|---|---|
