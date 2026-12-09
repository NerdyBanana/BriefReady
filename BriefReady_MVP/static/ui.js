'use strict';
(() => {
  const root = document.documentElement, theme = document.getElementById('themeToggle');
  const motion = document.getElementById('reduceMotion'), menu = document.getElementById('menuToggle');
  const media = matchMedia('(prefers-reduced-motion: reduce)');
  document.querySelector('.skip-link').onclick = event => {
    event.preventDefault();
    const content = document.getElementById('mainContent');
    content.focus({preventScroll: true}); content.scrollIntoView({behavior: 'instant'});
  };
  function persist() {
    try {localStorage.setItem('briefready-preferences-v1', JSON.stringify({theme: root.dataset.theme, motion: root.dataset.motion, palette: root.dataset.palette}));} catch {}
  }
  function labels() {
    const light = root.dataset.theme === 'light', animated = root.dataset.motion === 'on';
    theme.textContent = light ? '☾' : '☼';
    theme.setAttribute('aria-label', 'Switch to ' + (light ? 'dark' : 'light') + ' theme');
    theme.title = theme.getAttribute('aria-label');
    motion.checked = !animated;
    motion.disabled = media.matches;
    document.querySelectorAll('button[data-palette]').forEach(button => button.setAttribute('aria-pressed', String(button.dataset.palette === root.dataset.palette)));
    document.querySelector('meta[name=theme-color]').content = getComputedStyle(root).getPropertyValue('--bg').trim();
  }
  theme.onclick = event => {
    const box = theme.getBoundingClientRect(), x = box.x + box.width / 2, y = box.y + box.height / 2;
    root.style.setProperty('--reveal-x', x + 'px'); root.style.setProperty('--reveal-y', y + 'px');
    root.style.setProperty('--reveal-radius', Math.hypot(Math.max(x, innerWidth - x), Math.max(y, innerHeight - y)) + 'px');
    const update = () => {root.dataset.theme = root.dataset.theme === 'light' ? 'dark' : 'light'; persist(); labels();};
    if (document.startViewTransition && root.dataset.motion === 'on') document.startViewTransition(update);
    else update();
  };
  motion.onchange = () => {root.dataset.motion = media.matches || motion.checked ? 'off' : 'on'; persist(); labels();};
  document.querySelectorAll('button[data-palette]').forEach(button => {button.onclick = () => {root.dataset.palette = button.dataset.palette; persist(); labels();};});
  media.addEventListener('change', () => {if (media.matches) root.dataset.motion = 'off'; labels();});
  menu.onclick = () => {
    const open = menu.getAttribute('aria-expanded') !== 'true';
    menu.setAttribute('aria-expanded', String(open)); root.dataset.menu = open ? 'open' : 'closed';
  };
  document.querySelectorAll('#nav a').forEach(a => a.addEventListener('click', event => {
    if (!event.ctrlKey && !event.metaKey && !event.shiftKey) {root.dataset.menu = 'closed'; menu.setAttribute('aria-expanded', 'false');}
  }));
  const dialog = document.getElementById('helpDialog');
  document.querySelectorAll('#helpOpen,[data-help]').forEach(button => {button.onclick = () => dialog.showModal();});
  document.getElementById('helpClose').onclick = () => dialog.close();
  dialog.addEventListener('click', event => {if (event.target === dialog) {
    const box = dialog.getBoundingClientRect();
    if (event.clientX < box.left || event.clientX > box.right || event.clientY < box.top || event.clientY > box.bottom) dialog.close();
  }});
  document.addEventListener('keydown', event => {if (event.key === 'Escape') {root.dataset.menu = 'closed'; menu.setAttribute('aria-expanded', 'false');}});
  // Decorative pointer light never replaces focus states or changes project data.
  if (matchMedia('(pointer: fine)').matches) {
    document.addEventListener('pointermove', event => {
      if (root.dataset.motion !== 'on') return;
      const card = event.target.closest('.summary-card,.panel,.sculpture-stage');
      if (!card) return;
      const box = card.getBoundingClientRect(), x = event.clientX - box.left, y = event.clientY - box.top;
      card.style.setProperty('--pointer-x', x + 'px'); card.style.setProperty('--pointer-y', y + 'px');
      if (card.classList.contains('sculpture-stage')) {
        card.style.setProperty('--tilt-x', ((.5 - y / box.height) * 5) + 'deg');
        card.style.setProperty('--tilt-y', ((x / box.width - .5) * 5) + 'deg');
      }
    });
    const art = document.querySelector('.sculpture-stage');
    art.addEventListener('pointerleave', () => {art.style.setProperty('--tilt-x', '0deg'); art.style.setProperty('--tilt-y', '0deg');});
  }
  labels();
})();
