// Turns article pages into print pages. Runs in Chrome, driven by build.py, which sets window.JOB.
import '/bft/bft.js';
const $ = (h) => { const t = document.createElement('template'); t.innerHTML = h.trim(); return t.content.firstElementChild; };
const esc = (s) => s.replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
const J = window.JOB;
const root = document.getElementById('root');
const warn = [];

/* ---- the site's dither (zine/zine.js), drawn at a whole multiple so dots stay crisp in any viewer ---- */
const bayer = (n) => { if (n === 1) return [[0]]; const h = bayer(n / 2); return Array.from({ length: n }, (_, y) => Array.from({ length: n }, (_, x) => h[y % (n / 2)][x % (n / 2)] * 4 + [[0, 2], [3, 1]][Math.floor(y * 2 / n)][Math.floor(x * 2 / n)])); };
const DIFF = { floyd: [[1, 0, 7 / 16], [-1, 1, 3 / 16], [0, 1, 5 / 16], [1, 1, 1 / 16]], atkinson: [[1, 0, 1 / 8], [2, 0, 1 / 8], [-1, 1, 1 / 8], [0, 1, 1 / 8], [1, 1, 1 / 8], [0, 2, 1 / 8]] };
const ORD = { threshold: 1, bayer2: 2, bayer4: 4, bayer8: 8 };
const BONE = [224, 216, 200], INK = [34, 37, 36];
async function bit(src, w, method, target = 1300, pool = 1) {
  const im = new Image(); im.src = src; await im.decode();
  let h = Math.max(1, Math.round(w * im.naturalHeight / im.naturalWidth));
  const c = new OffscreenCanvas(w, h), x = c.getContext('2d', { willReadFrequently: true });
  x.fillStyle = '#222524'; x.fillRect(0, 0, w, h); x.clearRect(0, 0, w, h); x.drawImage(im, 0, 0, w, h);
  const f = x.getImageData(0, 0, w, h), p = f.data, l = new Float32Array(w * h);
  for (let i = 0; i < l.length; i++) l[i] = (0.2126 * p[i * 4] + 0.7152 * p[i * 4 + 1] + 0.0722 * p[i * 4 + 2]) / 255;
  // Dim pictures can fall entirely under a fixed threshold; lower the cut until at least 3% of the dots light up.
  let cut = 0.5;
  if (method === 'threshold') { const s = l.slice().sort(), lit = s.length - s.findIndex((v) => v > 0.5); if (s[s.length - 1] <= 0.5 || lit / s.length < 0.012) cut = Math.min(0.5, Math.max(0.06, s[Math.floor(s.length * 0.97)])); }
  const d = DIFF[method], n = ORD[method] ?? 4, m = bayer(n);
  for (let y = 0; y < h; y++) for (let q = 0; q < w; q++) {
    const i = q + y * w; let on;
    if (d) { on = l[i] > 0.5 ? 1 : 0; const e = l[i] - on; for (const [a, b, s] of d) if (q + a >= 0 && q + a < w && y + b < h) l[q + a + (y + b) * w] += e * s; }
    else on = l[i] > (n === 1 ? cut : (m[y % n][q % n] + 0.5) / (n * n)) ? 1 : 0;
    const k = on ? BONE : INK; p[i * 4] = k[0]; p[i * 4 + 1] = k[1]; p[i * 4 + 2] = k[2]; p[i * 4 + 3] = 255;
  }
  x.putImageData(f, 0, 0);
  if (pool > 1) { // small copies keep thin lines: a dot is lit if any dot under it is
    const g = new ImageData(w / pool, Math.floor(h / pool)), t = g.data;
    for (let y = 0; y < g.height; y++) for (let q = 0; q < g.width; q++) { let on = false; for (let b = 0; b < pool; b++) for (let a = 0; a < pool; a++) on ||= p[((y * pool + b) * w + q * pool + a) * 4] === 224; const k = on ? BONE : INK, i = (y * g.width + q) * 4; t[i] = k[0]; t[i + 1] = k[1]; t[i + 2] = k[2]; t[i + 3] = 255; }
    c.width = g.width; c.height = g.height; x.putImageData(g, 0, 0); w = g.width; h = g.height;
  }
  const s = Math.max(1, Math.round(target / w)), o = new OffscreenCanvas(w * s, h * s), z = o.getContext('2d', { alpha: false });
  z.imageSmoothingEnabled = false; z.drawImage(c, 0, 0, w * s, h * s);
  const out = new Image(); out.src = URL.createObjectURL(await o.convertToBlob({ type: 'image/png' })); await out.decode();
  if (Math.abs(im.naturalWidth / im.naturalHeight - 1) < 0.15) out.className = 'sq';
  out.alt = ''; return out;
}
const bitImg = async (img, base, target) => { const o = await bit(new URL(img.getAttribute('src'), base).href, Number(img.dataset.bit) || 240, img.dataset.method, target); o.alt = img.alt; return o; };
const disp = (el) => { el.removeAttribute('animate'); el.removeAttribute('class'); el.removeAttribute('style'); return el; };
// Words of a page, one text node at a time, so neighbors in different cells don't run together.
const words = (el) => { const out = [], t = document.createTreeWalker(el, NodeFilter.SHOW_TEXT); while (t.nextNode()) out.push(...(t.currentNode.data.match(/[\p{L}\p{N}]+/gu) ?? [])); return out; };

