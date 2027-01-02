# Les vidéos du soir : « une seule info » (à partir du 17/12/2026)

Validé par Simon le 16/12 au soir : ouverture B (« la scène ») et modèle « une seule info ». Ses mots : « Et si on essayait les 3 du coup ? Plutôt que de choisir » (donc **une vidéo par info**), « Elles partent » (sans réponse de sa part), « Essaye toutes les musiques que l'on a, et fais-les tourner, pour voir si on trouve des choses aussi en fonction des musiques (et pour casser la routine) ».

**Chaque jour : 8 publications.** À 8 h, le carrousel sur Instagram et sur TikTok. Le soir, 3 vidéos sur chaque réseau, à 18 h, 19 h 30 et 21 h. Ces vidéos remplacent l'ancien résumé de 27 s (`moteur/reel.py`), gardé comme secours.

**But** : toucher des gens qui ne nous connaissent pas, puis les amener au profil. Le carrousel, lui, sert aux abonnés.

## Le déroulé (24 s au plus, calé sur la musique)

**Durée au nombre de signes (Simon, 19/12, à partir du 20/12) : 16 signes par seconde.** Chaque page dure son nombre de signes (mot géant compris) divisé par 16, arrondi au-dessus à la demi-mesure (1,2 s). Le moteur s'en charge. Si la musique devient trop courte, il la prolonge en revenant quelques mesures en arrière (`musiques/boucles-solo.json`). Le tableau ci-dessous donne le cas le plus long ; toujours utiliser T1, T2, T3 et FIN dans les scènes.

Rythme ralenti le 18/12 au soir (Simon : « Les vidéos avec une seule info sont trop rapides au niveau des textes, on a pas le temps de les lire correctement. Modifie ça pour demain. »), à partir du 19/12 : environ 15 signes à lire par seconde au lieu de 25. Le moteur calcule les temps (`rythme()` dans `moteur/solo.py`) ; T1, T2, T3 et FIN ci-dessous.

| Temps | Écran |
|---|---|
| 0 à 3,6 s (T1) | **Ouverture** : une scène plein écran qui vit déjà, une accroche de deux lignes et un mot géant. Lisible dès la première image. Rien au-dessus de l'accroche, à part le logo et la date (« L'une des 3 infos du jour. » retiré par Simon le 18/12). |
| 3,6 s | **La révélation** : le sujet entre en scène, pile sur le changement de la musique. |
| 4,2 à 10,8 s (T2) | Le mot géant du jour et la phrase de la slide, mot pour mot, avec un passage surligné. |
| 10,8 à 19,2 s (T3) | **Deuxième page** : « Pourquoi ? », « Et après ? », « Qui ? »… et une phrase tirée du détail déjà vérifié. |
| 19,2 à 24 s (FIN, 4,8 s) | **Page de fin** (validée par Simon le 31/12, à partir du 31/12) : la carte de l'info qu'on vient de voir file remplir sa barre en haut à droite ; les 2 autres infos du jour sortent de leurs barres en deux cartes (« Les 2 autres infos du jour » ; agrandies un peu le 2/01 à la demande de Simon) ; puis « Abonne-toi », souligné aux 3 couleurs, « 3 infos par jour. Pas plus. », et une flèche fine qui pointe vers le bouton pour s'abonner, sur un bandeau à la couleur de la rubrique. Le moteur choisit seul la bonne carte et les 2 autres. **Une flèche par réseau** (Simon, 1/01) : sur Instagram, elle plonge dans le bandeau (en crème) vers « Suivre », à droite du nom du compte ; sur TikTok, elle monte vers le « + » sous la photo de profil, dans la colonne de droite. |

Plus court si les textes sont courts : au moins 6 s pour l'info et 4,8 s pour la deuxième page.

Le gabarit (polices, couleurs, textes fixes, rythme, page de fin) est validé : on n'y touche pas. Chaque jour, on n'écrit que les accroches, la deuxième page et les scènes.

## 1. Écrire `editions/DATE/videos.json`

