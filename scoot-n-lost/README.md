# scoot n Lost — version 3D

Même jeu que la version 2D (histoire, fins, sons, tactile), mais avec une **vraie perspective** :
le sol est incliné et tous les sprites 2D (le « n », les lettres, les arbres, la voiture…) se tiennent **debout** dessus,
comme dans Paper Mario. Les animations restent les animations 2D d’origine.

Ouvre `index.html` dans un navigateur (ou publie le dossier sur GitHub Pages).

## Contenu

- `index.html` : le jeu 3D (généré, un seul fichier).
- `2d/index.html` : la version 2D, source du portage.
- `tools/build3d.py` : applique le portage 3D sur `2d/index.html` et écrit `index.html`.
- `tools/3d.css`, `tools/cam.js` : le CSS 3D et la caméra.
- `assets/` : textures SVG et sons extraits (référence).

## Réglages (dans l’adresse)

- `index.html?tilt=44` : inclinaison du sol en degrés (0 = vue du dessus comme en 2D, 60 = très couché).
- `index.html?pers=1900` : force de la perspective (plus petit = plus fort, plus grand = plus plat).
- Exemple : `index.html?tilt=36&pers=2600`.

## Comment ça marche

- Le monde est un plan CSS incliné (`rotateX`) sous une caméra en perspective, qui suit le « n ».
- Chaque sprite est « debout » : il pivote autour de ses pieds, à l’inverse de l’inclinaison du sol (propriété CSS `rotate`).
- Le navigateur trie la profondeur tout seul : un arbre plus proche de l’écran passe devant le « n ».
- Ce qui flotte autour du « n » (« ! », fusil, flash, fumée, radio qui lévite) vit dans un plan vertical qui passe par ses pieds (`#hp`).
- Les morceaux et les gouttes de sang montent vraiment en hauteur ; les taches restent à plat sur le sol.
- Les bulles de dialogue sont dessinées à l’écran, accrochées à la position projetée du personnage.
- Un toucher/clic est converti en point du sol par la projection inverse (`unproject`).
- La salle de la maison revient à plat (inclinaison 0) pour rester lisible et cliquable.

## Mettre à jour le jeu

1. Modifie `2d/index.html` (le jeu 2D).
2. Lance `python3 tools/build3d.py` : `index.html` est régénéré en 3D.
3. Si le script s’arrête avec une erreur, c’est qu’un morceau de code qu’il retrouve par son texte a changé :
   le message donne le début du texte à adapter dans `tools/build3d.py`.

## À savoir

- Testé sur Chrome (ordinateur et émulation mobile). Pas encore testé sur de vrais téléphones, surtout Safari.
- Sur un téléphone lent, essaie `?tilt=30&pers=3000` ou reviens à la version 2D.
- Correction incluse : dans la salle, la zone cliquable des objets suit maintenant le vrai dessin (avant, elle était décalée en bas à droite).

Fins : page 33 (s’échapper avec les autres), page 35 (s’échapper seul).
Palette : brun `#29131a`, crème `#ebe7da` (+ bleu des écrans titre/game over et rouge du sang).