/* ---- one article ---- */
async function article(a) {
  const base = new URL(a.path, location.origin + '/').href;
  const doc = new DOMParser().parseFromString(await (await fetch(base)).text(), 'text/html');
  const secs = [...doc.querySelectorAll('.z-spread')];
  let n = 0; for (const s of secs) if (s.dataset.title) { n++; s.id ||= `p${n}`; }
  doc.querySelectorAll('.z-dial, script').forEach((e) => e.remove());
  const before = words(doc.body);
  // Relative links become absolute; build.py turns links to other articles into page links.
  for (const l of doc.querySelectorAll('a[href]')) { const h = l.getAttribute('href'); if (!h.startsWith('#')) l.setAttribute('href', new URL(h, 'https://bitfilter.org/' + a.path).href); l.removeAttribute('target'); }
  for (const s of doc.querySelectorAll('[data-sprite]')) {
    const r = s.dataset.sprite.split('|');
    s.innerHTML = `<svg viewBox="0 0 ${r[0].length} ${r.length}" shape-rendering="crispEdges"><path fill="currentColor" d="${r.flatMap((row, y) => [...row].map((c, x) => c === '#' ? `M${x} ${y}h1v1h-1z` : '')).join('')}"/></svg>`;
  }
  for (const au of doc.querySelectorAll('audio')) {
    const src = au.getAttribute('src') ?? au.querySelector('source')?.getAttribute('src');
    const p = doc.createElement('p'); p.className = 'k-note'; p.innerHTML = `Audio: <a href="${new URL(src, 'https://bitfilter.org/' + a.path).href}">bitfilter.org/${a.path}${src}</a>`; au.replaceWith(p);
  }
  const flow = $('<div class="flow"></div>');
  const list = [];
  for (const s of secs) {
    const title = s.dataset.title ?? '', id = s.id;
    if (title === 'Cover') { root.append(await opener(a, s, base)); continue; }
    if (s.querySelector('[data-contents]')) { flow.append($(`<nav id="toc" class="toc all"><h2 class="sec-title">${esc(s.querySelector('h2, p')?.textContent.trim() || 'In this article')}</h2><div class="toc-cols"></div></nav>`)); continue; }
    if (!('unlisted' in s.dataset)) list.push({ id, title, part: s.dataset.part ?? '' });
    const el = await section(s, title, base); el.id = id || `x${flow.children.length}`; flow.append(el);
  }
  const host = flow.querySelector('.toc-cols');
  let part = null;
  for (const it of list) {
    if (it.part && it.part !== part) { part = it.part; host.append($(`<h3>${esc(part)}</h3>`)); }
    host.append($(`<a href="#${CSS.escape(it.id) === it.id ? it.id : encodeURIComponent(it.id)}"><span>${esc(it.title)}</span><span class="k-num">${a.pages?.[it.id] ?? '0000'}</span></a>`));
  }
  root.append(flow);
  await customElements.whenDefined('k-display'); await document.fonts.ready;
  // The pen has no Greek, so a few display words draw nothing (on the site too). Their titles are set in text above.
  for (const d of root.querySelectorAll('k-display')) if (!d.querySelector('svg path, svg polyline, svg line, svg polygon')?.getBoundingClientRect().width) { warn.push('empty display: ' + d.getAttribute('text')); d.remove(); }
  document.querySelectorAll('.opener').forEach(fitOpener); fit(flow);
  // Every word of the source page must be in the print page.
  const bag = new Map(); for (const w of words(root)) bag.set(w, (bag.get(w) ?? 0) + 1);
  for (const w of words(host)) bag.set(w, bag.get(w) - 1);
  const missing = before.filter((w) => { const n = bag.get(w) ?? 0; bag.set(w, n - 1); return n <= 0; });
  return { list, missing };
}

