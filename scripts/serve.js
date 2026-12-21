// Dependency-free static server. ES modules need http://, not file://.
// Listens on localhost by default, which is what production uses behind nginx. `npm start` sets
// HOST=0.0.0.0 to share a preview on the local network. Either way it serves only what is published:
// source, server code, caches and dotfiles stay private.
import { createServer } from 'node:http';
import { readFile, stat } from 'node:fs/promises';
import { networkInterfaces } from 'node:os';
import { extname, join, normalize, resolve, sep } from 'node:path';
import { createSearch } from './search.mjs';

const root = resolve(process.argv[2] ?? '.');
const port = Number(process.env.PORT ?? 4173);
const host = process.env.HOST ?? '127.0.0.1';
const types = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.woff2': 'font/woff2', '.otf': 'font/otf', '.svg': 'image/svg+xml', '.json': 'application/json', '.png': 'image/png', '.jpg': 'image/jpeg', '.mp3': 'audio/mpeg', '.mp4': 'video/mp4', '.ico': 'image/x-icon' };
// Mirrors the excludes in deploy.sh, plus dotfiles (.git, .claude, .gitignore).
const privateTop = new Set(['scripts', 'server', 'node_modules', 'undefined', 'README.md', 'package.json', 'package-lock.json']);
const privateFiles = new Set(['bft/CLAUDE.md', 'bft/STYLE.md', 'bft/index.html']);

// Site search: GET /api/search?q=…&mode=words|exact|fuzzy|concept. Queries are answered in memory and never logged.
let search;
function answerSearch(url, res) {
  const json = (code, body) => res.writeHead(code, { 'content-type': 'application/json', 'cache-control': 'no-store' }).end(JSON.stringify(body));
  try {
    search ??= createSearch(join(root, 'server/search'));
    const mode = ['words', 'exact', 'fuzzy', 'concept'].includes(url.searchParams.get('mode')) ? url.searchParams.get('mode') : 'words';
    return json(200, search(url.searchParams.get('q') ?? '', mode));
  } catch {
    return json(503, { error: 'Search is not available on this server.' });
  }
}

function isPrivate(rel) {
  const parts = rel.split(sep).filter(Boolean);
  return parts.some((p) => p.startsWith('.') || p === '_blank') || privateTop.has(parts[0]) || privateFiles.has(parts.join('/'));
}

createServer(async (req, res) => {
  let url, path;
  try { url = new URL(req.url, 'http://x'); path = normalize(decodeURIComponent(url.pathname)); } catch { return res.writeHead(400).end(); }
  if (url.pathname === '/api/search') return answerSearch(url, res);
  let file = join(root, path);
  if (!file.startsWith(root) || isPrivate(file.slice(root.length))) return res.writeHead(404).end('Not found');
  try {
    if ((await stat(file)).isDirectory()) file = join(file, 'index.html');
    const body = await readFile(file);
    res.writeHead(200, { 'content-type': types[extname(file)] ?? 'application/octet-stream' }).end(body);
  } catch {
    res.writeHead(404).end('Not found');
  }
}).listen(port, host, () => {
  console.log(`http://localhost:${port}`);
  if (host === '0.0.0.0') for (const a of Object.values(networkInterfaces()).flat())
    if (a.family === 'IPv4' && !a.internal) console.log(`http://${a.address}:${port}`);
});
