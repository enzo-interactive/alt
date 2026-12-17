'use strict';
/* ---------- mise à l'échelle ---------- */
const device = document.getElementById('device');
function fit() {
  const vw = innerWidth, vh = innerHeight;
  const mobile = Math.min(vw, vh) < 600;
  document.body.classList.toggle('full', mobile);
  const pad = mobile ? 0 : 60;
  const s = Math.min((vw - pad) / 874, (vh - pad) / 402);
  device.style.transform = `scale(${s})`;
}
addEventListener('resize', fit); fit();

/* ---------- sons ---------- */
const snd = {
  intro: new Audio('assets/snd/intro.mp3'),
  select: new Audio('assets/snd/select.mp3'),
  tick: new Audio('assets/snd/tick.mp3'),
  load: new Audio('assets/snd/load.mp3'),
};
function play(a, vol = 1) { try { a.pause(); a.currentTime = 0; a.volume = vol; a.play().catch(()=>{}); } catch(e){} }
function fadeOut(a, ms = 500) {
  const start = a.volume, t0 = performance.now();
  (function step(t) {
    const k = Math.min(1, (t - t0) / ms);
    a.volume = start * (1 - k);
    if (k < 1) requestAnimationFrame(step); else a.pause();
  })(t0);
}
// petites réserves de sons courts (rejouables vite, débloquées au 1er toucher — iPhone)
const pool = (src, n) => Array.from({ length: n }, () => new Audio(src));
const ticks = pool('assets/snd/tick.mp3', 4), clicks = pool('assets/snd/select.mp3', 3);
let ti = 0, ci = 0;
function fire(list, i, vol) { const a = list[i % list.length]; try { a.pause(); a.currentTime = 0; a.volume = vol; a.play().catch(()=>{}); } catch(e){} }
// Web Audio : fiable sur mobile (iPhone/Android) une fois débloqué par un toucher
const AC = window.AudioContext || window.webkitAudioContext;
let ctx = null; const bufs = {};
function initAudio() {
  if (!AC) return;
  if (ctx) { if (ctx.state !== 'running') ctx.resume(); return; }
  ctx = new AC();
  const b = ctx.createBuffer(1, 1, 22050), src = ctx.createBufferSource(); // son vide = déblocage iOS
  src.buffer = b; src.connect(ctx.destination); src.start(0);
  ctx.resume();
  ['tick', 'select', 'load'].forEach(k => {
    fetch('assets/snd/' + k + '.mp3').then(r => r.arrayBuffer())
      .then(a => new Promise((ok, ko) => ctx.decodeAudioData(a, ok, ko)))
      .then(buf => bufs[k] = buf).catch(() => {});
  });
}
function sfx(k, vol) {
  if (!ctx || !bufs[k]) return false;
  if (ctx.state !== 'running') ctx.resume();
  const s = ctx.createBufferSource(), g = ctx.createGain();
  s.buffer = bufs[k]; g.gain.value = vol; s.connect(g); g.connect(ctx.destination); s.start(0);
  return true;
}
['pointerdown', 'touchstart', 'touchend', 'click', 'keydown'].forEach(ev => addEventListener(ev, initAudio, { capture: true, passive: true }));
function click() { if (!sfx('select', .9)) fire(clicks, ci++, .9); }
function tick() { if (!sfx('tick', .8)) fire(ticks, ti++, .7); }
function loadSound() { if (!sfx('load', .9)) play(snd.load, .9); }

// iOS / Safari : chaque son doit être lancé une fois pendant un geste de l'utilisateur
let unlocked = false;
function unlock() {
  if (unlocked) return; unlocked = true;
  [snd.select, snd.tick, snd.load, ...ticks, ...clicks].forEach(a => {
    a.muted = true;
    const p = a.play();
    if (p) p.then(() => { a.pause(); a.currentTime = 0; a.muted = false; }).catch(() => { a.muted = false; });
    else { a.pause(); a.muted = false; }
  });
}
['pointerdown', 'touchstart', 'keydown'].forEach(ev => addEventListener(ev, unlock, { capture: true, passive: true }));

