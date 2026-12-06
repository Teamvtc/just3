# JUST 3 : procédure de l'édition du matin (compte Actu)

Cette procédure est suivie chaque matin par la tâche planifiée, sans intervention de Simon.
Début vers 6 h 52 (heure de Paris), **publication programmée à 8 h 00**.

Règles qui priment sur tout le reste :
- Ne jamais supprimer un fichier existant du dépôt ni d'ailleurs. On ajoute, on ne détruit pas.
- Ne jamais publier une info dont un fait reste douteux. Mieux vaut remplacer l'info, ou ne rien publier et prévenir Simon.
- Ne jamais modifier le design (moteur/just3.py) pendant une édition : il a été validé par Simon.
- Ne jamais utiliser « Publier maintenant » avant 8 h. Seule exception, plus bas : si tout est prêt après 8 h.

## 0. Mise en route

1. Le dépôt doit être dans `/home/claude/just3`. S'il n'y est pas : outil `add_repo` (owner `teamvtc`, repo `just3`, access `push`), puis le clone qu'il indique. Ensuite `git -C /home/claude/just3 pull`.
2. Date et heure de Paris : `TZ=Europe/Paris date '+%F %H:%M'`. `DATE` = la date du jour au format AAAA-MM-JJ.
3. Le dossier de l'édition est `editions/DATE/`. Lire les éditions des 7 derniers jours (`editions/*/actu.json`) : elles servent aux règles de répétition.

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

Archiver le classement complet, avec les notes, dans `editions/DATE/classement.json`. Il sert à ajuster les poids plus tard.

## 3. Rédaction

Pour chaque info, remplir :
- `rub` : `FRANCE`, `MONDE` ou `LE SMILE` (exactement).
- `word` : le **mot géant**, un seul mot, sans point. Viser 8 lettres ou moins, 12 au maximum. On garde le nom propre quand c'est lui l'info (Sarkozy, Buffett…), y compris pour une décision de justice.
- `s` : la **phrase**, 115 signes au plus. Factuelle, au présent ou au passé composé, sans adjectif de jugement.
- `d` : le **détail**, 240 signes au plus. Contexte, chiffre clé, prochaine étape. Viser des longueurs proches pour les 3 infos : un texte très court laisse du vide sur la slide. Viser aussi 280 signes au plus pour la phrase et le détail réunis : au-delà, le texte rétrécit sur TikTok pour tenir.
- `src` : 2 ou 3 noms de médias séparés par des virgules (par exemple « Le Monde, Reuters »).
- `ic` : l'icône (étape 4).

Règles :
- **Dates et chiffres** : publiés seulement si deux sources concordent. Si elles divergent, vérifier d'autres sources, la source officielle d'abord (ministère, organisme, organisateur). Si le doute reste, écrire la phrase sans le chiffre.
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
     {"rub": "FRANCE", "word": "…", "ic": "…", "s": "…", "d": "…", "src": "…, …"},
     {"rub": "MONDE", "word": "…", "ic": "…", "s": "…", "d": "…", "src": "…, …"},
     {"rub": "LE SMILE", "word": "…", "ic": "…", "s": "…", "d": "…", "src": "…, …"}]}
   ```
2. Lancer `python3 moteur/rendre.py editions/DATE/actu.json`. Il crée `actu-instagram-1..5.jpg`, `actu-tiktok-1..5.jpg` et `actu-controle.json`.
3. Si le code de sortie n'est pas 0, lire `actu-controle.json`, corriger le texte (en général : raccourcir), relancer.
4. Regarder soi-même les 10 images (outil Read) avant de passer à la relecture.

## 6. Relecture : 2 relecteurs indépendants

Lancer **en parallèle deux sous-agents** (outil Agent), qui ne voient pas le raisonnement de la rédaction :

- **Relecteur faits**. Il reçoit le JSON et la liste des sources. Il revérifie lui-même, par de nouvelles recherches, chaque nom, date, chiffre et fait de chaque phrase et de chaque détail. Il contrôle aussi la présence de 2 sources dont une indépendante, la neutralité, et les filtres de l'étape 2. Il répond `OK` ou `BLOQUANT`, avec les raisons et les corrections.
- **Relecteur forme**. Il reçoit les chemins des 10 images. Il cherche : texte coupé ou qui se chevauche, lisibilité, icône qui ne colle pas, faute d'orthographe ou de typographie, ton. Il répond `OK` ou `BLOQUANT`, avec les raisons.

Ensuite :
- Faire **une seule passe de correction**, relancer le rendu, et vérifier soi-même la correction.
- Si un problème de **fait** reste douteux après correction : remplacer l'info par le sujet suivant du classement, puis faire revérifier cette seule info par un relecteur faits.
- **Limite : 7 h 50.** Si l'édition n'est pas propre à cette heure, ne rien publier. Prévenir Simon (étape 9) en expliquant ce qui bloque.

## 7. Publication

1. Commit puis push des fichiers de `editions/DATE/` : `git add editions/DATE && git commit -m "Édition du DATE" && git -c push.negotiate=true push`.
2. Attendre le déploiement de GitHub Pages : `gh api repos/teamvtc/just3/actions/runs --jq '.workflow_runs[0] | [.status, .conclusion, .created_at] | @tsv'` doit afficher `completed success`, avec une heure postérieure au push. Compter 1 à 2 minutes.
3. Adresse publique des images : `https://teamvtc.github.io/just3/editions/DATE/actu-instagram-K.jpg` et `…/actu-tiktok-K.jpg` (K de 1 à 5).
4. Buffer (connecteur) : `get_account` donne l'organisation ; `list_channels` donne les comptes. Instagram `just3.actu` (service instagram) et TikTok `just3.actu` (service tiktok).
5. Heure de publication : `DATE` à 08:00 heure de Paris, avec le bon décalage (`+01:00` en hiver, `+02:00` en été). Le calculer avec `python3 -c "from zoneinfo import ZoneInfo; import datetime as d; print(d.datetime.fromisoformat('DATE 08:00').replace(tzinfo=ZoneInfo('Europe/Paris')).isoformat())"`.
6. **Instagram** : `create_post` avec `schedulingType: automatic`, `mode: customScheduled`, `dueAt` (8 h), `metadata.instagram: {type: post, shouldShareToFeed: true, isAiGenerated: true}`. L'étiquette « Infos sur l'IA » de Meta fait office de mention IA. Joindre les 5 images Instagram dans l'ordre, chacune avec un `altText` qui reprend la rubrique, le mot et la phrase.
7. **TikTok** : `create_post` avec les 5 images TikTok, `schedulingType: automatic`, `mode: customScheduled`, `dueAt` (8 h), `metadata.tiktok.title` : « Les 3 infos du JOUR J MOIS » (90 signes au plus).
8. S'il est déjà plus de 8 h quand tout est prêt (et avant 9 h) : `mode: shareNow`. Après 9 h, ne pas publier et prévenir Simon.
9. Vérifier avec `get_post` que les deux publications sont bien programmées (statut et `dueAt`).

