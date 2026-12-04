#!/usr/bin/env python3
"""
Ashim Hasan: QA portfolio generator.
Run:  python build.py          -> creates the dist/ folder (index.html, style.css, script.js)
Preview:  python build.py --serve   -> builds, then opens http://localhost:8000
Deploy: upload everything inside dist/ (plus your assets/ CV) to GitHub Pages.

Edit only the PROFILE section below. Everything else is the generator.
"""
import json
import shutil
import sys
from html import escape as e
from pathlib import Path

# ============================ PROFILE (EDIT ME) ============================
GITHUB = "YOUR-GITHUB-USERNAME"
LINKEDIN = "YOUR-LINKEDIN-USERNAME"
GRAD_YEAR = "[ADD YEAR]"
CV_FILE = "assets/Ashim-Hasan-CV-PLACEHOLDER.pdf"
EMAIL = "ashim9832849100@gmail.com"
PHONE_TEL, PHONE_SHOW = "+919832849100", "+91 9832849100"
LOCATION = "Nalhati, Birbhum, West Bengal, India"  # public site: keep it general

NAME = "Ashim Hasan"
ROLE = "Software Tester | QA Engineer"
TAGLINE = "Finding bugs. Ensuring quality. Building better software."
LEAD = ("Computer Science and Engineering graduate passionate about Software Quality Assurance, "
        "Manual Testing and Automation Testing using Python and Selenium.")
ABOUT = [
    "I am a software tester with a B.Tech in Computer Science and Engineering. I practise on real "
    "websites and demo applications: writing test cases, reporting defects and automating repeat "
    "checks with Python and Selenium.",
    "I am looking for roles as a Manual Tester, QA Tester, Software Test Engineer or Junior "
    "Automation Tester, where I can keep learning and help ship better software.",
]
SKILLS = {
    "Manual testing": ["SDLC", "STLC", "Functional", "Regression", "Smoke", "Sanity", "Black Box",
                       "Test Case Design", "Bug Reporting", "Jira Basics"],
    "Automation testing": ["Python", "Selenium WebDriver", "XPath", "CSS Selectors",
                           "Login Automation", "Web App Testing"],
    "Tools": ["PyCharm", "VS Code", "Git", "GitHub", "Chrome DevTools"],
}
# (tag, title, summary, bullets, badges, view_link, repo_slug)
PROJECTS = [
    ("Manual + Automation", "ResCount AI: Website Testing", "Practice testing of a website's login and OTP flow.",
     ["Login page, valid and invalid scenarios", "Email and password validation", "OTP verification flow",
      "UI and functional testing", "Bug reporting, retesting and regression"],
     ["Python", "Selenium", "PyCharm"], "#placeholder", "rescount-ai-testing"),
    ("Manual", "Doc2Go: Healthcare Website Testing", "Manual testing of a healthcare website.",
     ["Website functionality testing", "Doctor listing verification", "UI and navigation testing",
      "Form validation", "Functional test scenarios and bug reporting"],
     ["Test Cases", "Bug Reports"], "https://doc2go.in/", "doc2go-testing"),
    ("Automation", "SauceDemo: E-commerce Automation", "Selenium scripts for a public demo shopping site.",
     ["Login and invalid login validation", "Product sorting", "Add to and remove from cart",
      "Checkout process", "XPath and CSS locator practice"],
     ["Python", "Selenium WebDriver", "PyCharm"], "https://www.saucedemo.com/", "saucedemo-automation"),
    ("Manual", "Login Functionality Testing", "A manual test suite and defect log for a login feature.",
     ["Positive and negative test cases", "Valid, invalid and empty inputs", "Expected vs actual result",
      "Defect documentation", "Severity and priority classification"],
     ["Test Cases", "Bug Reporting"], "#placeholder", "login-testing"),
]
TESTCASES = [
    ("TC_01", "Valid login", "Enter valid username and password, click Login", "User reaches the dashboard", "Positive"),
    ("TC_02", "Invalid password", "Valid username, wrong password, click Login", "Error message shown, no login", "Negative"),
    ("TC_03", "Empty fields", "Leave both fields blank, click Login", "Required-field validation shown", "Negative"),
    ("TC_04", "Invalid email format", 'Enter "abc" in the email field', "Email format error shown", "Negative"),
]
BUG = [
    ("Bug ID", "BUG_001 (sample)"),
    ("Title", "No error message when login is submitted with empty fields"),
    ("Steps", "1. Open the login page. 2. Leave both fields empty. 3. Click Login."),
    ("Expected", "A required-field message is displayed."),
    ("Actual", "Nothing happens."),
    ("Severity / Priority", "Medium / Medium"),
    ("Status", "New"),
]
EDU = ("B.Tech in Computer Science and Engineering",
       "Government College of Engineering and Textile Technology, Berhampore")