/* ---------- navigation en fondu ---------- */
let current = 'intro', busy = false;
function show(id) {
  if (busy) return; busy = true;
  document.getElementById(current).classList.remove('on');
  setTimeout(() => {
    document.getElementById(id).classList.add('on');
    current = id;
    setTimeout(() => busy = false, 500);
  }, 450);
}

/* son d'intro : lancé dès que le navigateur l'autorise */
let introOn=false;function tryIntro(){ if(introOn||current!=='intro')return; snd.intro.volume=.9; snd.intro.play().then(()=>introOn=true).catch(()=>{}); }
// page logo : pas de son au démarrage
document.getElementById('intro').addEventListener('click', () => {
  if (busy) return; introOn = true;
  click();
  show('menu');
  entryT = performance.now() + 450;
});
['na'].forEach(id => document.getElementById(id).addEventListener('click', e => {
  if (e.target.closest('a')) return;
  if (busy || e.target.tagName === 'A') return;
  click(); show('menu');
  entryT = performance.now() + 450;
}));

/* ---------- carrousel façon dock (tactile) ---------- */
const LINKS = { 1: 'https://enzo-interactive.github.io/alt/scoot-n-lost/' };
const N = 9, W = 874, CX = W / 2, RX = 430, RY = 130, CY = 410, STEP = .5, SPACING = 140, LOOP = N * SPACING, H0 = 120;
const track = document.getElementById('track'), menu = document.getElementById('menu');
const items = [];
const SRC_H = [656, 510, 514, 657, 441, 657, 510, 514, 488]; // hauteur d'origine des PNG
const OPT = [334, 429, 354, 385, 416, 420, 436, 375, 448]; // (√boîte + √encre)/2, mesuré sur les PNG
for (let i = 1; i <= N; i++) {
  const img = new Image(); img.src = `assets/img/${i}.webp`; img.className = 'sym'; img.dataset.n = i; img.draggable = false;
  track.appendChild(img);
  items.push({ el: img, n: i, w: 0 });
  // taille optique : chaque symbole a le même « poids » visuel
  img.onload = () => { const hh = SRC_H[i-1] * 92 / OPT[i-1]; items[i-1].h = hh; items[i-1].w = hh * img.naturalWidth / img.naturalHeight; img.style.height = hh + 'px'; };
}
const wrap = v => ((v % LOOP) + LOOP) % LOOP;
let offset = 0, vel = 0, target = null, dragging = false, startX = 0, lastX = 0, lastT = 0, moved = 0, paused = false, entryT = 0, lastIdx = 0;
let last = performance.now(), centerItem = null;

function scale() { return device.getBoundingClientRect().width / W; }
menu.addEventListener('pointerdown', e => {
  if (current !== 'menu' || paused) return;
  dragging = true; moved = 0; target = null; vel = 0;
  startX = lastX = e.clientX; lastT = performance.now();
  menu.setPointerCapture(e.pointerId); menu.style.cursor = 'grabbing';
});
menu.addEventListener('pointermove', e => {
  if (!dragging) return;
  const dx = (e.clientX - lastX) / scale() * SPACING / (RX * STEP), now = performance.now();
  offset = wrap(offset - dx);
  vel = -dx / Math.max(1, now - lastT) * 1000;
  moved += Math.abs(dx); lastX = e.clientX; lastT = now;
});
menu.addEventListener('pointerup', e => {
  if (!dragging) return; dragging = false; menu.style.cursor = '';
  if (moved < 6) { tap(e); return; }
  // inertie puis aimantation sur le symbole le plus proche
  const proj = offset + vel * 0.35;
  target = Math.round(proj / SPACING) * SPACING;
  vel = 0;
});
menu.addEventListener('pointercancel', () => { dragging = false; target = Math.round(offset / SPACING) * SPACING; });