**Légende Instagram** (modèle) :
```
Les 3 infos du lundi 7 décembre. Pas plus.

🇫🇷 <phrase de l'info France>
🌍 <phrase de l'info Monde>
😊 <phrase de l'info Le smile>

Sources : <toutes les sources, sans doublon>

#actu #info #actualité
```

**Légende TikTok** (modèle, la mention IA est obligatoire ici) :
```
Les 3 infos du lundi 7 décembre. Pas plus. 🇫🇷 <phrase 1> 🌍 <phrase 2> 😊 <phrase 3> Sources : <sources>. Réalisé avec l'aide de l'IA. #actu #info #actualité
```

Ne jamais mettre de mention IA sur les slides : c'est la décision de Simon.

## 8. Archivage

Commit puis push de `editions/DATE/classement.json` et de tout fichier ajouté depuis. Ne rien supprimer.

## 9. Résumé à Simon

Simon veut tout voir au même endroit : le message ET le carrousel. Il peut demander des changements en répondant, jusqu'à 7 h 55 (modifier alors la publication avec `edit_post`, ou la remplacer).

1. Envoyer les 5 slides Instagram (`actu-instagram-1.jpg` à `-5.jpg`) avec l'outil SendUserFile, dans l'ordre, en un seul envoi. TikTok reprend le même contenu en 9:16 : ne pas l'envoyer, sauf s'il le demande.
2. Envoyer un message court (outil SendUserMessage, et notification si disponible) :
   - la légende Instagram telle qu'elle est dans Buffer, en bloc de texte ;
   - l'heure de publication programmée ;
   - les verdicts des 2 relecteurs et ce qui a été corrigé ;
   - à signaler s'il y en a : actualité d'Anthropic, icône générique faute de mieux (avec une proposition), info remplacée, doute restant, publication annulée.
3. Si Simon répond dans la conversation :
   - **changement sur l'édition du jour** : le faire, refaire le rendu et ses contrôles automatiques, pousser, attendre le déploiement de Pages, puis `edit_post` sur les deux publications (Instagram et TikTok). Renvoyer ensuite les slides modifiées. Pas de nouveau tour de relecteurs pour un petit changement, sauf s'il touche un fait. Après 8 h, c'est publié : lui dire honnêtement ce qui est encore modifiable.
   - **règle valable pour la suite** (« plus jamais… », « à partir de maintenant… ») : l'ajouter aux « Règles de Simon » de l'étape 2 ou à l'étape concernée, commit, push, et le lui confirmer en une ligne. Chaque matin démarre dans une nouvelle conversation sans souvenir des précédentes : ce fichier est la seule mémoire de l'édition.