# Nodes orbiting the 3D core. kind: "skill" (mint) or "bug" (red, flickers)
NODES = [("Manual", "skill"), ("Automation", "skill"), ("Python", "skill"), ("Selenium", "skill"),
         ("Jira", "skill"), ("Git", "skill"), ("XPath", "skill"), ("Regression", "skill"),
         ("Bug found", "bug"), ("Retest", "skill")]
# ===========================================================================

FAVICON = ("data:image/svg+xml,<svg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 100 100%22>"
           "<rect width=%22100%22 height=%22100%22 rx=%2220%22 fill=%22%23050b18%22/>"
           "<text y=%2272%22 x=%2216%22 font-size=%2260%22 fill=%22%2310f5a0%22>✓</text></svg>")


def badges(items):
    return '<ul class="badges">' + "".join(f"<li>{e(i)}</li>" for i in items) + "</ul>"


def project(p):
    tag, title, summ, bullets, bdg, view, slug = p
    ext = ' target="_blank" rel="noopener"' if view.startswith("http") else ""
    lis = "".join(f"<li>{e(b)}</li>" for b in bullets)
    return (f'<article class="glass proj" data-tilt><span class="tag">{e(tag)}</span><h3>{e(title)}</h3>'
            f'<p>{e(summ)}</p><ul class="list">{lis}</ul>{badges(bdg)}'
            f'<a class="btn small" href="{view}"{ext}>View Project</a>'
            f'<a class="btn small" href="https://github.com/{GITHUB}/{slug}" target="_blank" rel="noopener">GitHub Repository</a></article>')


def build_html():
    manual, auto, tools = (len(SKILLS[k]) for k in SKILLS)
    stats = [(manual, "manual testing skills"), (auto, "automation skills"), (tools, "tools"),
             (len(PROJECTS), "practice projects")]
    stat_html = "".join(f'<div class="glass"><b data-count="{n}">0</b><span>{e(l)}</span></div>' for n, l in stats)
    skill_html = "".join(f'<div class="glass" data-tilt><h3>{e(k)}</h3>{badges(v)}</div>' for k, v in SKILLS.items())
    rows = "".join("<tr>" + "".join(f"<td>{e(c)}</td>" for c in r) + "</tr>" for r in TESTCASES)
    bug = "".join(f"<dt>{e(k)}</dt><dd>{e(v)}</dd>" for k, v in BUG)
    about = "".join(f"<p>{e(p)}</p>" for p in ABOUT)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(NAME)} | {e(ROLE.replace('|', '&').replace('&', 'and'))}</title>
<meta name="description" content="Portfolio of {e(NAME)}, a B.Tech CSE graduate seeking Manual Testing and Automation Testing roles. Python, Selenium, Jira, test cases and bug reports.">
<meta name="theme-color" content="#050b18">
<link rel="icon" href="{FAVICON}">
<script>document.documentElement.classList.add('js')</script>
<link rel="stylesheet" href="style.css">
</head>
<body>
<div id="loader" aria-hidden="true"><div class="ring"></div><p>Running test suite...</p></div>
<canvas id="gl" aria-hidden="true"></canvas>
<div id="toast" role="status"></div>

<header class="nav">
  <a class="brand" href="#home">{e(NAME)}</a>
  <button class="burger" aria-label="Open menu" aria-expanded="false">Menu</button>
  <nav id="menu">
    <a href="#about">About</a><a href="#skills">Skills</a><a href="#projects">Projects</a>
    <a href="#testcases">Test Cases</a><a href="#bugs">Bug Report</a><a href="#education">Education</a>
    <a href="#contact" class="pill">Contact</a>
  </nav>
</header>

<main>
<section id="home" class="hero">
  <div class="hero-text">
    <h1>{e(NAME.upper())}</h1>
    <p class="role">{e(ROLE)}</p>
    <p class="tagline">&ldquo;{e(TAGLINE)}&rdquo;</p>
    <p class="lead">{e(LEAD)}</p>
    <div class="btns">
      <a class="btn primary" href="{CV_FILE}" download>Download CV</a>
      <a class="btn" href="#projects">Explore Projects</a>
      <a class="btn" href="#contact">Contact Me</a>
    </div>
  </div>
  <div class="hero-side" aria-hidden="true">
    <pre class="panel p1">driver.get("https://www.saucedemo.com/")
