/* Shared entrance motion: children of [data-reveal] rise in, staggered, once. Content stays visible without JS. */
(function () {
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  document.documentElement.classList.add('js');
  if (reduce || !('IntersectionObserver' in window)) { document.documentElement.classList.add('no-motion'); return; }
  const io = new IntersectionObserver((entries) => {
    entries.forEach((e) => {
      if (!e.isIntersecting) return;
      const kids = e.target.matches('[data-reveal-self]') ? [e.target] : Array.from(e.target.children);
      kids.forEach((k, i) => { k.style.transitionDelay = (i * 75) + 'ms'; k.classList.add('is-in'); });
      io.unobserve(e.target);
    });
  }, { rootMargin: '0px 0px -12% 0px' });
  const go = () => document.querySelectorAll('[data-reveal]').forEach((el) => {
    (el.matches('[data-reveal-self]') ? [el] : Array.from(el.children)).forEach((k) => k.classList.add('rv'));
    io.observe(el);
  });
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', go); else go();
})();