Trois objets, dans l'ordre France, Monde, Le smile :
```json
{"type": "devine", "ligne": "Au pays de Galles, un animal|fait son grand retour.", "geant": "Devine lequel",
 "fort": "93 %", "mot2": "Pourquoi ?", "texte2": "Moins de pollution et une protection légale, selon l'agence galloise de la nature.", "fort2": "Moins de pollution"}
```
- `ligne` : 2 lignes de 31 signes au plus, séparées par `|`. `geant` : 15 signes au plus. **12 mots au plus en tout** : on n'a que 3,6 s.
- `fort` : le passage de la phrase à surligner (un chiffre, 1 à 3 mots), recopié tel quel depuis `s`. `fort2` : pareil dans `texte2`.
- `mot2` : 12 signes au plus. `texte2` : **le plus court possible, 112 signes au plus**, tiré de `d` : **aucun fait nouveau**.
- **L'explication en deux temps (règle, Simon, 19/12)** : « On se sent plus intelligent que de simplement avoir une news. » La première page dit ce qui se passe, la deuxième répond à la question qu'elle fait naître. `mot2` pose cette question, `texte2` y répond vraiment. « Pourquoi ? » d'abord ; si l'info ne s'y prête pas : « Comment ? », « Concrètement », « Et après ? », « Et avant ? ». Jamais de cause devinée : elle doit être dans un des médias affichés, et s'attribuer si une seule partie la donne. Modèle : le Japon du 19/12. Depuis le 20/12, les slides font pareil : `mot2` et `texte2` reprennent en principe `q` et `d` d'`actu.json`, mot pour mot.
- **Minimalisme (Simon, 18/12)** : la deuxième page dit une seule chose, en une phrase qu'on dirait à voix haute (deux très courtes si une précision évite un contresens). Un seul nombre ou une seule date au plus. On ne recopie pas le détail de la slide, on garde ce qui intéresse vraiment. Refusé : « Neuf individus ont été capturés en montagne, en 2012 et en 2024. » Accepté dans l'esprit : « Elle pèse environ 2 grammes et vit en montagne. » Arrondir est permis si cela reste exact.
- `type` : `devine`, `question`, `chiffre` ou `affirmation`. Les 3 du jour ne sont pas toutes du même type : c'est ce qu'on compare dans TESTS.md.

**Une bonne accroche** donne une raison de rester sans livrer la réponse, et reste exacte si on la lit seule.
- Elle parle d'une chose concrète, d'une personne ou d'un chiffre, jamais d'une institution (« Tes billets en euros vont changer de tête », pas « La BCE a choisi »).
- Elle dit où ça se passe quand ce n'est pas en France.
- Jamais de « tu ne vas pas y croire », de fausse question, de peur gonflée. Un chiffre contesté ou donné par une seule personne s'attribue, ou ne sert pas d'accroche.
- Pour un décès, un drame ou une guerre : pas de devinette ni de scène légère. Accroche sobre de type `affirmation`.
- Politique : neutre, sans jugement, comme sur les slides.

## 2. Dessiner les scènes

Le dessin du bandeau et la scène de la vidéo sont **le même objet**, décrit une fois dans `editions/DATE/dessins.py` avec `Scene` (tous les réglages sont expliqués en tête de `moteur/scenes.py`). **Partir de l'exemple** `essais/videos/2026-12-16/dessins.py` et regarder `essais/videos/2026-12-16/etalon.jpg` : c'est le niveau attendu.

