# Ce que ce dépôt fournit au site just3.fr

Le site est fabriqué par le dépôt `teamvtc/just3-site`, chaque matin après 8 h. Ce fichier dit ce qu'il trouve ici.

Pour chaque édition, dans `editions/AAAA-MM-JJ/` (aussi à l'adresse `https://teamvtc.github.io/just3/editions/AAAA-MM-JJ/`) :

| Fichier | Contenu |
|---|---|
| `actu.json` | les 3 infos, dans l'ordre France, Monde, Le smile (format inchangé) |
| `liens.json` | « Pour creuser » (arrive parfois un peu après 8 h) |
| `actu-instagram-1.jpg` à `-5.jpg` | les slides publiées, **dessins compris** depuis le 16/12 (mêmes noms qu'avant) |
| `dessin-1.jpg` à `dessin-3.jpg` | **nouveau, à partir du 16/12** : le dessin de chaque info, 1620 × 432 (rapport 15/4), dans l'ordre des infos |
| `dessin-K.svg`, `dessins.py` | sources des dessins ; préférer les `.jpg` (les polices ne suivent pas dans un SVG affiché en image) |

Règles d'affichage :
- le dessin de l'info K va en haut de sa carte, sur toute la largeur, **sans texte ajouté dessus** autre que l'étiquette de rubrique (coin haut gauche laissé vide pour elle) ;
- décoratif : `alt=""` ;
- éditions d'avant le 16/12 : pas de `dessin-K.jpg`, le site garde son affichage actuel. **Un fichier absent ne doit jamais casser la page** ;
- en cas de changement d'info après coup, une version `-v2` des slides peut exister pour Buffer ; les noms sans suffixe sont toujours à jour.

Jeu d'essai : `essais/dessins/exemple-site/` (les 3 dessins de l'édition du 15/12).
