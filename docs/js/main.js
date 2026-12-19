// Mobile nav
const t = document.querySelector('.nav-toggle'), n = document.getElementById('nav');
if (t && n) t.addEventListener('click', () => {
  const h = document.querySelector('.site-header');
  if (h) n.style.setProperty('--nav-top', Math.round(h.getBoundingClientRect().bottom) + 'px');
  const open = n.classList.toggle('open');
  t.setAttribute('aria-expanded', open);
  document.body.style.overflow = open ? 'hidden' : '';
});
// Reveal on scroll
const io = 'IntersectionObserver' in window && new IntersectionObserver(es => es.forEach(e => {
  if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
}), { rootMargin: '0px 0px -40px 0px' });
document.querySelectorAll('.reveal').forEach(el => io ? io.observe(el) : el.classList.add('in'));
// Photo lightbox: opens in a closable window with previous/next
const links = [...document.querySelectorAll('a[data-lightbox]')];
if (links.length) {
  const lb = document.createElement('div');
  lb.className = 'lb'; lb.setAttribute('role', 'dialog'); lb.setAttribute('aria-modal', 'true'); lb.setAttribute('aria-label', 'Photo viewer');
  lb.innerHTML = '<button class="lb-close" aria-label="Close">&times;</button><button class="lb-prev" aria-label="Previous photo">&#8249;</button>' +
    '<figure><img alt=""><figcaption></figcaption></figure><button class="lb-next" aria-label="Next photo">&#8250;</button>';
  document.body.appendChild(lb);
  const img = lb.querySelector('img'), cap = lb.querySelector('figcaption');
  let i = 0, last = null;
  const show = k => { i = (k + links.length) % links.length; img.src = links[i].href; img.alt = links[i].dataset.caption || '';
    cap.textContent = (links[i].dataset.caption || '') + '  (' + (i + 1) + ' of ' + links.length + ')'; };
  const open = k => { last = document.activeElement; show(k); lb.classList.add('open'); document.body.style.overflow = 'hidden'; lb.querySelector('.lb-close').focus(); };
  const close = () => { lb.classList.remove('open'); document.body.style.overflow = ''; if (last) last.focus(); };
  links.forEach((a, k) => a.addEventListener('click', e => { e.preventDefault(); open(k); }));
  lb.querySelector('.lb-close').addEventListener('click', close);
  lb.querySelector('.lb-prev').addEventListener('click', () => show(i - 1));
  lb.querySelector('.lb-next').addEventListener('click', () => show(i + 1));
  lb.addEventListener('click', e => { if (e.target === lb || e.target.tagName === 'FIGURE') close(); });
  document.addEventListener('keydown', e => { if (!lb.classList.contains('open')) return;
    if (e.key === 'Escape') close(); else if (e.key === 'ArrowLeft') show(i - 1); else if (e.key === 'ArrowRight') show(i + 1); });
  let x0 = null;
  lb.addEventListener('touchstart', e => { x0 = e.touches[0].clientX; }, { passive: true });
  lb.addEventListener('touchend', e => { if (x0 === null) return; const dx = e.changedTouches[0].clientX - x0;
    if (Math.abs(dx) > 50) show(dx < 0 ? i + 1 : i - 1); x0 = null; });
}
