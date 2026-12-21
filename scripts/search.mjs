// Site search. Dependency-free, shared by the build (which writes the index) and the server (which answers
// /api/search). Every page of every article is one searchable unit, addressed by its spread anchor.
//
// Four ways to search:
//   words    (default) keyword ranking (BM25) fused with conceptual ranking; typos fall back to fuzzy matches
//   exact    the phrase as typed, ignoring case and accents
//   fuzzy    keyword ranking where each word also matches near spellings and longer words it starts
//   concept  meaning only: a static embedding of the query against an embedding of each page
// In any mode, "quoted phrases" must appear exactly.
//
// Concepts use model2vec's potion-base-8M (MIT licence): a WordPiece token table whose rows are averaged into a
// sentence vector, so the query is embedded on our own server with no neural network and no third party.
// See scripts/search-model.mjs for how the model files were made.
import { readFileSync, writeFileSync, mkdirSync, statSync, existsSync } from 'node:fs';
import { join } from 'node:path';

// ---------- text ----------

const ENTITIES = { amp: '&', lt: '<', gt: '>', quot: '"', apos: "'", nbsp: ' ', ndash: '–', mdash: '—', hellip: '…', rsquo: '’', lsquo: '‘', rdquo: '”', ldquo: '“', times: '×', minus: '−', middot: '·', shy: '' };
const decode = (s) => s.replace(/&(#x[0-9a-f]+|#\d+|[a-z]+);/gi, (m, e) => {
  if (e[0] === '#') { const n = e[1] === 'x' || e[1] === 'X' ? parseInt(e.slice(2), 16) : Number(e.slice(1)); return Number.isFinite(n) ? String.fromCodePoint(n) : m; }
  return ENTITIES[e.toLowerCase()] ?? m;
});

// Case- and accent-folded copy with the same length as the input, so positions carry over for snippets.
const foldChar = (c) => {
  const d = c.normalize('NFKD').replace(/\p{M}/gu, '').toLowerCase();
  return d.length ? d[0] : c;
};
const FOLD = new Map();
export function fold(s) {
  let out = '';
  for (const c of s) {
    let f = FOLD.get(c);
    if (f === undefined) { f = c.length === 1 ? foldChar(c) : c; FOLD.set(c, f); }
    out += f.length === c.length ? f : c;
  }
  return out.replace(/[’‘]/g, "'").replace(/[“”]/g, '"');
}

const WORD = /[\p{L}\p{N}]+/gu;
const STOP = new Set('a an and are as at be but by for from has have in into is it its of on or that the their then there these this to was were which with'.split(' '));
const words = (folded) => folded.match(WORD) ?? [];

// ---------- index (build time) ----------

const SPREAD = /<section\b([^>]*\bclass="[^"]*\bz-spread\b[^"]*"[^>]*)>/g;
const attr = (attrs, name) => { const m = attrs.match(new RegExp(`\\b${name}="([^"]*)"`)); return m ? decode(m[1]) : null; };

function pageText(html) {
  return decode(html
    .replace(/<!--tex-->[\s\S]*?<!--\/tex-->/g, ' ')
    .replace(/<(script|style|svg|template)\b[\s\S]*?<\/\1>/g, ' ')
    .replace(/<!--[\s\S]*?-->/g, ' ')
    .replace(/<(br|\/p|\/li|\/h\d|\/td|\/th|\/tr|\/div|\/figcaption|\/blockquote)\b[^>]*>/g, ' \n ')
    .replace(/<[^>]+>/g, ' '))
    .replace(/\s+/g, ' ').trim();
}

