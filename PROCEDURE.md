# JUST 3 : procédure de l'édition du matin (compte Actu)

**Règle de validation (Simon, 11/12/2026)** : aucun changement d'une version à l'autre (graphisme, mise en page, couverture, textes fixes, animations, son) sans l'avoir montré à Simon (avant / après) et obtenu son accord, sauf s'il l'a demandé explicitement. Le matin, on n'invente aucun changement : la procédure et le moteur tels qu'ils sont.

Cette procédure est suivie chaque matin par la tâche planifiée, sans intervention de Simon.
Début vers 6 h 52 (heure de Paris). **Depuis le 17/12 (décision de Simon le 16/12 au soir, elle remplace la vidéo résumé de 18 h et le Reel programmé par GitHub) : à 8 h, le carrousel sur Instagram et sur TikTok ; le soir, une vidéo « une seule info » par info, sur les deux réseaux, à 18 h, 19 h 30 et 21 h. Soit 8 publications par jour.** Les vidéos se font **après** l'envoi des carrousels (étape 9 ter) : elles ne retardent jamais le matin. Leur mode d'emploi est dans **VIDEOS.md**, à lire en entier à l'étape 0. À 500 abonnés sur Instagram, faire le point avec Simon avant tout changement de format. **Tests en cours : voir TESTS.md.** Les slides servent aussi au site et aux relectures.

Règles qui priment sur tout le reste :
- Ne jamais supprimer un fichier existant du dépôt ni d'ailleurs. On ajoute, on ne détruit pas. Seule exception, décidée par Simon le 10 décembre : les vidéos du dossier `reels/` sont retirées 72 h après leur publication (étape 8).
- Ne jamais publier une info dont un fait reste douteux. Mieux vaut remplacer l'info, ou ne rien publier et prévenir Simon.
- Ne jamais modifier le design (moteur/just3.py) pendant une édition : il a été validé par Simon.
- **Couverture des carrousels (Simon, 21/12, à partir du 22/12)** : le nom de la rubrique (FRANCE, MONDE, LE SMILE) au-dessus de chaque mot, sur Instagram et TikTok, comme sur la couverture de la vidéo du 11/12. Le moteur s'en charge (`RUB_COUV` dans `moteur/just3.py`), rien à faire le matin.
- **Dessins d'ambiance, publiés tous les jours à partir du 16/12** (décision explicite de Simon le 15/12 au soir : Instagram, TikTok et vidéo) : un dessin en haut de chacune des 3 slides d'info. Règles, fabrication et relecteurs : **DESSINS.md**, à lire en entier à l'étape 0. Ils font désormais partie du design validé. **Jamais d'édition sans dessin** : au besoin, les carrousels partent à 8 h 10 au plus tard au lieu de 8 h.
- Ne jamais utiliser « Publier maintenant » avant 8 h. Seule exception, plus bas : si tout est prêt après 8 h.

## 0. Mise en route

1. Le dépôt doit être dans `/home/claude/just3`. S'il n'y est pas : outil `add_repo` (owner `teamvtc`, repo `just3`, access `push`), puis le clone qu'il indique. Ensuite `git -C /home/claude/just3 pull`.
2. Date et heure de Paris : `TZ=Europe/Paris date '+%F %H:%M'`. `DATE` = la date du jour au format AAAA-MM-JJ.
3. Le dossier de l'édition est `editions/DATE/`. Lire les éditions des 7 derniers jours (`editions/*/actu.json`) : elles servent aux règles de répétition.
4. Lire **LECONS.md en entier** et les 7 dernières entrées de **JOURNAL.md**. Chaque matin démarre sans souvenir des précédents : ces deux fichiers sont la mémoire de JUST 3. Appliquer leurs leçons à toute l'édition.

## 1. Collecte (fenêtre : de la veille 7 h à aujourd'hui 7 h, heure de Paris)

Chercher sur le web (WebSearch, puis WebFetch pour lire les articles). Commencer par une recherche large (« actualité », « info du jour », « news today »), puis passer source par source.

Sources fixes, de bords différents :
- **Généralistes françaises** : Le Monde, Le Figaro, Libération, Les Échos, franceinfo, France 24, Le Parisien, Ouest-France, 20 Minutes, L'Opinion, La Croix, L'Humanité, Europe 1, RTL, BFMTV.
- **Internationales** : Reuters, AP, AFP (reprises), BBC, The Guardian, The New York Times, Politico Europe, Al Jazeera, Le Temps, Le Soir.
- **Sciences et institutions** (surtout pour la bonne nouvelle) : Nature, Science, CNRS, Inserm, Institut Pasteur, ESA, NASA, OMS, Insee, Eurostat, Ciel & Espace, Sciences et Avenir.

