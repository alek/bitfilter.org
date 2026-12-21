// The zine layer: builds the contents and the folio from the spreads, and filters the images.
// A spread is any <section class="z-spread" data-title="...">. Nothing else needs registering.
import { enableGridOverlay } from '../bft/bft.js';

const spreads = [...document.querySelectorAll('.z-spread[data-title]')];
spreads.forEach((spread, i) => { spread.id ||= `p${i + 1}`; });

function contentsRow(spread) {
  const i = spreads.indexOf(spread);
  const li = document.createElement('li');
  const a = document.createElement('a');
  a.href = `#${spread.id}`;
  const number = document.createElement('span');
  number.className = 'k-data';
  number.textContent = i + 1;
  const title = document.createElement('span');
  title.textContent = spread.dataset.title;
  const by = document.createElement('span');
  by.className = 'k-note k-quiet';
  by.textContent = spread.dataset.by ?? '';
  a.append(number, title, by);
  li.append(a);
  return li;
}

// With data-part on the spreads, the contents group by part. Without it, they are one list.
function buildContents() {
  const listed = spreads.filter((spread) => !spread.hasAttribute('data-unlisted'));
  const parts = [...new Set(listed.map((spread) => spread.dataset.part).filter(Boolean))];
  for (const list of document.querySelectorAll('[data-contents]')) {
    list.innerHTML = '';
    if (!parts.length) {
      list.classList.add('z-toc', 'z-toc--large');
      list.append(...listed.map(contentsRow));
      continue;
    }
    list.classList.add('z-parts');
    for (const part of parts) {
      const li = document.createElement('li');
      const name = document.createElement('h3');
      name.className = 'k-lead';
      name.textContent = part;
      const rows = document.createElement('ol');
      rows.className = 'z-toc k-note';
      rows.append(...listed.filter((spread) => spread.dataset.part === part).map(contentsRow));
      li.append(name, rows);
      list.append(li);
    }
  }
}

// data-sprite="..##..|.####." draws a bitmap by hand: # is ink, | starts a new row.
function drawSprites() {
  for (const el of document.querySelectorAll('[data-sprite]')) {
    const rows = el.dataset.sprite.split('|');
    const dots = rows.flatMap((row, y) => [...row].map((c, x) => (c === '#' ? `M${x} ${y}h1v1h-1z` : ''))).join('');
    el.innerHTML = `<svg viewBox="0 0 ${rows[0].length} ${rows.length}" shape-rendering="crispEdges"><path fill="currentColor" d="${dots}"/></svg>`;
  }
}