async function opener(a, s, base) {
  const o = $('<section class="full ink opener"></section>');
  const notes = s.querySelector('.z-notes'), h1 = s.querySelector('h1'), imgs = [...s.querySelectorAll('img')], d = s.querySelector('k-display');
  o.id = s.id;
  const row = $('<div class="row k-note"></div>');
  const cells = notes ? [...notes.children] : [];
  cells.forEach((c) => { c.style.cssText = ''; c.className = ''; c.style.gridColumn = c.tagName === 'H1' ? 'span 7' : c.textContent.trim() === 'bitfilter' ? 'span 2' : 'span 3'; row.append(c); });
  o.append(row);
  if (d) o.append(disp(d));
  s.querySelectorAll('figure').forEach((f) => { if (!f.textContent.trim()) f.remove(); });
  notes?.remove(); imgs.forEach((i) => i.remove());
  if (s.textContent.trim()) { const e = $('<div class="extra k-note"></div>'); [...s.childNodes].forEach((c) => e.append(c)); e.querySelectorAll('[style]').forEach((x) => { x.style.cssText = ''; }); o.append(e); }
  if (imgs.length) { const f = $('<div class="art"></div>'); const im = await bitImg(imgs[0], base, 1900); f.append(im); if (im.className === 'sq') f.classList.add('square'); o.append(f); if (imgs.length > 1) warn.push('cover images ' + imgs.length); }
  o.dataset.fit = '1'; return o;
}
// A long subtitle takes room from the big type first, then from the picture.
function fitOpener(o) {
  const bottom = () => o.querySelector('.row').getBoundingClientRect().bottom + 24, over = () => o.scrollHeight > o.clientHeight + 1 || o.querySelector('k-display').getBoundingClientRect().top < bottom();
  for (let h = 92; h > 56 && over(); h -= 4) o.style.setProperty('--dh', h + 'mm');
  for (let w = o.querySelector('.square') ? 150 : 210; w > 100 && over(); w -= 6) o.style.setProperty('--aw', w + 'mm');
  if (over()) warn.push('opener too tall');
}

