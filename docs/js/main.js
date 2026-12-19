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