function buildFolio() {
  const name = document.documentElement.dataset.issue ?? document.title;
  const folio = document.createElement('nav');
  folio.className = 'z-folio k-note';
  folio.setAttribute('aria-label', 'Pages');
  folio.innerHTML = `<p><a href="/"></a> <span class="k-quiet" data-where></span></p>
    <div class="k-line" style="--gap:0">
      <a class="k-num" data-count></a>
      <a class="k-btn k-btn--icon" data-go="-1" aria-label="Previous page"><k-icon name="arrow-up"></k-icon></a>
      <a class="k-btn k-btn--icon" data-go="1" aria-label="Next page"><k-icon name="arrow-down"></k-icon></a>
    </div>`;
  folio.querySelector('a').textContent = name;
  const contents = document.querySelector('[data-contents]')?.closest('.z-spread');
  if (contents) folio.querySelector('[data-count]').href = `#${contents.id}`;
  document.body.append(folio);

  let current = 0;
  const show = () => {
    const { title, part } = spreads[current].dataset;
    folio.querySelector('[data-where]').textContent = part ? `${part}: ${title}` : title;
    folio.querySelector('[data-count]').textContent = `${current + 1} of ${spreads.length}`;
    for (const link of folio.querySelectorAll('[data-go]')) {
      const target = spreads[current + Number(link.dataset.go)];
      if (target) link.href = `#${target.id}`; else link.removeAttribute('href');
    }
  };
  // On touch screens the article is a book: one spread at a time, turned by swiping or the arrows,
  // so a swipe is never mistaken for scrolling into the next spread. Elsewhere spreads run on and scroll.
  const paged = matchMedia('(hover: none) and (pointer: coarse)').matches;
  const spreadOf = (id) => {
    const el = id && document.getElementById(decodeURIComponent(id));
    return el ? spreads.findIndex((spread) => spread.contains(el)) : -1;
  };
  const open = (i, anchor) => {
    current = Math.max(0, Math.min(spreads.length - 1, i));
    spreads.forEach((spread, j) => spread.classList.toggle('z-shown', j === current));
    if (anchor && anchor !== spreads[current]) anchor.scrollIntoView(); else scrollTo(0, 0);
    history.replaceState(null, '', `#${spreads[current].id}`);
    show();
    dispatchEvent(new Event('scroll')); // lets the particle field re-measure the page
  };
  if (paged) {
    document.documentElement.classList.add('z-paged');
    for (const link of folio.querySelectorAll('[data-go]')) {
      link.querySelector('k-icon').setAttribute('name', link.dataset.go === '1' ? 'arrow-right' : 'arrow-left');
      link.addEventListener('click', (e) => { e.preventDefault(); turn(Number(link.dataset.go)); });
    }
    // Contents rows, the page count and other in-page links open the spread that holds their target.
    addEventListener('click', (e) => {
      const a = e.target.closest?.('a[href^="#"]');
      if (!a || a.hasAttribute('data-go')) return;
      const id = a.getAttribute('href').slice(1);
      const i = spreadOf(id);
      if (i < 0) return;
      e.preventDefault();
      open(i, document.getElementById(decodeURIComponent(id)));
    });
    addEventListener('hashchange', () => { const i = spreadOf(location.hash.slice(1)); if (i >= 0 && i !== current) open(i); });
    const start = spreadOf(location.hash.slice(1));
    open(start < 0 ? 0 : start, start < 0 ? null : document.getElementById(decodeURIComponent(location.hash.slice(1))));
  } else {
    // The current page is the one crossing the middle of the screen.
    const seen = new IntersectionObserver((entries) => {
      for (const entry of entries) if (entry.isIntersecting) current = spreads.indexOf(entry.target);
      show();
    }, { rootMargin: '-50% 0px -50% 0px' });
    spreads.forEach((spread) => seen.observe(spread));
    show();
  }

  function turn(step) {
    const target = spreads[current + step];
    if (!target) return false;
    if (paged) open(current + step); else target.scrollIntoView();
    return true;
  }
  addEventListener('keydown', (e) => {
    if (e.metaKey || e.ctrlKey || e.altKey || e.target.closest?.('input, textarea, select, [contenteditable]')) return;
    const step = { ArrowRight: 1, j: 1, ArrowLeft: -1, k: -1 }[e.key];
    if (step && turn(step)) e.preventDefault();
  });
  // Swiping left turns to the next page, right to the previous one, like the arrow keys.
  onSwipe((step) => turn(step));
}

/**
 * Calls back with 1 for a swipe to the left and -1 for a swipe to the right.
 * Only clear horizontal flicks count, so vertical scrolling, sliders and wide tables keep working,
 * and touches starting at the screen edges are left to the browser's own back and forward gestures.
 */