/** Splits one article page into its spreads: [{ id, title, part, text }], skipping the cover and contents. */
export function articlePages(html) {
  const opens = [...html.matchAll(SPREAD)].filter((m) => /\bdata-title="/.test(m[1]));
  return opens.map((m, i) => {
    const end = i + 1 < opens.length ? opens[i + 1].index : html.length;
    return { id: attr(m[1], 'id') || `p${i + 1}`, title: attr(m[1], 'data-title'), part: attr(m[1], 'data-part'),
      unlisted: /\bdata-unlisted\b/.test(m[1]), text: pageText(html.slice(m.index + m[0].length, end).replace(/<\/main>[\s\S]*$/, '')) };
  }).filter((p) => !p.unlisted && p.text.length > 40).map(({ unlisted, ...p }) => p);
}

/** Passages of about 50 words, overlapping, as [start, end] character offsets into the page text. */
function passages(text) {
  const bounds = [...text.matchAll(/\S+/g)].map((m) => [m.index, m.index + m[0].length]);
  const out = [];
  for (let i = 0; i < bounds.length; i += 35) {
    out.push([bounds[i][0], bounds[Math.min(bounds.length, i + 50) - 1][1]]);
    if (i + 50 >= bounds.length) break;
  }
  return out;
}

/**
 * Writes server/search/index.json and vectors.bin for every article listed in scripts/articles.json.
 * Both are generated (and git-ignored): the build makes them locally, and deploy.sh makes them on the server.
 */
export function buildSearchIndex(root) {
  const dir = join(root, 'server/search');
  const model = loadModel(join(dir, 'model'));
  const { articles: list } = JSON.parse(readFileSync(join(root, 'scripts/articles.json'), 'utf8'));
  const articles = [], pages = [], windows = [];
  for (const a of list) {
    const num = String(a.number).padStart(2, '0');
    const file = join(root, 'issues', String(a.issue), 'articles', num, 'index.html');
    if (!existsSync(file)) continue;
    const ai = articles.push({ n: `${a.issue}.${num}`, title: a.title, url: `/issues/${a.issue}/articles/${num}/`, date: a.date }) - 1;
    for (const p of articlePages(readFileSync(file, 'utf8'))) pages.push({ a: ai, ...p });
  }
  // Concepts are matched passage by passage, so a page about many things is found for each of them.
  // Passages under 100 characters (part openers, captions) are too short to place by meaning; words still find them.
  pages.forEach((p, i) => { for (const [from, to] of passages(p.text)) if (to - from >= 100) windows.push([i, from, to]); });
  const dim = model.dim, n = windows.length;
  const out = new Uint8Array(n * 4 + n * dim);
  const scales = new Float32Array(out.buffer, 0, n), vecs = new Int8Array(out.buffer, n * 4, n * dim);
  windows.forEach(([pi, from, to], i) => {
    const p = pages[pi];
    const v = model.embed(`${p.title}. ${p.text.slice(from, to)}`);
    let max = 0; for (const x of v) max = Math.max(max, Math.abs(x));
    scales[i] = max / 127 || 1;
    for (let d = 0; d < dim; d++) vecs[i * dim + d] = Math.round(v[d] / scales[i]);
  });
  mkdirSync(dir, { recursive: true });
  writeFileSync(join(dir, 'index.json'), JSON.stringify({ dim, articles, pages, windows }));
  writeFileSync(join(dir, 'vectors.bin'), out);
  return { articles: articles.length, pages: pages.length, passages: n };
}

// ---------- static embedding model ----------

const isPunct = (c) => /[\p{P}\p{S}]/u.test(c);
function bertTokens(text) {
  // BertNormalizer (clean text, CJK spacing, strip accents, lowercase) then BertPreTokenizer.
  const s = text.replace(/[\u0000�\p{Cc}]/gu, ' ').replace(/([一-鿿㐀-䶿])/g, ' $1 ')
    .normalize('NFKD').replace(/\p{M}/gu, '').toLowerCase();
  const out = [];
  for (const chunk of s.split(/\s+/)) {
    let cur = '';
    for (const c of chunk) {
      if (isPunct(c)) { if (cur) out.push(cur); out.push(c); cur = ''; } else cur += c;
    }
    if (cur) out.push(cur);
  }
  return out;
}

export function loadModel(dir) {
  const vocab = readFileSync(join(dir, 'vocab.txt'), 'utf8').split('\n');
  const ids = new Map(vocab.map((t, i) => [t, i]));
  const raw = readFileSync(join(dir, 'emb.i8'));
  const emb = new Int8Array(raw.buffer, raw.byteOffset, raw.length);
  const sraw = readFileSync(join(dir, 'scale.f32'));
  const scale = new Float32Array(sraw.buffer.slice(sraw.byteOffset, sraw.byteOffset + sraw.length));
  const dim = emb.length / vocab.length;
  const unk = ids.get('[UNK]');
  const cache = new Map();
  const pieces = (word) => {
    let hit = cache.get(word);
    if (hit) return hit;
    hit = [];
    if (word.length > 100) { cache.set(word, hit); return hit; }
    for (let start = 0; start < word.length;) {
      let end = word.length, id;
      while (end > start) {
        const sub = (start ? '##' : '') + word.slice(start, end);
        if ((id = ids.get(sub)) !== undefined) break;
        end--;
      }
      if (end === start) { hit = []; break; } // WordPiece: an unknown word becomes [UNK], which model2vec drops
      hit.push(id); start = end;
    }
    if (cache.size < 200000) cache.set(word, hit);
    return hit;
  };
  return {
    dim,
    embed(text) {
      const v = new Float32Array(dim);
      let count = 0;
      for (const w of bertTokens(text)) for (const id of pieces(w)) {
        if (id === unk) continue;
        const s = scale[id], o = id * dim;
        for (let d = 0; d < dim; d++) v[d] += emb[o + d] * s;
        count++;
      }
      let norm = 0; for (let d = 0; d < dim; d++) norm += v[d] * v[d];
      norm = Math.sqrt(norm) || 1;
      for (let d = 0; d < dim; d++) v[d] /= norm;
      return v;
    },
  };
}

// ---------- engine (server) ----------

function levenshtein(a, b, max) {
  if (Math.abs(a.length - b.length) > max) return max + 1;
  let prev = Array.from({ length: b.length + 1 }, (_, i) => i);
  for (let i = 1; i <= a.length; i++) {
    const cur = [i];
    let best = i;
    for (let j = 1; j <= b.length; j++) {
      cur[j] = Math.min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (a[i - 1] === b[j - 1] ? 0 : 1));
      best = Math.min(best, cur[j]);
    }
    if (best > max) return max + 1;
    prev = cur;
  }
  return prev[b.length];
}