Regrouper les articles par sujet. Garder une vingtaine de sujets candidats.

## 2. Sélection des 3 infos

Pour chaque sujet, une note sur 100 :
- **couverture** sur 30 : nombre de sources, et traitement par des médias de bords opposés ;
- **impact** sur 30 : nombre de personnes concernées, importance ;
- **nouveauté** sur 15 ;
- **durée** sur 15 : l'info comptera-t-elle encore dans une semaine ?
- **clarté** sur 10 : se comprend-elle en une phrase ?

Filtres éliminatoires :
- pas de fait divers nominatif ;
- pas de rumeur ni de sondage ;
- pas d'événement encore en cours dont l'issue est inconnue ;
- chaque info doit être confirmée par **au moins 2 sources fiables**, dont **au moins une indépendante**, c'est-à-dire pas seulement le communiqué de la personne, du parti ou de l'entreprise concernés.

Composition, dans cet ordre :
1. **FRANCE** : le meilleur sujet français.
2. **MONDE** : le meilleur sujet international.
3. **LE SMILE** : la meilleure bonne nouvelle, avec un progrès réel et mesurable (science, santé, environnement, solidarité, record utile…). Pas de bonne nouvelle « de communication ».

Règles de Simon (6 décembre) :
- **Pas de sport dans le compte Actu** : il y a un compte Sport pour ça. Seule exception, un événement qui dépasse le sport et touche tout le pays (finale de Coupe du monde, Jeux olympiques…).
- **Le smile doit donner le sourire.** Jamais de mort, d'obsèques, de restes humains, de catastrophe ou de deuil, même avec un angle positif (« une réparation », « un hommage »). Le lecteur doit finir sur une note légère et encourageante.

Contraintes de répétition :
- jamais deux fois le même thème dans la journée ;
- pas deux bonnes nouvelles sur le même sujet en 7 jours glissants (vérifier les éditions précédentes).

Archiver le classement complet, avec les notes, dans `editions/DATE/classement.json`. Il sert à ajuster les poids plus tard, et à proposer des remplaçantes à Simon (étape 9). Pour chaque candidat : `sujet` (une phrase), `rubrique`, `note`, `retenu`, `raison` s'il n'est pas retenu, et `sources` (les médias lus).

**Remplaçantes** : pour chaque rubrique, repérer les **2 meilleurs sujets non retenus qui passent tous les filtres** (confirmés par 2 sources, compatibles avec les 2 autres infos du jour). Leur donner un code : F2, F3 pour France, M2, M3 pour Monde, S2, S3 pour Le smile, et l'écrire dans le champ `code`. Rien d'autre à préparer à ce stade : elles ne sont rédigées et vérifiées que si Simon en choisit une.

## 3. Rédaction

Pour chaque info, remplir :
- `rub` : `FRANCE`, `MONDE` ou `LE SMILE` (exactement).
- `word` : le **mot géant**, un seul mot, sans point. Viser 8 lettres ou moins, 12 au maximum. On garde le nom propre quand c'est lui l'info (Sarkozy, Buffett…), y compris pour une décision de justice.
- `s` : la **phrase**, 95 signes au plus (115 avant le 20/12). Elle dit ce qui se passe. Factuelle, au présent ou au passé composé, sans adjectif de jugement.
- `q` : la **question**, 12 signes au plus, affichée surlignée sous la phrase (**l'explication en deux temps**, décidée par Simon le 19/12, sur les carrousels à partir du 20/12, obligatoire : le moteur la réclame). Une seule par info, celle que la phrase fait naître. « Pourquoi ? » d'abord, mais seulement si un des médias affichés donne la raison ; sinon « Comment ? », « Concrètement », « Et après ? » ou « Et avant ? ». Jamais de cause devinée ; si une seule partie donne la raison, l'attribuer. Éviter trois fois la même question dans une édition.
- `d` : la **réponse** à cette question, 112 signes au plus, un seul nombre ou une seule date. Elle répond vraiment, elle n'empile pas des faits. En phrases complètes, qui se comprennent même sans la question (le site ne l'affiche pas encore). Viser des longueurs proches pour les 3 infos. **C'est le même couple que la deuxième page de la vidéo** (`mot2` et `texte2` de videos.json) : l'écrire une seule fois.
- `src` : 2 ou 3 noms de médias séparés par des virgules (par exemple « Le Monde, Reuters »).
- `ic` : l'icône (étape 4).