function onSwipe(callback) {
  let start = null;
  addEventListener('touchstart', (e) => {
    const t = e.touches[0];
    const edge = 24;
    if (e.touches.length !== 1 || t.clientX < edge || t.clientX > innerWidth - edge
      || e.target.closest?.('input, textarea, select, [contenteditable], .k-scroll, .z-truth--list, [data-no-swipe]')) { start = null; return; }
    start = { x: t.clientX, y: t.clientY, time: e.timeStamp };
  }, { passive: true });
  addEventListener('touchend', (e) => {
    if (!start) return;
    const t = e.changedTouches[0];
    const dx = t.clientX - start.x;
    const dy = t.clientY - start.y;
    const quick = e.timeStamp - start.time < 800;
    start = null;
    if (quick && Math.abs(dx) > 50 && Math.abs(dx) > 1.5 * Math.abs(dy)) callback(dx < 0 ? 1 : -1);
  }, { passive: true });
  addEventListener('touchcancel', () => { start = null; }, { passive: true });
}

// CSS colours can be written in any form, so let the canvas read them back as numbers.
function rgb(ctx, colour) {
  ctx.fillStyle = colour;
  ctx.fillRect(0, 0, 1, 1);
  return ctx.getImageData(0, 0, 1, 1).data;
}

function bayer(size) {
  if (size === 1) return [[0]];
  const half = bayer(size / 2);
  const m = [];
  for (let y = 0; y < size; y += 1) {
    m.push([]);
    for (let x = 0; x < size; x += 1) {
      const v = half[y % (size / 2)][x % (size / 2)] * 4;
      m[y].push(v + [[0, 2], [3, 1]][Math.floor((y * 2) / size)][Math.floor((x * 2) / size)]);
    }
  }
  return m;
}

// Error diffusion: each dot's rounding error is shared among neighbours. [dx, dy, share]
const DIFFUSION = {
  floyd: [[1, 0, 7 / 16], [-1, 1, 3 / 16], [0, 1, 5 / 16], [1, 1, 1 / 16]],
  atkinson: [[1, 0, 1 / 8], [2, 0, 1 / 8], [-1, 1, 1 / 8], [0, 1, 1 / 8], [1, 1, 1 / 8], [0, 2, 1 / 8]],
};
const ORDERED = { threshold: 1, bayer2: 2, bayer4: 4, bayer8: 8 };

/** Decides ink or ground for each dot, from a width by height list of lights between 0 and 1. */
function dither(light, width, height, method) {
  const on = new Uint8Array(width * height);
  const spread = DIFFUSION[method];
  if (spread) {
    for (let y = 0; y < height; y += 1) {
      for (let x = 0; x < width; x += 1) {
        const old = light[x + y * width];
        on[x + y * width] = old > 0.5 ? 1 : 0;
        const error = old - on[x + y * width];
        for (const [dx, dy, share] of spread) {
          if (x + dx >= 0 && x + dx < width && y + dy < height) light[x + dx + (y + dy) * width] += error * share;
        }
      }
    }
    return on;
  }
  const size = ORDERED[method] ?? 4;
  const m = bayer(size);
  for (let y = 0; y < height; y += 1) {
    for (let x = 0; x < width; x += 1) {
      on[x + y * width] = light[x + y * width] > (m[y % size][x % size] + 0.5) / (size * size) ? 1 : 0;
    }
  }
  return on;
}

/** Redraws an image in two colours of ink, at `width` dots across. See DIFFUSION and ORDERED for the methods. */
function filterImage(img, canvas, width) {
  const height = Math.max(1, Math.round((width * img.naturalHeight) / img.naturalWidth));
  canvas.width = width;
  canvas.height = height;
  const ctx = canvas.getContext('2d', { willReadFrequently: true });
  const style = getComputedStyle(canvas);
  const ink = rgb(ctx, style.getPropertyValue('--k-fg'));
  const ground = rgb(ctx, style.getPropertyValue('--k-bg'));
  ctx.clearRect(0, 0, 1, 1);
  ctx.drawImage(img, 0, 0, width, height);
  const frame = ctx.getImageData(0, 0, width, height);
  const px = frame.data;
  // Just after loading, Safari sometimes draws nothing at all. Report that, so the caller can try again.
  let drawn = false;
  for (let i = 3; i < px.length && !drawn; i += 4) drawn = px[i] > 0;
  if (!drawn) return false;
  const light = new Float32Array(width * height);
  for (let i = 0; i < light.length; i += 1) light[i] = (0.2126 * px[i * 4] + 0.7152 * px[i * 4 + 1] + 0.0722 * px[i * 4 + 2]) / 255;
  const on = dither(light, width, height, img.dataset.method);
  for (let i = 0; i < on.length; i += 1) {
    const c = on[i] ? ink : ground;
    px[i * 4] = c[0]; px[i * 4 + 1] = c[1]; px[i * 4 + 2] = c[2]; px[i * 4 + 3] = 255;
  }
  ctx.putImageData(frame, 0, 0);
  return true;
}

