const DATA = {"nodes": [["Manual", "skill"], ["Automation", "skill"], ["Python", "skill"], ["Selenium", "skill"], ["Jira", "skill"], ["Git", "skill"], ["XPath", "skill"], ["Regression", "skill"], ["Bug found", "bug"], ["Retest", "skill"]]};
const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
const $ = (s, el = document) => el.querySelector(s);
const $$ = (s, el = document) => [...el.querySelectorAll(s)];

// Loader (always hides, even if something is slow)
const hideLoader = () => $('#loader').classList.add('done');
addEventListener('load', () => setTimeout(hideLoader, reduce ? 0 : 700));
setTimeout(hideLoader, 3000);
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
    t.textContent = 'Placeholder link: edit build.py (see the top of the file) and rebuild.';
    t.classList.add('show'); setTimeout(() => t.classList.remove('show'), 2800);
  }
});

// Card tilt (desktop only)
if (!reduce && matchMedia('(hover: hover)').matches) {
  $$('[data-tilt]').forEach(el => {
    el.addEventListener('mousemove', e => {
      const r = el.getBoundingClientRect(), x = (e.clientX - r.left) / r.width - .5, y = (e.clientY - r.top) / r.height - .5;
      el.style.transform = `perspective(800px) rotateX(${-y * 8}deg) rotateY(${x * 8}deg) translateZ(6px)`;
    });
    el.addEventListener('mouseleave', () => el.style.transform = '');
  });
}

/* ===================== 3D SCENE (Three.js) =====================
   A wireframe "test graph": glowing core, counter-rotating shells, orbit rings,
   skill nodes linked to the core, one red "bug" node that flickers, and a star field.
   Drag to spin, mouse for parallax, scroll to push the scene back. */