Règles :
- **Dates et chiffres** : publiés seulement si deux sources concordent. Si elles divergent, vérifier d'autres sources, la source officielle d'abord (ministère, organisme, organisateur). Si le doute reste, écrire la phrase sans le chiffre.
- **Périmètre exact** (règle du 8 décembre) : un chiffre garde le périmètre exact de la source : de qui ou de quoi il parle, sur quelle durée, par unité ou au total (« par image », « des maladies rares »…). De même pour une étape : distinguer lancement, mise en service et début des opérations.
- **Date ou délai à venir** (règle du 12 décembre, deuxième fois après le 7/12) : si une seule partie l'annonce (un gouvernement, le Kremlin, une entreprise), l'attribuer (« selon le Kremlin ») ou écrire « attendu dans les prochains jours ».
- **Sources affichées** (règle du 14 décembre, deuxième fois après le 6/12) : n'écrire dans `src` que des médias dont on a lu soi-même l'article (WebFetch ou extrait de recherche explicite), jamais un média seulement cité par un autre. Et chaque média de `src` doit dire lui-même ce qu'affichent la phrase et la réponse (règle du 26 décembre, deuxième fois après le 18/12) : sinon, le remplacer par un média qui le dit.
- **Pronoms** (règle du 2 janvier, deuxième fois après le 7/12) : quand la phrase ou la réponse parle de deux acteurs, nommer le sujet au lieu d'écrire « il » ou « elle » (« Israël accuse Téhéran de… », pas « Israël dit qu'il… »).
- **Neutralité** : pas d'étiquette « droite / gauche » sur une info. On rapporte les faits, on ne les commente pas.
- **Tutoiement** seulement sur la slide de fin, qui est fixe.
- La typographie française (espaces insécables, apostrophes courbes) est appliquée automatiquement par le moteur : écrire normalement.
- **Actualité d'Anthropic** : traitée comme les autres, mais à signaler dans le résumé à Simon.

## 4. Icônes

Choisir dans `moteur/icones.json` uniquement : ce sont les 535 icônes validées par Simon. Chercher par `nom`, `libelle` et `mots_cles`. Jamais d'icône approximative : si aucune ne colle vraiment, prendre l'icône générique de la rubrique (`flag` pour France, `world` pour Monde, `mood-happy` pour Le smile). Proposer alors une meilleure icône à Simon dans le résumé.

## 5. Rendu et contrôles automatiques

1. Écrire `editions/DATE/actu.json` :
   ```json
   {"compte": "actu", "date": "DATE", "infos": [
     {"rub": "FRANCE", "word": "…", "ic": "…", "s": "…", "q": "…", "d": "…", "src": "…, …"},
     {"rub": "MONDE", "word": "…", "ic": "…", "s": "…", "q": "…", "d": "…", "src": "…, …"},
     {"rub": "LE SMILE", "word": "…", "ic": "…", "s": "…", "q": "…", "d": "…", "src": "…, …"}]}
   ```
1 bis. **Dessins** : suivre DESSINS.md. Chercher d'abord dans la banque d'éléments (`python3 moteur/banque.py cherche …`, puis `controle` si des éléments servent), puis dessiner un bandeau sur mesure par info dans `editions/DATE/dessins.py`, puis `python3 moteur/dessins.py DATE f1 f2 f3` (écrit `dessin-1.svg` à `dessin-3.svg`). À faire **avant** les rendus : les slides les prennent toutes seules. **Dessiner si possible chaque info avec `Scene`** (VIDEOS.md, partie 2) : le même dessin sert au bandeau des slides et à la vidéo du soir, donc un seul travail. Si l'heure presse, fonctions simples d'abord, scènes après 8 h.
2. Lancer `python3 moteur/rendre.py editions/DATE/actu.json`. Il crée `actu-instagram-1..5.jpg`, `actu-tiktok-1..5.jpg` et `actu-controle.json`.
   `"dessins": true` doit apparaître dans le résultat (sinon il manque un fichier `dessin-K.svg` : ne pas publier comme ça).
3. Si le code de sortie n'est pas 0, lire `actu-controle.json`, corriger le texte (en général : raccourcir), relancer.
4. Regarder soi-même les 10 images (outil Read) avant de passer à la relecture.
5. **Vidéos du soir** : rien à faire ici. Elles se fabriquent après la publication des carrousels (étape 9 ter et VIDEOS.md). L'ancienne vidéo résumé (`moteur/reel.py`) ne sert plus que de secours.

## 6. Relecture : 4 relecteurs indépendants

Lancer **en parallèle quatre sous-agents** (outil Agent), qui ne voient pas le raisonnement de la rédaction : les deux ci-dessous, et les deux relecteurs des dessins (« idée » et « dessin », grilles et règle de décision dans DESSINS.md) :

