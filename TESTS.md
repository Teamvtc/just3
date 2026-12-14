# Tests A/B — JUST 3 (compte Actu)

Décidé avec Simon le 10/12/2026. Le matin, l'étape 5.5 de PROCEDURE.md lit la ligne du jour dans le calendrier ci-dessous et l'applique sans improviser. Chaque matin, l'étape 8.2 bis ajoute une ligne au tableau des résultats.

## Règles

- **Un seul paramètre change à la fois.** Pendant un test, tout le reste est figé (mise en page, rythme, couleurs, légende, heure de publication).
- Une seule vidéo par jour, la même sur Instagram et TikTok.
- **Calendrier écrit à l'avance**. On ne choisit jamais la variante selon l'actu du jour.
- **Mesures, toujours au même âge : 72 h après publication.** Chaque matin, l'édition relève la vidéo publiée 3 jours plus tôt (PROCEDURE.md, étape 8.2 bis) avec Buffer `list_posts` et `includeMetrics: true` : TikTok — vues, durée moyenne de visionnage (s), partages (Buffer les fournit, vérifié le 10/12) ; Instagram — ce que Buffer fournit (le 10/12, rien encore pour Instagram : Simon peut noter vues et partages depuis les statistiques de l'appli s'il le souhaite). Abonnés gagnés notés chaque dimanche.
- Pour comparer deux variantes seulement (test A / B) : alternance sur 14 jours, 7 paires par jour de la semaine ; une variante gagne si elle remporte au moins 6 paires sur 7, avec une médiane au moins 10 % au-dessus.
- **Honnêteté** : avec un petit compte et une vidéo par jour, le sujet du jour pèse plus que la musique. Seules les grosses différences se verront. C'est une indication, pas une preuve.

## Mise en page : décidée sans test

Le 10/12 au soir, Simon a choisi **tout à gauche** (`--aligne gauche`) pour de bon : le lecteur indépendant et Claude la préféraient nettement (16/20 contre 12 et 13), et un test de mise en page aurait peu de chances de montrer une différence. La page de fin reste toujours centrée. Ce paramètre est figé pendant tous les tests de musique.

## Test en cours — 5 musiques en rotation, les jours de vidéo (du 11/12/2026 au 03/02/2027)

