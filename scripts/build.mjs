// Builds the published assets and points every page at them. Run before publishing (scripts/deploy.sh does this).
// The sources stay as they are: pages written by the generators link bft/bft.css, zine/zine.css and zine/zine.js,
// and this script swaps those for:
//   dist/site-<hash>.css  both stylesheets in one minified file
//   dist/zine-<hash>.js   zine.js and the bft modules in one minified file (particles load as a separate chunk)
// plus preloads for the two fonts every page uses, so they download alongside the stylesheet instead of after it.
// File names carry a content hash, so a changed file is always a new URL. Safe to run repeatedly.
import { build, transform } from 'esbuild';
import { createHash } from 'node:crypto';
import { readFileSync, writeFileSync, readdirSync, rmSync, mkdirSync, existsSync, copyFileSync } from 'node:fs';
import katex from 'katex';
import { writeIssues } from './issues.mjs';
import { buildSearchIndex } from './search.mjs';
import { ensureModel } from './search-model.mjs';
import { join, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';

const root = join(dirname(fileURLToPath(import.meta.url)), '..');
const dist = join(root, 'dist');
const hash = (s) => createHash('sha1').update(s).digest('hex').slice(0, 10);
const FONTS = ['bft/fonts/inter-tight-latin-wght-normal.woff2', 'bft/fonts/dm-mono-latin-400-normal.woff2'];

rmSync(dist, { recursive: true, force: true });
mkdirSync(dist);

// Stylesheets: bft.css refers to its fonts relative to bft/, so re-point them from dist/.
const css = readFileSync(join(root, 'bft/bft.css'), 'utf8').replaceAll('url("fonts/', 'url("../bft/fonts/')
  + '\n' + readFileSync(join(root, 'zine/zine.css'), 'utf8');
const { code: cssMin } = await transform(css, { loader: 'css', minify: true });
const cssName = `site-${hash(cssMin)}.css`;
writeFileSync(join(dist, cssName), cssMin);

// Scripts: no syntax lowering (target esnext), so the bundle runs exactly the source code.
const js = await build({
  entryPoints: [join(root, 'zine/zine.js')], bundle: true, splitting: true, format: 'esm', minify: true,
  target: 'esnext', outdir: dist, entryNames: '[name]-[hash]', chunkNames: '[name]-[hash]', write: true, metafile: true, logLevel: 'warning',
});
const jsName = Object.entries(js.metafile.outputs).find(([, o]) => o.entryPoint?.endsWith('zine/zine.js'))[0].split('/').pop();

// Math: generators write <span|div class="z-tex" data-tex="…"><!--tex-->…<!--/tex--></span|div>. KaTeX renders the TeX
// between the markers into static HTML (no math JavaScript in the browser); data-tex keeps the source, so this is
// repeatable. Pages with math also get KaTeX's stylesheet; its woff2 fonts are copied to dist/katex/.
const katexDir = join(root, 'node_modules/katex/dist');
mkdirSync(join(dist, 'katex'));
for (const f of readdirSync(join(katexDir, 'fonts')).filter((f) => f.endsWith('.woff2'))) copyFileSync(join(katexDir, 'fonts', f), join(dist, 'katex', f));
const katexCss = readFileSync(join(katexDir, 'katex.min.css'), 'utf8')
  .replace(/,url\(fonts\/[^)]+\.woff\) format\("woff"\)|,url\(fonts\/[^)]+\.ttf\) format\("truetype"\)/g, '')
  .replaceAll('url(fonts/', 'url(katex/');
const { code: katexMin } = await transform(katexCss + '\n' + readFileSync(join(root, 'zine/math.css'), 'utf8'), { loader: 'css', minify: true });
const katexName = `katex-${hash(katexMin)}.css`;
writeFileSync(join(dist, katexName), katexMin);
const unescape = (s) => s.replace(/&quot;/g, '"').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&#39;/g, "'").replace(/&amp;/g, '&');
const TEX = /(<(span|div) class="z-tex[^"]*" data-tex="([^"]*)"[^>]*>)<!--tex-->[\s\S]*?<!--\/tex-->/g;
const renderMath = (s, page) => s.replace(TEX, (_, open, tag, tex) => {
  try {
    return open + '<!--tex-->' + katex.renderToString(unescape(tex), { displayMode: tag === 'div', throwOnError: true, output: 'htmlAndMathml', strict: 'ignore' }) + '<!--/tex-->';
  } catch (e) { throw new Error(`${page}: bad TeX ${JSON.stringify(unescape(tex))}: ${e.message}`); }
});

// Pages: drop any earlier asset tags, built or source, and put the built ones where the first stylesheet was.
// Homepage list and issue pages come from scripts/articles.json. Articles live at issues/N/articles/MM/.
const issuePages = writeIssues(root);
const ISSUES = readdirSync(join(root, 'issues')).filter((d) => /^\d+$/.test(d) && existsSync(join(root, 'issues', d, 'articles')));
const pages = ['index.html', 'about/index.html', 'search/index.html', ...issuePages,
  ...ISSUES.flatMap((i) => readdirSync(join(root, 'issues', i, 'articles')).map((d) => `issues/${i}/articles/${d}/index.html`))]
  .filter((p) => existsSync(join(root, p)) && !p.includes('_blank'));
const ASSET_LINK = /[ \t]*<link rel="(?:stylesheet|preload|modulepreload)" href="[./]*(?:bft\/bft\.css|zine\/zine\.css|dist\/site-[0-9a-f]+\.css|dist\/katex-[0-9a-f]+\.css|dist\/zine-\w+\.js|bft\/fonts\/[^"]+)[^>]*>\n?/g;
const SCRIPT = /<script type="module" src="([./]*)(?:zine\/zine|dist\/zine-[\w]+)\.js(?:\?v=[0-9a-f]+)?"><\/script>/;
for (const page of pages) {
  const file = join(root, page);
  const s0 = readFileSync(file, 'utf8');
  const s = renderMath(s0, page);
  const m = s.match(SCRIPT);
  if (!m) { if (s !== s0) writeFileSync(file, s); continue; }
  const up = m[1];
  const head = FONTS.map((f) => `<link rel="preload" href="${up}${f}" as="font" type="font/woff2" crossorigin>\n`).join('')
    + `<link rel="stylesheet" href="${up}dist/${cssName}">\n`
    + (s.includes('class="z-tex') ? `<link rel="stylesheet" href="${up}dist/${katexName}">\n` : '');
  const first = s.search(ASSET_LINK);
  if (first < 0) continue;
  let out = s.slice(0, first) + '\u0000' + s.slice(first);
  out = out.replace(ASSET_LINK, '').replace('\u0000', head).replace(SCRIPT, `<script type="module" src="${up}dist/${jsName}"></script>`);
  if (out !== s) writeFileSync(file, out);
}
console.log(`dist/${cssName} ${cssMin.length} B, dist/${jsName} ${Object.values(js.metafile.outputs).map((o) => o.bytes).join(' + ')} B, ${pages.length} pages`);
// Search: server/search/index.json and vectors.bin, read by the server's /api/search (scripts/search.mjs).
await ensureModel();
const indexed = buildSearchIndex(root);
console.log(`search index: ${indexed.pages} pages from ${indexed.articles} articles`);