driver.find_element(By.ID, "user-name")</pre>
    <pre class="panel p2">assert "inventory" in driver.current_url
<span class="ok">// expected == actual  PASS</span></pre>
    <pre class="panel p3">New &rarr; Assigned &rarr; Open
&rarr; Fixed &rarr; Retest &rarr; Closed</pre>
    <p class="hint">Move your mouse. Drag to spin.</p>
  </div>
</section>

<section id="about" class="reveal"><h2>About me</h2><div class="two">{about}</div></section>

<section id="skills" class="reveal"><h2>Skills</h2>
  <div class="stats">{stat_html}</div>
  <div class="grid3">{skill_html}</div>
</section>

<section id="projects" class="reveal"><h2>Projects</h2>
  <p class="muted">Hands-on practice projects. No production bugs or results are claimed.</p>
  <div class="grid2">{"".join(project(p) for p in PROJECTS)}</div>
</section>

<section id="testcases" class="reveal"><h2>Test cases</h2>
  <p class="muted">Sample format for a login page. Replace with your own test cases.</p>
  <div class="scroll glass"><table>
    <thead><tr><th>ID</th><th>Scenario</th><th>Steps</th><th>Expected result</th><th>Type</th></tr></thead>
    <tbody>{rows}</tbody></table></div>
</section>

<section id="bugs" class="reveal"><h2>Bug report</h2>
  <p class="muted">A sample showing how I document defects. This is an example, not a real defect.</p>
  <div class="glass"><dl>{bug}</dl></div>
</section>

<section id="education" class="reveal"><h2>Education</h2>
  <div class="glass"><h3>{e(EDU[0])}</h3><p>{e(EDU[1])}</p><p class="muted">Graduation year: {e(GRAD_YEAR)}</p></div>
</section>

<section id="contact" class="reveal"><h2>Contact me</h2>
  <div class="glass contact">
    <p><span class="muted">Email</span><a href="mailto:{EMAIL}">{EMAIL}</a></p>
    <p><span class="muted">Phone</span><a href="tel:{PHONE_TEL}">{e(PHONE_SHOW)}</a></p>
    <p><span class="muted">Location</span><span>{e(LOCATION)}</span></p>
    <div class="btns">
      <a class="btn primary" href="mailto:{EMAIL}">Send email</a>
      <a class="btn" href="https://github.com/{GITHUB}" target="_blank" rel="noopener">GitHub</a>
      <a class="btn" href="https://www.linkedin.com/in/{LINKEDIN}" target="_blank" rel="noopener">LinkedIn</a>
    </div>
  </div>
</section>
</main>

