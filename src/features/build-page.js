/* Build planner page (#builder/<hero>). Pick a hero, build the list from the shop, save it.
   Saving makes it that hero's Quick Buy, which the hero page shows in match with the counters.
   The planner itself is build-planner.js; Quick Buy storage stays in match-build.js. */
(() => {
  'use strict';
  const page = () => document.getElementById('builder');
  let saved = '';
  let fresh = ''; // hero whose planner should open on the current Quick Buy (from "Edit order")

  function node(tag, cls = '', text) {
    const el = document.createElement(tag);
    el.className = cls;
    el.dataset.fx = 'build-page';
    if (text !== undefined) el.textContent = text;
    return el;
  }
  function button(text, action, cls = '', label = '') {
    const el = node('button', cls, text);
    el.type = 'button';
    if (label) el.setAttribute('aria-label', label);
    el.addEventListener('click', action);
    return el;
  }

  // Same hero picker as Compare and Draft (CompanionUX.pickHero + .ux-selection button).
  // Reuse established app components; do not invent a new picker here.
  // Name plate (owner request): the hero's game background art behind, the outlined cutout head,
  // and the official name logo in place of plain text. Uses the hero splash's layers; plain if missing.
  function plate(b, hero) {
    const L = window.CompanionHeroIntro?.layers;
    if (typeof L !== 'function') return;
    L(hero.id).then(a => {
      if (!a || !b.isConnected) return;
      b.classList.add('lab-bp-plate');
      if (a.scene) b.style.setProperty('--plate-scene', 'url("' + a.scene + '")');
      if (a.figure && a.head) {
        const f = document.createElement('span'), i = document.createElement('img');
        f.className = 'lab-bp-closeup'; f.setAttribute('aria-hidden', 'true');
        i.alt = ''; i.src = a.figure; i.decoding = 'async';
        f.style.setProperty('--hx', a.head[0]); f.style.setProperty('--hy', a.head[1]); f.style.setProperty('--hs', a.head[2]);
        f.append(i); b.append(f); b.classList.add('has-head');
      }
      if (a.mark) {
        const n = b.querySelector('.lab-bp-name'), i = document.createElement('img');
        i.className = 'lab-bp-mark'; i.alt = ''; i.src = a.mark; i.setAttribute('aria-hidden', 'true');
        n?.classList.add("lab-bp-name-hid"); n?.after(i);
      }
    }).catch(() => {});
  }
  function heroChoice(hero) {
    const b = button('', () => window.CompanionUX?.pickHero(hero?.id || '', b, id => { if (id) go('builder/' + id); }, 'Choose hero'), 'ux-selection lab-bp-choice');
    b.innerHTML = hero ? heroArt(hero) + '<span class="lab-bp-name">' + esc(hero.name) + '</span>' : '<span>Choose hero…</span>';
    if (hero) plate(b, hero);
    b.setAttribute('aria-label', hero ? hero.name + ', change hero' : 'Choose hero');
    return b;
  }

  function render() {
    const host = page();
    if (!host || host.hidden) return;
    const id = location.hash.slice(1).split('/')[1];
    const hero = H.has(id) ? H.get(id) : null;
    const head = node('header', 'lab-bp-head');
    head.append(node('h1', '', 'Build planner'),
      node('p', 'lab-bp-lede', 'Pick a hero and build your list. Save it, and it becomes that hero’s Quick Buy.'));
    const bar = node('div', 'lab-bp-bar');
    bar.append(heroChoice(hero));
    if (!hero) {
      host.replaceChildren(head, bar);
      artRefresh();
      return;
    }
    bar.append(button('Open Quick Buy ›', () => go('hero/' + hero.id + '/builds'), 'lab-bp-link', 'Open ' + hero.name + '’s Quick Buy'));
    const parts = [head, bar];
    if (saved === hero.id) {
      const note = node('p', 'lab-bp-saved');
      note.setAttribute('role', 'status');
      note.append('✓ Saved. This is now ' + hero.name + '’s Quick Buy.');
      parts.push(note);
    }
    const qb = window.CompanionQuickBuy, planner = window.CompanionBuildPlanner;
    const root = node('div', 'qb-root lab-bp-root');
    if (qb && planner) {
      root.append(planner.render({
        hero, plan: qb.plan(hero), command: qb.command, bonus: qb.bonus, fresh: fresh === hero.id,
        apply(order) { qb.save(hero, order); saved = hero.id; render(); page()?.querySelector('.lab-bp-bar .lab-bp-link')?.focus(); }
      }));
    } else root.append(node('p', 'muted', 'The planner did not load.'));
    fresh = '';
    parts.push(root);
    host.replaceChildren(...parts);
    artRefresh();
  }

  let last = '';
  function sync() {
    let hash = location.hash.slice(1);
    if (!hash.startsWith('builder')) { last = ''; return; }
    // builder/<id>/queue: open once on the live Quick Buy order, then drop the suffix.
    if (/^builder\/[^/]+\/queue$/.test(hash)) {
      fresh = hash.split('/')[1];
      hash = 'builder/' + fresh;
      location.replace('#' + hash); // (window.history is shadowed by the app's history() view)
    }
    if (hash !== last) saved = '';
    last = hash;
    render();
  }
  window.addEventListener('hashchange', () => setTimeout(sync));
  if (document.readyState === 'complete') sync(); else window.addEventListener('load', sync, { once: true });
  window.CompanionBuildPage = { render };
})();