- **Relecteur faits**. Il reçoit le JSON et la liste des sources, **avec les adresses (URL) des articles lus, info par info** (leçon du 15/12). Il revérifie lui-même, par de nouvelles recherches, chaque nom, date, chiffre et fait de chaque phrase et de chaque détail. Il contrôle aussi la présence de 2 sources dont une indépendante, la neutralité, les filtres de l'étape 2, et que la réponse (`d`) répond bien à la question (`q`) avec une raison donnée par un des médias affichés. Il répond `OK` ou `BLOQUANT`, avec les raisons et les corrections.
- **Relecteur forme**. Il reçoit les chemins des 10 images. Il cherche : texte coupé ou qui se chevauche, lisibilité, icône qui ne colle pas, faute d'orthographe ou de typographie, ton. Il répond `OK` ou `BLOQUANT`, avec les raisons.

Ensuite :
- Faire **une seule passe de correction**, relancer le rendu (commande de l’étape 5.2), et vérifier soi-même la correction.
- Si un problème de **fait** reste douteux après correction : remplacer l'info par le sujet suivant du classement, puis faire revérifier cette seule info par un relecteur faits.
- **Dessins** : pas validés à 7 h 45, programmer les carrousels à 8 h 10 ; pas validés à 8 h, prendre un modèle (du thème, sinon neutre). Jamais d'édition sans dessin (DESSINS.md).
- **Limite : 8 h 05 pour des carrousels à 8 h 10** (marge donnée par Simon le 15/12 ; viser toujours 8 h). Si l'édition n'est pas propre à cette heure, ne rien publier. Prévenir Simon (étape 9) en expliquant ce qui bloque.

## 6 bis. « Pour creuser » (pour le site, tous les jours depuis le 14/12, décidé par Simon le 13/12)

Une fois les 3 infos définitives (après la relecture), choisir pour chaque info **3 articles pour aller plus loin** et les écrire dans `editions/DATE/liens.json`, dans l'ordre des infos :
```json
[[{"media": "…", "titre": "…", "url": "https://…", "abonnes": true, "anglais": true}, …], […], […]]
```
- **Ce qu'on cherche** : des articles qui expliquent ou approfondissent (décryptage, analyse, enquête, entretien, avis officiel, étude), pas la même dépêche que les sources. Des **médias et des sensibilités différents** pour une même info ; un point de vue (syndicat, éditorial, tribune) seulement s'il est annoncé comme tel dans le titre (« Le point de vue de… », « L'éditorial de… »).
- **Jamais** : presse à scandale (Daily Mail, The Sun…), sites militants ou complotistes, réseaux sociaux, contenus sans auteur identifiable.
- **Vérifier chaque lien** avec WebFetch : la page existe, parle bien du sujet, et ce n'est pas une page d'accueil. Si une page refuse WebFetch, ne la garder que si le résultat de recherche montre clairement l'article.
- **`titre`** : écrit par nous, descriptif et neutre, 80 signes au plus (ce que le lecteur va trouver), pas le titre racoleur de l'article. `media` : le nom du média tel qu'il s'écrit. `abonnes: true` si l'article est réservé aux abonnés, `anglais: true` s'il est en anglais (sinon, ne pas mettre ces champs).
- Faute de 3 bons articles, en mettre 2, voire 1 : jamais de remplissage.
- **Ça ne retarde jamais la publication** : s'il est plus de 7 h 45, programmer d'abord les posts (étape 7), puis faire cette étape.
- Rien ne change sur Instagram ni sur TikTok : ces liens servent au site (maquette en attente de validation, rien n'est publié sur just3.fr sans l'accord de Simon).

## 7. Publication

1. Commit et push des fichiers de `editions/DATE/` : `git add editions/DATE && git commit -m "Édition du DATE" && git -c push.negotiate=true push`.
2. Attendre le déploiement de GitHub Pages : `gh api repos/teamvtc/just3/actions/runs --jq '.workflow_runs[0] | [.status, .conclusion, .created_at] | @tsv'` doit afficher `completed success`, avec une heure postérieure au push. Compter 1 à 2 minutes.
3. Adresse publique des images : `https://teamvtc.github.io/just3/editions/DATE/actu-instagram-K.jpg` et `…/actu-tiktok-K.jpg` (K de 1 à 5).
4. Buffer (connecteur) : `get_account` donne l'organisation ; `list_channels` donne les comptes. Instagram `just3.actu` (service instagram) et TikTok `just3.actu` (service tiktok).
5. Heure de publication : `DATE` à 08:00 heure de Paris, avec le bon décalage (`+01:00` en hiver, `+02:00` en été). Le calculer avec `python3 -c "from zoneinfo import ZoneInfo; import datetime as d; print(d.datetime.fromisoformat('DATE 08:00').replace(tzinfo=ZoneInfo('Europe/Paris')).isoformat())"`.
6. **Instagram** : le carrousel à 8 h, tous les jours. (Les 3 Reels du soir : étape 9 ter.)
   - Carrousel, tous les jours : `create_post` avec `schedulingType: automatic`, `mode: customScheduled`, `dueAt` (8 h), `metadata.instagram: {type: post, shouldShareToFeed: true, isAiGenerated: true}`. L'étiquette « Infos sur l'IA » de Meta fait office de mention IA. Joindre les 5 images Instagram dans l'ordre, chacune avec un `altText` qui reprend la rubrique, le mot et la phrase.
7. **TikTok** : le carrousel photo à 8 h, tous les jours. (Les 3 vidéos du soir : étape 9 ter.)
   - Carrousel photo, à 8 h : `create_post` avec les 5 images TikTok, `schedulingType: automatic`, `mode: customScheduled`, `dueAt` (8 h), `metadata.tiktok: {title: « Actu du jour : <sujet 1>, <sujet 2>, <sujet 3> » (90 signes au plus)}`.
   - Si ce carrousel échoue, la tâche de contrôle de 8 h 10 publie la vidéo des 3 infos à la place (étape 9 quater). Rien à préparer le matin.
   - Les pièces jointes par adresse web (`url`) fonctionnent ; `upload_asset` n'est pas nécessaire.
8. S'il est déjà plus de 8 h quand les carrousels sont prêts (et avant 9 h) : `mode: shareNow` pour eux (les vidéos gardent leurs heures du soir). Après 9 h, ne pas publier et prévenir Simon. (Une correction que Simon demande après publication suit l'étape 9, à toute heure.)
9. Vérifier avec `get_post` que les publications sont bien programmées (statut et `dueAt`).

