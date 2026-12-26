# Base de commandes — à lire avant de créer un jeu

Ce dossier sert de départ à de nouveaux jeux pour navigateur (téléphone en paysage, ordinateur, manette).
Les jeux doivent garder **les mêmes commandes, le même HUD, les mêmes écrans et la même façon de fonctionner**.
Le contenu est neutre exprès : formes et textes sont à remplacer.

## Pour Claude : comment t'en servir

1. Copie le dossier et travaille sur la copie. Ne modifie jamais l'original.
2. Choisis le point de départ :
   - **Jeu 2D vu de dessus** (zones, PNJ, objets) : pars de `index.html` et modifie surtout `contenu.js`.
   - **Autre genre** (3D, plateforme, course, puzzle…) : pars de `modele-vide.html` et remplace `avancer(dt)` et `dessiner()`.
3. Réutilise les fichiers tels quels. Ne recode pas les commandes et ne redessine pas les boutons.
4. N'ouvre pas `polices.css` : ce sont des polices encodées, longues à lire et sans intérêt.
5. Le jeu a plusieurs fichiers. Pour le publier, garde-les ensemble, avec `musique.mp3`.
6. Teste avec un serveur local (`python3 -m http.server`) : ouvert en double-clic, le jeu marche mais sans musique.

| Fichier | Rôle | À modifier ? |
|---|---|---|
| `contenu.js` | dessins, objets, recettes, zones, PNJ, étapes du tutoriel, textes des écrans, réglages | **oui** |
| `modele-vide.html` | commandes + HUD + écrans + pause, sans moteur | **oui**, pour un autre genre |
| `jeu.js` | règles du jeu 2D (déplacement, saut, dialogue, craft, tutoriel) | si besoin |
| `style.css` | tout le style visuel | rarement |
| `index.html` | structure, avec les boutons en SVG | non |
| `commandes.js` | joystick, boutons, cases, regard, clavier, manette | non |
| `terminal.js` | gabarit des écrans terminal | non |
| `musique.js` | lecture en boucle, coupée en pause | non |
| `dessins/` | SVG d'origine du joystick, des boutons et des cases | non |

## Commandes

| Action | Téléphone | Clavier et souris | Manette |
|---|---|---|---|
| Bouger | joystick, actif sur les 45 % gauches de l'écran | flèches ou WASD | stick gauche |
| Courir | stick poussé à fond (plus de 92 %) ou A tenu | J tenu en bougeant | stick à fond ou A tenu |
| Regarder | glisser à droite de l'écran | glisser à la souris, à droite | stick droit |
| **A** (bleu) | courir, parler, valider, sélectionner | J | bouton 0 |
| **B** (vert) | agir ou ramasser, sinon sauter ; crafter | K | bouton 1 |
| **Rouge** | pause, ou fermer le menu d'objet | L ou Échap | bouton 2 |
| Cases 1 à 4 | toucher | touches 1 à 4 | L1 / R1 |
| Interagir | tap court à droite (moins de 250 ms et 12 px) | clic court à droite | — |

### Règles à respecter

- **Courir ne déclenche jamais un dialogue.** Il faut s'arrêter, puis appuyer sur A. Un A qui a servi à parler ou à valider doit être relâché avant de faire courir.
- B agit sur ce qui est proche ; s'il n'y a rien, il saute.
- Ouvrir une case pleine affiche les images A et B au-dessus, sans cadre, avec le texte dessous (« sélectionner », « crafter »).
- L'objet sélectionné se voit dans la main du joueur, sans pastille A sur la case.
- Craft : B sur un objet, choisir l'autre, B à nouveau.
- Cases pleines : ramasser échange avec la case choisie.
- Le joystick et le regard marchent en même temps.

### Dans le code

```js
Commandes.lire()                 // une fois par image, avant tout le reste
Commandes.x, Commandes.y         // direction, de -1 à 1
Commandes.pousse                 // stick poussé à fond
Commandes.tenu('A')              // 'A', 'B' ou 'rouge' maintenu
Commandes.quand('A', fn)         // à chaque appui ; aussi 'B', 'rouge', 'tap', 'case'
Commandes.regardX, .regardY      // regard depuis l'image d'avant, en radians
Commandes.caseActive             // 1 à 4 ; Commandes.choisir(n) pour changer
Commandes.mode                   // 'tactile', 'clavier' ou 'manette', pour adapter les textes
```

`commandes.js` a besoin des éléments `#jeu`, `#joystick`, `#joystick-stick`, `#btnA`, `#btnB`, `#btnR` et `.case`, déjà présents dans les deux pages.

## Style

- **Disposition** : joystick à gauche, 4 cases en bas au centre ; A à gauche, rouge en haut à droite, B en bas à droite. Sur écran étroit, les cases passent au-dessus.
- **Boutons** : toujours les SVG fournis, légèrement transparents. Ils s'enfoncent de 5 px sur leur socle.
- **Fond** : sombre, `#292927` avec grille `#353532`, `#070707` pour les écrans. Dégradé noir en haut pour que le texte reste lisible.
- **HUD** : police Menlo (DejaVu Sans Mono intégrée en secours), majuscules par le CSS et textes en minuscules dans le code, interlettrage .06em, couleur `#e2e2dc`. Ni cadre, ni fond, ni clic possible.
  - En haut à gauche : étiquette 15 px à 55 % d'opacité, puis info 21 px.
  - En haut à droite : grande valeur 40 px, puis ligne 15 px à 55 %.
- **Écrans (titre, pause, transition, fin)** : faux terminal, fond `#070707`, Ubuntu Mono, texte collé en bas à gauche.
  - Les lignes s'écrivent une à une, à un rythme irrégulier, puis curseur bloc qui clignote (1,06 s).
  - Texte `#b9b9b4`, `[  OK  ]` en `#7fa37a`, lignes secondaires `#5d5d59`, erreurs `#b0605a`, important `#e6e6e1`.
  - Taille du texte `clamp(16px, 2vw, 25px)`. **Les choix sont 1,6 fois plus grands**, pour le confort.
- **Objets** : en blanc.
- **Fondu noir** de 0,6 s à chaque changement de zone ou d'écran.
- **Portrait sur téléphone** : un écran terminal demande de tourner l'appareil.
- **Pause automatique** quand on quitte l'onglet ou qu'on perd le pointer lock. La musique se coupe, puis reprend.

## Tutoriel intégré (`index.html`)

Une seule consigne courte à la fois, avec l'image du bouton. La commande utile brille, celles pas encore apprises sont estompées et une flèche montre la cible. Les étapes sont dans `ETAPES` (`contenu.js`). Pour l'enlever : `AVEC_TUTORIEL = false`.
Si tu changes les zones, adapte aussi les étapes : elles utilisent la position de la barre, des portes et `OBJET_TUTO`.

## Avant de livrer

- Tester au doigt en paysage (environ 844 × 390) et au clavier.
- Vérifier : bouger, courir, parler à l'arrêt seulement, sauter, ramasser, sélectionner, crafter, pause puis reprise.
- Écrire les textes en français simple, avec une espace fine insécable avant : ; ! ? et à l'intérieur des guillemets « ».

## Exemple de demande

> Lis `LISEZMOI.md`, puis crée un jeu de [genre] avec cette base. Garde les mêmes commandes et le même style. Le but du jeu : […]. Mes dessins : […].
