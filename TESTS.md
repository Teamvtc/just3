# Tests — JUST 3 (compte Actu)

## En cours depuis le 17/12/2026 : les 3 vidéos du soir

Décidé par Simon le 16/12 au soir (VIDEOS.md). On ne fige plus un seul paramètre : on fait tourner, de façon équilibrée, pour voir ce que les gens aiment et pour casser la routine. **Le test des musiques seul (du 11/12 au 10/01) est arrêté** ; ses règles et ses résultats sont gardés plus bas.

**Ce qui tourne tout seul** (`python3 moteur/solo.py plan DATE`, ne rien choisir à la main) : cycles de **6 jours, 18 vidéos**. Dans un cycle, chaque morceau passe une fois par rubrique et une fois par horaire, et chaque rubrique passe deux fois à chaque heure. On peut donc comparer les musiques, les rubriques et les heures sans que l'une fausse l'autre.
- **6 morceaux** : Morning Light, A Fresh Start, Morning Fingerpicks, Sunny Morning Pick 2, Sunny Café Groove, Morning Briefing. (Hors rotation : Sunny Morning Pick, écarté par Simon le 10/12, et le premier essai de Morning Briefing.)
- **3 heures** : 18 h, 19 h 30, 21 h.

**Ce qu'on choisit selon l'info** : le type d'accroche (`devine`, `question`, `chiffre`, `affirmation`). Il dépend du sujet, donc sa lecture est moins fiable : c'est une indication.

