(() => {
  const menu = document.querySelector('.mobile-menu');
  const openMenu = document.querySelector('.menu-toggle');
  const closeMenu = document.querySelector('.menu-close');
  const unlock = () => { document.body.classList.remove('menu-open'); openMenu?.focus(); };
  openMenu?.addEventListener('click', () => { menu.showModal(); document.body.classList.add('menu-open'); });
  closeMenu?.addEventListener('click', () => menu.close());
  menu?.addEventListener('close', unlock);
  menu?.querySelectorAll('a').forEach(a => a.addEventListener('click', () => menu.close()));
  const dropdown = document.querySelector('.nav-domains');
  document.addEventListener('click', e => { if (!dropdown?.contains(e.target)) dropdown?.removeAttribute('open'); });
  document.addEventListener('keydown', e => { if (e.key === 'Escape' && dropdown?.open) { dropdown.open = false; dropdown.querySelector('summary').focus(); } });
  document.addEventListener('focusin', e => { if (dropdown?.open && !dropdown.contains(e.target)) dropdown.open = false; });
  const showAnchor = () => {
    let id;
    try { id = decodeURIComponent(location.hash.slice(1)); } catch { return; }
    const target = id && document.getElementById(id);
    if (target?.tagName === 'DETAILS') target.open = true;
  };
  showAnchor();
  window.addEventListener('hashchange', showAnchor);
})();

/* All records remain readable without JavaScript. Filters never collect user input. */
document.querySelectorAll('.listing').forEach(list => {
  const group = list.querySelector('.filters');
  const buttons = [...group.querySelectorAll('button')];
  const records = [...list.querySelectorAll('[data-tags]')];
  function show(selection) {
    let count = 0;
    for (const button of buttons) button.setAttribute('aria-pressed', String(button.dataset.filter === selection));
    for (const row of records) {
      row.hidden = selection !== 'all' && !row.dataset.tags.split(' ').includes(selection);
      if (!row.hidden) count++;
    }
    list.querySelector('[role="status"]').textContent = count + ' of ' + records.length + ' ' + list.dataset.unit;
  }
  const sync = () => {
    const hash = location.hash.slice(1);
    const selected = buttons.find(button => button.dataset.filter === hash);
    show(selected ? hash : 'all');
    if (selected) list.scrollIntoView({behavior:'instant'});
  };
  group.hidden = false;
  for (const button of buttons) {
    button.addEventListener('click', () => {
      const value = button.dataset.filter;
      show(value);
      const hash = value === 'all' ? '' : '#' + value;
      history.replaceState(null,'',location.pathname + location.search + hash);
    });
  }
  sync();
  window.addEventListener('hashchange',sync);
});

const wide = matchMedia('(min-width: 821px)');
wide.addEventListener('change', () => {
  const mobile = document.querySelector('.mobile-menu');
  if (wide.matches && mobile.open) mobile.close();
  if (!wide.matches) document.querySelector('.nav-domains').open = false;
});
