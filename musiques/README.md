# Musiques des vidéos

Pistes faites par Simon avec Suno (10/12/2026), 100 bpm, 4/4, pour une vidéo de 27,6 s.
Le moteur (`moteur/reel.py --musique FICHIER`) les cale tout seul sur les temps et les changements de scène, normalise à −14 LUFS et termine par un fondu 0,2 s avant la fin.

- `essai-1.mp3` : premier essai (décalage retenu +0,21 s, calage sûr : ses changements de partie tombent sur les changements de scène) 
- `essai-2.mp3` : deuxième essai (décalage retenu +0,32 s, calage moins sûr : son vrai changement de partie arrive vers 18,3 s, 1,5 s après le début de l'info 3) — choisie par Simon le 10/12 après-midi ; hors test depuis, sert de remplaçant si un morceau est retiré du test (TESTS.md).
- `essai-3.mp3` : « Morning Light », troisième essai fait avec le prompt v2 (ré majeur, accords plus riches). Décalage retenu −0,59 s (on saute la petite intro : la vidéo démarre pile sur le premier temps) ; le grand changement de partie tombe sur le début de l'info 2. **Musique de départ choisie par Simon le 10/12 au soir** (défaut du moteur), en test avec les 4 autres morceaux (TESTS.md).

Droits : une piste faite avec le plan gratuit de Suno appartient à Suno et reste limitée à un usage non commercial. La musique signature définitive doit être faite pendant un abonnement payant.
Ne jamais supprimer ces fichiers.
- `a-fresh-start.mp3` : « A Fresh Start ». 99,5 bpm, remis à 100. Calage −0,39 s.
- `morning-fingerpicks.mp3` : « Morning Fingerpicks » (d'abord reçu sous le nom RAP_CHILL). 97 bpm, accéléré de 3 %. Calage −0,72 s.
- `sunny-morning-pick.mp3` : « Sunny Morning Pick ». 96 bpm, accéléré de 4,2 %. Calage −0,13 s. Écarté par Simon le 10/12 (hors test).
- `sunny-morning-pick-2.mp3` : « Sunny Morning Pick 2 » (d'abord reçu sous le nom GUITARE_2). 96 bpm, accéléré de 4,2 %. Calage +0,17 s.
- `sunny-cafe-groove.mp3` : « Sunny Café Groove ». 95 bpm, accéléré de 5,3 %. Calage −0,15 s.
- `essai-3.mp3` est « Morning Light ».

5 morceaux (Morning Light, A Fresh Start, Morning Fingerpicks, Sunny Morning Pick 2, Sunny Café Groove) sont en test en rotation du 11/12/2026 au 09/01/2027 (TESTS.md).

`calages.json` : décalage retenu pour chaque morceau, décidé une fois pour toutes (le moteur le lit avant de calculer quoi que ce soit). Le moteur remet aussi tout morceau entre 92 et 108 bpm à 100 bpm, sans changer la hauteur des notes. Pour les prochains morceaux : écrire « 100 BPM » dans le prompt Suno (plus le morceau en est loin, plus il faut l'étirer).
