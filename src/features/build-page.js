/* Build planner page (#builder/<hero>). Pick a hero, build the list from the shop, save it.
   Saving makes it that hero's Quick Buy, which the hero page shows in match with the counters.
   The planner itself is build-planner.js; Quick Buy storage stays in match-build.js. */
(() => {
  'use strict';
  const page = () => document.getElementById('builder');
  let picking = false;
  let saved = '';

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
  const face = (id, cls) => window.CompanionThreats?.face?.(id, cls) || node('span', cls, H.get(id).name[0]);

  function heroGrid(current) {
    const grid = node('div', 'lab-bp-grid');
    grid.setAttribute('role', 'list');
    grid.setAttribute('aria-label', 'Choose a hero');
    const fav = new Set(typeof state !== 'undefined' ? state.favorites || [] : []);
    const list = [...heroes].sort((a, b) => Number(fav.has(b.id)) - Number(fav.has(a.id)) || a.name.localeCompare(b.name));
    for (const h of list) {
      const b = button('', () => { picking = false; go('builder/' + h.id); }, 'lab-bp-hero', 'Plan a build for ' + h.name);
      b.setAttribute('role', 'listitem');
      if (h.id === current) b.setAttribute('aria-current', 'true');
      b.append(face(h.id, 'lab-bp-face'), node('span', 'lab-bp-name', h.name));
      grid.append(b);
    }
    return grid;
  }

  function render() {
    const host = page();
    if (!host || host.hidden) return;
    const id = location.hash.slice(1).split('/')[1];
    const hero = H.has(id) ? H.get(id) : null;
    const head = node('header', 'lab-bp-head');
    head.append(node('h1', '', 'Build planner'),
      node('p', 'lab-bp-lede', 'Pick a hero and build your list. Save it, and it becomes that hero’s Quick Buy.'));
    if (!hero) {
      host.replaceChildren(head, node('h2', 'lab-kicker', 'Choose a hero'), heroGrid(''));
      artRefresh();
      return;
    }
    const bar = node('div', 'lab-bp-bar');
    const who = node('div', 'lab-bp-who');
    who.append(face(hero.id, 'lab-bp-face lab-bp-face-big'), node('strong', 'lab-bp-hero-name', hero.name));
    const change = button(picking ? 'Close' : 'Change hero', () => { picking = !picking; render(); }, 'lab-bp-link', picking ? 'Close the hero list' : 'Change hero');
    change.setAttribute('aria-expanded', String(picking));
    const open = button('Open Quick Buy ›', () => go('hero/' + hero.id + '/builds'), 'lab-bp-link', 'Open ' + hero.name + '’s Quick Buy');
    bar.append(who, change, open);
    const parts = [head, bar];
    if (picking) parts.push(heroGrid(hero.id));
    if (saved === hero.id) {
      const note = node('p', 'lab-bp-saved');
      note.setAttribute('role', 'status');
      note.append('✓ Saved. This is now ' + hero.name + '’s Quick Buy. ');
      note.append(button('Open it ›', () => go('hero/' + hero.id + '/builds'), 'lab-bp-link'));
      parts.push(note);
    }
    const qb = window.CompanionQuickBuy, planner = window.CompanionBuildPlanner;
    const root = node('div', 'qb-root lab-bp-root');
    if (qb && planner) {
      root.append(planner.render({
        hero, plan: qb.plan(hero), command: qb.command, bonus: qb.bonus,
        apply(order) { qb.save(hero, order); saved = hero.id; render(); page()?.querySelector('.lab-bp-saved button')?.focus(); }
      }));
    } else root.append(node('p', 'muted', 'The planner did not load.'));
    parts.push(root);
    host.replaceChildren(...parts);
    artRefresh();
  }

  let last = '';
  function sync() {
    const hash = location.hash.slice(1);
    if (!hash.startsWith('builder')) { last = ''; return; }
    if (hash !== last) { saved = ''; picking = false; }
    last = hash;
    render();
  }
  window.addEventListener('hashchange', () => setTimeout(sync));
  if (document.readyState === 'complete') sync(); else window.addEventListener('load', sync, { once: true });
  window.CompanionBuildPage = { render };
})();
