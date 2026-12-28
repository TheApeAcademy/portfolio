// Tabs, filters and "read more". Without this file every section still shows.
document.addEventListener('click', (e) => {
  const tab = e.target.closest('[data-set]'), more = e.target.closest('[data-more]');
  if (tab) {
    const [group, value] = tab.dataset.set.split(':');
    document.querySelectorAll(`[data-set^="${group}:"]`).forEach((b) => b.setAttribute('aria-pressed', b === tab));
    document.querySelectorAll(`[data-show^="${group}:"]`).forEach((p) => { p.hidden = p.dataset.show !== tab.dataset.set; });
    document.querySelectorAll(`article[data-${group}]`).forEach((a) => { a.hidden = value !== 'all' && a.getAttribute(`data-${group}`) !== value; });
  }
  if (more) {
    const box = document.getElementById(more.dataset.more), es = document.documentElement.lang === 'es';
    box.hidden = !box.hidden; more.setAttribute('aria-expanded', !box.hidden);
    more.textContent = box.hidden ? (es ? 'Leer más' : 'Read more') : (es ? 'Ver menos' : 'Show less');
  }
});
