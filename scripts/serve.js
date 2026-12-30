// Dependency-free static server. ES modules need http://, not file://.
// Listens on localhost by default, which is what production uses behind nginx. `npm start` sets
// HOST=0.0.0.0 to share a preview on the local network. Either way it serves only what is published:
// source, server code, caches and dotfiles stay private.
import { createServer } from 'node:http';
import { createReadStream } from 'node:fs';
import { readFile, stat } from 'node:fs/promises';
import { pipeline } from 'node:stream';
import { networkInterfaces } from 'node:os';
import { extname, join, normalize, resolve, sep } from 'node:path';
import { createSearch } from './search.mjs';

const root = resolve(process.argv[2] ?? '.');
const port = Number(process.env.PORT ?? 4173);
const host = process.env.HOST ?? '127.0.0.1';
const types = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.woff2': 'font/woff2', '.otf': 'font/otf', '.svg': 'image/svg+xml', '.json': 'application/json', '.png': 'image/png', '.jpg': 'image/jpeg', '.mp3': 'audio/mpeg', '.mp4': 'video/mp4', '.ico': 'image/x-icon', '.pdf': 'application/pdf' };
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
  if (parts[0] === 'pdf') return parts.join('/') !== 'pdf/bitfilter.pdf'; // the PDF edition, not its sources
  return parts.some((p) => p.startsWith('.') || p === '_blank') || privateTop.has(parts[0]) || privateFiles.has(parts.join('/'));
}

// Large files are streamed rather than read into memory, with single byte ranges so downloads can resume.
const STREAM_FROM = 4 * 1024 * 1024;
function sendLarge(req, res, file, info) {
  const etag = `"${info.size.toString(16)}-${Math.floor(info.mtimeMs).toString(16)}"`;
  const headers = { 'content-type': types[extname(file)] ?? 'application/octet-stream', 'accept-ranges': 'bytes', etag, 'last-modified': info.mtime.toUTCString(), 'cache-control': 'no-cache' };
  if (req.headers['if-none-match'] === etag) return res.writeHead(304, headers).end();
  let start = 0, end = info.size - 1, code = 200;
  const range = /^bytes=(\d*)-(\d*)$/.exec(req.headers.range ?? '');
  const fresh = !req.headers['if-range'] || req.headers['if-range'] === etag;
  if (range && fresh && (range[1] || range[2])) {
    if (range[1]) { start = Number(range[1]); if (range[2]) end = Math.min(end, Number(range[2])); }
    else start = Math.max(0, info.size - Number(range[2]));
    if (start > end) return res.writeHead(416, { 'content-range': `bytes */${info.size}` }).end();
    code = 206; headers['content-range'] = `bytes ${start}-${end}/${info.size}`;
  }
  res.writeHead(code, { ...headers, 'content-length': end - start + 1 });
  if (req.method === 'HEAD') return res.end();
  pipeline(createReadStream(file, { start, end }), res, () => {}); // a cancelled download is not an error
}

createServer(async (req, res) => {
  let url, path;
  try { url = new URL(req.url, 'http://x'); path = normalize(decodeURIComponent(url.pathname)); } catch { return res.writeHead(400).end(); }
  if (url.pathname === '/api/search') return answerSearch(url, res);
  let file = join(root, path);
  if (!file.startsWith(root) || isPrivate(file.slice(root.length))) return res.writeHead(404).end('Not found');
  try {
    const info = await stat(file);
    if (info.isDirectory()) file = join(file, 'index.html');
    else if (info.size >= STREAM_FROM) return sendLarge(req, res, file, info);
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