Décidé avec Simon le 10/12 au soir : on compare les **5 morceaux séparément** (pas de familles pour l'instant), assez longtemps pour comparer ce qui est comparable. Ensuite, Simon refera des morceaux proches de ceux qui marchent et écartera ceux qui font fuir. (Sunny Morning Pick a été écarté par Simon avant le début.)

Fixe pendant tout le test : `--aligne gauche`, sans bruitages, tout le reste identique. Seule la musique change. (Seul écart : le 11/12, la couverture affichait encore les noms des rubriques ; Simon les a fait retirer à partir du 12/12. Ça touche les 5 morceaux de la même façon sauf Morning Light au cycle 1 : à garder en tête pour ce cycle-là. À partir du 13/12, la version TikTok a une marge gauche de 120 px au lieu de 68 (validé par Simon) ; la version Instagram ne change pas. Le 14/12, à la demande de Simon, les noms de rubriques reviennent sur la couverture, pour recueillir l'avis de ses proches : comme ça touche tous les morceaux de la même façon, ça ne fausse pas le classement des cycles 2 et suivants.)

**Depuis le 14/12, la vidéo ne sort que les jours impairs** (les jours pairs, carrousel) : la rotation avance d'un morceau **à chaque jour de vidéo**, dans le même ordre qu'avant ; le calendrier ci-dessous donne les dates. **Principe** : **6 cycles de 5 vidéos**. Dans chaque cycle, chaque morceau passe **une fois**, dans un ordre qui change d'un cycle à l'autre : chaque morceau passe à chacune des 5 places du cycle et sur au moins 5 jours de la semaine différents. Au total, chaque morceau passe 6 fois.

**Lecture** :
- Dans chaque cycle, on **classe** les 5 vidéos de 1 à 5 sur la durée moyenne de visionnage TikTok à 72 h (en cas d'égalité : les vues). Classer à l'intérieur d'un cycle neutralise la croissance du compte : une vidéo de janvier n'est comparée qu'à des vidéos de la même période.
- **Point d'étape après le cycle 3** (chiffres complets le 08/01) : un morceau classé **dernier dans les 3 cycles** est retiré (par pur hasard, environ 4 % de risque qu'un des 5 morceaux soit dans ce cas).
- **Fin après le cycle 6** (chiffres complets le 06/02) : on additionne les 6 rangs de chaque morceau. **10 ou moins** (rang moyen 1,7 ou mieux) : vrai « bon morceau ». **26 ou plus** (rang moyen 4,3 ou pire) : vrai « mauvais ». Par hasard, environ 1 chance sur 8 qu'un des 5 morceaux reçoive une de ces étiquettes. Entre 11 et 13, ou entre 23 et 25 : seulement une « tendance ». Le reste est au milieu : on ne peut pas départager. Vues et partages (médianes) en complément.
- À tout moment, Simon peut retirer un morceau (commentaires négatifs sur la musique, « bad buzz »). Les jours d'un morceau retiré, on publie avec `musiques/essai-2.mp3` (Morning Briefing, hors test, jamais classé) et on classe les morceaux restants dans chaque cycle ; le calendrier n'est pas réécrit.
- **Honnêteté** : 6 passages par morceau, ça ne détecte que les grosses différences. Le sujet du jour pèse beaucoup ; c'est pour ça qu'on classe dans chaque cycle et qu'on attend 6 cycles.

| Date | Jour | Cycle | Morceau | Option |
|---|---|---|---|---|
| 2026-12-11 | vendredi | 1 | Morning Light | `--musique musiques/essai-3.mp3` (publié) |
| 2026-12-12 | samedi | 1 | A Fresh Start | `--musique musiques/a-fresh-start.mp3` (publié) |
| 2026-12-13 | dimanche | 1 | Morning Fingerpicks | `--musique musiques/morning-fingerpicks.mp3` (publié) |
| 2026-12-15 | mardi | 1 | Sunny Morning Pick 2 | `--musique musiques/sunny-morning-pick-2.mp3` |
| 2026-12-17 | jeudi | 1 | Sunny Café Groove | `--musique musiques/sunny-cafe-groove.mp3` |
| 2026-12-19 | samedi | 2 | Morning Fingerpicks | `--musique musiques/morning-fingerpicks.mp3` |
| 2026-12-21 | lundi | 2 | Sunny Morning Pick 2 | `--musique musiques/sunny-morning-pick-2.mp3` |
| 2026-12-23 | mercredi | 2 | Sunny Café Groove | `--musique musiques/sunny-cafe-groove.mp3` |
| 2026-12-25 | vendredi | 2 | Morning Light | `--musique musiques/essai-3.mp3` |
| 2026-12-27 | dimanche | 2 | A Fresh Start | `--musique musiques/a-fresh-start.mp3` |
| 2026-12-29 | mardi | 3 | Sunny Café Groove | `--musique musiques/sunny-cafe-groove.mp3` |
| 2026-12-31 | jeudi | 3 | Morning Light | `--musique musiques/essai-3.mp3` |
| 2027-01-01 | vendredi | 3 | A Fresh Start | `--musique musiques/a-fresh-start.mp3` |
| 2027-01-03 | dimanche | 3 | Morning Fingerpicks | `--musique musiques/morning-fingerpicks.mp3` |
| 2027-01-05 | mardi | 3 | Sunny Morning Pick 2 | `--musique musiques/sunny-morning-pick-2.mp3` |
| 2027-01-07 | jeudi | 4 | Morning Light | `--musique musiques/essai-3.mp3` |
| 2027-01-09 | samedi | 4 | Morning Fingerpicks | `--musique musiques/morning-fingerpicks.mp3` |
| 2027-01-11 | lundi | 4 | Sunny Café Groove | `--musique musiques/sunny-cafe-groove.mp3` |
| 2027-01-13 | mercredi | 4 | A Fresh Start | `--musique musiques/a-fresh-start.mp3` |
| 2027-01-15 | vendredi | 4 | Sunny Morning Pick 2 | `--musique musiques/sunny-morning-pick-2.mp3` |
| 2027-01-17 | dimanche | 5 | A Fresh Start | `--musique musiques/a-fresh-start.mp3` |
| 2027-01-19 | mardi | 5 | Morning Fingerpicks | `--musique musiques/morning-fingerpicks.mp3` |
| 2027-01-21 | jeudi | 5 | Sunny Morning Pick 2 | `--musique musiques/sunny-morning-pick-2.mp3` |
| 2027-01-23 | samedi | 5 | Sunny Café Groove | `--musique musiques/sunny-cafe-groove.mp3` |
| 2027-01-25 | lundi | 5 | Morning Light | `--musique musiques/essai-3.mp3` |
| 2027-01-27 | mercredi | 6 | Sunny Morning Pick 2 | `--musique musiques/sunny-morning-pick-2.mp3` |
| 2027-01-29 | vendredi | 6 | Sunny Café Groove | `--musique musiques/sunny-cafe-groove.mp3` |
| 2027-01-31 | dimanche | 6 | Morning Light | `--musique musiques/essai-3.mp3` |
| 2027-02-01 | lundi | 6 | A Fresh Start | `--musique musiques/a-fresh-start.mp3` |
| 2027-02-03 | mercredi | 6 | Morning Fingerpicks | `--musique musiques/morning-fingerpicks.mp3` |

Après le 03/02 et en attendant la décision de Simon : `--musique musiques/essai-3.mp3` (Morning Light).

## Morceaux en test

| Morceau (titre Suno) | Fichier | Tempo d'origine | Remarques |
|---|---|---|---|
| Morning Light | `essai-3.mp3` | 100 bpm | Calé à −0,59 s ; démarre pile sur un temps. |
| A Fresh Start | `a-fresh-start.mp3` | 99,5 bpm (remis à 100) | Changement de partie sur le début du Smile ; fin coupée en fondu. |
| Morning Fingerpicks | `morning-fingerpicks.mp3` | 97 bpm (accéléré de 3 %) | Dernière partie sur « Tu es à jour » ; beaucoup de basses. |
| Sunny Morning Pick 2 | `sunny-morning-pick-2.mp3` | 96 bpm (accéléré de 4,2 %) | Peu de changements sur les coupes ; très chargé en basses. |
| Sunny Café Groove | `sunny-cafe-groove.mp3` | 95 bpm (accéléré de 5,3 %) | Grand changement de partie sur l'info Monde ; le fichier s'arrête net vers 26,8 s : fondu ajouté, puis environ 0,8 s de silence ; beaucoup de basses. |

Écarté avant le test (choix de Simon, 10/12) : Sunny Morning Pick (`sunny-morning-pick.mp3`, gardé dans le dépôt).

## Carrousel ou vidéo (à partir du 14/12)

Décidé par Simon le 13/12 : alternance sur les deux comptes, carrousel les jours pairs, vidéo les jours impairs. **Depuis le 15/12 (décision de Simon le 14/12), Instagram publie le carrousel tous les jours : la comparaison ne se fait plus que sur TikTok.** Les retours de ses proches préfèrent le carrousel (on lit à son rythme) ; la vidéo reste testée pour la découverte du compte. Le relevé à 72 h couvre aussi les carrousels. Comparaison au bout de 3 semaines environ (vers le 04/01) : vues, partages, enregistrements et abonnements gagnés, en médiane par format, plateforme par plateforme. La durée de visionnage ne sert qu'à départager les musiques entre elles.

## Résultats (une ligne chaque matin, chiffres à 72 h)

| Date | Morceau | TikTok vues | TikTok durée moy. (s) | TikTok partages | Instagram vues | Instagram partages | Remarque |
|---|---|---|---|---|---|---|---|
| 2026-12-11 | Morning Light | 81 | 4,25 | 0 | 39 | 0 | Chiffres Buffer mis à jour le 13/12 (environ 60 h, pas 72 h). Instagram : durée moy. 25,8 s, portée 12. Vidéo de 27,6 s. |
