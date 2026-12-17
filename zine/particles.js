// Particle fields behind spreads. Opt in per spread with data-particles="mode".
// Modes: drift, anneal, swarm, search, repel, rain, tour. Particles are square dots on a coarse grid,
// drawn in the foreground colour at low opacity, so they sit under the text like the dithered images.
// Only spreads on screen animate. With reduced motion, each field draws one still frame.

const CELL = 4; // CSS pixels per particle dot
const reduced = matchMedia('(prefers-reduced-motion: reduce)').matches;

function rng(seed) {
  let s = seed >>> 0 || 1;
  return () => ((s = (s * 1664525 + 1013904223) >>> 0) / 4294967296);
}

const MODES = {
  // A flow field: dots follow a slowly turning current, like search wandering a landscape.
  drift: {
    init(f) { f.p = Array.from({ length: Math.round(f.w * f.h / 520) }, () => ({ x: f.r() * f.w, y: f.r() * f.h })); },
    step(f, t) {
      for (const p of f.p) {
        const a = Math.sin(p.x * 0.035 + t * 0.0003) * 2 + Math.cos(p.y * 0.041 - t * 0.0002) * 2;
        p.x = (p.x + Math.cos(a) * 0.35 + f.w) % f.w; p.y = (p.y + Math.sin(a) * 0.35 + f.h) % f.h;
      }
      f.clear(); for (const p of f.p) f.dot(p.x, p.y);
    },
  },
  // Simulated annealing: hot dots wander, then the temperature falls and they settle onto a lattice.
  anneal: {
    init(f) {
      f.p = [];
      for (let y = 6; y < f.h - 4; y += 10) for (let x = 6; x < f.w - 4; x += 10) f.p.push({ hx: x, hy: y, x: f.r() * f.w, y: f.r() * f.h });
    },
    step(f, t) {
      const phase = (t / 9000) % 1; const T = phase < 0.15 ? 1 : Math.max(0, 1 - (phase - 0.15) / 0.6);
      for (const p of f.p) {
        p.x += (p.hx - p.x) * 0.04 * (1 - T) + (f.r() - 0.5) * 3 * T;
        p.y += (p.hy - p.y) * 0.04 * (1 - T) + (f.r() - 0.5) * 3 * T;
      }
      f.clear(); for (const p of f.p) f.dot(p.x, p.y);
    },
  },
  // Task allocation: dots drift to the nearest of a few moving tasks.
  swarm: {
    init(f) {
      f.goals = Array.from({ length: 5 }, (_, i) => ({ a: f.r() * 6.28, s: 0.00008 + f.r() * 0.0001, rx: 0.25 + 0.2 * f.r(), ry: 0.2 + 0.2 * f.r(), i }));
      f.p = Array.from({ length: Math.round(f.w * f.h / 640) }, () => ({ x: f.r() * f.w, y: f.r() * f.h, vx: 0, vy: 0 }));
    },
    step(f, t) {
      const g = f.goals.map((q) => ({ x: f.w * (0.5 + q.rx * Math.cos(q.a + t * q.s * (q.i % 2 ? 1 : -1))), y: f.h * (0.5 + q.ry * Math.sin(q.a * 1.3 + t * q.s)) }));
      for (const p of f.p) {
        let best = g[0], d = Infinity;
        for (const q of g) { const e = (q.x - p.x) ** 2 + (q.y - p.y) ** 2; if (e < d) { d = e; best = q; } }
        p.vx = p.vx * 0.94 + (best.x - p.x) * 0.0009 + (f.r() - 0.5) * 0.25;
        p.vy = p.vy * 0.94 + (best.y - p.y) * 0.0009 + (f.r() - 0.5) * 0.25;
        p.x += p.vx; p.y += p.vy;
      }
      f.clear(); for (const p of f.p) f.dot(p.x, p.y);
    },
  },
  // Backtracking search: walkers branch and leave fading trails, and dead ends are abandoned.
  search: {
    init(f) { f.p = Array.from({ length: 14 }, () => ({ x: f.w / 2, y: f.h * 0.15, dx: 0, dy: 1, life: 0 })); },
    step(f) {
      f.fade(0.03);
      for (const p of f.p) {
        if (f.r() < 0.06) { const turn = f.r() < 0.5 ? 1 : -1; [p.dx, p.dy] = [p.dy * turn, -p.dx * turn]; if (p.dy < 0) p.dy = -p.dy; }
        p.x += p.dx * 0.6; p.y += p.dy * 0.6; p.life++;
        if (p.y > f.h || p.x < 0 || p.x > f.w || p.life > 180 + f.r() * 200) Object.assign(p, { x: f.w / 2 + (f.r() - 0.5) * f.w * 0.3, y: f.h * 0.15, dx: 0, dy: 1, life: 0 });
        f.dot(p.x, p.y);
      }
    },
  },
  // Constraint satisfaction: dots push each other apart until no two are too close, then get kicked.
  repel: {
    init(f) { f.p = Array.from({ length: Math.min(110, Math.round(f.w * f.h / 900)) }, () => ({ x: f.w * (0.3 + 0.4 * f.r()), y: f.h * (0.3 + 0.4 * f.r()) })); },
    step(f, t) {
      const R = Math.sqrt(f.w * f.h / f.p.length) * 0.9;
      for (const a of f.p) for (const b of f.p) {
        if (a === b) continue;
        const dx = a.x - b.x, dy = a.y - b.y, d = Math.hypot(dx, dy) || 1;
        if (d < R) { const k = (R - d) / d * 0.01; a.x += dx * k; a.y += dy * k; }
      }
      const kick = (t % 11000) < 40;
      for (const p of f.p) {
        if (kick) { p.x = f.w / 2 + (f.r() - 0.5) * f.w * 0.2; p.y = f.h / 2 + (f.r() - 0.5) * f.h * 0.2; }
        p.x = Math.min(f.w - 2, Math.max(2, p.x)); p.y = Math.min(f.h - 2, Math.max(2, p.y));
      }
      f.clear(); for (const p of f.p) f.dot(p.x, p.y);
    },
  },
  // Bits falling in columns, at different speeds.
  rain: {
    init(f) { f.p = Array.from({ length: Math.round(f.w / 5) }, (_, i) => ({ x: i * 5 + 2, y: f.r() * f.h, v: 0.15 + f.r() * 0.5, n: 3 + Math.floor(f.r() * 8) })); },
    step(f) {
      f.clear();
      for (const p of f.p) { p.y += p.v; if (p.y - p.n * 2 > f.h) p.y = 0; for (let k = 0; k < p.n; k++) if ((k * 7 + Math.floor(p.y)) % 3) f.dot(p.x, p.y - k * 2); }
    },
  },
  // A tour: fixed cities and one travelling dot drawing the route, which keeps being redrawn.
  tour: {
    init(f) {
      const pts = Array.from({ length: 22 }, () => ({ x: 6 + f.r() * (f.w - 12), y: 6 + f.r() * (f.h - 12) }));
      const route = [pts.shift()];
      while (pts.length) { const last = route.at(-1); pts.sort((a, b) => Math.hypot(a.x - last.x, a.y - last.y) - Math.hypot(b.x - last.x, b.y - last.y)); route.push(pts.shift()); }
      f.route = route; f.k = 0; f.s = 0;
    },
    step(f) {
      f.fade(0.004);
      const a = f.route[f.k], b = f.route[(f.k + 1) % f.route.length];
      const L = Math.hypot(b.x - a.x, b.y - a.y) || 1;
      for (let i = 0; i < 3; i++) { f.s += 0.5; f.dot(a.x + (b.x - a.x) * Math.min(1, f.s / L), a.y + (b.y - a.y) * Math.min(1, f.s / L)); }
      if (f.s >= L) { f.k = (f.k + 1) % f.route.length; f.s = 0; if (f.k === 0) f.clear(); }
      for (const c of f.route) { f.dot(c.x, c.y); f.dot(c.x + 1, c.y); f.dot(c.x, c.y + 1); f.dot(c.x + 1, c.y + 1); }
    },
  },
};