function setUpImage(img) {
  const figure = img.closest('.z-bit');
  const dial = figure?.querySelector('[data-bit-dial]');
  const output = figure?.querySelector('output');
  const canvas = document.createElement('canvas');
  canvas.setAttribute('role', 'img');
  canvas.setAttribute('aria-label', img.alt);
  let retries = 0;
  const draw = () => {
    const width = Number(dial?.value ?? img.dataset.bit);
    try {
      if (!filterImage(img, canvas, width)) {
        if (retries++ < 40) setTimeout(draw, 50);
        return;
      }
    } catch {
      // Images from another site without CORS can't be read. The original stays on show.
      canvas.remove();
      img.hidden = false;
      if (dial) dial.closest('.z-dial').hidden = true;
      return;
    }
    if (output) output.textContent = `${width} dots`;
  };
  const start = () => {
    // Draw while the image is still on show: Safari may drop the pixels of a hidden image and draw nothing.
    img.before(canvas);
    draw();
    img.hidden = true;
    dial?.addEventListener('input', draw);
  };
  // Safari can report an image complete before its pixels are decoded, and drawing it then gives a blank canvas,
  // so wait for decode() before drawing.
  let started = false;
  const ready = () => {
    const go = () => { if (!started) { started = true; start(); } };
    if (img.decode) img.decode().then(go, go); else go();
  };
  if (img.complete && img.naturalWidth) ready();
  else img.addEventListener('load', ready, { once: true });
}


