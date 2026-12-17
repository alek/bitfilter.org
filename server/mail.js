// Sends a plain-text email through the local sendmail. FROM can be set in the environment.
'use strict';
const { spawn } = require('child_process');
const FROM = process.env.FROM || 'bitfilter <list@bitfilter.org>';
const clean = (s) => String(s).replace(/[\r\n]+/g, ' ');

exports.sendMail = ({ to, subject, text, headers = {} }) => new Promise((resolve, reject) => {
  const extra = Object.entries(headers).map(([k, v]) => `${k}: ${clean(v)}\n`).join('');
  const message = `From: ${FROM}\nTo: ${clean(to)}\nSubject: ${clean(subject)}\nMIME-Version: 1.0\nContent-Type: text/plain; charset=utf-8\nContent-Transfer-Encoding: 8bit\n${extra}\n${text}`;
  const p = spawn(process.env.SENDMAIL || '/usr/sbin/sendmail', ['-t', '-i', '-f', FROM.replace(/^.*<|>.*$/g, '')]);
  p.on('error', reject);
  p.on('close', (code) => (code === 0 ? resolve() : reject(new Error(`sendmail exited ${code}`))));
  p.stdin.end(message);
});
