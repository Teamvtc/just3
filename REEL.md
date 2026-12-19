# JUST 3 : la vidéo du jour (Reel), prototype

> **Depuis le 17/12/2026, cette vidéo résumé n'est plus publiée.** Elle est remplacée par les 3 vidéos « une seule info » du soir (VIDEOS.md) et ne sert plus que de secours, en particulier sur TikTok quand le carrousel de 8 h échoue (PROCEDURE.md, étape 9 quater).

État au 10 décembre 2026 (soir) : **publié tous les jours à partir du 11/12 (Instagram et TikTok).** Réglages : `--accent les2 --effet surligne --musique musiques/essai-3.mp3 --son aucun --aligne gauche` (musique par défaut ; en test en rotation avec 4 autres morceaux, voir TESTS.md) (voir PROCEDURE.md, étape 5). La musique fabriquée (`--son musique`) est abandonnée ; les ambiances `papier|bois|kalimba|piano` servent de repli ou de bruitages sous la musique. Ce qui suit décrit les versions précédentes.

Version 3 (10/12, après les retours de Simon et une relecture) :
- tout est calé sur 100 battements par minute ;
- chaque info dure 3 mesures (7,2 s), soit environ 1 s de lecture en plus ;
- au début de chaque info, la rubrique arrive en grand (icône et nom), puis se range en haut ;
- l'accent « icône seule » est écarté : l'icône montre le sujet de l'info, pas la rubrique ;
- la musique est fabriquée et calée sur l'image, à −14 LUFS avec une crête sous −1 dBTP, et réglée pour un haut-parleur de téléphone (attaque aiguë sur la grosse caisse, médiums renforcés) ;
- la fin s'éteint doucement.

## Le prototype

- Fabrication : `python3 moteur/reel.py editions/AAAA-MM-JJ/actu.json [sortie.mp4]`, environ 1 min de calcul.
- Format : 1080 × 1920, 30 images/s, H.264 et AAC. Entre 21 et 25 s selon la longueur des phrases (environ 3 Mo).
- Déroulé :
  - couverture (2,2 s) : logo, date et « 3 infos. Pas plus. » dès la première image, puis les 3 mots un par un ;
  - une scène par info, avec rubrique, mot géant, phrase écrite mot à mot, sources et barre de progression ;
  - fin (3 s) : « Bravo ! Tu es à jour », renvoi au carrousel, « Demain, 3 autres » et @compte.
- Durée d'une info : 0,7 s d'entrée, puis 4,3 mots par seconde, 0,2 s de plus par nombre et 0,4 s de marge.
- Contenu : seulement la phrase et les sources. Le détail reste dans le carrousel.
- Son : entièrement fabriqué, sans musique sous droits. Il comprend :
  - une nappe qui change d'accord à chaque scène ;
  - une note par mot sur la couverture (do, mi, sol) ;
  - un glissement sonore et un coup sourd à chaque info ;
  - un tic-tac discret pendant les infos ;
  - un arpège à la fin.
  Crête sous −2 dB.
- Zone utile : x de 68 à 900 px, y de 368 à 1460 px. Le bas est plus haut que sur TikTok, parce que la légende des Reels couvre davantage le bas de l'écran.
- Contrôle : `actu-reel-controle.jpg`, une planche de 8 images réparties sur toute la durée.

## Protocole proposé (à trancher avec Simon)

1. **Phase de test de 2 semaines, sur Actu seulement.** Un Reel par jour, en plus du carrousel, jamais à sa place.
2. **Heure** : à décider.
   - Option A : 12 h 30, deuxième rendez-vous de la journée, pour un public différent de celui de 8 h.
   - Option B : 8 h avec le carrousel.
   - Préférence de Claude : A. Les deux publications ne se concurrencent pas, et le Reel peut renvoyer au carrousel du matin.
3. **Fabrication** : nouvelle étape 5 bis de la procédure, après le rendu des slides. Le texte est le même que celui du carrousel, donc les faits sont déjà vérifiés par les 2 relecteurs. Le relecteur forme regarde en plus la planche de contrôle de la vidéo.
4. **Hébergement** : on ne met pas les vidéos dans le dépôt, sinon on dépasse 1 Go en quelques mois. À tester : une pièce jointe de « release » GitHub (adresse publique, hors du dépôt), puis `upload_asset` de Buffer, qui recopie la vidéo chez Buffer.
5. **Publication** : Instagram en Reel, avec l'étiquette « Infos sur l'IA ». La légende est courte, avec les mots-clés en tête et le renvoi au carrousel. TikTok garde le carrousel photo, et on testera la vidéo sur TikTok plus tard.
6. **Mesure** : le bilan du dimanche compare le Reel et le carrousel sur trois points :
   - les comptes touchés qui ne sont pas abonnés ;
   - les envois ;
   - les abonnés gagnés.
7. **Décision au bout de 2 semaines** : on garde le Reel s'il touche plus de non-abonnés que le carrousel sans en faire baisser les chiffres. Sinon on l'arrête, ou on change une seule chose et on teste 2 semaines de plus.

## Questions ouvertes

- Le son fabriqué suffit-il ? Une musique tendance ne peut pas être ajoutée automatiquement : Instagram ne le permet que depuis l'appli.
- Faut-il faire plus court (environ 15 s, avec seulement les mots et une phrase réduite) ?
- Faut-il mettre une voix off (voix de synthèse, à étiqueter comme IA) ?