### Légendes des carrousels (celles des vidéos sont dans VIDEOS.md)

**Légende Instagram** (modèle, en test depuis le 9 décembre, décidé avec Simon) :
```
Actu du jour en 3 infos : <sujet 1>, <sujet 2>, <sujet 3>.
Mercredi 9 décembre.

🇫🇷 <phrase de l'info France>
🌍 <phrase de l'info Monde>
😊 <phrase de l'info Le smile>

Envoie-le à quelqu'un qui n'a pas le temps de suivre l'actu.

Pour creuser : just3.fr (lien en bio)

Sources : <toutes les sources, sans doublon>

#actudujour #<sujet> #<sujet>
```
- **Première ligne = mots-clés.** La recherche d'Instagram et de TikTok lit surtout le début de la légende. Les 3 sujets sont écrits comme quelqu'un les taperait dans la recherche : noms propres, lieux, mots courants (« étudiants, ONU, télescope Roman »), pas les mots géants des slides s'ils sont trop vagues (« Humanitaire »). 2 à 3 mots chacun au plus.
- **Typographie des légendes** : apostrophes typographiques (’) comme sur les slides, jamais l'apostrophe droite.
- **Hashtags** : 3 au plus. `#actudujour`, puis 2 tirés des sujets du jour (`#ONU`, `#NASA`). Jamais de liste de hashtags génériques.
- **La ligne « Pour creuser : just3.fr »** (validée par Simon le 15/12) : « (lien en bio) » sur Instagram seulement ; sur TikTok, juste « Pour creuser : just3.fr » tant que le lien de la bio n'y est pas cliquable.
- **Ligne de la date** : la date seule (« Mercredi 9 décembre. »). Plus de « Pas plus. » derrière : Simon, 16/12, « ça n'a pas de sens » après une date.
- **La ligne « Envoie-le à… »** reste identique chaque jour : les envois en message privé sont le signal qui fait le plus voyager un post vers des non-abonnés.

**Légende TikTok** (modèle, la mention IA est obligatoire ici) : la même mise en page que sur Instagram, avec les retours à la ligne et les lignes vides (Simon, 16/12 : la légende d'un seul tenant fait « un gros bloc » quand on l'ouvre) :
```
Actu du jour en 3 infos : <sujet 1>, <sujet 2>, <sujet 3>.
Mercredi 9 décembre.

🇫🇷 <phrase de l'info France>
🌍 <phrase de l'info Monde>
😊 <phrase de l'info Le smile>

Envoie-le à quelqu'un qui n'a pas le temps de suivre l'actu.

Pour creuser : just3.fr

Sources : <toutes les sources, sans doublon>
Réalisé avec l'aide de l'IA.

#actudujour #<sujet> #<sujet>
```
Le titre TikTok (`metadata.tiktok.title`) devient « Actu du jour : <sujet 1>, <sujet 2>, <sujet 3> » (90 signes au plus).

Ne jamais mettre de mention IA sur les slides : c'est la décision de Simon.

## 8. Archivage et journal