async function section(s, title, base) {
  const has = (q) => s.querySelector(q);
  const h2 = [...s.querySelectorAll('h2')].find((h) => !h.closest('.z-prose'));
  const imgs = [...s.querySelectorAll('img')], sprites = [...s.querySelectorAll('[data-sprite], k-pattern, .z-scale')];
  const head = () => { const h = $(`<h2 class="sec-title"></h2>`); if (h2) { h.innerHTML = h2.innerHTML; h2.remove(); } else h.textContent = title; return h; };
  // Picture plate
  if ((imgs.length || sprites.length) && !has('.z-props')) {
    const el = $('<section class="band ink all"><div class="in"><div class="pics"></div><div class="words"></div></div></section>');
    const pics = el.querySelector('.pics'), w = el.querySelector('.words'), all = [...s.querySelectorAll('img, [data-sprite], k-pattern, .z-scale')];
    const n = all.length; if (n > 6) pics.classList.add('many'); else if (n > 1) pics.classList.add('n' + n);
    const compare = has('.z-compare, .z-glyphs, .z-sixteen');
    for (const p of all) {
      const fig = p.closest('figure'); const x = p.tagName === 'IMG' ? await bitImg(p, base, n > 1 ? 800 : 1400) : p;
      const cell = $('<div></div>'); cell.append(x);
      if (p.tagName === 'IMG') p.remove();
      const cap = compare && fig && fig.querySelectorAll('img, [data-sprite]').length === 0 && fig.querySelector('figcaption');
      if (cap) { const c = $('<p class="k-note" style="padding-top:1mm"></p>'); c.innerHTML = cap.innerHTML; cap.remove(); cell.append(c); }
      pics.append(cell);
    }
    const top = $('<div></div>'), bot = $('<div class="k-note"></div>'); const nt = has('.z-notes');
    if (nt && !h2) { const h = $('<h2></h2>'); [...nt.children].forEach((c, i) => { const x = $('<span></span>'); x.innerHTML = c.innerHTML; if (i) x.className = 'k-quiet'; h.append(x, ' '); }); nt.remove(); top.append(h); } else top.append(head());
    top.firstChild.className = '';
    const q = has('.z-plate-quote, blockquote'); if (q) { q.className = 'z-plate-quote'; top.append(q); q.style.marginTop = '3mm'; }
    const d = s.querySelector('k-display'); if (d) { disp(d); d.style.marginTop = '3mm'; top.append(d); }
    s.querySelectorAll('[style]').forEach((e) => { e.style.cssText = ''; }); s.querySelectorAll('.k-grid, .z-compare, .z-glyphs, .z-sixteen, .z-bit').forEach((e) => { e.className = ''; });
    bot.append(...s.childNodes); if (bot.textContent.length > 900) bot.classList.add('long');
    w.append(top, bot); return el;
  }
  const prose = has('.z-prose'), d = has('k-display');
  // Essay
  if (prose) {
    const el = $('<section class="sec essay"></section>'); const hd = $('<div class="head"></div>'); hd.append(head()); if (d) hd.append(disp(d)); el.append(hd);
    s.querySelectorAll('.z-prose').forEach((p) => { p.className = 'prose'; p.style.cssText = ''; el.append(p); });
    rest(s, el); return el;
  }
  // Part heading, or a page that is only big type
  if (d && !has('table, dl, pre, .z-props')) {
    const el = $('<section class="part all"><div class="row k-note"></div></section>'), row = el.firstElementChild;
    const notes = has('.z-notes');
    if (/^part /i.test(notes?.textContent.trim() ?? '')) el.classList.add('opens');
    if (notes) [...notes.children].forEach((c, i) => { c.className = i ? 'wide k-quiet' : ''; c.style.cssText = ''; row.append(c); });
    else row.append(Object.assign(head(), { className: '' }));
    s.querySelectorAll('k-display').forEach((x) => { const gap = el.querySelector('k-display'); disp(x); if (gap) x.style.marginTop = '4mm'; el.append(x); });
    const after = $('<div class="after k-note"></div>'); s.querySelectorAll('.z-opener-text').forEach((x) => { x.style.cssText = ''; el.append(x); x.style.marginTop = '5mm'; });
    [...s.childNodes].forEach((c) => after.append(c)); after.querySelectorAll('[style]').forEach((x) => { x.style.cssText = ''; });
    if (after.textContent.trim()) el.append(after);
    return el;
  }
  const el = $('<section class="sec"></section>');
  const quote = has('blockquote') && !has('table, dl, pre'); if (quote) el.classList.add('quote');
  const notes = has('.z-notes'); 
  if (notes && !h2) { const h = $('<h2 class="sec-title"></h2>'); [...notes.children].forEach((c, i) => { const x = $('<span></span>'); x.innerHTML = c.innerHTML; if (i) x.className = 'k-quiet'; h.append(x, ' '); }); notes.remove(); el.append(h); }
  else el.append(head());
  for (const im of [...s.querySelectorAll('img')]) { const b = await bitImg(im, base, 800); im.replaceWith(b); }
  if (d) el.append(disp(d));
  rest(s, el);
  const cols = Math.max(0, ...[...el.querySelectorAll('table:not(.z-truth)')].map((t) => t.rows[0]?.cells.length ?? 0));
  if (cols >= 3) el.classList.add('all');
  else if (cols === 2 && [...el.querySelectorAll('td:first-child')].some((t) => t.textContent.length > 90)) el.classList.add('all');
  const code = el.querySelector('pre'); if (code && Math.max(...code.textContent.split('\n').map((l) => l.length)) > 46) el.classList.add('all');
  return el;
}
function rest(s, el) {
  s.querySelectorAll('aside').forEach((x) => { x.className = 'aside k-note'; x.style.cssText = ''; });
  s.querySelectorAll('[style]').forEach((x) => { if (!x.closest('.katex, .z-prop, svg, k-display')) x.style.cssText = ''; });
  s.querySelectorAll('.k-grid').forEach((x) => { x.classList.remove('k-grid'); });
  s.querySelectorAll('.z-end').forEach((x) => { x.classList.remove('z-end'); });
  [...s.childNodes].forEach((c) => { if (c.nodeType !== 1 || c.textContent.trim() || c.querySelector('img, svg, k-display')) el.append(c); });
}