<footer><p>&copy; <span id="year">2026</span> {e(NAME)}. {e(ROLE)}.</p><a href="#home">Back to top</a></footer>
<script src="https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js"></script>
<script src="script.js"></script>
</body>
</html>
"""


CSS = r"""
:root{--bg:#050b18;--text:#f4f8ff;--muted:#8fa6c4;--g:#10f5a0;--bug:#ff5d5d;--glass:rgba(12,26,50,.62);--edge:rgba(16,245,160,.26)}
*{box-sizing:border-box}
html{scroll-behavior:smooth;scroll-padding-top:72px}
body{margin:0;background:radial-gradient(1200px 700px at 78% 8%,#0c2147 0%,var(--bg) 60%) fixed;color:var(--text);font:16px/1.65 "Segoe UI",system-ui,-apple-system,Roboto,Arial,sans-serif;overflow-x:hidden}
a{color:inherit;text-decoration:none}
:focus-visible{outline:2px solid var(--g);outline-offset:3px}
h1,h2,h3{line-height:1.15;margin:0 0 .6em}
h1{font-size:clamp(2.6rem,7.5vw,5rem);letter-spacing:.02em;text-shadow:0 0 30px rgba(16,245,160,.35)}
h2{font-size:clamp(1.6rem,3.5vw,2.3rem);margin-bottom:.4em;text-shadow:0 0 18px rgba(16,245,160,.35)}
h3{font-size:1.1rem}
section{max-width:1100px;margin:0 auto;padding:4.5rem 1.25rem 1rem;position:relative;z-index:1}
.muted{color:var(--muted)}
#gl{position:fixed;inset:0;width:100%;height:100%;z-index:0;cursor:grab;transition:opacity .3s}
#gl:active{cursor:grabbing}
#loader{position:fixed;inset:0;z-index:100;background:var(--bg);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:1rem;transition:opacity .5s,visibility .5s}
#loader.done{opacity:0;visibility:hidden}
.ring{width:64px;height:64px;border:3px solid rgba(16,245,160,.15);border-top-color:var(--g);border-radius:50%;box-shadow:0 0 24px rgba(16,245,160,.4);animation:rot 1s linear infinite}
@keyframes rot{to{transform:rotate(360deg)}}
#loader p{color:var(--g);font-family:Consolas,monospace;margin:0}
#toast{position:fixed;left:50%;bottom:1.5rem;transform:translate(-50%,30px);z-index:50;background:#0b2a22;border:1px solid var(--g);color:var(--text);padding:.7rem 1.1rem;border-radius:10px;opacity:0;pointer-events:none;transition:.3s;max-width:90vw;text-align:center}
#toast.show{opacity:1;transform:translate(-50%,0)}
.nav{position:sticky;top:0;z-index:20;display:flex;justify-content:space-between;align-items:center;padding:.8rem 1.25rem;background:rgba(5,11,24,.75);backdrop-filter:blur(12px);border-bottom:1px solid var(--edge)}
.brand{font-weight:700;color:var(--g);text-shadow:0 0 12px rgba(16,245,160,.5)}
nav{display:flex;gap:1.1rem;align-items:center;font-size:.92rem}
nav a{color:var(--muted);transition:color .2s}nav a:hover,nav a.active{color:var(--g)}
nav .pill{border:1px solid var(--g);color:var(--g);padding:.25rem .9rem;border-radius:99px}
.burger{display:none;background:none;border:1px solid var(--edge);color:var(--text);padding:.35rem .8rem;border-radius:6px;font:inherit}
.hero{display:grid;grid-template-columns:1.1fr .9fr;gap:2rem;align-items:center;min-height:92vh;padding-top:3rem;pointer-events:none}
.hero a,.hero .btns{pointer-events:auto}
.role{font-size:1.15rem;letter-spacing:.14em;color:var(--g);font-weight:600;margin:0 0 1rem}
.tagline{font-style:italic;font-size:1.15rem;margin:0 0 .8rem}
.lead{max-width:34rem;color:#c3d3ea}
.btns{display:flex;flex-wrap:wrap;gap:.8rem;margin:1.4rem 0 0}
.btn{display:inline-block;border:1px solid var(--edge);background:var(--glass);padding:.65rem 1.3rem;border-radius:10px;font-weight:600;box-shadow:0 5px 0 rgba(16,245,160,.18),0 10px 24px rgba(0,0,0,.35);transition:transform .15s,box-shadow .15s,border-color .2s}
.btn:hover{transform:translateY(-3px);border-color:var(--g);box-shadow:0 8px 0 rgba(16,245,160,.25),0 0 24px rgba(16,245,160,.35)}
.btn:active{transform:translateY(3px);box-shadow:0 1px 0 rgba(16,245,160,.25)}
.btn.primary{background:var(--g);color:#032016;border-color:var(--g);box-shadow:0 5px 0 #0a9c66,0 0 28px rgba(16,245,160,.4)}
.btn.small{padding:.35rem .9rem;font-size:.88rem;margin:.7rem .5rem 0 0}
.hero-side{position:relative;height:420px}
.panel{position:absolute;margin:0;padding:.8rem 1rem;background:var(--glass);border:1px solid var(--edge);border-radius:10px;backdrop-filter:blur(8px);font:.76rem/1.6 Consolas,"Courier New",monospace;color:#c8ffe9;box-shadow:0 0 22px rgba(16,245,160,.15);animation:float 6s ease-in-out infinite}
.p1{top:0;right:0}.p2{bottom:14%;left:-6%;animation-delay:-2s}.p3{bottom:-2%;right:4%;animation-delay:-4s}
.ok{color:var(--g)}
.hint{position:absolute;left:50%;top:48%;transform:translateX(-50%);margin:0;color:var(--muted);font-size:.8rem;opacity:.0}
@keyframes float{50%{transform:translateY(-12px)}}
.glass{background:var(--glass);border:1px solid var(--edge);border-radius:16px;padding:1.4rem;backdrop-filter:blur(14px);box-shadow:0 0 26px rgba(16,245,160,.07),0 12px 40px rgba(0,0,0,.35);transition:box-shadow .3s,border-color .3s}
.glass:hover{border-color:var(--g);box-shadow:0 0 30px rgba(16,245,160,.25),0 12px 40px rgba(0,0,0,.35)}
[data-tilt]{transform-style:preserve-3d;will-change:transform}
.two{display:grid;grid-template-columns:1fr 1fr;gap:2rem}
.stats{display:grid;grid-template-columns:repeat(4,1fr);gap:1rem;margin:1.2rem 0}
.stats b{display:block;font-size:2.2rem;color:var(--g);text-shadow:0 0 16px rgba(16,245,160,.5)}
.stats span{color:var(--muted);font-size:.9rem}
.grid3{display:grid;grid-template-columns:repeat(3,1fr);gap:1.2rem}
.grid2{display:grid;grid-template-columns:repeat(2,1fr);gap:1.4rem;margin-top:1rem}
.badges{list-style:none;padding:0;margin:.8rem 0 0;display:flex;flex-wrap:wrap;gap:.45rem}
.badges li{background:rgba(16,245,160,.08);color:var(--g);border:1px solid rgba(16,245,160,.35);border-radius:99px;padding:.15rem .75rem;font-size:.85rem}
.reveal.in .badges li{animation:pop .5s both}
.reveal.in .badges li:nth-child(2){animation-delay:.05s}.reveal.in .badges li:nth-child(3){animation-delay:.1s}.reveal.in .badges li:nth-child(4){animation-delay:.15s}.reveal.in .badges li:nth-child(n+5){animation-delay:.2s}
@keyframes pop{from{opacity:0;transform:scale(.7)}}
.tag{font-size:.85rem;color:var(--g)}
.list{padding-left:1.1rem;margin:.6rem 0;color:#c3d3ea;font-size:.95rem}
.scroll{overflow-x:auto;padding:0}
table{border-collapse:collapse;width:100%;min-width:640px;font-size:.93rem}
th,td{text-align:left;padding:.8rem 1rem;border-bottom:1px solid rgba(16,245,160,.12);vertical-align:top}
th{color:var(--g)}tr:last-child td{border-bottom:0}
dl{margin:0;display:grid;grid-template-columns:11rem 1fr;gap:.6rem 1rem}
dt{color:var(--g);font-weight:600}dd{margin:0}
.contact p{display:flex;gap:1rem;margin:.3rem 0}.contact p>:first-child{min-width:5.5rem}
.contact a:hover{color:var(--g)}
footer{position:relative;z-index:1;margin-top:4rem;padding:1.5rem 1.25rem;border-top:1px solid var(--edge);display:flex;justify-content:space-between;flex-wrap:wrap;gap:.5rem;color:var(--muted);font-size:.9rem}
footer p{margin:0}footer a:hover{color:var(--g)}
.js .reveal{opacity:0;transform:translateY(34px) scale(.98);transition:opacity .8s,transform .8s}
.js .reveal.in{opacity:1;transform:none}
@media(max-width:860px){
  .hero,.two,.grid2,.grid3{grid-template-columns:1fr}.stats{grid-template-columns:repeat(2,1fr)}
  .hero{min-height:auto}.hero-side{height:300px}.p2{left:0}.p1{right:0}
  .burger{display:block}
  nav{display:none;position:absolute;top:100%;left:0;right:0;flex-direction:column;align-items:flex-start;background:var(--bg);padding:1rem 1.25rem;border-bottom:1px solid var(--edge)}
  nav.open{display:flex}
  dl{grid-template-columns:1fr;gap:.1rem}dd{margin-bottom:.6rem}
}
@media(prefers-reduced-motion:reduce){
  html{scroll-behavior:auto}
  *,*::before,*::after{animation:none!important;transition:none!important}
  .js .reveal{opacity:1;transform:none}
}
"""

JS = r"""
const DATA = __DATA__;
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
"""


def build():
    out = Path(__file__).with_name("dist")
    out.mkdir(exist_ok=True)
    (out / "index.html").write_text(build_html(), encoding="utf-8")
    (out / "style.css").write_text(CSS.strip() + "\n", encoding="utf-8")
    data = json.dumps({"nodes": NODES})
    (out / "script.js").write_text(JS.strip().replace("__DATA__", data) + "\n", encoding="utf-8")
    assets = Path(__file__).with_name("assets")
    if assets.is_dir():
        shutil.copytree(assets, out / "assets", dirs_exist_ok=True)
    print(f"Built {out}/  (index.html, style.css, script.js)")
    return out


if __name__ == "__main__":
    folder = build()
    if "--serve" in sys.argv:
        import functools
        import http.server
        import webbrowser
        webbrowser.open("http://localhost:8000")
        h = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(folder))
        http.server.ThreadingHTTPServer(("", 8000), h).serve_forever()
