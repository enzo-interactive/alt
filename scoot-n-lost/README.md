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

- `index.html?tilt=54` : inclinaison du sol en degrés (0 = vue du dessus comme en 2D, 60 = très couché). Défaut : 48.
- `index.html?pers=1400` : force de la perspective (plus petit = plus fort, plus grand = plus plat). Défaut : 1700.
- Exemple : `index.html?tilt=36&pers=2600` (vue plus douce).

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

## Contrôles et collisions (2D et 3D)

- Arbres, sapins, rochers, buissons, tente et maison sont solides (ellipses au sol, aux pieds du décor). Le « n » glisse le long au lieu de se bloquer.
- Clic / toucher : le « n » contourne tout seul le décor qui barre le chemin. Une cible placée dans un décor est ramenée juste à côté.
- Si le chemin est vraiment bloqué, le « n » s’arrête au bout d’une demi-seconde.
- Démarrage et arrêt progressifs (plus agréable au clavier).
- 3D : la caméra anticipe un peu le mouvement ; un arbre qui passe devant le « n » devient translucide.
- `tools/patch_collisions.py` : a déjà été appliqué à `2d/index.html` (ne pas relancer).

## Style terminal (menus, boutons, HUD)

- Écrans titre, aide, game over, fins et « tourne ton téléphone » : faux terminal (fond #070707, Ubuntu Mono), lignes écrites une à une, invite avec curseur bloc.
- Bouton d’action (VT323, étiquette [E] / [F]) : placé au-dessus de la radio, de la tente, du fusil ou de la maison ; hors champ, il reste en bas au centre. Anti double-clic de 400 ms.
- Mobile : joystick en bas à gauche (le toucher d’écran pour aller quelque part marche toujours).
- Fondu noir de 0,6 s entre les écrans.
- Polices chargées depuis jsDelivr (@fontsource) ; hors ligne, le navigateur utilise une police mono de secours.
- Pas fait : « glisser pour regarder » et bouton pause (le jeu n’a pas de caméra libre ni de pause) ; le son reste cliquable en haut à gauche.
- `tools/patch_terminal.py` : déjà appliqué à `2d/index.html` (ne pas relancer).

## Version 3

- **Une seule grande carte** : plus de changement d’écran ni de fondu. Les écrans voisins sont affichés autour du joueur et la caméra suit sans coupure (fait dans `tools/build3d.py`, la version `2d/` garde ses écrans séparés).
- **Joystick seul** sur mobile : toucher l’écran ne déplace plus le « n » (la souris peut encore cliquer sur ordinateur). Inventaire à droite.
- Boutons d’action en **[A]** (le bouton [F] de la radio reste [F]). Au clavier, la touche E fonctionne toujours (A sert à aller à gauche).
- Lettre **g** posée sur le sol.
- Maison : la salle s’ouvre à plat sans déformation, et la maison ne devient plus translucide pendant qu’on y entre.
- Stabilité : décors en cache (plus de reconstruction à chaque écran), translucidité sans clignotement, faces cachées masquées.
- Graphismes : vignette, grain léger, halo au sol sous les arbres et rochers. Perspective plus douce (48°, 1700).

## Version 4 : base-commandes intégrée

Les commandes viennent de `base-commandes.zip` (copie dans `tools/base-commandes/`, utilisée par `tools/build3d.py`).

| Action | Téléphone | Clavier | Manette |
|---|---|---|---|
| Bouger | joystick (45 % gauches de l’écran) | flèches / WASD | stick gauche |
| Courir | stick à fond, ou A tenu | J tenu | stick à fond / A |
| Regarder | glisser à droite : change l’angle de vue | — | stick droit |
| A (bleu) | tenu : courir ; appui : parler à un PNJ, valider un dialogue | J | bouton 0 |
| B (vert) | agir, ramasser, entrer, radio | K (ou E) | bouton 1 |
| Rouge | pause | L / Échap | bouton 2 |

- Courir ne déclenche jamais un dialogue : un A qui a servi à valider doit être relâché avant de courir.
- Pause automatique quand on quitte l’onglet.
- Le déplacement au toucher/clic est supprimé : seul le joystick (ou le clavier) déplace le « n ».
- Les boutons d’action au-dessus des objets affichent [B].
- Pas intégré : les 4 cases (le jeu garde ses 2 emplacements d’inventaire, à droite, et le bouton Fabriquer).

- Parler à un PNJ : le dialogue ne démarre plus tout seul. Un bouton [A] PARLER apparaît au-dessus des lettres, on appuie sur A.

- Les boutons d’action au-dessus des objets reprennent le dessin du bouton A (parler) ou B (agir). Le réglage du son est dans le menu pause (et touche M) ; plus rien en haut à gauche.

- Fins : plus de « page X ». Compteur de points en grand (seul : 272, en groupe : 722), puis « retour au menu système ». Un toucher passe l’animation.

- Inventaire : les 4 cases du kit base-commandes (touches 1 à 4, toucher une case). Case pleine : menu A (utiliser / mettre en main) et B (fabriquer). Réglage du son retiré du menu pause. Polices Ubuntu Mono et VT323 intégrées au fichier.

- v10 stabilité GPU : plus de will-change sur le monde, sprites et personnage décollés du sol de 4 px, calques posés au sol espacés de plus de 1 px (fin des découpes de polygones et du z-fighting sur la maison et la mer).

- Insultes censurées (%*=?). Vomi de la cigarette : vert clair jaune (jet et taches). Icônes des cases : proportions préservées.

- v11 bulles : textures du kit (petite pour les textes très courts, large sinon), texte découpé en pages, petit A en bas à gauche pour continuer.
- v12 mobile : commandes plus petites, perspective plus douce (40°), plus de dégradés en bandes (grain de dithering), texte non agrandi par le navigateur.

- Fin : après le compteur de points, la phrase « Aller à la page 34 » s’affiche.

- v13 : fond sonore = tourterelle (boucle sans coupure), plus de musique de menu, écran d’aide supprimé, mobile = même rendu que PC (perspective 48°).

v14 : plein écran auto au 1er toucher (Android ; iPhone = « Sur l'écran d'accueil »), raccords de route/mer recouverts de 2 px, route en miroir une zone sur deux (plus de saut de lignes).

v15 : will-change/fond du monde retirés ; liens de diagnostic ?t=1 (sans grain/vignette), ?t=2 (sans backface/levée des sprites), ?t=3 (sans inclinaison 3D).