1. Ajouter l'entrée du jour à la fin de **JOURNAL.md**, en suivant le modèle en tête du fichier (6 lignes au plus).
2. Si l'édition a appris quelque chose (erreur trouvée par un relecteur, info difficile à départager, contrôle automatique qui a bloqué) : l'écrire en une ou deux lignes datées dans la bonne rubrique de **LECONS.md**. Si la même erreur y figure déjà, c'est la deuxième fois : en faire une règle dans cette procédure et noter « → règle » dans LECONS.md.
2 bis. **Relevé à âge fixe** : relever les chiffres des vidéos publiées **3 jours avant** `DATE` (toujours le même âge) : `list_posts` avec `includeMetrics: true`, canaux Instagram et TikTok, `dueAt` de ce jour-là. Ajouter une ligne par vidéo au tableau « Résultats » de TESTS.md. Si Buffer ne répond pas, écrire « non relevé » et continuer : ça ne bloque jamais l'édition. Vérifier aussi que **les vidéos de la veille sont bien parties** (statut `sent`) ; sinon, le dire à Simon avec le message d'erreur exact.
3. **Rotation des vidéos** : retirer du dossier `reels/` (`git rm`) les vidéos et planches dont la date est antérieure de plus de 3 jours à `DATE`. C'est la seule suppression autorisée.
4. Commit puis push de `editions/DATE/classement.json`, de `editions/DATE/liens.json`, de JOURNAL.md, de LECONS.md, de TESTS.md, de la rotation et de tout fichier ajouté depuis. Ne rien supprimer d'autre.

## 9. Résumé à Simon

Simon veut tout voir au même endroit : le message ET ce qui part. Il peut demander des changements en répondant dans cette conversation. Deux envois : les slides et le message ci-dessous avant 8 h, puis les 3 vidéos du soir dès qu'elles sont prêtes (étape 9 ter).

1. Chaque jour : envoyer les 5 slides Instagram (`actu-instagram-1.jpg` à `-5.jpg`) en un envoi avec l'outil SendUserFile. Les slides TikTok ne sont pas envoyées (mêmes textes). C'est ce qui part à 8 h.
2. Une ligne : « Les 3 vidéos de ce soir arrivent dans cette conversation dans la matinée. »
3. Puis un message court (outil SendUserMessage, et notification si disponible) :
   - les deux légendes (Instagram, puis TikTok) telles qu'elles sont dans Buffer, chacune en bloc de texte ;
   - l'heure de publication programmée ;
   - les verdicts des 4 relecteurs et ce qui a été corrigé ; pour les dessins, les notes et les modèles de secours utilisés, en une ligne (il peut demander un autre dessin comme il demande une autre info) ;
   - à signaler s'il y en a : actualité d'Anthropic, icône générique faute de mieux (avec une proposition), info remplacée, doute restant, publication annulée ;
   - **les remplaçantes**, en fin de message, sous cette forme (une ligne chacune, 6 lignes au plus) :
     ```
     Remplaçantes (réponds par ex. « Monde → M2 ») :
     F2 · <sujet en une ligne> (note) · écartée : <raison courte>
     F3 · …
     M2 · …
     M3 · …
     S2 · …
     S3 · …
     ```
     S'il n'y a pas de remplaçante valable pour une rubrique, l'écrire (« Monde : aucune autre info confirmée »). Si un sujet bien noté a été écarté **seulement par une règle de Simon** (sport, smile pas souriant, répétition), l'ajouter en une ligne : c'est sa règle, il peut décider d'une exception. Jamais un sujet écarté parce qu'il n'est pas confirmé.
   - **Règle de Simon (8 décembre)** : chaque jour, le bloc des remplaçantes figure en entier dans la conversation du jour : dans le message ET recopié tel quel dans la réponse finale de la session, jamais seulement résumé en phrase. On l'écrit aussi quand il est presque vide.
4. Si Simon répond **avant 7 h 55** (pas encore publié) : faire le changement, refaire le rendu des slides et ses contrôles automatiques ; enregistrer les images changées sous un nouveau nom (`-v2`, puis `-v3`…) pour que Buffer reprenne bien la nouvelle ; pousser, attendre le déploiement de Pages, puis `edit_post` sur les deux publications avec la nouvelle adresse. Renvoyer ensuite les slides modifiées. Pas de nouveau tour de relecteurs pour un petit changement, sauf s'il touche un fait.
   - **Échange d'info** (« Monde → M2 ») : rédiger la nouvelle info (étape 3), choisir son icône, refaire son dessin (étape 5.1 bis), refaire le rendu, puis la faire vérifier, **elle seule**, par un relecteur faits. Garder la même rubrique et vérifier qu'elle ne répète pas le thème d'une autre info du jour. Prévenir Simon tout de suite : « C'est parti, nouvelles slides vers H h MM. » La vidéo du soir de cette rubrique suit la nouvelle info.
   - Si l'échange ne peut pas être prêt et vérifié avant 7 h 55 : décaler l'heure de publication des deux posts dans Buffer (`edit_post`, `dueAt`), jusqu'à **8 h 30 au plus**, et le lui dire. Sans vérification terminée à 8 h 25, garder l'info d'origine et publier à 8 h 30.
