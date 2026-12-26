/* ===== GABARIT DES ÉCRANS TERMINAL ===== */
function creerTerminal(el) {
  const CLASSES = { '-': 'gris', '!': 'err', '*': 'fort' };
  const calme = matchMedia('(prefers-reduced-motion:reduce)').matches;
  let minuteur, reste = [], choix = [], sel = 0, fini = false, auTerme, auto;
  const ajouter = (html, classe, balise = 'div') => { const d = document.createElement(balise); if (classe) d.className = classe; d.append(...html); el.append(d); return d; };
  const span = (texte, classe) => { const s = document.createElement('span'); s.textContent = texte; if (classe) s.className = classe; return s; };
  const marquer = () => choix.forEach((c, i) => { if (c.el) { c.el.className = i === sel ? 'choisi' : ''; c.el.textContent = (i === sel ? '> ' : '  ') + c.texte(); } });
  function ecrire(l) {
    if (typeof l === 'function') return l();
    if (l[0] === '+') ajouter(['[', span('  OK  ', 'ok'), '] ' + l.slice(1)]);
    else ajouter([CLASSES[l[0]] ? l.slice(1) : l], CLASSES[l[0]]);
  }
  function pas() {
    ecrire(reste.shift());
    if (!reste.length) { fini = true; if (auto) minuteur = setTimeout(auTerme, 700); return; }
    // rythme irrégulier : souvent très vite, parfois une pause
    minuteur = setTimeout(pas, Math.random() < .2 ? 140 + Math.random() * 200 : 15 + Math.random() * 55);
  }
  const finir = () => { clearTimeout(minuteur); while (reste.length) ecrire(reste.shift()); fini = true; if (auto) minuteur = setTimeout(auTerme, 700); };
  const t = {
    get ouvert() { return !el.hidden; },
    ouvrir(ecran, o = {}) {
      clearTimeout(minuteur); el.replaceChildren(); el.hidden = false;
      choix = (o.choix || []).map(c => ({ ...c })); sel = 0; fini = false; auTerme = o.suite; auto = o.auto;
      reste = [...ecran.lignes, ...choix.map(c => () => {
          c.el = ajouter([], '', 'button'); c.el.addEventListener('click', e => { e.stopPropagation(); sel = choix.indexOf(c); marquer(); c.action(); });
          marquer(); }),
        () => ajouter([span('joueur@base', 'ok'), ':~$ ' + ecran.invite + (o.ajout || ''), span('', 'curseur')]),
        () => ajouter([ecran.aide], 'gris')];
      document.activeElement?.blur(); el.focus({ preventScroll: true });
      if (calme) finir(); else pas();
    },
    fermer() { clearTimeout(minuteur); el.hidden = true; },
    bouger(d) { if (fini && choix.length) { sel = (sel + d + choix.length) % choix.length; marquer(); } },
    valider() { if (!fini) finir(); else if (choix.length) choix[sel].action(); else if (!auto) auTerme?.(); },
    redessiner: () => marquer(),
  };
  el.addEventListener('click', () => { if (!fini) finir(); else if (!choix.length) t.valider(); });
  return t;
}