// Wide formulas and tables: first give them the full page width, then reduce the type.
function fit(flow) {
  for (const sec of flow.querySelectorAll('.sec')) {
    const mathW = (e) => { const bs = [...e.querySelector('.katex-html').children].map((x) => x.getBoundingClientRect()); return Math.max(...bs.map((r) => r.right)) - Math.min(...bs.map((r) => r.left)); };
    const room = (e) => e.closest('dd, .prose, .sec').getBoundingClientRect().width;
    const maths = [...sec.querySelectorAll('.katex-display > .katex')];
    if (!sec.classList.contains('essay') && maths.some((e) => mathW(e) > room(e) * 1.12)) sec.classList.add('all');
    for (const e of maths) {
      let size = 9.6;
      while (size > 7 && mathW(e) > room(e)) { size -= 0.3; e.style.fontSize = size + 'pt'; }
      if (mathW(e) > room(e)) { e.classList.add('wrap'); while (size > 5 && mathW(e) > room(e)) { size -= 0.3; e.style.fontSize = size + 'pt'; } }
      if (mathW(e) > room(e) + 1) warn.push('wide formula in ' + sec.id);
    }
    // Inline formulas do not break, so a long one in a narrow column gets smaller type.
    for (const e of sec.querySelectorAll('span.z-tex')) {
      const b = (e.closest('td, dd, .aside, p, .sec') ?? sec); let size = 1.05;
      while (size > 0.6 && e.getBoundingClientRect().width > b.getBoundingClientRect().width + 1) { size -= 0.05; (e.querySelector('.katex') ?? e).style.fontSize = size + 'em'; }
      if (e.getBoundingClientRect().width > b.getBoundingClientRect().width + 2) warn.push('wide inline formula in ' + sec.id);
    }
    for (const t of sec.querySelectorAll('table')) { let size = 7.1; while (size > 5.4 && t.getBoundingClientRect().width > t.parentElement.getBoundingClientRect().width + 1) { size -= 0.3; t.style.fontSize = size + 'pt'; } if (t.getBoundingClientRect().width > t.parentElement.getBoundingClientRect().width + 2) warn.push('wide table in ' + sec.id); }
  }
}