// Links in the reading open in a new tab, so the page stays where it was. In-page anchors and the way home do not.
function openLinksInNewTabs() {
  for (const a of document.querySelectorAll('a[href]')) {
    const href = a.getAttribute('href');
    if (href.startsWith('#') || href === '/' || /^\/?search\//.test(href) || a.closest('.z-folio, [data-contents], [data-paginate]')) continue;
    a.target = '_blank';
    a.rel = 'noopener';
  }
}

// A long list shows a page at a time: <ul data-paginate="8">. Two arrows go after the list's heading
// (the element named by data-paginate-label, or the list's previous sibling). Without JavaScript every item shows.
// data-paginate="fit" sizes each page to what fits in the window without scrolling (at least one row),
// and recomputes the pages when the window is resized.
// Every page shows at least FIT_MIN articles (issue rows don't count), even if that means scrolling.
const FIT_MIN = 4;
function fitBreaks(items, host) {
  const root = document.documentElement;
  // Measure the content's own height against the layout viewport. The spread's min-height (in svh) is
  // switched off while measuring: iOS Safari can size svh differently from the viewport, which made
  // every row look like overflow and left one article per page on iPad.
  const saved = host?.style.minHeight;
  if (host) host.style.minHeight = '0px';
  const viewport = root.clientHeight || innerHeight;
  const fits = () => root.scrollHeight <= viewport + 1;
  const isArticle = (li) => !li.classList.contains('z-toc-issue');
  const breaks = [0];
  items.forEach((li) => { li.hidden = true; });
  for (let i = 0, start = 0, articles = 0; i < items.length; i++) {
    items[i].hidden = false;
    if (i > start && articles >= FIT_MIN && !fits()) {
      for (let j = start; j < i; j++) items[j].hidden = true;
      breaks.push(start = i);
      articles = 0;
    }
    if (isArticle(items[i])) articles++;
  }
  if (host) host.style.minHeight = saved;
  return breaks;
}

function paginate(list) {
  const items = [...list.children];
  const fit = list.dataset.paginate === 'fit';
  const size = Number(list.dataset.paginate) || 8;
  // starts[p] is the index of the first item on page p + 1.
  const evenStarts = () => Array.from({ length: Math.ceil(items.length / size) }, (_, p) => p * size);
  let starts = fit ? [0] : evenStarts();
  if (!fit && starts.length < 2) return;
  let pages = starts.length;
  const label = document.getElementById(list.dataset.paginateLabel) ?? list.previousElementSibling;
  const nav = document.createElement('span');
  nav.className = 'z-pager';
  const button = (text, name) => Object.assign(document.createElement('button'), { type: 'button', textContent: text, ariaLabel: name });
  const newer = button('←', 'Newer articles');
  const older = button('→', 'Older articles');
  nav.append(newer, older);
  label.classList.add('z-pager-host');
  label.append(nav);
  let page = Math.max(1, Number(new URLSearchParams(location.search).get('page')) || 1);
  const show = () => {
    page = Math.min(page, pages);
    const from = starts[page - 1], to = starts[page] ?? items.length;
    items.forEach((li, i) => { li.hidden = i < from || i >= to; });
    nav.hidden = pages < 2;
    newer.disabled = page === 1;
    older.disabled = page === pages;
    const url = new URL(location.href);
    page === 1 ? url.searchParams.delete('page') : url.searchParams.set('page', page);
    history.replaceState(null, '', url);
  };
  newer.addEventListener('click', () => { page -= 1; show(); });
  older.addEventListener('click', () => { page += 1; show(); });
  // The arrow keys press the arrows, unless the page already uses them to turn spreads.
  if (!spreads.length) {
    addEventListener('keydown', (e) => {
      if (e.metaKey || e.ctrlKey || e.altKey || e.shiftKey || e.target.closest?.('input, textarea, select, [contenteditable]')) return;
      const target = { ArrowLeft: newer, ArrowRight: older }[e.key];
      if (!target || target.disabled) return;
      e.preventDefault();
      target.click();
    });
    // On touch screens, swiping left shows older articles and swiping right newer ones.
    onSwipe((step) => {
      const target = step > 0 ? older : newer;
      if (!target.disabled) target.click();
    });
  }
  if (fit) {
    // Keep the reader on the same first article when the page boundaries move.
    let fitted = false;
    const refit = () => {
      const first = starts[page - 1] ?? 0;
      starts = fitBreaks(items, list.closest('.z-spread'));
      pages = starts.length;
      // The first fit keeps the ?page= from the address; later ones keep the first visible article.
      if (fitted) page = starts.findLastIndex((s) => s <= first) + 1;
      fitted = true;
      show();
    };
    let timer;
    addEventListener('resize', () => { clearTimeout(timer); timer = setTimeout(refit, 150); });
    // Fonts change row heights, so fit again once they have loaded.
    document.fonts?.ready.then(refit);
    refit();
  } else show();
}

// Search. Pressing / on any page opens /search/ (with the selected text, if any, as the query).
// The search page asks the server's /api/search as you type and lists pages, each linked to its spread.
function searchShortcut() {
  addEventListener('keydown', (e) => {
    if (e.key !== '/' || e.metaKey || e.ctrlKey || e.altKey || e.target.closest?.('input, textarea, select, [contenteditable]')) return;
    e.preventDefault();
    const input = document.querySelector('[data-search] input[type="search"]');
    if (input) { input.focus(); input.select(); return; }
    const selected = String(getSelection?.() ?? '').trim().slice(0, 120);
    location.href = '/search/' + (selected ? `?q=${encodeURIComponent(selected)}` : '');
  });
}

function setUpSearch(box) {
  const input = box.querySelector('input[type="search"]');
  const modeField = box.querySelector('input[name="mode"]');
  const modes = [...box.querySelectorAll('[data-mode]')];
  const status = box.querySelector('[data-search-status]');
  const list = box.querySelector('[data-search-results]');
  const hint = status.textContent;
  const params = new URLSearchParams(location.search);
  let mode = modes.some((b) => b.dataset.mode === params.get('mode')) ? params.get('mode') : 'words';
  input.value = params.get('q') ?? '';
  let timer, seq = 0;

  const marked = (snippet) => {
    const span = document.createElement('span');
    span.className = 'z-search-snippet';
    let at = 0;
    for (const [a, z] of snippet.marks) {
      if (a < at) continue;
      span.append(snippet.text.slice(at, a));
      const m = document.createElement('mark');
      m.textContent = snippet.text.slice(a, z);
      span.append(m);
      at = z;
    }
    span.append(snippet.text.slice(at));
    return span;
  };
  const row = (r) => {
    const li = document.createElement('li');
    const a = document.createElement('a');
    a.href = r.url;
    const n = Object.assign(document.createElement('span'), { className: 'k-data', textContent: r.n });
    const title = Object.assign(document.createElement('span'), { className: 'z-toc-title' });
    title.append(r.page);
    title.append(Object.assign(document.createElement('span'), { className: 'z-toc-sub', textContent: r.part && r.part !== r.page ? `${r.article} · ${r.part}` : r.article }));
    title.append(marked(r.snippet));
    a.append(n, title);
    li.append(a);
    return li;
  };
  const run = async () => {
    const q = input.value.trim();
    const url = new URL(location.href);
    q ? url.searchParams.set('q', q) : url.searchParams.delete('q');
    mode === 'words' ? url.searchParams.delete('mode') : url.searchParams.set('mode', mode);
    history.replaceState(null, '', url);
    const mine = ++seq;
    if (!q) { list.replaceChildren(); status.textContent = hint; return; }
    try {
      const res = await fetch(`/api/search?q=${encodeURIComponent(q)}&mode=${mode}`);
      const data = await res.json();
      if (mine !== seq) return;
      if (!res.ok) throw new Error(data.error);
      list.replaceChildren(...data.results.map(row));
      const shown = data.results.length;
      status.textContent = !shown ? 'No pages match. Try Fuzzy for near spellings, or Concepts for the idea in other words.'
        : `${data.total > shown ? `Top ${shown} of ${data.total}` : shown} ${data.total === 1 ? 'page' : 'pages'}, at most three per article.`;
    } catch (err) {
      if (mine === seq) { list.replaceChildren(); status.textContent = err?.message || 'Search is not available right now.'; }
    }
  };
  const setMode = (m) => {
    mode = m;
    modeField.value = m;
    modes.forEach((b) => b.setAttribute('aria-checked', String(b.dataset.mode === m)));
  };
  modes.forEach((b) => b.addEventListener('click', () => { setMode(b.dataset.mode); run(); input.focus(); }));
  input.addEventListener('input', () => { clearTimeout(timer); timer = setTimeout(run, 180); });
  box.querySelector('form').addEventListener('submit', (e) => { e.preventDefault(); clearTimeout(timer); run(); });
  setMode(mode);
  if (input.value) run();
  input.focus();
}

buildContents();
drawSprites();
searchShortcut();
document.querySelectorAll('[data-search]').forEach(setUpSearch);
if (spreads.length) buildFolio();
document.querySelectorAll('img[data-bit]').forEach(setUpImage);
enableGridOverlay();
document.querySelectorAll('[data-paginate]').forEach(paginate);
openLinksInNewTabs();
if (document.querySelector('[data-particles]')) import('./particles.js').then((m) => m.startParticles());
