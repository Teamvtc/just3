# Musiques des vidéos

Pistes faites par Simon avec Suno (10/12/2026), 100 bpm, 4/4, pour une vidéo de 27,6 s.
Le moteur (`moteur/reel.py --musique FICHIER`) les cale tout seul sur les temps et les changements de scène, normalise à −14 LUFS et termine par un fondu 0,2 s avant la fin.

- `essai-1.mp3` : premier essai (décalage retenu +0,21 s, calage sûr : ses changements de partie tombent sur les changements de scène) 
- `essai-2.mp3` : deuxième essai (décalage retenu +0,32 s, calage moins sûr : son vrai changement de partie arrive vers 18,3 s, 1,5 s après le début de l'info 3) — choisie par Simon le 10/12 après-midi ; depuis, en test contre l'essai 3 (TESTS.md).
- `essai-3.mp3` : « Morning Light », troisième essai fait avec le prompt v2 (ré majeur, accords plus riches). Décalage retenu −0,59 s (on saute la petite intro : la vidéo démarre pile sur le premier temps) ; le grand changement de partie tombe sur le début de l'info 2. **Musique de départ choisie par Simon le 10/12 au soir** (défaut du moteur), en test contre l'essai 2 (TESTS.md).

Droits : une piste faite avec le plan gratuit de Suno appartient à Suno et reste limitée à un usage non commercial. La musique signature définitive doit être faite pendant un abonnement payant.
Ne jamais supprimer ces fichiers.
- `fresh-start.mp3` : « A Fresh Start » (10/12 au soir). Simon l'a envoyé trois fois, sous les noms GUITARE_1, LOFI et PIANO minimaliste : c'est le même fichier. À 99,5 bpm, remis à 100 par le moteur. Calage −0,39 s (fixé dans `calages.json`) : son changement de partie tombe sur le début du Smile.
- `guitare-2.mp3` : « Sunny Morning Pick » (envoyé comme GUITARE_2). À 96 bpm, accéléré de 4,2 % par le moteur (la hauteur des notes ne change pas). Calage +0,17 s. Beaucoup de basses.
- `rap-chill-1.mp3` : « Morning Fingerpicks » (envoyé comme RAP_CHILL). À 97 bpm, accéléré de 3 %. Calage −0,72 s. Assez chargé en basses.

`calages.json` : décalage retenu pour chaque morceau, décidé une fois pour toutes (le moteur le lit avant de calculer quoi que ce soit). Le moteur remet aussi tout morceau entre 92 et 108 bpm à 100 bpm.

