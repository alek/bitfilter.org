// Emails every confirmed subscriber about one new article. Each article is sent once.
//   node notify.js --number 08 --title "Circle packing" --url https://bitfilter.org/issues/0/articles/08/  (article N.MM: /issues/N/articles/MM/) --summary "..." [--dry-run]
'use strict';
const fs = require('fs');
const path = require('path');
const { sendMail } = require('./mail');

const args = {};
const argv = process.argv.slice(2);
for (let i = 0; i < argv.length; i++) if (argv[i].startsWith('--')) args[argv[i].slice(2)] = argv[i + 1] && !argv[i + 1].startsWith('--') ? argv[++i] : true;
if (!args.number || !args.title || !args.url) { console.error('Need --number, --title and --url'); process.exit(1); }

const SITE = process.env.SITE || 'https://bitfilter.org';
const DATA = process.env.DATA || path.join(__dirname, 'data');
const db = JSON.parse(fs.readFileSync(path.join(DATA, 'subscribers.json'), 'utf8'));
const sentFile = path.join(DATA, 'sent.json');
const sent = fs.existsSync(sentFile) ? JSON.parse(fs.readFileSync(sentFile, 'utf8')) : {};
if (sent[args.number] && !args.force) { console.log(`Article ${args.number} was already sent on ${sent[args.number].at}.`); process.exit(0); }

const people = db.subscribers.filter((s) => s.confirmed);
console.log(`${people.length} confirmed subscribers${args['dry-run'] ? ' (dry run, nothing sent)' : ''}`);
(async () => {
  let ok = 0;
  for (const s of people) {
    const unsub = `${SITE}/api/unsubscribe?t=${s.token}`;
    const text = `New on bitfilter: ${args.title}\n\n${args.summary ? args.summary + '\n\n' : ''}Read it here:\n${args.url}\n\n--\nYou get this because you subscribed at ${SITE}/about/\nTo stop these emails: ${unsub}\n`;
    if (args['dry-run']) { ok++; continue; }
    try {
      await sendMail({ to: s.email, subject: `bitfilter ${args.number}: ${args.title}`, text, headers: { 'List-Unsubscribe': `<${unsub}>` } });
      ok++;
    } catch (e) { console.error(s.email, e.message); }
  }
  if (!args['dry-run']) { sent[args.number] = { at: new Date().toISOString(), title: args.title, recipients: ok }; fs.writeFileSync(sentFile, JSON.stringify(sent, null, 1)); }
  console.log(`Sent ${ok} of ${people.length}.`);
})();