function tap(e) {
  const el = document.elementsFromPoint(e.clientX, e.clientY).find(x => x.classList && x.classList.contains('sym'));
  if (!el) return;
  const idx = +el.dataset.n - 1;
  if (idx === lastIdx) { select(el); return; }
  // amener le symbole touché au centre par le chemin le plus court
  let d = idx * SPACING - wrap(offset);
  if (d > LOOP / 2) d -= LOOP; if (d < -LOOP / 2) d += LOOP;
  target = offset + d;
}
// molette de la souris / trackpad : un cran = un symbole
let wheelAcc = 0, wheelT = 0;
menu.addEventListener('wheel', e => {
  if (current !== 'menu' || paused) return;
  e.preventDefault();
  wheelAcc += Math.abs(e.deltaX) > Math.abs(e.deltaY) ? e.deltaX : e.deltaY;
  const now = performance.now();
  if (Math.abs(wheelAcc) > 30 && now - wheelT > 110) {
    const base = target !== null ? target : Math.round(offset / SPACING) * SPACING;
    target = base + Math.sign(wheelAcc) * SPACING;
    wheelAcc = 0; wheelT = now;
  }
}, { passive: false });
addEventListener('keydown', e => {
  if (current !== 'menu' || paused) return;
  if (e.key === 'ArrowRight') target = Math.round(offset / SPACING) * SPACING + SPACING;
  if (e.key === 'ArrowLeft') target = Math.round(offset / SPACING) * SPACING - SPACING;
  if (e.key === 'Enter' || e.key === ' ') select(items[lastIdx].el);
});

function frame(t) {
  const dt = Math.min(.05, (t - last) / 1000); last = t;
  if (!dragging && target !== null) {
    const d = target - offset;
    offset += d * Math.min(1, dt * 12);          // ressort doux
    if (Math.abs(d) < .3) { offset = target; target = null; offset = wrap(offset); }
  }
  let best = null, bestD = 1e9;
  items.forEach((it, idx) => {
    const d = wrap(idx * SPACING - offset + LOOP / 2) - LOOP / 2, ad = Math.abs(d);
    const th = d / SPACING * STEP;                               // angle sur l'arc
    const c = Math.cos(th), x = CX + RX * Math.sin(th);
    const depth = (c + 1) / 2, g = Math.pow(Math.max(0, c), 5);  // effet dock accentué
    let s = .12 + 1.13 * g;
    const e = Math.min(1, Math.max(0, (t - entryT - idx * 40) / 380));
    const pop = e < 1 ? (1 - Math.pow(1 - e, 3)) * (1 + .18 * Math.sin(e * Math.PI)) : 1;
    s *= pop;
    const y = CY - RY * c + 4;                                  // pied posé sur le haut de la sphère
    const rot = Math.atan(Math.tan(th) * RY / RX) * 180 / Math.PI; // penche avec la courbe
    const op = c <= 0 ? 0 : Math.pow(c, 1.2);
    const w = it.w || 100;
    it.el.style.transform = `translate(${x - w / 2}px, ${y - (it.h || H0)}px) scale(${s})`;
    it.el.style.opacity = op * e;
    it.el.style.zIndex = Math.round(depth * 100);
    if (ad < bestD) { bestD = ad; best = it; }
  });
  items.forEach(it => it.el.classList.toggle('lit', it === best && bestD < 20 && !dragging));
  // son de molette quand un nouveau symbole passe au centre
  if (current === 'menu' && best.n - 1 !== lastIdx) tick();
  centerItem = best; lastIdx = best.n - 1;
  requestAnimationFrame(frame);
}
requestAnimationFrame(frame);

function select(el) {
  if (busy || paused) return;
  const n = +el.dataset.n;
  paused = true;
  click();                                   // son du bouton au toucher
  el.animate([{ filter: 'brightness(1)' }, { filter: 'brightness(2.2) drop-shadow(0 0 20px #fff)' }, { filter: 'brightness(1)' }], { duration: 420 });
  document.getElementById('flash').animate([{ opacity: 0 }, { opacity: .55 }, { opacity: 0 }], { duration: 420 });
  setTimeout(() => {
    paused = false;
    if (LINKS[n]) {
      show('go');
      setTimeout(loadSound, 450);              // son sur l'écran de chargement
      setTimeout(() => {          // 5 s de chargement puis on atterrit sur la page
        location.href = LINKS[n];
      }, 5450);
    } else {
      document.getElementById('naImg').src = `assets/img/${n}.webp`;
      show('na');
    }
  }, 500);
}