**Mesure principale, à 72 h, sur TikTok** : la **part regardée** = durée moyenne de visionnage ÷ durée de la vidéo (13,8 s jusqu'au 18/12 ; 19,8 s ou 18,6 s le 19/12 ; de 17,4 à 22,2 s depuis le 20/12, 16 signes par seconde : comparer les parts, pas les durées). Ensuite les partages, puis les vues. Sur Instagram, les personnes touchées. L'ancien résumé de 27,6 s était regardé à 13 % en moyenne (4 vidéos, du 11 au 15/12).

**Lecture** :
- Pas de conclusion avant **2 cycles complets** (36 vidéos, du 17 au 28/12, chiffres complets le 31/12). Comparer des **médianes**. À environ 80 vues par vidéo, un écart ne compte que s'il va dans le même sens dans les deux cycles et dépasse un quart (par exemple 40 % contre 30 %).
- Le 31/12 : dire à Simon ce qui ressort (rubrique, heure, type d'accroche, musique) et proposer **un** changement. Un morceau dans les deux derniers aux deux cycles peut être remplacé par un nouveau de Simon.
  - **Horaires** (Simon, 19/12) : le 31/12, un point à part sur les 3 heures du soir, TikTok et Instagram séparés : on garde tout, ou on change **une** des 3 heures si elle est nettement derrière (piste de Claude : 12 h 30). **Le carrousel reste à 8 h** : on ne teste pas d'autre heure le matin.
  - **Musiques** (Simon, 19/12) : il ajoutera peut-être des morceaux début 2027. Lui dire lesquels marchent le mieux et lesquels remplacer. (Conseil de Claude : n'ajouter un morceau à la rotation qu'entre deux cycles.)
- Une vidéo qui fait 3 fois la médiane des vues : le lui dire tout de suite, et reprendre le même type d'accroche dans les deux jours.
- À tout moment, Simon peut retirer un morceau : mettre à jour `MUSIQUES` dans `moteur/solo.py`.

**Nouveau morceau** : le déposer dans `musiques/`, l'ajouter à `MUSIQUES` et son calage à `musiques/calages-solo.json` (décalage en secondes qui place son plus grand changement à 2,4 s, au moment où le sujet apparaissait ; le moteur le décale tout seul pour l'ouverture de 3,6 s depuis le 19/12), et son raccord à `musiques/boucles-solo.json` (moment dans la vidéo, nombre de mesures rejouées ; le tempo doit être fixe).

### Résultats des vidéos du soir (une ligne par vidéo, chiffres à 72 h)

| Date | Rubrique | Heure | Musique | Type | Accroche (mot géant) | TikTok vues | Durée moy. (s) | Part regardée | Partages | Instagram touchées | Remarque |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-12-17 | France | 18:00 | Morning Light | question | L'Insee répond | non relevé | – | – | – | 116 | Buffer n'a pas encore de chiffres TikTok pour cette vidéo (dernière mise à jour avant publication). Instagram : 134 vues, 1 partage, durée moy. 6,2 s. |
| 2026-12-17 | Monde | 19:30 | Morning Fingerpicks | chiffre | 2 004 captifs | 89 | 2,76 | 20 % | 0 | 18 | Chiffres Buffer mis à jour le 19/12 (TikTok environ 37 h, Instagram environ 50 h, pas 72 h). Instagram : 25 vues, durée moy. 7,3 s. |
| 2026-12-17 | Le smile | 21:00 | Sunny Café Groove | devine | Devine lequel | 92 | 1,97 | 14 % | 0 | 20 | Chiffres Buffer mis à jour le 19/12 (TikTok environ 37 h, Instagram environ 50 h, pas 72 h). Instagram : 33 vues, durée moy. 7 s. Carrousels du 17/12 : TikTok 82 vues ; Instagram 20 vues, portée 8. |
| 2026-12-18 | France | 19:30 | A Fresh Start | affirmation | Va changer | 87 | 2,0 | 14 % | 0 | 66 | Chiffres Buffer mis à jour le 20/12 (TikTok environ 36 h, Instagram environ 50 h, pas 72 h). Instagram : 82 vues, durée moy. 3,8 s. |
| 2026-12-18 | Monde | 21:00 | Sunny Morning Pick 2 | chiffre | 1,9 milliard € | 90 | 3,01 | 22 % | 0 | 16 | Chiffres Buffer mis à jour le 20/12 (TikTok environ 36 h, Instagram environ 50 h, pas 72 h). Instagram : 21 vues, durée moy. 6,4 s. |
| 2026-12-18 | Le smile | 18:00 | Morning Briefing | devine | Devine lequel | 81 | 2,68 | 19 % | 0 | 107 | Chiffres Buffer mis à jour le 20/12 (TikTok environ 36 h, Instagram environ 50 h, pas 72 h). Instagram : 119 vues, durée moy. 4,1 s. Carrousels du 18/12 : TikTok 99 vues ; Instagram 17 vues, portée 7. |
| 2026-12-19 | France | 21:00 | Morning Fingerpicks | affirmation | APL gelées | 105 | 2,83 | 14 % | 0 | 109 | Chiffres Buffer mis à jour le 22/12 (environ 58 h, pas 72 h ; vidéo -v2). Instagram : 121 vues, durée moy. 3,3 s. Vidéos de 19,8 s. |
| 2026-12-19 | Monde | 18:00 | Sunny Café Groove | chiffre | 382 milliards € | 81 | 2,81 | 14 % | 0 | 106 | Chiffres Buffer mis à jour le 22/12 (environ 61 h, pas 72 h). Instagram : 117 vues, 1 commentaire, durée moy. 4,6 s. |
| 2026-12-19 | Le smile | 19:30 | Morning Light | question | Mais laquelle ? | 89 | 1,67 | 8 % | 0 | 37 | Chiffres Buffer mis à jour le 22/12 (environ 59 h, pas 72 h). Instagram : 41 vues, durée moy. 3,2 s. Carrousels du 19/12 : TikTok en erreur (panne) ; Instagram 14 vues, portée 4. |
| 2026-12-20 | France | 18:00 | Sunny Morning Pick 2 | affirmation | Dans la rue | 84 | 8,05 | 38 % | 0 | 27 | Chiffres Buffer mis à jour le 23/12 (environ 60 h, pas 72 h). Instagram : 29 vues, durée moy. 6,3 s. Vidéos de 21 s. |
| 2026-12-20 | Monde | 19:30 | Morning Briefing | question | L'ONU ? | 81 | 2,09 | 10 % | 0 | 38 | Chiffres Buffer mis à jour le 23/12 (environ 58 h, pas 72 h). Instagram : 41 vues, durée moy. 2,6 s. |
| 2026-12-20 | Le smile | 21:00 | A Fresh Start | chiffre | 760 logements | 82 | 1,67 | 8 % | 0 | 37 | Chiffres Buffer mis à jour le 23/12 (environ 57 h, pas 72 h). Instagram : 46 vues, 3 réactions, durée moy. 4,6 s. Carrousels du 20/12 : TikTok en erreur (panne, vidéo de secours publiée). |
| 2026-12-21 | France | 19:30 | Sunny Café Groove | affirmation | Un nouveau cap | 92 | 3,97 | 18 % | 0 | 63 | Chiffres Buffer mis à jour le 24/12 (environ 57 h, pas 72 h). Instagram : 70 vues, durée moy. 2,9 s. Vidéos de 22,2 s. |
| 2026-12-21 | Monde | 21:00 | Morning Light | affirmation | Mariage virtuel | 98 | 1,88 | 8 % | 0 | 6 | Chiffres Buffer mis à jour le 24/12 (environ 56 h, pas 72 h). Instagram : 12 vues, 1 réaction, durée moy. 12,2 s. |
| 2026-12-21 | Le smile | 18:00 | Morning Fingerpicks | devine | Traverser | 83 | 1,87 | 8 % | 0 | 9 | Chiffres Buffer mis à jour le 24/12 (environ 59 h, pas 72 h). Instagram : 10 vues, durée moy. 8,9 s. Carrousels du 21/12 : TikTok en erreur (panne, vidéo de secours publiée). |
| 2026-12-22 | France | 21:00 | Morning Briefing | chiffre | 7 jours | 92 | 4,47 | 23 % | 0 | 69 | Chiffres Buffer mis à jour le 25/12 (environ 55 h, pas 72 h). Instagram : 81 vues, durée moy. 3,3 s. Vidéo de 19,8 s. |
| 2026-12-22 | Monde | 18:00 | A Fresh Start | affirmation | Pas négociable | 73 | 2,99 | 13 % | 0 | 24 | Chiffres Buffer mis à jour le 25/12 (environ 58 h, pas 72 h). Instagram : 28 vues, durée moy. 6 s. Vidéo de 22,2 s. |
| 2026-12-22 | Le smile | 19:30 | Sunny Morning Pick 2 | devine | Devine lequel | 79 | 2,88 | 14 % | 0 | 20 | Chiffres Buffer mis à jour le 25/12 (environ 56 h, pas 72 h). Instagram : 24 vues, 1 réaction, durée moy. 6,2 s. Vidéo de 21 s. Carrousels du 22/12 : TikTok 81 vues ; Instagram 12 vues, portée 4, 1 enregistrement. |
| 2026-12-23 | France | 18:00 | Morning Light | question | Jusqu'à quand ? | 80 | 3,75 | 17 % | 0 | 12 | Chiffres Buffer mis à jour le 26/12 (environ 57 h, pas 72 h). Instagram : 13 vues, durée moy. 3,2 s. Vidéo de 22,2 s. |
| 2026-12-23 | Monde | 19:30 | Morning Fingerpicks | chiffre | 331 à 0 | 73 | 2,85 | 13 % | 0 | 17 | Chiffres Buffer mis à jour le 26/12 (environ 55 h, pas 72 h). Instagram : 18 vues, durée moy. 2,1 s. TikTok : 1 réaction. Vidéo de 22,2 s. |
| 2026-12-23 | Le smile | 21:00 | Sunny Café Groove | affirmation | La moitié | 76 | 6,14 | 28 % | 0 | 10 | Chiffres Buffer mis à jour le 26/12 (environ 54 h, pas 72 h). Instagram : 16 vues, durée moy. 4,8 s. Vidéo de 22,2 s. Carrousels du 23/12 : TikTok 93 vues, 2 réactions, durée moy. 7,9 s ; Instagram 4 vues, portée 3. |
| 2026-12-24 | France | 19:30 | A Fresh Start | question | Lesquelles ? | 85 | 2,22 | 11 % | 0 | 57 | Chiffres Buffer mis à jour le 27/12 (environ 54 h, pas 72 h). Instagram : 62 vues, durée moy. 1,9 s. Vidéo de 19,8 s. |
| 2026-12-24 | Monde | 21:00 | Sunny Morning Pick 2 | affirmation | Clint Eastwood | 82 | 2,78 | 13 % | 0 | 18 | Chiffres Buffer mis à jour le 27/12 (environ 53 h, pas 72 h). Instagram : 20 vues, 1 réaction, durée moy. 6,5 s. TikTok : 5 réactions. Vidéo de 21 s. |
| 2026-12-24 | Le smile | 18:00 | Morning Briefing | devine | Devine quoi | 85 | 2,83 | 13 % | 0 | 19 | Chiffres Buffer mis à jour le 27/12 (environ 56 h, pas 72 h). Instagram : 23 vues, durée moy. 3 s. Vidéo de 22,2 s. Carrousels du 24/12 : TikTok 96 vues, 2 réactions, durée moy. 9,6 s ; Instagram 7 vues, portée 2. |
| 2026-12-25 | France | 21:00 | Morning Fingerpicks | question | Quand ? | 92 | 3,23 | 15 % | 0 | 111 | Chiffres Buffer mis à jour le 28/12 (environ 51 h, pas 72 h). Instagram : 116 vues, 1 réaction, durée moy. 1,5 s. TikTok : 1 réaction. Vidéo de 21 s. |
| 2026-12-25 | Monde | 18:00 | Sunny Café Groove | affirmation | Kinshasa | 96 | 5,71 | 29 % | 0 | 16 | Chiffres Buffer mis à jour le 28/12 (environ 54 h, pas 72 h). Instagram : 17 vues, durée moy. 1,3 s. Vidéo de 19,8 s. |
| 2026-12-25 | Le smile | 19:30 | Morning Light | devine | Devine laquelle | 82 | 2,73 | 13 % | 0 | 2 | Chiffres Buffer mis à jour le 28/12 (environ 52 h, pas 72 h). Instagram : 1 vue, durée moy. 5,5 s. Vidéo de 21 s. Carrousels du 25/12 : TikTok 126 vues, durée moy. 10,1 s ; Instagram 9 vues, portée 4, 1 réaction. |
| 2026-12-26 | France | 18:00 | Sunny Morning Pick 2 | devine | Lequel ? | 129 | 2,38 | 12 % | 0 | 25 | Chiffres Buffer mis à jour le 28/12 (environ 54 h, pas 72 h ; vidéo -v2). Instagram : 29 vues, durée moy. 3,6 s. TikTok : 1 réaction. Vidéo de 19,8 s. |
| 2026-12-26 | Monde | 19:30 | Morning Briefing | question | Russe ? | 88 | 6,7 | 30 % | 0 | 113 | Chiffres Buffer mis à jour le 28/12 (environ 52 h, pas 72 h ; vidéo -v2). Instagram : 128 vues, 2 réactions, durée moy. 3,7 s. TikTok : 1 commentaire. Vidéo de 22,2 s. |
| 2026-12-26 | Le smile | 21:00 | A Fresh Start | chiffre | 2 400 ans | 77 | 3,26 | 16 % | 0 | 8 | Chiffres Buffer mis à jour le 28/12 (environ 51 h, pas 72 h ; vidéo -v2). Instagram : 10 vues, durée moy. 7,5 s. TikTok : 1 réaction. Vidéo de 21 s. Carrousels du 26/12 : TikTok 98 vues, durée moy. 10,6 s, 1 réaction ; Instagram 2 vues, portée 1. |
| 2026-12-27 | France | 19:30 | Sunny Café Groove | question | Lesquelles ? | 108 | 3,57 | 17 % | 0 | 51 | Chiffres Buffer mis à jour le 29/12 (environ 51 h, pas 72 h). Instagram : 59 vues, 1 réaction, durée moy. 45,7 s (valeur de Buffer, sans doute fausse). TikTok : portée 92. Vidéo de 21 s. |
| 2026-12-27 | Monde | 21:00 | Morning Light | chiffre | 7 000 morts | 78 | 2,56 | 13 % | 0 | 61 | Chiffres Buffer mis à jour le 29/12 (environ 50 h, pas 72 h). Instagram : 68 vues, 1 réaction, durée moy. 2,4 s. Vidéo de 19,8 s. |
| 2026-12-27 | Le smile | 18:00 | Morning Fingerpicks | devine | Devine laquelle | 80 | 2,52 | 11 % | 0 | 31 | Chiffres Buffer mis à jour le 29/12 (environ 53 h, pas 72 h ; vidéo -v4, Turin). Instagram : 42 vues, 2 réactions, durée moy. 5,4 s. Vidéo de 22,2 s. Carrousels du 27/12 : TikTok 108 vues, 5 réactions, durée moy. 13,3 s ; Instagram 5 vues, portée 2. |
| 2026-12-28 | France | 21:00 | Morning Briefing | affirmation | Mistral | 82 | 4,83 | 22 % | 0 | 11 | Chiffres Buffer mis à jour le 30/12 (environ 49 h, pas 72 h). Instagram : 18 vues, 1 réaction, durée moy. 6,75 s. TikTok : 1 réaction. Vidéo de 22,2 s. |
| 2026-12-28 | Monde | 18:00 | A Fresh Start | question | Pourquoi ? | 89 | 4,86 | 23 % | 0 | 54 | Chiffres Buffer mis à jour le 30/12 (environ 52 h, pas 72 h). Instagram : 62 vues, 1 réaction, durée moy. 3,9 s. Vidéo de 21 s. |
| 2026-12-28 | Le smile | 19:30 | Sunny Morning Pick 2 | devine | Devine lequel | 86 | 2,67 | 13 % | 0 | 1 | Chiffres Buffer mis à jour le 30/12 (environ 50 h, pas 72 h). Instagram : 5 vues, 1 réaction, 1 commentaire, durée moy. 66,25 s (valeur de Buffer, sans doute fausse). Vidéo de 19,8 s. Carrousels du 28/12 : TikTok 90 vues, durée moy. 9,7 s ; Instagram 10 vues, portée 3, 1 réaction. |
| 2026-12-29 | France | 18:00 | Morning Light | question | Quand ? | 76 | 2,37 | 11 % | 0 | 10 | Chiffres Buffer mis à jour le 31/12 (environ 51 h, pas 72 h). Instagram : 13 vues, durée moy. 3,2 s. Vidéo de 22,2 s. |
| 2026-12-29 | Monde | 19:30 | Morning Fingerpicks | affirmation | Cuba | 77 | 3,34 | 16 % | 0 | 33 | Chiffres Buffer mis à jour le 31/12 (environ 50 h, pas 72 h). Instagram : 40 vues, 1 réaction, durée moy. 4,6 s. Vidéo de 21 s. |
| 2026-12-29 | Le smile | 21:00 | Sunny Café Groove | chiffre | 51,7 GW | 79 | 3,29 | 17 % | 0 | 10 | Chiffres Buffer mis à jour le 31/12 (environ 48 h, pas 72 h). Instagram : 11 vues, durée moy. 4 s. Vidéo de 19,8 s. Carrousels du 29/12 : TikTok 165 vues, 2 réactions, durée moy. 11 s ; Instagram 1 vue, portée 1. |
| 2026-12-30 | France | 19:30 | A Fresh Start | chiffre | 1,40 € | 85 | 3,79 | 20 % | 0 | 10 | Chiffres Buffer mis à jour le 01/01 (environ 48 h, pas 72 h ; vidéo -v4). Instagram : 11 vues, durée moy. 2,94 s. Vidéo de 18,6 s. |
| 2026-12-30 | Monde | 21:00 | Sunny Morning Pick 2 | affirmation | Gemini | 79 | 2,47 | 12 % | 0 | 9 | Chiffres Buffer mis à jour le 01/01 (environ 47 h, pas 72 h ; vidéo -v4). Instagram : 15 vues, 1 réaction, durée moy. 12,26 s. Vidéo de 21 s. |
| 2026-12-30 | Le smile | 18:00 | Morning Briefing | question | Combien ? | 91 | 1,9 | 10 % | 0 | 4 | Chiffres Buffer mis à jour le 01/01 (environ 50 h, pas 72 h ; vidéo -v2). Instagram : 5 vues, durée moy. 5,42 s. Vidéo de 18,6 s. Carrousels du 30/12 : TikTok 143 vues, 1 réaction, durée moy. 10,7 s ; Instagram 14 vues, portée 4, 1 réaction. |

---

# Archives : le test des musiques seul (arrêté le 16/12/2026)

Les vidéos du 15 et du 16/12 se relèvent encore dans le tableau « Résultats » ci-dessous.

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

## Test en cours — 5 musiques en rotation (du 11/12/2026 au 10/01/2027)

Décidé avec Simon le 10/12 au soir : on compare les **5 morceaux séparément** (pas de familles pour l'instant), assez longtemps pour comparer ce qui est comparable. Ensuite, Simon refera des morceaux proches de ceux qui marchent et écartera ceux qui font fuir. (Sunny Morning Pick a été écarté par Simon avant le début.)

Fixe pendant tout le test : `--aligne gauche`, sans bruitages, tout le reste identique. Seule la musique change. (Seul écart : le 11/12, la couverture affichait encore les noms des rubriques ; Simon les a fait retirer à partir du 12/12. Ça touche les 5 morceaux de la même façon sauf Morning Light au cycle 1 : à garder en tête pour ce cycle-là. À partir du 13/12, la version TikTok a une marge gauche de 120 px au lieu de 68 (validé par Simon) ; la version Instagram ne change pas. Le 14/12, à la demande de Simon, les noms de rubriques reviennent sur la couverture, pour recueillir l'avis de ses proches : comme ça touche tous les morceaux de la même façon, ça ne fausse pas le classement des cycles 2 et suivants.)

**À partir du 16/12, un dessin d'ambiance en haut de chaque page d'info** (décision de Simon le 15/12 au soir, slides et vidéo). Le cycle 1 est donc à cheval : seule sa dernière vidéo (Sunny Café Groove, 16/12) a les dessins, son rang dans ce cycle est à lire avec prudence. Les cycles 2 à 6 ne sont pas touchés : tous les morceaux y ont des dessins. Pour juger l'effet des dessins : comparer les médianes d'avant et d'après le 16/12, sans conclure trop vite (peu de vues).

**Depuis le 15/12, une vidéo par jour** (décision de Simon le 14/12 au soir : TikTok à 18 h, et Reel test Instagram) : la rotation avance d'un morceau chaque jour, dans le même ordre ; le calendrier ci-dessous donne les dates (le 14/12, pas de vidéo). On classe sur la vidéo **TikTok** (même heure, 18 h, tous les jours). **Principe** : **6 cycles de 5 vidéos**. Dans chaque cycle, chaque morceau passe **une fois**, dans un ordre qui change d'un cycle à l'autre : chaque morceau passe à chacune des 5 places du cycle et sur au moins 5 jours de la semaine différents. Au total, chaque morceau passe 6 fois.

**Lecture** :
- Dans chaque cycle, on **classe** les 5 vidéos de 1 à 5 sur la durée moyenne de visionnage TikTok à 72 h (en cas d'égalité : les vues). Classer à l'intérieur d'un cycle neutralise la croissance du compte : une vidéo de janvier n'est comparée qu'à des vidéos de la même période.
- **Point d'étape après le cycle 3** (chiffres complets le 29/12) : un morceau classé **dernier dans les 3 cycles** est retiré (par pur hasard, environ 4 % de risque qu'un des 5 morceaux soit dans ce cas).
- **Fin après le cycle 6** (chiffres complets le 13/01) : on additionne les 6 rangs de chaque morceau. **10 ou moins** (rang moyen 1,7 ou mieux) : vrai « bon morceau ». **26 ou plus** (rang moyen 4,3 ou pire) : vrai « mauvais ». Par hasard, environ 1 chance sur 8 qu'un des 5 morceaux reçoive une de ces étiquettes. Entre 11 et 13, ou entre 23 et 25 : seulement une « tendance ». Le reste est au milieu : on ne peut pas départager. Vues et partages (médianes) en complément.
- À tout moment, Simon peut retirer un morceau (commentaires négatifs sur la musique, « bad buzz »). Les jours d'un morceau retiré, on publie avec `musiques/essai-2.mp3` (Morning Briefing, hors test, jamais classé) et on classe les morceaux restants dans chaque cycle ; le calendrier n'est pas réécrit.
- **Honnêteté** : 6 passages par morceau, ça ne détecte que les grosses différences. Le sujet du jour pèse beaucoup ; c'est pour ça qu'on classe dans chaque cycle et qu'on attend 6 cycles.

| Date | Jour | Cycle | Morceau | Option |
|---|---|---|---|---|
| 2026-12-11 | vendredi | 1 | Morning Light | `--musique musiques/essai-3.mp3` (publié) |
| 2026-12-12 | samedi | 1 | A Fresh Start | `--musique musiques/a-fresh-start.mp3` (publié) |
| 2026-12-13 | dimanche | 1 | Morning Fingerpicks | `--musique musiques/morning-fingerpicks.mp3` (publié) |
| 2026-12-15 | mardi | 1 | Sunny Morning Pick 2 | `--musique musiques/sunny-morning-pick-2.mp3` |
| 2026-12-16 | mercredi | 1 | Sunny Café Groove | `--musique musiques/sunny-cafe-groove.mp3` |
| 2026-12-17 | jeudi | 2 | Morning Fingerpicks | `--musique musiques/morning-fingerpicks.mp3` |
| 2026-12-18 | vendredi | 2 | Sunny Morning Pick 2 | `--musique musiques/sunny-morning-pick-2.mp3` |
| 2026-12-19 | samedi | 2 | Sunny Café Groove | `--musique musiques/sunny-cafe-groove.mp3` |
| 2026-12-20 | dimanche | 2 | Morning Light | `--musique musiques/essai-3.mp3` |
| 2026-12-21 | lundi | 2 | A Fresh Start | `--musique musiques/a-fresh-start.mp3` |
| 2026-12-22 | mardi | 3 | Sunny Café Groove | `--musique musiques/sunny-cafe-groove.mp3` |
| 2026-12-23 | mercredi | 3 | Morning Light | `--musique musiques/essai-3.mp3` |
| 2026-12-24 | jeudi | 3 | A Fresh Start | `--musique musiques/a-fresh-start.mp3` |
| 2026-12-25 | vendredi | 3 | Morning Fingerpicks | `--musique musiques/morning-fingerpicks.mp3` |
| 2026-12-26 | samedi | 3 | Sunny Morning Pick 2 | `--musique musiques/sunny-morning-pick-2.mp3` |
| 2026-12-27 | dimanche | 4 | Morning Light | `--musique musiques/essai-3.mp3` |
| 2026-12-28 | lundi | 4 | Morning Fingerpicks | `--musique musiques/morning-fingerpicks.mp3` |
| 2026-12-29 | mardi | 4 | Sunny Café Groove | `--musique musiques/sunny-cafe-groove.mp3` |
| 2026-12-30 | mercredi | 4 | A Fresh Start | `--musique musiques/a-fresh-start.mp3` |
| 2026-12-31 | jeudi | 4 | Sunny Morning Pick 2 | `--musique musiques/sunny-morning-pick-2.mp3` |
| 2027-01-01 | vendredi | 5 | A Fresh Start | `--musique musiques/a-fresh-start.mp3` |
| 2027-01-02 | samedi | 5 | Morning Fingerpicks | `--musique musiques/morning-fingerpicks.mp3` |
| 2027-01-03 | dimanche | 5 | Sunny Morning Pick 2 | `--musique musiques/sunny-morning-pick-2.mp3` |
| 2027-01-04 | lundi | 5 | Sunny Café Groove | `--musique musiques/sunny-cafe-groove.mp3` |
| 2027-01-05 | mardi | 5 | Morning Light | `--musique musiques/essai-3.mp3` |
| 2027-01-06 | mercredi | 6 | Sunny Morning Pick 2 | `--musique musiques/sunny-morning-pick-2.mp3` |
| 2027-01-07 | jeudi | 6 | Sunny Café Groove | `--musique musiques/sunny-cafe-groove.mp3` |
| 2027-01-08 | vendredi | 6 | Morning Light | `--musique musiques/essai-3.mp3` |
| 2027-01-09 | samedi | 6 | A Fresh Start | `--musique musiques/a-fresh-start.mp3` |
| 2027-01-10 | dimanche | 6 | Morning Fingerpicks | `--musique musiques/morning-fingerpicks.mp3` |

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

Décidé par Simon le 13/12 : alternance sur les deux comptes, carrousel les jours pairs, vidéo les jours impairs. **Depuis le 15/12 (décision de Simon le 14/12 au soir), TikTok publie les deux formats chaque jour (carrousel à 8 h, vidéo à 18 h) : la comparaison se fait jour par jour sur TikTok (vues, partages, enregistrements, abonnements gagnés de chaque format le même jour). Attention, l'heure diffère : la comparaison mêle format et horaire. Instagram : carrousel tous les jours ; le Reel test ne touche que des non-abonnés et se lit à part.** Les retours de ses proches préfèrent le carrousel (on lit à son rythme) ; la vidéo reste testée pour la découverte du compte. Le relevé à 72 h couvre aussi les carrousels. Comparaison au bout de 3 semaines environ (vers le 04/01) : vues, partages, enregistrements et abonnements gagnés, en médiane par format, plateforme par plateforme. La durée de visionnage ne sert qu'à départager les musiques entre elles.

## Résultats (une ligne chaque matin, chiffres à 72 h)

| Date | Morceau | TikTok vues | TikTok durée moy. (s) | TikTok partages | Instagram vues | Instagram partages | Remarque |
|---|---|---|---|---|---|---|---|
| 2026-12-11 | Morning Light | 81 | 4,25 | 0 | 39 | 0 | Chiffres Buffer mis à jour le 13/12 (environ 60 h, pas 72 h). Instagram : durée moy. 25,8 s, portée 12. Vidéo de 27,6 s. |
| 2026-12-12 | A Fresh Start | 77 | 5,5 | 2 | 67 | 0 | Chiffres Buffer mis à jour le 14/12 (TikTok environ 54 h, Instagram environ 62 h, pas 72 h). Instagram : durée moy. 14,8 s, portée 35. |
| 2026-12-13 | Morning Fingerpicks | 74 | 2,59 | 0 | 73 | 0 | Chiffres Buffer mis à jour le 15/12 (TikTok environ 54 h, Instagram environ 62 h, pas 72 h). Instagram : durée moy. 12,1 s, portée 46. |
| 2026-12-15 | Sunny Morning Pick 2 | 89 | 1,77 | 0 | – | – | Chiffres Buffer mis à jour le 17/12 (TikTok environ 42 h, pas 72 h). Instagram : Reel test refusé (moins de 200 abonnés), rien de publié. Carrousels du 15/12 : TikTok 113 vues, Instagram 29 vues, portée 8. |
| 2026-12-16 | Sunny Café Groove | 74 | 2,37 | 0 | 19 | 1 | Chiffres Buffer mis à jour le 18/12 (TikTok environ 40 h, Instagram environ 52 h, pas 72 h). Instagram : durée moy. 13,95 s, portée 13 (Reel classique, hors grille). Carrousels du 16/12 : TikTok 167 vues, 2 partages ; Instagram 28 vues, portée 7. |