(function () {
  if (!window.THREE) return;
  const cv = $('#gl'); let renderer;
  try { renderer = new THREE.WebGLRenderer({ canvas: cv, antialias: true, alpha: true }); } catch (_) { return; }
  renderer.setPixelRatio(Math.min(devicePixelRatio, 2));
  const scene = new THREE.Scene();
  scene.fog = new THREE.FogExp2(0x050b18, 0.035);
  const cam = new THREE.PerspectiveCamera(55, 1, .1, 200); cam.position.z = 10;
  const MINT = 0x10f5a0, BLUE = 0x3b82f6, RED = 0xff5d5d;
  const root = new THREE.Group(); scene.add(root);

  const wire = (geo, color, op) => new THREE.Mesh(geo, new THREE.MeshBasicMaterial({ color, wireframe: true, transparent: true, opacity: op }));
  const shellA = wire(new THREE.IcosahedronGeometry(1.9, 1), MINT, .5);
  const shellB = wire(new THREE.IcosahedronGeometry(2.5, 0), BLUE, .28);
  const crystal = wire(new THREE.OctahedronGeometry(1.0, 0), 0xffffff, .55);
  const glow = new THREE.Mesh(new THREE.SphereGeometry(.42, 24, 24), new THREE.MeshBasicMaterial({ color: MINT }));
  const halo = new THREE.Mesh(new THREE.SphereGeometry(.8, 24, 24), new THREE.MeshBasicMaterial({ color: MINT, transparent: true, opacity: .12 }));
  root.add(shellA, shellB, crystal, glow, halo);

  const rings = [0, 1, 2].map(i => {
    const r = new THREE.Mesh(new THREE.TorusGeometry(3.1 + i * .55, .012, 8, 160),
      new THREE.MeshBasicMaterial({ color: i === 1 ? BLUE : MINT, transparent: true, opacity: .4 }));
    r.rotation.set(Math.PI / 2 + (i - 1) * .55, i * .8, 0); root.add(r); return r;
  });

  // Labels as sprites
  function label(text, color) {
    const c = document.createElement('canvas'); c.width = 320; c.height = 84;
    const x = c.getContext('2d'), css = '#' + color.toString(16).padStart(6, '0');
    x.fillStyle = 'rgba(5,16,30,.82)'; x.strokeStyle = css; x.lineWidth = 3;
    x.beginPath(); x.roundRect ? x.roundRect(6, 6, 308, 72, 22) : x.rect(6, 6, 308, 72); x.fill(); x.stroke();
    x.fillStyle = css; x.font = '600 34px Segoe UI, Arial, sans-serif'; x.textAlign = 'center'; x.textBaseline = 'middle';
    x.fillText(text, 160, 44);
    const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: new THREE.CanvasTexture(c), transparent: true, depthWrite: false }));
    s.scale.set(1.9, .5, 1); return s;
  }
  const nodes = [], linePts = [], N = DATA.nodes.length;
  DATA.nodes.forEach(([text, kind], i) => {
    const col = kind === 'bug' ? RED : MINT;
    const y = 1 - (i + .5) / N * 2, rad = Math.sqrt(1 - y * y), th = i * 2.399963;   // fibonacci sphere
    const R = 4.4, p = new THREE.Vector3(Math.cos(th) * rad * R, y * R * .85, Math.sin(th) * rad * R);
    const dot = new THREE.Mesh(new THREE.SphereGeometry(kind === 'bug' ? .17 : .11, 16, 16), new THREE.MeshBasicMaterial({ color: col }));
    const lab = label(text, col);
    dot.position.copy(p); lab.position.copy(p).add(new THREE.Vector3(0, .42, 0));
    root.add(dot, lab); nodes.push({ dot, kind });
    linePts.push(new THREE.Vector3(), p.clone());
  });
  root.add(new THREE.LineSegments(new THREE.BufferGeometry().setFromPoints(linePts),
    new THREE.LineBasicMaterial({ color: MINT, transparent: true, opacity: .22 })));

  // Star field
  const M = 1100, pos = new Float32Array(M * 3);
  for (let i = 0; i < M * 3; i++) pos[i] = (Math.random() - .5) * 60;
  const sg = new THREE.BufferGeometry(); sg.setAttribute('position', new THREE.BufferAttribute(pos, 3));
  const stars = new THREE.Points(sg, new THREE.PointsMaterial({ color: 0x9fe8ff, size: .05, transparent: true, opacity: .75 }));
  scene.add(stars);

  // Layout + input
  let desk = true;
  function resize() {
    const w = innerWidth, h = innerHeight; desk = w > 860;
    renderer.setSize(w, h, false); cam.aspect = w / h; cam.updateProjectionMatrix();
    root.scale.setScalar(desk ? 1 : .62);
  }
  resize(); addEventListener('resize', resize);
  let mx = 0, my = 0, dragX = 0, dragY = 0, vx = 0, vy = 0, drag = false, px = 0, py = 0, scrollP = 0;
  addEventListener('pointermove', e => { mx = e.clientX / innerWidth - .5; my = e.clientY / innerHeight - .5; });
  cv.addEventListener('pointerdown', e => { drag = true; px = e.clientX; py = e.clientY; });
  addEventListener('pointerup', () => drag = false);
  addEventListener('pointermove', e => { if (!drag) return; vy = (e.clientX - px) * .006; vx = (e.clientY - py) * .006; px = e.clientX; py = e.clientY; });
  // The hero text sits above the canvas, so also allow spinning from the empty right side
  $('.hero-side').style.pointerEvents = 'none';
  addEventListener('scroll', () => { scrollP = Math.min(scrollY / innerHeight, 2); }, { passive: true });

  const clock = new THREE.Clock(); let tx = 0, ty = 0;
  function frame() {
    const t = clock.getElapsedTime();
    const spin = reduce ? 0 : 1;
    dragY += vy; dragX += vx; vx *= .94; vy *= .94;
    root.rotation.y = dragY + t * .12 * spin; root.rotation.x = dragX + (reduce ? 0 : Math.sin(t * .3) * .12) + my * .35;
    shellA.rotation.y = t * .25 * spin; shellA.rotation.x = t * .15 * spin;
    shellB.rotation.y = -t * .18 * spin; shellB.rotation.z = t * .1 * spin;
    crystal.rotation.y = t * .9 * spin; crystal.rotation.x = t * .6 * spin;
    rings.forEach((r, i) => r.rotation.z += (.002 + i * .0015) * spin);
    const pulse = 1 + Math.sin(t * 2.2) * .14 * spin; glow.scale.setScalar(pulse); halo.scale.setScalar(1 + Math.sin(t * 2.2 + 1) * .2 * spin);
    nodes.forEach((n, i) => {
      if (n.kind === 'bug') { const f = reduce ? 1 : (Math.sin(t * 9) > .55 ? 1.9 : 1); n.dot.scale.setScalar(f); }
      else n.dot.scale.setScalar(1 + Math.sin(t * 2 + i) * .15 * spin);
    });
    stars.rotation.y = t * .01 * spin;
    // Scene sits right of the hero text on desktop, drifts left and back on scroll
    tx = desk ? 3.1 * (1 - Math.min(scrollP, 1)) - 0.0 : 0;
    ty = desk ? 0 : 2.3 * (1 - Math.min(scrollP, 1));
    root.position.x += (tx - root.position.x) * .06; root.position.y += (ty + scrollP * .6 - root.position.y) * .06;
    cam.position.x += (mx * 1.4 - cam.position.x) * .05; cam.position.y += (-my * 1.0 - cam.position.y) * .05;
    cam.position.z = 10 + scrollP * 2.2; cam.lookAt(0, 0, 0);
    cv.style.opacity = Math.max(.22, 1 - scrollP * .55);
    renderer.render(scene, cam);
    if (!reduce) requestAnimationFrame(frame);
  }
  if (reduce) { frame(); addEventListener('resize', frame); addEventListener('scroll', frame, { passive: true }); }
  else {
    frame();
    document.addEventListener('visibilitychange', () => { if (!document.hidden) { clock.getDelta(); } });
  }
})();
