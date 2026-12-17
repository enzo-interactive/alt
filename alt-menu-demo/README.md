# ALT — menu demo

Maquette mobile (paysage) du menu de redirection **Atrotech / machine A72-RR**.

- **Accueil** : logo en fondu, clic pour entrer.
- **Menu** : 9 symboles sur une sphère, effet dock, à faire glisser au doigt.
- **Sélection** : touche le symbole du centre. Le `∫` mène à *scoot-n-lost* (chargement de 5 s), les autres affichent « non disponible ».

## Structure
```
index.html
css/style.css
js/main.js          ← liens dans LINKS (en haut du carrousel)
assets/img/         ← symboles 1 à 9 (.webp) + logo.svg
assets/snd/         ← intro, select, tick, load (.mp3)
```

## Mise en ligne (GitHub Pages)
Pousse le dossier dans le repo, puis *Settings → Pages → Deploy from branch*.

Pour ajouter un lien : `const LINKS = { 1: '…', 2: '…' };` dans `js/main.js`.