export function createSearch(dir) {
  let state = null, stamp = 0, model = null;
  const load = () => {
    const t = statSync(join(dir, 'index.json')).mtimeMs;
    if (state && t === stamp) return state;
    const { dim, articles, pages, windows } = JSON.parse(readFileSync(join(dir, 'index.json'), 'utf8'));
    const raw = readFileSync(join(dir, 'vectors.bin'));
    const n = pages.length, nw = windows.length;
    const scales = new Float32Array(raw.buffer.slice(raw.byteOffset, raw.byteOffset + nw * 4));
    const vecs = new Int8Array(raw.buffer.slice(raw.byteOffset + nw * 4, raw.byteOffset + nw * 4 + nw * dim));
    model ??= loadModel(join(dir, 'model'));
    // Keyword index: page text plus its page title once more. Article titles are left out: they would make
    // every short page of an article (part openers, say) outrank the pages that discuss the words.
    const postings = new Map();
    const lengths = new Float32Array(n);
    pages.forEach((p, i) => {
      p.folded = fold(p.text);
      const terms = words(fold(`${p.title} `) + p.folded);
      lengths[i] = terms.length;
      const tf = new Map();
      for (const t of terms) tf.set(t, (tf.get(t) ?? 0) + 1);
      for (const [t, c] of tf) { let l = postings.get(t); if (!l) postings.set(t, l = []); l.push(i, c); }
    });
    const avg = lengths.reduce((s, x) => s + x, 0) / (n || 1);
    const byLength = new Map();
    for (const t of postings.keys()) { if (!byLength.has(t.length)) byLength.set(t.length, []); byLength.get(t.length).push(t); }
    state = { dim, articles, pages, windows, scales, vecs, postings, lengths, avg, byLength, n };
    stamp = t;
    return state;
  };

  // Near spellings within an edit distance that grows with word length, and longer words with this prefix.
  const expand = (s, term, fuzzy) => {
    const out = new Map();
    if (s.postings.has(term)) out.set(term, 1);
    if (!fuzzy && out.size) return out;
    const max = term.length <= 3 ? 0 : term.length <= 6 ? 1 : 2;
    for (let len = term.length - max; len <= term.length + max; len++) {
      for (const t of s.byLength.get(len) ?? []) {
        if (out.has(t)) continue;
        const d = levenshtein(term, t, max);
        if (d <= max) out.set(t, d === 0 ? 1 : 0.6 / d);
      }
    }
    if (term.length >= 4) {
      let added = 0;
      for (const [len, list] of s.byLength) {
        if (len <= term.length || len > term.length + 8) continue;
        for (const t of list) if (!out.has(t) && t.startsWith(term) && added++ < 60) out.set(t, 0.5);
      }
    }
    return out;
  };

  const bm25 = (s, terms, fuzzy) => {
    const scores = new Float32Array(s.n), matched = new Set();
    const k1 = 1.2, b = 0.5;
    for (const term of terms) {
      for (const [t, w] of expand(s, term, fuzzy)) {
        const list = s.postings.get(t);
        const idf = Math.log(1 + (s.n - list.length / 2 + 0.5) / (list.length / 2 + 0.5));
        matched.add(t);
        for (let i = 0; i < list.length; i += 2) {
          const d = list[i], tf = list[i + 1];
          scores[d] += w * idf * (tf * (k1 + 1)) / (tf + k1 * (1 - b + b * s.lengths[d] / s.avg));
        }
      }
    }
    return { scores, matched: [...matched] };
  };

  // Each page scores as its best passage; best[i] remembers that passage for the snippet.
  const cosine = (s, q) => {
    const scores = new Float32Array(s.n), best = new Int32Array(s.n).fill(-1);
    for (let w = 0; w < s.windows.length; w++) {
      let dot = 0; const o = w * s.dim;
      for (let d = 0; d < s.dim; d++) dot += q[d] * s.vecs[o + d];
      dot *= s.scales[w];
      const i = s.windows[w][0];
      if (best[i] < 0 || dot > scores[i]) { scores[i] = dot; best[i] = w; }
    }
    s.bestWindow = best;
    return scores;
  };

  const rank = (scores, filter) => {
    const idx = [];
    for (let i = 0; i < scores.length; i++) if (scores[i] > 0 && (!filter || filter(i))) idx.push(i);
    return idx.sort((x, y) => scores[y] - scores[x]);
  };

  // A window of the page around the best cluster of matches, with the matches marked.
  const snippet = (s, i, needles, query) => {
    const p = s.pages[i], text = p.text, f = p.folded, W = 260;
    let hits = [];
    for (const nd of needles) {
      if (!nd) continue;
      const isWord = /^[\p{L}\p{N}]+$/u.test(nd);
      for (let k = f.indexOf(nd); k >= 0 && hits.length < 400; k = f.indexOf(nd, k + 1)) {
        if (isWord && (/[\p{L}\p{N}]/u.test(f[k - 1] ?? '') || /[\p{L}\p{N}]/u.test(f[k + nd.length] ?? ''))) continue;
        hits.push([k, k + nd.length, nd]);
      }
    }
    hits.sort((x, y) => x[0] - y[0]);
    let start = 0;
    if (hits.length) {
      let best = -1;
      for (const [k] of hits) {
        const kinds = new Set(hits.filter((h) => h[0] >= k && h[1] <= k + W).map((h) => h[2])).size;
        if (kinds > best) { best = kinds; start = k; }
      }
      start = Math.max(0, start - 60);
    } else if (query && s.bestWindow?.[i] >= 0) {
      // No literal match: show the passage closest in meaning to the query.
      start = s.windows[s.bestWindow[i]][1];
    }
    if (start > 0) { const sp = text.lastIndexOf(' ', start); start = sp > start - 30 ? sp + 1 : start; }
    let end = Math.min(text.length, start + W);
    if (end < text.length) { const sp = text.lastIndexOf(' ', end); if (sp > start + W / 2) end = sp; }
    const marks = hits.filter(([a, z]) => a >= start && z <= end).map(([a, z]) => [a - start, z - start]);
    return { text: (start > 0 ? '…' : '') + text.slice(start, end) + (end < text.length ? '…' : ''), marks: marks.map(([a, z]) => start > 0 ? [a + 1, z + 1] : [a, z]) };
  };

  return function search(rawQuery, mode = 'words', limit = 40) {
    const s = load();
    s.bestWindow = null;
    const t0 = performance.now();
    const query = String(rawQuery ?? '').slice(0, 300).trim();
    if (!query) return { results: [], total: 0 };
    const folded = fold(query).replace(/\s+/g, ' ');
    const phrases = [...folded.matchAll(/"([^"]+)"/g)].map((m) => m[1].trim()).filter(Boolean);
    const loose = folded.replace(/"[^"]*"/g, ' ').trim();
    if (mode === 'exact' && !phrases.length) phrases.push(folded.replace(/"/g, '').trim());
    const filter = phrases.length ? (i) => phrases.every((ph) => s.pages[i].folded.includes(ph)) : null;
    const terms = [...new Set(words(mode === 'exact' ? '' : loose))].filter((t) => !STOP.has(t) || words(loose).length === 1);

    let order, needles = [...phrases];
    if (mode === 'exact') {
      const scores = new Float32Array(s.n);
      for (let i = 0; i < s.n; i++) if (filter(i)) for (const ph of phrases) { let c = 0; for (let k = s.pages[i].folded.indexOf(ph); k >= 0 && c < 50; k = s.pages[i].folded.indexOf(ph, k + 1)) c++; scores[i] += 1 + Math.log(c || 1); }
      order = rank(scores);
    } else if (mode === 'concept') {
      order = rank(cosine(s, model.embed(loose || phrases.join(' '))), filter);
      needles.push(...terms);
    } else {
      const lexical = terms.length ? bm25(s, terms, mode === 'fuzzy') : { scores: new Float32Array(s.n).fill(phrases.length ? 1 : 0), matched: [] };
      needles.push(...lexical.matched);
      const lex = rank(lexical.scores, filter);
      if (mode === 'fuzzy') order = lex;
      else {
        // Reciprocal rank fusion of keywords and concepts. Concepts alone cannot add pages far down their list.
        const sem = rank(cosine(s, model.embed(loose || phrases.join(' '))), filter).slice(0, 200);
        const fused = new Map();
        lex.slice(0, 400).forEach((i, r) => fused.set(i, (fused.get(i) ?? 0) + 1 / (60 + r)));
        sem.forEach((i, r) => fused.set(i, (fused.get(i) ?? 0) + 0.8 / (60 + r)));
        order = [...fused.keys()].sort((x, y) => fused.get(y) - fused.get(x));
      }
    }
    // At most three pages from any one article, so one long article cannot fill the list.
    const perArticle = new Map(), results = [];
    for (const i of order) {
      const p = s.pages[i];
      const c = perArticle.get(p.a) ?? 0;
      if (c >= 3) continue;
      perArticle.set(p.a, c + 1);
      const a = s.articles[p.a];
      results.push({ url: `${a.url}#${p.id}`, n: a.n, article: a.title, page: p.title, part: p.part, snippet: snippet(s, i, needles, mode === 'exact' ? '' : loose) });
      if (results.length >= limit) break;
    }
    return { results, total: order.length, ms: Math.round(performance.now() - t0) };
  };
}
