'use strict';
// Synchronous head script applies saved preferences before the stylesheet paints.
(() => {
  let saved = {};
  try {saved = JSON.parse(localStorage.getItem('briefready-preferences-v1')) || {};} catch {}
  const root = document.documentElement;
  root.dataset.palette = ['obsidian','mineral','archive'].includes(saved.palette) ? saved.palette : 'obsidian';
  root.dataset.theme = saved.theme === 'light' ? 'light' : 'dark';
  root.dataset.motion = saved.motion === 'off' || matchMedia('(prefers-reduced-motion: reduce)').matches ? 'off' : 'on';
})();
