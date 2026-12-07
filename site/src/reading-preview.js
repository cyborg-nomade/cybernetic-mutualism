(() => {
  const root = document.documentElement;
  const url = new URL(location.href);
  const choices = [...document.querySelectorAll('[data-design-choice]')];
  const themeToggle = document.querySelector('[data-theme-toggle]');
  const editionLinks = [...document.querySelectorAll('[data-preview-link]')];
  const embedded = url.searchParams.has('embedded');
  root.toggleAttribute('data-embedded', embedded);

  function applyPreferences(design, theme) {
    root.dataset.design = design;
    root.dataset.theme = theme;
    themeToggle.setAttribute('aria-pressed', String(theme === 'dark'));
    for (const choice of choices) {
      choice.setAttribute('aria-pressed', String(choice.dataset.designChoice === design));
    }
    for (const link of editionLinks) {
      const target = new URL(link.href);
      target.searchParams.set('design', design);
      target.searchParams.set('theme', theme);
      if (embedded) target.searchParams.set('embedded', '1');
      link.href = target.href;
    }
  }

  function setPreferences(design, theme) {
    applyPreferences(design, theme);
    url.searchParams.set('design', design);
    url.searchParams.set('theme', theme);
    try { history.replaceState(null, '', url.href); } catch { /* Local-file navigation still carries the settings. */ }
  }

  applyPreferences(url.searchParams.get('design') === 'terminal' ? 'terminal' : 'pamphlet',
    url.searchParams.get('theme') === 'dark' ? 'dark' : 'light');
  for (const choice of choices) {
    choice.addEventListener('click', () => setPreferences(choice.dataset.designChoice, root.dataset.theme));
  }
  themeToggle.addEventListener('click', () => {
    setPreferences(root.dataset.design, root.dataset.theme === 'dark' ? 'light' : 'dark');
  });

  const archive = document.querySelector('[data-post-archive]');
  const desktopArchive = document.querySelector('[data-desktop-archive]');
  const mobileArchive = document.querySelector('[data-mobile-archive]');
  const textNav = document.querySelector('[data-text-nav]');
  const mobile = matchMedia('(max-width: 62rem)');
  function placeNavigation() {
    (mobile.matches ? mobileArchive : desktopArchive).append(archive);
    if (textNav) textNav.open = !mobile.matches;
  }
  placeNavigation();
  mobile.addEventListener('change', placeNavigation);
  textNav?.addEventListener('click', (event) => {
    if (mobile.matches && event.target instanceof HTMLAnchorElement) textNav.open = false;
  });

  const filters = archive.querySelectorAll('[data-archive-filter]');
  const months = archive.querySelectorAll('[data-archive-month]');
  const empty = archive.querySelector('[data-archive-empty]');
  archive.addEventListener('change', (event) => {
    if (!(event.target instanceof HTMLSelectElement)) return;
    const [month, category, tag] = [...filters].map((filter) => filter.value);
    let hasResults = false;
    for (const group of months) {
      let hasMatches = false;
      for (const post of group.querySelectorAll('[data-archive-entry]')) {
        post.hidden = Boolean(
          (month && group.dataset.archiveMonth !== month)
          || (category && post.dataset.category !== category)
          || (tag && !post.dataset.tags.split(' ').includes(tag)),
        );
        hasMatches ||= !post.hidden;
      }
      group.hidden = !hasMatches;
      group.open = hasMatches && (Boolean(month || category || tag) || group.dataset.archiveMonth === '2026-08');
      hasResults ||= hasMatches;
    }
    empty.hidden = hasResults;
  });
})();
