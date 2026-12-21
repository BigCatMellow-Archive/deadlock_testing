/* Hero poster and hero-colour theme (lab, owner request 2026-12-21). The poster and the theme are
   on for every hero. Hero poster: for the heroes in POSTER, the hero page opens
   as the game's "Introducing <hero>" poster, and every tab below is themed in the hero's colour.
   Built from the same layers as the hero introduction (hero-intro.js) and the stickers and accent
   from hero-splash.js. Additive: the normal banner stays in the page (hidden), so its ability
   buttons, the Overview quick reference and the sticky bar keep working. No state or storage. */
(function () {
  'use strict';
  // On for every hero (owner pick 2026-12-21, after a short park). To limit it, set ALL to false and
  // list hero ids in POSTER, e.g. new Set(['graves']). Notes: docs/testing-lab/parked/hero-poster.md
  const ALL = true;
  const POSTER = new Set();
  const pc = document.getElementById('profileContent'), prof = document.getElementById('profile');
  if (!pc || !prof) return;
  const html = document.documentElement;
  const el = (t, c, x) => { const n = document.createElement(t); if (c) n.className = c; if (x) n.textContent = x; return n; };
  const img = (c, src) => { const i = el('img', c); i.alt = ''; i.decoding = 'async'; i.referrerPolicy = 'no-referrer'; i.src = src; return i; };
  const artOff = () => html.classList.contains('art-disabled') || (typeof artOn !== 'undefined' && artOn === false);
  const hero = () => (typeof currentHero !== 'undefined' ? currentHero : null);
  const tab = name => pc.querySelector(':scope>.tabbar [data-tab="' + name + '"]');
  function goTab(name) {
    const t = tab(name);
    if (t && t.getAttribute('aria-pressed') !== 'true') t.click();
    setTimeout(() => pc.querySelector(':scope>.tabbar')?.scrollIntoView({ block: 'start', behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' }), 340);
  }
  let layers = { id: '', value: null };
  function build(h) {
    const look = window.CompanionHeroSplash, head = pc.querySelector(':scope>.profile-head');
    const poster = el('section', 'hp-poster');
    poster.dataset.fx = 'hero-poster';
    poster.dataset.hero = h.id;
    poster.setAttribute('aria-label', h.name);
    const scene = el('div', 'hp-scene'), art = el('div', 'hp-art');
    scene.setAttribute('aria-hidden', 'true'); art.setAttribute('aria-hidden', 'true');
    const copy = el('div', 'hp-copy');
    // Not an <h1>: the scene layer decorates every h1 with a sigil.
    const name = el('div', 'hp-name'); name.setAttribute('role', 'heading'); name.setAttribute('aria-level', '1');
    name.append(el('span', 'hp-name-text', h.name));
    // No line above "Introducing": the game's card starts there (owner, 2026-12-21).
    copy.append(el('span', 'hp-intro', 'Introducing'), name);
    const tags = look?.stickers(h); if (tags) copy.append(tags);
    // Discs press the banner's own ability buttons (they open the Abilities tab at that card).
    const own = [...(head?.querySelectorAll('.proto-abilities .proto-ability') || [])];
    const discs = el('div', 'hp-discs'); discs.setAttribute('role', 'group'); discs.setAttribute('aria-label', 'Abilities');
    h.abilities.forEach((a, i) => {
      const d = el('button', 'hp-disc'); d.type = 'button'; d.title = a.name; d.setAttribute('aria-label', 'Ability ' + (i + 1) + ': ' + a.name);
      const src = own[i]?.querySelector('img')?.getAttribute('src');
      d.append(src ? img('', src) : el('span', '', a.name[0]));
      d.addEventListener('click', () => own[i]?.click());
      discs.append(d);
    });
    copy.append(discs);
    // Desktop: the ink stamps sit under the ability discs (owner, 2026-12-21). Phone keeps them under the art.
    const inkRow = el('div', 'hp-stamps hp-stamps-copy'); inkRow.setAttribute('aria-hidden', 'true');
    head?.querySelectorAll('.proto-stamp').forEach(s => inkRow.append(s.cloneNode(true)));
    copy.append(inkRow);
    const actions = el('div', 'hp-actions');
    const main = el('button', 'hp-main', 'Plan a build'), alt = el('button', 'hp-alt', 'Quick Buy');
    main.type = alt.type = 'button';
    main.addEventListener('click', () => goTab('planner')); alt.addEventListener('click', () => goTab('builds'));
    actions.append(main, alt); copy.append(actions);
    const stamps = el('div', 'hp-stamps'); stamps.setAttribute('aria-hidden', 'true');
    // Same ink stamps as the banner (owner: keep them ink-stamped, under the character).
    head?.querySelectorAll('.proto-stamp').forEach(s => stamps.append(s.cloneNode(true)));
    const more = el('span', 'hp-more', 'Abilities and builds'); more.setAttribute('aria-hidden', 'true');
    const fav = head?.querySelector('.star');
    poster.append(scene, el('div', 'hp-left'), art, copy, stamps, more, el('div', 'hp-grain'));
    if (fav) { const f = fav.cloneNode(true); f.addEventListener('click', () => { fav.click(); f.textContent = fav.textContent; f.setAttribute('aria-pressed', fav.getAttribute('aria-pressed')); }); f.classList.add('hp-star'); poster.append(f); }
    const fill = a => {
      if (!a) return;
      // The game's scene art only covers the right side; a dimmed mirror copy fills the left (owner: background fills the space).
      if (a.scene) scene.replaceChildren(img('hp-scene-mirror', a.scene), img('', a.scene));
      if (a.figure) art.replaceChildren(img('', a.figure));
      if (a.mark) { name.prepend(img('hp-mark', a.mark)); poster.classList.add('has-mark'); }
      const cfg = window.CompanionHeroIntro?.HEROES?.[String(h.name).toLowerCase().replace(/[^a-z0-9]/g, '')] || {};
      art.style.setProperty('--hp-focus', (cfg.x || '60%') + ' ' + (cfg.y || '100%'));
    };
    if (layers.id === h.id && layers.value) fill(layers.value);
    else window.CompanionHeroIntro?.layers?.(h.id).then(a => { layers = { id: h.id, value: a }; fill(a); }).catch(() => {});
    return poster;
  }
  function sync() {
    const h = hero(), on = !!h && !sync.off && (ALL || POSTER.has(h.id)) && !prof.hidden && !artOff();
    // The hero-colour theme stays on for every hero with a game colour, poster or not.
    const themed = !!h && !prof.hidden && !!window.CompanionHeroSplash?.paintAccent(prof, h);
    if (themed) window.CompanionHeroSplash.paintAccent(html, h); // the page ground uses it too
    html.classList.toggle('hero-themed', themed);
    prof.classList.toggle('hero-themed', themed);
    html.classList.toggle('hero-poster-on', on);
    prof.classList.toggle('has-poster', on);
    const have = pc.querySelector(':scope>.hp-poster');
    if (!on) { have?.remove(); return; }
    window.CompanionHeroSplash?.paintAccent(prof, h);
    const head = pc.querySelector(':scope>.profile-head.proto-profile');
    if (!head) { if ((sync.tries = (sync.tries || 0) + 1) < 40) setTimeout(sync, 50); return; } // banner still being prepared
    sync.tries = 0;
    if (have && have.dataset.hero === h.id && have.nextElementSibling === head) return;
    have?.remove();
    head.before(build(h));
  }
  new MutationObserver(() => sync()).observe(pc, { childList: true });
  new MutationObserver(() => sync()).observe(html, { attributes: true, attributeFilter: ['class'] });
  window.addEventListener('hashchange', () => setTimeout(sync));
  sync();
  // off(true) shows the normal banner instead (used by tests/browser_check.py, which checks the banner).
  window.CompanionHeroPoster = { heroes: POSTER, sync, off(v = true) { sync.off = !!v; sync(); } };
})();
