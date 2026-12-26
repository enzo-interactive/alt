/* ===== COMMANDES (à garder) =====
   Commandes.x, Commandes.y      direction, de -1 à 1
   Commandes.tenu('A')           vrai tant que A est appuyé ('A', 'B', 'rouge')
   Commandes.quand('A', fn)      lance fn à chaque appui
   Commandes.pousse              vrai si le stick est poussé à fond (courir)
   Commandes.regardX, regardY    glissé à droite de l'écran, en radians depuis l'image d'avant
   Commandes.quand('tap', fn)    tap court à droite de l'écran (interagir)
   Commandes.caseActive          numéro de la case choisie, 1 à 4
   Commandes.quand('case', fn)   lance fn(numéro) quand la case change */
const Commandes = (() => {
  const TOUCHES = { KeyJ: 'A', KeyK: 'B', KeyL: 'rouge', Escape: 'rouge' };
  const DIRS = { ArrowLeft: [-1,0], KeyA: [-1,0], ArrowRight: [1,0], KeyD: [1,0], ArrowUp: [0,-1], KeyW: [0,-1], ArrowDown: [0,1], KeyS: [0,1] };
  const COURSE = 31;        // rayon du stick, en pixels
  const COURIR = .92;       // au-delà, on court
  const PART_GAUCHE = .45;  // zone du joystick
  const SENS_X = .0055, SENS_Y = .0045;   // sensibilité du regard, en radians par pixel
  const ZONE_MORTE = 0.15;
  const ENFONCEMENT = 5;    // profondeur d'appui des boutons

  const $ = id => document.getElementById(id);
  const boutons = { A: $('btnA'), B: $('btnB'), rouge: $('btnR') };
  const sources = { A: new Set(), B: new Set(), rouge: new Set() };
  const ecoute = {}, dirs = new Set();
  const joy = $('joystick'), stick = $('joystick-stick');
  const cases = [...document.querySelectorAll('.case')];
  let doigt = null, ox = 0, oy = 0, tx = 0, ty = 0, avant = [];

  const api = { x: 0, y: 0, regardX: 0, regardY: 0, regarde: false, pousse: false, mode: matchMedia('(pointer:coarse)').matches ? 'tactile' : 'clavier', caseActive: 1,
    tenu: n => sources[n].size > 0,
    choisir,
    quand: (n, fn) => (ecoute[n] ||= []).push(fn) };
  const signale = (n, v) => (ecoute[n] || []).forEach(fn => fn(v));

  function appui(n, source, oui) {
    const etait = api.tenu(n);
    sources[n][oui ? 'add' : 'delete'](source);
    const est = api.tenu(n);
    if (est === etait) return;
    // tout descend sauf le socle
    for (const e of boutons[n].querySelectorAll('svg > g > :not([id$=socle])'))
      e.setAttribute('transform', `translate(0 ${est ? ENFONCEMENT : 0})`);
    boutons[n].classList.toggle('appuye', est);
    if (est) signale(n);
  }
  function choisir(i) {
    api.caseActive = (i - 1 + cases.length) % cases.length + 1;
    cases.forEach((c, k) => c.setAttribute('aria-pressed', k + 1 === api.caseActive));
    signale('case', api.caseActive);
  }

  // Dernier appareil utilisé : sert à choisir les textes d'aide
  addEventListener('pointerdown', e => { if (e.pointerType === 'touch' || joy.contains(e.target)) api.mode = 'tactile'; }, true);
  addEventListener('keydown', () => api.mode = 'clavier', true);

  // Tactile et souris
  for (const n in boutons) {
    const b = boutons[n];
    b.addEventListener('pointerdown', e => { b.setPointerCapture(e.pointerId); appui(n, 'p' + e.pointerId, true); });
    for (const t of ['pointerup', 'pointercancel', 'lostpointercapture'])
      b.addEventListener(t, e => appui(n, 'p' + e.pointerId, false));
  }
  cases.forEach((c, i) => c.addEventListener('click', () => choisir(i + 1)));
  function viser(e) {
    const x = (e.clientX - ox) / COURSE, y = (e.clientY - oy) / COURSE, d = Math.max(1, Math.hypot(x, y));
    tx = x / d; ty = y / d;
  }
  function saisir(e) {
    if (doigt !== null) return;
    const r = joy.getBoundingClientRect(), cx = r.left + r.width / 2, cy = r.top + r.height / 2;
    const dessus = Math.hypot(e.clientX - cx, e.clientY - cy) < r.width / 2;
    // sur le joystick : depuis son centre ; ailleurs à gauche : depuis le doigt
    ox = dessus ? cx : e.clientX; oy = dessus ? cy : e.clientY;
    doigt = e.pointerId; e.currentTarget.setPointerCapture(doigt); viser(e);
  }
  const jeu = $('jeu');
  joy.addEventListener('pointerdown', saisir);
  jeu.addEventListener('pointerdown', e => { if (e.clientX < innerWidth * PART_GAUCHE) saisir(e); });
  for (const z of [joy, jeu]) {
    z.addEventListener('pointermove', e => { if (e.pointerId === doigt) viser(e); });
    for (const n of ['pointerup', 'pointercancel', 'lostpointercapture'])
      z.addEventListener(n, e => { if (e.pointerId === doigt) { doigt = null; tx = ty = 0; } });
  }
  addEventListener('contextmenu', e => e.preventDefault());

  // Droite de l'écran : glisser = regarder, tap court = interagir
  let vue = null, dx = 0, dy = 0;
  jeu.addEventListener('pointerdown', e => {
    if (vue || e.clientX < innerWidth * PART_GAUCHE) return;
    vue = { id: e.pointerId, x: e.clientX, y: e.clientY, x0: e.clientX, y0: e.clientY, t: e.timeStamp };
    api.regarde = true; jeu.setPointerCapture(e.pointerId);
  });
  jeu.addEventListener('pointermove', e => { if (vue?.id !== e.pointerId) return; dx += e.clientX - vue.x; dy += e.clientY - vue.y; vue.x = e.clientX; vue.y = e.clientY; });
  for (const t of ['pointerup', 'pointercancel', 'lostpointercapture'])
    jeu.addEventListener(t, e => {
      if (vue?.id !== e.pointerId) return;
      const tap = t === 'pointerup' && e.timeStamp - vue.t < 250 && Math.hypot(e.clientX - vue.x0, e.clientY - vue.y0) < 12;
      vue = null; api.regarde = false; if (tap) signale('tap');
    });

  // Clavier
  const focus = () => Object.keys(boutons).find(n => boutons[n] === document.activeElement);
  addEventListener('keydown', e => {
    if (e.repeat && !DIRS[e.code]) return;
    if (e.ctrlKey || e.metaKey || e.altKey) return;
    const n = TOUCHES[e.code] || (/^(Space|Enter)$/.test(e.code) && focus());
    if (n) { e.preventDefault(); appui(n, e.code, true); }
    else if (DIRS[e.code]) { e.preventDefault(); dirs.add(e.code); }
    else if (/^Digit[1-4]$/.test(e.code)) choisir(+e.code[5]);
  });
  addEventListener('keyup', e => { dirs.delete(e.code); for (const n in boutons) appui(n, e.code, false); });
  addEventListener('blur', () => { dirs.clear(); doigt = null; tx = ty = 0; for (const n in boutons) for (const s of [...sources[n]]) appui(n, s, false); });

  // À appeler une fois par image
  api.lire = () => {
    let x = tx, y = ty;
    for (const c of dirs) { x += DIRS[c][0]; y += DIRS[c][1]; }
    let m = null;
    try { m = [...navigator.getGamepads()].find(Boolean); } catch {}
    const p = i => !!m?.buttons[i]?.pressed;
    if (m) { x += (m.axes[0] || 0) + p(15) - p(14); y += (m.axes[1] || 0) + p(13) - p(12); }
    // pousser le stick à fond = courir (le clavier utilise la touche de A)
    api.pousse = Math.hypot(tx, ty) > COURIR || (!!m && Math.hypot(m.axes[0] || 0, m.axes[1] || 0) > COURIR);
    appui('A', 'manette', p(0)); appui('B', 'manette', p(1)); appui('rouge', 'manette', p(2));
    if (p(4) && !avant[4]) choisir(api.caseActive - 1);
    if (p(5) && !avant[5]) choisir(api.caseActive + 1);
    avant = { 4: p(4), 5: p(5) };
    const d = Math.hypot(x, y), f = d < ZONE_MORTE ? 0 : 1 / Math.max(1, d);
    api.x = x * f; api.y = y * f;
    const vx = Math.abs(m?.axes[2]) > ZONE_MORTE ? m.axes[2] : 0, vy = Math.abs(m?.axes[3]) > ZONE_MORTE ? m.axes[3] : 0;   // stick droit
    if (m && (vx || vy || Math.hypot(m.axes[0], m.axes[1]) > .3 || m.buttons.some(b => b.pressed))) api.mode = 'manette';
    api.regarde = !!vue || !!(vx || vy);
    api.regardX = dx * SENS_X - vx * .04; api.regardY = dy * SENS_Y - vy * .04; dx = dy = 0;
    stick.setAttribute('transform', `translate(${api.x * COURSE} ${api.y * COURSE})`);
  };
  choisir(1);
  return api;
})();
