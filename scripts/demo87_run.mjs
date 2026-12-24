// One measurement for article 7.02, run in a fresh Node process so V8 flags apply to it alone:
//   node [v8 flags] scripts/demo87_run.mjs <experiment> [args]
// Prints one JSON line. scripts/demo87.py runs every configuration several times and keeps medians.
import { readFileSync } from 'node:fs';
import { join, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';
import { createRequire } from 'node:module';
const here = dirname(fileURLToPath(import.meta.url));
const W = (n) => readFileSync(join(here, 'demo87_cache', 'wasm', n + '.wasm'));
const now = () => performance.now();
const [exp, arg] = process.argv.slice(2);

if (exp === 'rand') {
  // random-access kernel: compile, warm up until optimized, then time 5 runs of 20M accesses within the mask
  const { exports: e } = new WebAssembly.Instance(new WebAssembly.Module(W(arg)));
  const mask = Number(process.argv[4]) & ~3;
  for (let w = 0; w < 6; w++) e.run(2_000_000, w + 1, mask);
  const t = [];
  for (let r = 0; r < 5; r++) { const t0 = now(); e.run(20_000_000, 99 + r, mask); t.push(now() - t0); }
  console.log(JSON.stringify({ ms: t.sort((a, b) => a - b)[2] }));
} else if (exp === 'scan') {
  // throughput-bound scan of a 32 KiB block, 20,000 times (about 164M loads)
  const { exports: e } = new WebAssembly.Instance(new WebAssembly.Module(W(arg)));
  for (let w = 0; w < 4; w++) e.run(2000, 32768);
  const t = [];
  for (let r = 0; r < 5; r++) { const t0 = now(); e.run(20000, 32768); t.push(now() - t0); }
  console.log(JSON.stringify({ ms: t.sort((a, b) => a - b)[2] }));
} else if (exp === 'matmul') {
  // tiering curve: time each of the first R multiplications of two n x n matrices
  const n = Number(arg || 160), R = Number(process.argv[4] || 30);
  const { exports: e } = new WebAssembly.Instance(new WebAssembly.Module(W('matmul')));
  e.init(n);
  const t = [];
  for (let r = 0; r < R; r++) { const t0 = now(); e.mm(n); t.push(now() - t0); }
  console.log(JSON.stringify({ ms: t }));
} else if (exp === 'compile') {
  // compile the 2,000-function module synchronously, then call every function once
  const bytes = W('big');
  const t0 = now(); const mod = new WebAssembly.Module(bytes); const t1 = now();
  const { exports: e } = new WebAssembly.Instance(mod); const t2 = now();
  let s = 0; for (let f = 0; f < 2000; f++) s ^= e['f' + f](f, 500);
  const t3 = now();
  console.log(JSON.stringify({ compile: t1 - t0, instantiate: t2 - t1, firstCalls: t3 - t2, total: t3 - t0, s }));
} else if (exp === 'features') {
  // which proposals this engine validates, with whatever flags this process was started with
  const require = createRequire(join(here, 'demo87_cache', 'npm', 'package.json'));
  const fd = await import(join(here, 'demo87_cache', 'npm', 'node_modules', 'wasm-feature-detect', 'dist', 'esm', 'index.js'));
  const res = {};
  for (const [k, f] of Object.entries(fd)) { if (typeof f === 'function') { try { res[k] = await f(); } catch { res[k] = false; } } }
  console.log(JSON.stringify(res));
} else {
  throw new Error('unknown experiment ' + exp);
}