1. Séparer le **décor** (`fond`), le **sujet** (dessiné autour de 0, 0, posé au sol, comme les éléments de la banque : `B.loutre()` peut servir directement de sujet) et ce qui bouge tout seul (`vif`, `ambiance`).
2. Choisir l'entrée du sujet : `surgit` (de l'eau, d'un muret), `gauche` ou `droite`, `tombe`, `grandit`.
3. Choisir ce qu'on voit avant : `cache` (rien, ou un regard avec `surgit`), `ombre` (silhouette : marche pour tout), `visible` (le sujet est déjà là et bouge : véhicule, foule).
4. **Il se passe toujours quelque chose** : jamais d'image figée (Simon : « on dirait presque un bug »). Donner au décor au moins un mouvement continu (voyants, vagues, fumée, arbres qui défilent, neige).
4 bis. (Simon, 17/12) L'action commence dès l'ouverture et se dénoue à la fin.
4 bis bis. **Le sujet lui-même bouge pendant toute la vidéo** (Simon, 26/12, à l'essai : « Oui on essaye »), pas seulement le décor : une partie du sujet avance de l'ouverture à la fin, dans le sens de l'info (un rideau de fer qui descend peu à peu, une antenne qui tourne, un voyant qui clignote). `vif` est dessiné derrière le sujet : soit laisser un trou dans le sujet (`fill-rule="evenodd"`) et dessiner la partie mobile dans `vif` aux coordonnées du sujet (x, y, échelle de la Scene), soit la poser juste à côté. Exemples : `RIDEAU` et `RADAR_VIF` dans `editions/2026-12-26/dessins.py`. Si les scènes des vidéos diffèrent de celles des slides, garder S1 à S3 pour `f1` à `f3` et donner `SCENES = [V1, V2, V3]`.
4 ter. Dans `vif`, jamais de temps écrits en dur (« 2.4 », « 7.2 ») : utiliser T1, T2, T3 et FIN, qui suivent le rythme du jour.
5. Règles de DESSINS.md inchangées : rien d'explicatif, pas de personne réelle, pas de logo, animaux simples. Pas de grand aplat noir : en rubrique France, un sol prune ou rose foncé.
6. En ouverture, le haut du sujet doit rester sous le mot géant (510 px sur 960). Trop haut : baisser `z1` ou augmenter `ysol`.

**Le matin, le temps compte** : si les scènes ne sont pas prêtes avant les carrousels, faire d'abord les fonctions simples de DESSINS.md, publier, puis écrire les scènes pour les vidéos. Après 8 h, **ne plus relancer** `moteur/dessins.py DATE` : le site et les slides utilisent déjà ces images.
Sans scène (pas de `SCENES` dans le fichier), le moteur anime simplement le dessin fixe. C'est un secours acceptable, pas la règle.

## 3. Fabriquer et contrôler

1. `python3 moteur/solo.py DATE --planche` (10 s) : regarder les 3 planches de `/tmp`, corriger les textes et les scènes.
2. `python3 moteur/solo.py DATE` (environ 1 min 30) : écrit `reels/actu-DATE-france.mp4`, `-monde.mp4`, `-smile.mp4` (Instagram), leurs copies **TikTok** `reels/actu-DATE-france-tiktok.mp4`, `-monde-tiktok.mp4`, `-smile-tiktok.mp4` (seule la flèche de fin change) et leurs planches. La **musique et l'heure** du jour sont choisies par le moteur (`python3 moteur/solo.py plan DATE`). `soucis` doit être vide.
3. **Un seul relecteur indépendant** (sous-agent) pour les 3 vidéos. Il reçoit les 3 fichiers, les planches, `actu.json`, `videos.json` et l'étalon. Il vérifie : accroches exactes et pas exagérées par rapport aux faits ; lisibilité ; textes qui se chevauchent, surtout aux changements de scène (donner au relecteur les temps exacts : `rythme()`, T1, T2, T3) ; temps de lecture suffisant ; dessins bizarres ; envie de rester. Réponse : note sur 20 et défauts `BLOQUANT` ou mineurs.
4. **Une seule passe de correction**, vérifiée soi-même, sans nouveau relecteur (règle de Simon). Une vidéo sous 16/20 après correction : passer au dessin fixe, ou ne pas la publier et le dire.

## 4. Programmer dans Buffer (6 posts)

Commit et push des vidéos, attendre le déploiement de Pages, puis pour chaque vidéo, à l'heure donnée par `plan` (heure de Paris) :
- **Instagram** (`create_post`) : `schedulingType: automatic`, `mode: customScheduled`, `assets: [{video: {url: "https://teamvtc.github.io/just3/reels/actu-DATE-smile.mp4", metadata: {thumbnailOffset: 1000}}}]`, `metadata.instagram: {type: reel, shouldShareToFeed: false, isAiGenerated: true}`. **Hors de la grille** (`false`) : choix de Simon, il veut une grille propre.
- **TikTok** : la vidéo **`-tiktok.mp4`** (`…/reels/actu-DATE-smile-tiktok.mp4`), jamais celle d'Instagram : sa flèche vise le « + » de TikTok. `metadata.tiktok: {title: <première ligne de la légende, 90 signes au plus>, isAiGenerated: true}`.
- Vérifier les 6 avec `list_posts` (statut `scheduled`, bonne heure). Au-delà de 10 posts programmés sur un canal, l'offre gratuite de Buffer refuse : signaler.
- L'automate GitHub « Reel test » (dépôt just3-site) est en pause : c'est bien le connecteur qui programme les Reels. À **200 abonnés** Instagram : prévenir Simon. Les Reels test demandent l'API de Buffer (`trialReelGraduationStrategy`), donc il faudra adapter `reel_test.py` aux 3 vidéos.

**Légende Instagram** (mots-clés d'abord, apostrophes courbes) :
```
Loutres au pays de Galles : le grand retour.

Des traces de loutres ont été trouvées sur 93 % des sites visités, contre 20 % en 1977.

Les 2 autres infos du jour sont sur le profil.
Abonne-toi : demain, 3 autres. Pas plus.

Sources : Nation.Cymru, Nature World News

#actudujour #loutre #paysdegalles
```
**Légende TikTok** : la même, avec la ligne « Réalisé avec l’aide de l’IA. » sous les sources (obligatoire).

## 5. Les envoyer à Simon

Envoyer les **3 vidéos** (SendUserFile, sans planches : il ne les regarde pas) avec un message court : l'heure, la musique et l'accroche de chacune, et la note du relecteur. Finir par : « Elles partent ce soir sans réponse de ta part. Pour changer ou arrêter, dis-le-moi avant 17 h 30. » Si possible avant 9 h 30, pour qu'il ait la journée.

S'il demande un changement : refaire la vidéo sous un nouveau nom (`…-smile-v2.mp4` pour Instagram, `…-smile-v2-tiktok.mp4` pour TikTok), pousser, attendre Pages, puis `edit_post` sur les deux réseaux (`assets: [{video: {url, metadata: {thumbnailOffset: 1000}}}]` suffit), et lui renvoyer la vidéo. S'il dit d'arrêter une vidéo : la repasser en brouillon (`edit_post`, `saveToDraft: true`), jamais la supprimer.

## Si ça coince

- Une vidéo échoue : publier les deux autres, le dire à Simon.
- Les trois échouent : `python3 moteur/reel.py editions/DATE/actu.json reels/actu-DATE-resume.mp4 --accent les2 --effet surligne --musique musiques/essai-3.mp3 --son aucun --aligne gauche --marge 60`, publiée à 18 h sur les deux réseaux avec la légende du carrousel.
- Rien n'est prêt à 17 h : pas de vidéo ce jour-là, et on le dit. Les vidéos ne retardent jamais les carrousels.
