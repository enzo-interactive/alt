# ēracom — carte 3D (bêta)

Petite carte 3D à la première personne de l’ēracom (Lausanne) et de son parc, jouable dans le navigateur. Rendu style PS2 : basse résolution, couleurs compressées en blocs, bavure de couleur et lignes entrelacées comme sur une télé branchée en composite, sommets qui tremblent, ambiance de nuit dans le brouillard. Presque toutes les surfaces utilisent des photos (béton, mur, fenêtres, volets, métal, graffitis, cailloux, herbe, tram…).

## Lancer le jeu

Le jeu charge ses images et son son depuis le dossier `assets/`. Il faut donc l’ouvrir via un petit serveur local, pas en double-cliquant sur `index.html`.

```bash
cd eracom-beta
python3 -m http.server 8000
```

Puis ouvrir http://localhost:8000 dans le navigateur.

### En ligne avec GitHub Pages

1. Pousser le dossier sur un dépôt GitHub.
2. *Settings → Pages → Deploy from a branch*, choisir `main` et le dossier `/ (root)`.
3. Le jeu est disponible à l’adresse donnée par GitHub après une minute environ.

Three.js est chargé depuis un CDN (jsDelivr), une connexion internet est donc nécessaire.

## Commandes

| Action | Ordinateur | Mobile |
|---|---|---|
| Se déplacer | Z Q S D / W A S D | joystick à gauche |
| Courir | Maj | pousser le joystick à fond |
| Regarder | souris | glisser à droite de l’écran |
| Sauter | Espace | bouton « Saut » |
| Main (attraper) | E ou clic | petit tap sur la droite de l’écran |
| Revenir au départ | R | — |
| Pause | Échap | bouton « II » |

Sur téléphone, le jeu se joue en mode paysage.

## Écrans bleus

Les écrans de chargement, de départ, de pause et d’erreur utilisent un style « écran bleu » façon DOS. Pour en afficher un depuis le code :

```js
blueScreen('TITRE', 'ligne d’indication');                // aligné à gauche
blueScreen('TITRE', 'ligne d’indication', { centre: true }); // centré
```

Le titre est préfixé automatiquement par `C:\>` et suivi d’un curseur clignotant.

## Structure

```
eracom-beta/
├── index.html        le jeu (JavaScript + Three.js, un seul fichier)
├── assets/
│   ├── sub*.jpg/mp3  flashs (images + sons)
│   ├── main.webp     main du joueur
│   ├── logo.webp     logo sur l’auvent
│   ├── affiche*.webp affiches des panneaux
│   ├── tram_*.webp   faces du tram
│   └── …             textures photo : béton, mur, fenêtre, volet, métal, graffitis, cailloux, herbe, arbres, banc, poubelle, scooters, vélo, statue
└── README.md
```

## Technique

- JavaScript (modules ES) et Three.js 0.160 pour la 3D
- GLSL pour l’effet de compression, le tremblement des sommets et les arbres toujours droits
- Flashs : une image et un son de 1 à 2 s, le premier après environ 1 min de jeu, puis à un rythme irrégulier (parfois 2 ou 3 à la suite, parfois une longue pause)
- 30 images par seconde, ombres calculées une seule fois, objets fixes fusionnés : le jeu consomme peu d’énergie

## Bêta

Seule la version PS2 est gardée. L’activité en cours affiche « Rien pour le moment » en attendant le début du jeu (interactions, objectifs).
