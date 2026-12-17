// bitfilter mailing list: a tiny double opt-in service with no dependencies.
// Runs on the server behind nginx (location /api/). Stores addresses in a JSON file outside the web root
// and sends mail with the local sendmail. Node 15 or later.
//
//   POST /api/subscribe        email=...   adds a pending address and sends a confirmation link
//   GET  /api/confirm?t=...                 confirms it
//   GET  /api/unsubscribe?t=...             removes it
//
// Every response redirects back to /about/ with a status, so the page needs no JavaScript.
'use strict';
const http = require('http');
const fs = require('fs');
const path = require('path');
const crypto = require('crypto');
const { sendMail } = require('./mail');

const PORT = Number(process.env.PORT || 4191);
const SITE = process.env.SITE || 'https://bitfilter.org';
const DATA = process.env.DATA || path.join(__dirname, 'data');
const FILE = path.join(DATA, 'subscribers.json');
const PENDING_DAYS = 7;

fs.mkdirSync(DATA, { recursive: true });
const load = () => { try { return JSON.parse(fs.readFileSync(FILE, 'utf8')); } catch (e) { return { subscribers: [] }; } };
const save = (db) => { const tmp = FILE + '.tmp'; fs.writeFileSync(tmp, JSON.stringify(db, null, 1)); fs.renameSync(tmp, FILE); };
const token = () => crypto.randomBytes(18).toString('hex');
const valid = (e) => typeof e === 'string' && e.length <= 254 && /^[^\s@<>()"',;]+@[^\s@<>()"',;]+\.[^\s@<>()"',;]{2,}$/.test(e);

// A few requests per address per hour is plenty for a sign-up form.
const hits = new Map();
const limited = (ip) => {
  const now = Date.now(); const list = (hits.get(ip) || []).filter((t) => now - t < 3600e3);
  list.push(now); hits.set(ip, list); return list.length > 6;
};

const back = (res, status) => { res.writeHead(303, { Location: `/about/?list=${status}#list`, 'Cache-Control': 'no-store' }); res.end(); };

async function subscribe(email) {
  const db = load();
  const now = Date.now();
  db.subscribers = db.subscribers.filter((s) => s.confirmed || now - s.created < PENDING_DAYS * 864e5);
  let s = db.subscribers.find((x) => x.email === email);
  if (s && s.confirmed) return; // already on the list: say nothing different, send nothing
  if (!s) { s = { email, token: token(), created: now, confirmed: null }; db.subscribers.push(s); }
  save(db);
  await sendMail({
    to: email,
    subject: 'Confirm your bitfilter subscription',
    text: `Someone, probably you, asked to get an email when bitfilter publishes a new article.\n\nTo confirm, open this link:\n${SITE}/api/confirm?t=${s.token}\n\nIf it wasn't you, ignore this email and nothing will happen.\n\nbitfilter\n${SITE}/\n`,
  });
}

function confirm(t) {
  const db = load(); const s = db.subscribers.find((x) => x.token === t);
  if (!s) return false;
  if (!s.confirmed) { s.confirmed = Date.now(); save(db); }
  return true;
}

function unsubscribe(t) {
  const db = load(); const n = db.subscribers.length;
  db.subscribers = db.subscribers.filter((x) => x.token !== t);
  if (db.subscribers.length !== n) save(db);
  return db.subscribers.length !== n;
}

function body(req) {
  return new Promise((resolve, reject) => {
    let data = '';
    req.on('data', (c) => { data += c; if (data.length > 4096) { reject(new Error('too large')); req.destroy(); } });
    req.on('end', () => resolve(new URLSearchParams(data)));
    req.on('error', reject);
  });
}

http.createServer(async (req, res) => {
  const url = new URL(req.url, SITE);
  const ip = req.headers['x-real-ip'] || req.socket.remoteAddress;
  try {
    if (req.method === 'POST' && url.pathname === '/api/subscribe') {
      if (limited(ip)) return back(res, 'later');
      const form = await body(req);
      if (form.get('website')) return back(res, 'check'); // a field people cannot see; bots fill it
      const email = String(form.get('email') || '').trim().toLowerCase();
      if (!valid(email)) return back(res, 'invalid');
      await subscribe(email);
      return back(res, 'check');
    }
    if (req.method === 'GET' && url.pathname === '/api/confirm') return back(res, confirm(url.searchParams.get('t')) ? 'confirmed' : 'unknown');
    if (req.method === 'GET' && url.pathname === '/api/unsubscribe') return back(res, unsubscribe(url.searchParams.get('t')) ? 'removed' : 'unknown');
    res.writeHead(404, { 'Content-Type': 'text/plain' }); res.end('Not found');
  } catch (e) {
    console.error(new Date().toISOString(), e.message);
    back(res, 'error');
  }
}).listen(PORT, '127.0.0.1', () => console.log(`bitfilter list on 127.0.0.1:${PORT}`));