/* ---- cover, contents, issue pages, last pages ---- */
const split = (t) => { const i = t.indexOf(': '); return i < 0 ? [t, ''] : [t.slice(0, i), t.slice(i + 2)]; };
const url = (a) => `https://bitfilter.org/${a.path}`;
const num = (a) => `${a.issue}.${String(a.number).padStart(2, '0')}`;
async function cover() {
  const el = $(`<section class="full ink cover"><div class="row k-note"><p style="grid-column:span 3">bitfilter</p><p style="grid-column:span 4">An online zine about the frontiers of computation, language and cognition.</p><p style="grid-column:span 5">PDF edition<br><span class="k-quiet">Issues 0 to 7, all ${J.articles.length} articles<br>November and December 2026</span></p></div><k-display text="BITFILTER" weight="1.2"></k-display><div class="wall"></div></section>`);
  const wall = el.querySelector('.wall'), by = {};
  for (const a of J.articles) by[`${a.issue}.${a.number}`] = a;
  const doc = {}; await Promise.all(J.articles.map(async (a) => { doc[a.path] = new DOMParser().parseFromString(await (await fetch('/' + a.path)).text(), 'text/html'); }));
  for (let i = 0; i < 8; i++) wall.append($(`<span class="n">${i}</span>`));
  for (let r = 1; r <= 12; r++) for (let i = 0; i < 8; i++) {
    const a = by[`${i}.${r}`]; if (!a) { wall.append($('<span></span>')); continue; }
    const l = $(`<a href="${url(a)}"></a>`), im = doc[a.path].querySelector('.z-spread img');
    if (im) { const src = new URL(im.getAttribute('src'), location.origin + '/' + a.path).href; const thr = im.dataset.method === 'threshold'; const b = await bit(src, thr ? 240 : 120, thr ? 'threshold' : 'floyd', 480, thr ? 2 : 1); b.alt = split(a.title)[0]; l.append(b); } else warn.push('no cover ' + a.path);
    wall.append(l);
  }
  root.append(el);
}
function contents() {
  const el = $('<section class="main-toc"><k-display text="CONTENTS" weight="0.9"></k-display><div class="cols"></div></section>'), c = el.lastElementChild;
  for (let i = 0; i < 8; i++) {
    c.append($(`<h2><a href="https://bitfilter.org/issues/${i}/"><span class="k-data">${i}</span><span>Issue ${i}</span><span class="k-data k-num">${J.starts?.['i' + i] ?? '0000'}</span></a></h2>`));
    const ol = $('<ol></ol>'); for (const a of J.articles.filter((x) => x.issue === i)) ol.append($(`<li><a href="${url(a)}"><span class="k-data">${num(a)}</span><span>${esc(split(a.title)[0])}</span><span class="k-data k-num">${J.starts?.[a.path] ?? '0000'}</span></a></li>`)); c.append(ol);
  }
  root.append(el);
}
function issue(i) {
  const as = J.articles.filter((x) => x.issue === i);
  const el = $(`<section class="full signal issue"><div class="row k-note"><p style="grid-column:span 3">bitfilter</p><p style="grid-column:span 4">Issue ${i}<br>${as.length} articles</p></div><k-display text="${i}" weight="1.2" style="margin-top:12mm"></k-display><ol></ol></section>`);
  for (const a of as) { const [t, s] = split(a.title); el.querySelector('ol').append($(`<li><a href="${url(a)}"><span class="k-data">${num(a)}</span><span><b>${esc(t)}</b>${s ? `<span class="sub">${esc(s)}</span>` : ''}</span><span class="k-data k-num">${J.starts?.[a.path] ?? '0000'}</span></a></li>`)); }
  root.append(el);
}
function back() {
  root.append($(`<section class="full ink"><div class="row k-note"><p style="grid-column:span 3">bitfilter</p><p style="grid-column:span 4">About this edition</p></div><k-display text="ABOUT" weight="1.2" style="margin-top:auto"></k-display>
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:8mm;margin-top:12mm"><div class="prose"><p>bitfilter is an online zine about the frontiers of computation, language and cognition. Each article is a long read, set one screen at a time, that follows a single question through the work behind it. Sources are linked where they are mentioned.</p><p>New issues are announced on <a href="https://x.com/bitfilter" style="text-decoration:underline">x.com/bitfilter</a>.</p></div>
  <dl class="k-dl"><dt>Contents</dt><dd>All ${J.articles.length} articles published on bitfilter.org as of ${J.asof}, in order.</dd><dt>Links</dt><dd>Underlined sources open on the web. References to other bitfilter articles go to their page in this file.</dd><dt>Pictures</dt><dd>Drawn with the same dot filter as the site, at each picture's own resolution. Very dim ones are lightened.</dd><dt>Sound</dt><dd>Recordings are linked to the site.</dd><dt>Type</dt><dd>bft display, Inter Tight, DM Mono; formulas in KaTeX fonts.</dd><dt>Editor</dt><dd>Aleksandar Bradic</dd></dl></div></section>`));
}

// Moves plates later by one section of text. Returns the ids that could move.
window.later = (ids) => ids.filter((id) => { const e = document.getElementById(id); let n = e?.nextElementSibling; if (!n || !e.classList.contains('band')) return false; while (n?.classList.contains('band')) n = n.nextElementSibling; if (!n || n.classList.contains('part')) return false; n.after(e); return true; });
window.order = () => [...document.querySelectorAll('.flow > *')].map((e) => e.id);
window.setOrder = (ids) => { const f = document.querySelector('.flow'); const by = new Map([...f.children].map((e) => [e.id, e])); ids.forEach((i) => f.append(by.get(i))); };
window.bands = () => [...document.querySelectorAll('.flow > .band')].map((e) => e.id);

try {
  let r = {};
  if (J.kind === 'article') r = await article(J.a);
  if (J.kind === 'cover') await cover();
  if (J.kind === 'contents') contents();
  if (J.kind === 'issue') issue(J.issue);
  if (J.kind === 'back') back();
  await document.fonts.ready; await new Promise((f) => setTimeout(f, 60));
  const big = document.querySelector('.issue k-display svg'), sheet = document.querySelector('.issue');
  for (let h = 88; big && h > 40 && sheet.scrollHeight > sheet.clientHeight + 1; h -= 4) big.style.height = h + 'mm';
  const over = [...document.querySelectorAll('.full')].filter((e) => e.scrollHeight > e.clientHeight + 2).map((e) => 'overfull page ' + (e.scrollHeight - e.clientHeight));
  window.DONE = { ...r, warn: [...warn, ...over] };
} catch (e) { window.DONE = { error: String(e.stack ?? e) }; }