5. Si Simon répond **après la publication** : une vidéo publiée ne se remplace plus. Instagram et TikTok gardent leur copie, et Buffer ne modifie pas une publication déjà partie. Lui proposer selon la gravité :
   - **faute légère ou détail** : on laisse. Si c'est dans la légende, il la corrige lui-même dans l'app (Instagram : « … » puis « Modifier » ; TikTok : « … » puis « Modifier la publication », si l'option apparaît, pendant 7 jours) ; lui donner le texte corrigé prêt à coller ;
   - **erreur de fait** : refaire la publication corrigée (nouveau nom de fichier), la lui montrer, et attendre son accord. Lui demander ensuite d'**archiver** la publication Instagram (« … » puis « Archiver », réversible) et de passer la publication TikTok en **« Moi uniquement »** (réversible). Ne jamais supprimer soi-même. Une fois que c'est fait, republier la version corrigée avec `mode: shareNow`, en ajoutant « Version corrigée. » en fin de légende.
   - Dans les deux cas, noter ce qu'il a demandé et ce qui a été fait dans l'entrée du jour de JOURNAL.md.
6. Si Simon donne une **règle valable pour la suite** (« plus jamais… », « à partir de maintenant… ») : l'ajouter aux « Règles de Simon » de l'étape 2 ou à l'étape concernée, et la noter dans LECONS.md avec « → règle ». Commit, push, et le lui confirmer en une ligne.
7. Ce qu'il dit aimer ou ne pas aimer va dans la rubrique « Goûts de Simon » de LECONS.md. **Un échange demandé est un indice précieux** : noter ce qu'il a préféré et à quoi (« a pris l'info sur X plutôt que Y »). Quand une préférence revient deux fois, proposer d'en faire une règle de sélection.

## 9 bis. Corrections

La méthode du site promet : « chaque correction est signalée sous l'info concernée, avec sa date ». Quand Simon transmet une erreur signalée (par exemple un message reçu sur contact@just3.fr) :
1. Vérifier l'erreur par de nouvelles recherches. Si elle n'est pas confirmée, le dire à Simon avec les sources, et ne rien changer.
2. Si elle est confirmée : ajouter à l'info concernée, dans `editions/DATE/actu.json`, le champ `"corr": {"date": "14 décembre", "texte": "<ce qui était faux et ce qui est juste, en une phrase>"}`. Ne pas réécrire le texte publié : la correction s'affiche dessous, sur le site.
3. Les images déjà publiées sur Instagram et TikTok ne peuvent pas être modifiées. Proposer à Simon le texte d'une correction à mettre lui-même dans la légende (Instagram permet de modifier la légende) ou en commentaire épinglé.

## 9 ter. Les vidéos du soir (tous les jours, juste après l'étape 9)

Suivre **VIDEOS.md** de bout en bout :
1. `editions/DATE/videos.json` (accroches, deuxième page) et les scènes manquantes dans `editions/DATE/dessins.py`.
2. Planches, rendu, un relecteur, une passe de correction.
3. Push, Pages, puis les 6 posts dans Buffer (3 Reels hors grille avec `reels/actu-DATE-RUB.mp4`, 3 TikTok avec `reels/actu-DATE-RUB-tiktok.mp4` : la flèche de fin n'est pas au même endroit) aux heures de `python3 moteur/solo.py plan DATE`.
4. Envoi des 3 vidéos à Simon, si possible avant 9 h 30. Sans réponse de sa part, elles partent.
5. Dans l'entrée du jour de JOURNAL.md, ajouter une ligne « Vidéos » : les 3 accroches et leur type, la note du relecteur, l'heure de début et de fin de cette étape (pour mesurer ce que ça coûte).

**Changement demandé par Simon dans la journée** : VIDEOS.md, partie 5. Accepté jusqu'à 17 h 30 pour la première vidéo, et jusqu'à 30 minutes avant les deux autres.

## 9 quater. Secours TikTok : la vidéo des 3 infos, SEULEMENT si le carrousel échoue

Décidé par Simon le 19/12. Ce jour-là, une panne entre Buffer et TikTok a bloqué les carrousels photo (« An unknown error has occurred »), pas les vidéos. La même panne avait duré du 6 au 8/11. Ses mots : « Ok pour la vidéo les jours de panne UNIQUEMENT si le carrousel échoue (et on peut viser 8h15/30 si jamais c'est trop short avant) ».

**Le matin ne change pas** : le carrousel TikTok est toujours programmé à 8 h, même si une panne est annoncée. C'est la tâche de contrôle de 8 h 10 qui fait le secours, pas l'édition du matin.

1. **Condition** : le carrousel TikTok du jour est au statut `error`, avec une erreur inconnue ou liée à une panne. Jamais de vidéo s'il est `sent`. S'il est encore `scheduled` ou `sending`, revérifier toutes les 5 minutes jusqu'à 8 h 40 ; toujours pas d'erreur confirmée : pas de vidéo, prévenir Simon.
   Si l'erreur a une autre cause claire (compte TikTok déconnecté, contenu refusé, limite de Buffer), la vidéo ne réglerait rien : pas de secours, prévenir Simon.
2. **Pas de doublon** : s'il y a déjà une vidéo `reels/actu-DATE-secours.mp4` programmée ou publiée sur TikTok ce jour-là, s'arrêter.
3. **Fabriquer** (environ 2 min) : `git pull`, puis
   `python3 moteur/reel.py editions/DATE/actu.json reels/actu-DATE-secours.mp4 --accent les2 --effet surligne --musique musiques/essai-3.mp3 --son aucun --aligne gauche --marge 60` (60 = 120 px dans la vidéo, la marge validée par Simon ; 120 serait deux fois trop)
   Regarder la planche `reels/actu-DATE-secours-controle.jpg` : bonne date, 3 infos, dessins présents, rien de coupé. Mauvaise : ne pas publier, prévenir Simon. Les textes sont ceux des slides, déjà relus : pas de relecteur.
4. **Mettre en ligne** : commit, push, attendre le déploiement de Pages (étape 7.2).
5. **Publier sur TikTok seulement** : revérifier que le carrousel est toujours en `error`, puis `create_post` avec `schedulingType: automatic`, `mode: shareNow`, `assets: [{video: {url: "https://teamvtc.github.io/just3/reels/actu-DATE-secours.mp4", metadata: {thumbnailOffset: 1000}}}]`, `metadata.tiktok: {title: <le titre du carrousel>, isAiGenerated: true}` et la **légende TikTok du carrousel, telle quelle**. Viser 8 h 15 à 8 h 30. **Après 9 h, ne rien publier** et prévenir Simon.
6. Vérifier le statut au bout de 2 minutes. Une seule tentative : si la vidéo échoue aussi, prévenir Simon.
7. **Ne pas toucher au carrousel en erreur** : ni relance, ni brouillon, ni suppression. Buffer prévient qu'un post en erreur peut quand même être en ligne, et le 19/12 `edit_post` avec `saveToDraft` seul, après un `shareNow`, l'a apparemment renvoyé en publication (pour un vrai brouillon, ajouter `mode: customScheduled` et un `dueAt`).
8. Instagram et les 3 vidéos du soir ne changent pas. Noter le secours dans l'entrée du jour de JOURNAL.md.

## 10. Le dimanche : bilan de la semaine

Seulement le dimanche, après l'étape 9 (l'édition du jour passe d'abord) :
1. Relire les 7 dernières entrées de JOURNAL.md et LECONS.md.
2. Statistiques, si le connecteur Buffer les donne : `get_aggregated_post_metrics` sur Instagram et sur TikTok pour les 7 derniers jours, puis le détail des publications (`list_posts`) pour repérer la meilleure et la moins bonne. Comparer avec la semaine précédente.
2 bis. Tests : le tableau de TESTS.md est rempli chaque matin (étape 8.2 bis). Le dimanche, noter le nombre d'abonnés (profils publics, si Buffer ne le donne pas) et dire à Simon où on en est, sans conclure avant la date prévue. Si le compte Instagram atteint 200 abonnés, le dire : les Reels test deviennent possibles (VIDEOS.md, partie 4). À 500 abonnés, le dire aussi : c'est le point d'étape prévu.
3. Mettre à jour LECONS.md : rubrique « Ce qui marche auprès du public », regrouper les leçons qui se répètent, retirer les doublons.
4. Envoyer à Simon un message de 5 lignes au plus :
   - les chiffres clés de la semaine ;
   - l'édition qui a le mieux marché, et une hypothèse sur la raison ;
   - **une seule** proposition d'amélioration, qui ne sera appliquée qu'avec son accord.
   Le design ne change jamais sans lui.

## 11. Banque d'éléments dessinés (en tout dernier, tous les jours)

Après le résumé à Simon (étape 9), et le dimanche après le bilan (étape 10) : ranger les nouveaux éléments dessinés du jour et noter les utilisations, puis commit à part. Mode d'emploi : DESSINS.md, « Ranger ». 15 minutes au plus ; ça ne retarde jamais rien. On ne pousse jamais une banque qui ne passe pas `python3 moteur/banque.py verifie` : en cas d'échec, `git checkout -- moteur/banque.py moteur/banque.json` et une ligne dans JOURNAL.md.
