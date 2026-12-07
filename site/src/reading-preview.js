(() => {
  const root = document.documentElement;
  const url = new URL(location.href);
  const themeToggle = document.querySelector('[data-theme-toggle]');
  const editionLinks = [...document.querySelectorAll('[data-preview-link]')];

  function applyTheme(theme) {
    root.dataset.theme = theme;
    themeToggle.setAttribute('aria-pressed', String(theme === 'dark'));
    for (const link of editionLinks) {
      const target = new URL(link.href);
      target.searchParams.set('theme', theme);
      link.href = target.href;
    }
  }

  applyTheme(url.searchParams.get('theme') === 'dark' ? 'dark' : 'light');
  themeToggle.addEventListener('click', () => {
    const theme = root.dataset.theme === 'dark' ? 'light' : 'dark';
    applyTheme(theme);
    url.searchParams.set('theme', theme);
    try { history.replaceState(null, '', url.href); } catch { /* Local-file navigation still carries the settings. */ }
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