// One canvas for the whole page, fixed behind the content. It takes the mode of the spread in view.
export function startParticles() {
  const sections = [...document.querySelectorAll('[data-particles]')];
  if (!sections.length) return;
  const canvas = document.createElement('canvas');
  canvas.className = 'z-particles';
  canvas.setAttribute('aria-hidden', 'true');
  canvas.style.cssText = 'position:fixed;inset:0;width:100vw;height:100vh;z-index:-1;pointer-events:none;image-rendering:pixelated';
  document.body.prepend(canvas);
  // The body paints the same colour as the page, which would hide a canvas behind it. Let the page colour show through instead.
  document.documentElement.style.backgroundColor = getComputedStyle(document.body).backgroundColor;
  document.body.style.background = 'transparent';
  const ctx = canvas.getContext('2d', { alpha: true });
  const f = { r: rng(17), mode: null, alpha: 0 };
  let current = null;
  f.clear = () => ctx.clearRect(0, 0, f.w, f.h);
  f.fade = (a) => { ctx.globalCompositeOperation = 'destination-out'; ctx.globalAlpha = 1; ctx.fillStyle = `rgba(0,0,0,${a})`; ctx.fillRect(0, 0, f.w, f.h); ctx.globalCompositeOperation = 'source-over'; };
  // Dots are collected and drawn in one batch per frame.
  let batch = [];
  f.dot = (x, y) => { batch.push(Math.round(x), Math.round(y)); };
  // Text stays clear: dots that would land on a paragraph, heading, table or caption are not drawn.
  let mask = [];
  const TEXT = 'p, h1, h2, h3, li, dt, dd, td, th, figcaption, blockquote, label, .z-prose, .k-table';
  const measure = () => {
    const pad = 10;
    mask = [];
    for (const el of document.querySelectorAll(TEXT)) {
      const r = el.getBoundingClientRect();
      if (r.bottom < 0 || r.top > innerHeight || !r.width) continue;
      mask.push([(r.left - pad) / CELL, (r.top - pad) / CELL, (r.right + pad) / CELL, (r.bottom + pad) / CELL]);
    }
  };
  const clear = (x, y) => { for (const m of mask) if (x >= m[0] && x <= m[2] && y >= m[1] && y <= m[3]) return false; return true; };
  const flush = () => {
    ctx.globalAlpha = f.alpha; ctx.fillStyle = f.colour; ctx.beginPath();
    for (let i = 0; i < batch.length; i += 2) if (clear(batch[i], batch[i + 1])) ctx.rect(batch[i], batch[i + 1], 1, 1);
    ctx.fill(); batch = [];
  };
  const resize = () => {
    measure();
    f.w = canvas.width = Math.max(1, Math.round(innerWidth / CELL));
    f.h = canvas.height = Math.max(1, Math.round(innerHeight / CELL));
    f.colour = getComputedStyle(document.body).color;
    if (f.mode) f.mode.init(f);
  };
  const use = (section) => {
    const mode = MODES[section.dataset.particles] ?? MODES.drift;
    if (mode === f.mode) return;
    f.mode = mode; f.alpha = 0; f.clear(); mode.init(f); measure();
  };
  resize();
  use(sections[0]);
  const step = (t) => { f.mode.step(f, t); flush(); for (const m of mask) ctx.clearRect(m[0], m[1], m[2] - m[0], m[3] - m[1]); };
  if (reduced) { measure(); f.alpha = 0.24; for (let i = 0; i < 240; i++) { batch = []; step(4000 + i * 16); } return; }
  // The spread that covers the middle of the screen sets the mode.
  const io = new IntersectionObserver((entries) => {
    for (const e of entries) if (e.isIntersecting) current = e.target;
    if (current) use(current);
  }, { rootMargin: '-50% 0px -50% 0px' });
  sections.forEach((s) => io.observe(s));
  let resizeTimer;
  addEventListener('resize', () => { clearTimeout(resizeTimer); resizeTimer = setTimeout(resize, 150); });
  // Rest while the page scrolls, so the scroll itself stays smooth. Run at 30 frames a second otherwise.
  let scrolling = 0;
  let measured = true;
  addEventListener('scroll', () => { scrolling = performance.now(); measured = false; }, { passive: true });
  let last = 0;
  const frame = (t) => {
    requestAnimationFrame(frame);
    if (document.hidden || t - last < 33 || t - scrolling < 120) return;
    if (scrolling && !measured) { measure(); f.clear(); measured = true; }
    last = t;
    f.alpha = Math.min(0.24, f.alpha + 0.02);
    step(t);
  };
  requestAnimationFrame(frame);
}
