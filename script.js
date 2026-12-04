/* ===== EDIT ME =====
   Your full postal address is kept EMPTY on purpose: this site is public, so anything here can be read by anyone.
   Add it only if you are comfortable with that, e.g. "Nalhati, Gopalpur, Birbhum 721220, West Bengal, India". */
const CONFIG = { fullAddress: "", showFullAddress: false };

const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
const $ = (s, el = document) => el.querySelector(s);
const $$ = (s, el = document) => [...el.querySelectorAll(s)];

// Loader (always hides, even if something is slow)
const hideLoader = () => $('#loader').classList.add('done');
addEventListener('load', () => setTimeout(hideLoader, reduce ? 0 : 700));
setTimeout(hideLoader, 3000);

// Address (only shown in full if you turn it on)
if (CONFIG.showFullAddress && CONFIG.fullAddress) $('#addr').textContent = CONFIG.fullAddress;
$('#year').textContent = new Date().getFullYear();

// Mobile menu
const burger = $('.burger'), menu = $('#menu');
burger.addEventListener('click', () => burger.setAttribute('aria-expanded', menu.classList.toggle('open')));
$$('a', menu).forEach(a => a.addEventListener('click', () => { menu.classList.remove('open'); burger.setAttribute('aria-expanded', 'false'); }));

// Active nav link
const links = $$('a', menu);
const navObs = new IntersectionObserver(es => es.forEach(e => {
  if (e.isIntersecting) links.forEach(l => l.classList.toggle('active', l.getAttribute('href') === '#' + e.target.id));
}), { rootMargin: '-40% 0px -55% 0px' });
$$('main section[id]').forEach(s => navObs.observe(s));

// Reveal sections + animated counters
const count = el => {
  const to = +el.dataset.count; let n = 0;
  if (reduce) { el.textContent = to; return; }
  const t = setInterval(() => { el.textContent = ++n; if (n >= to) clearInterval(t); }, 90);
};
const revObs = new IntersectionObserver(es => es.forEach(e => {
  if (!e.isIntersecting) return;
  e.target.classList.add('in'); $$('[data-count]', e.target).forEach(count); revObs.unobserve(e.target);
}), { threshold: .12 });
$$('.reveal').forEach(s => revObs.observe(s));

// Placeholder links show a message instead of going nowhere
document.addEventListener('click', e => {
  const a = e.target.closest('a'); if (!a) return;
  const h = a.getAttribute('href') || '';
  if (h === '#placeholder' || /YOUR-/.test(h)) {
    e.preventDefault();
    const t = $('#toast');
    t.textContent = 'Placeholder link: replace it in index.html (see README).';
    t.classList.add('show'); setTimeout(() => t.classList.remove('show'), 2800);
  }
});

// Mouse-responsive 3D tilt (desktop only)
if (!reduce && matchMedia('(hover: hover)').matches) {
  $$('[data-tilt]').forEach(el => {
    el.addEventListener('mousemove', e => {
      const r = el.getBoundingClientRect(), x = (e.clientX - r.left) / r.width - .5, y = (e.clientY - r.top) / r.height - .5;
      el.style.transform = `perspective(800px) rotateX(${-y * 10}deg) rotateY(${x * 10}deg) translateZ(6px)`;
    });
    el.addEventListener('mouseleave', () => el.style.transform = '');
  });
  const stage = $('.stage');
  $('#home').addEventListener('mousemove', e => {
    const x = e.clientX / innerWidth - .5, y = e.clientY / innerHeight - .5;
    stage.style.transform = `rotateY(${x * 18}deg) rotateX(${-y * 12}deg)`;
  });
}

// Particle background (light 2D canvas)
const cv = $('#bg'), cx = cv.getContext('2d'); let W, H, P = [];
const size = () => { W = cv.width = innerWidth; H = cv.height = innerHeight; };
size(); addEventListener('resize', size);
const N = innerWidth < 700 ? 28 : 55;
for (let i = 0; i < N; i++) P.push({ x: Math.random() * W, y: Math.random() * H, vx: (Math.random() - .5) * .35, vy: (Math.random() - .5) * .35 });
function draw() {
  cx.clearRect(0, 0, W, H);
  P.forEach((p, i) => {
    if (!reduce) { p.x = (p.x + p.vx + W) % W; p.y = (p.y + p.vy + H) % H; }
    cx.fillStyle = 'rgba(16,245,160,.7)'; cx.beginPath(); cx.arc(p.x, p.y, 1.6, 0, 6.3); cx.fill();
    for (let j = i + 1; j < P.length; j++) {
      const d = Math.hypot(p.x - P[j].x, p.y - P[j].y);
      if (d < 120) { cx.strokeStyle = `rgba(16,245,160,${.14 * (1 - d / 120)})`; cx.beginPath(); cx.moveTo(p.x, p.y); cx.lineTo(P[j].x, P[j].y); cx.stroke(); }
    }
  });
  if (!reduce && !document.hidden) requestAnimationFrame(draw); else if (!reduce) setTimeout(draw, 500);
}
draw();
