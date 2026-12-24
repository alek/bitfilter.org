// Builds the WebAssembly modules for article 7.02's measurements (scripts/demo87.py runs this first).
// Text-format sources are written here and assembled with wabt (the npm build of the WebAssembly Binary
// Toolkit, installed into the git-ignored scripts/demo87_cache/npm). Output: scripts/demo87_cache/wasm/*.wasm
import { createRequire } from 'node:module';
import { mkdirSync, writeFileSync } from 'node:fs';
import { join, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';
const here = dirname(fileURLToPath(import.meta.url));
const cache = join(here, 'demo87_cache');
const require = createRequire(join(cache, 'npm', 'package.json'));
const wabt = await require('wabt')();
const out = join(cache, 'wasm'); mkdirSync(out, { recursive: true });

function emit(name, wat, features = {}) {
  const m = wabt.parseWat(name + '.wat', wat, features);
  m.validate();
  const { buffer } = m.toBinary({});
  writeFileSync(join(out, name + '.wasm'), buffer);
  writeFileSync(join(out, name + '.wat'), wat);
  return buffer.length;
}

// 1. Random access over a 16 MiB memory: a linear congruential generator picks a word, which is read and
// rewritten. Every access needs a bounds check, either explicit or by the guard-region trap handler.
// The same kernel with a 32-bit and a 64-bit index type (memory64); $m masks the address, so the working set
// can be the whole 16 MiB (cache misses dominate) or 32 KiB (stays in the L1 cache, so check costs show).
function randomAccess(idx64) {
  const addr = idx64 ? '(i64.extend_i32_u (local.get $a))' : '(local.get $a)';
  return `(module
  (memory (export "mem") ${idx64 ? 'i64 ' : ''}256 256)
  (func (export "run") (param $n i32) (param $x i32) (param $m i32) (result i32)
    (local $i i32) (local $a i32) (local $s i32)
    (loop $l
      (local.set $x (i32.add (i32.mul (local.get $x) (i32.const 1103515245)) (i32.const 12345)))
      (local.set $a (i32.and (i32.shr_u (local.get $x) (i32.const 4)) (local.get $m)))
      (local.set $s (i32.add (local.get $s) (i32.load ${addr})))
      (i32.store ${addr} (i32.xor (local.get $s) (local.get $a)))
      (br_if $l (i32.lt_u (local.tee $i (i32.add (local.get $i) (i32.const 1))) (local.get $n))))
    (local.get $s)))`;
}

// 1b. A throughput-bound scan: four independent loads per iteration summed into four accumulators, repeated over a
// 32 KiB block (in the L1 cache). With no long dependency chain, the extra compare-and-branch of an explicit
// bounds check competes for issue slots instead of hiding behind latency.
function scan(idx64) {
  // The address is formed once per iteration and the four loads use the static offset immediate, as a compiler
  // would emit them; with memory64 the index is a 64-bit value.
  const q = idx64 ? '(local.get $q)' : '(local.get $p)';
  const setq = idx64 ? '(local.set $q (i64.extend_i32_u (local.get $p)))' : '';
  return `(module
  (memory (export "mem") ${idx64 ? 'i64 ' : ''}256 256)
  (func (export "run") (param $reps i32) (param $len i32) (result i32)
    (local $r i32) (local $p i32) (local $q i64) (local $a i32) (local $b i32) (local $c i32) (local $d i32)
    (loop $lr
      (local.set $p (i32.const 0))
      (loop $lp
        ${setq}
        (local.set $a (i32.add (local.get $a) (i32.load offset=0 ${q})))
        (local.set $b (i32.add (local.get $b) (i32.load offset=4 ${q})))
        (local.set $c (i32.add (local.get $c) (i32.load offset=8 ${q})))
        (local.set $d (i32.add (local.get $d) (i32.load offset=12 ${q})))
        (br_if $lp (i32.lt_u (local.tee $p (i32.add (local.get $p) (i32.const 16))) (local.get $len))))
      (br_if $lr (i32.lt_u (local.tee $r (i32.add (local.get $r) (i32.const 1))) (local.get $reps))))
    (i32.add (i32.add (local.get $a) (local.get $b)) (i32.add (local.get $c) (local.get $d)))))`;
}

// 2. Dense f64 matrix multiply (n x n, three matrices in linear memory): a compute kernel to compare the
// interpreter, the baseline compiler (Liftoff), the optimizing compiler (TurboFan/Turboshaft) and dynamic tiering.
const matmul = `(module
  (memory (export "mem") 64)
  (func (export "init") (param $n i32)
    (local $i i32) (local $t i32)
    (local.set $t (i32.mul (i32.mul (local.get $n) (local.get $n)) (i32.const 3)))
    (loop $l
      (f64.store (i32.shl (local.get $i) (i32.const 3))
        (f64.div (f64.convert_i32_u (i32.rem_u (local.get $i) (i32.const 17))) (f64.const 7)))
      (br_if $l (i32.lt_u (local.tee $i (i32.add (local.get $i) (i32.const 1))) (local.get $t)))))
  (func (export "mm") (param $n i32) (result f64)
    (local $i i32) (local $j i32) (local $k i32) (local $acc f64) (local $nn i32) (local $b i32) (local $c i32)
    (local.set $nn (i32.mul (local.get $n) (local.get $n)))
    (local.set $b (i32.shl (local.get $nn) (i32.const 3)))
    (local.set $c (i32.shl (local.get $nn) (i32.const 4)))
    (local.set $i (i32.const 0))
    (loop $li
      (local.set $j (i32.const 0))
      (loop $lj
        (local.set $acc (f64.const 0))
        (local.set $k (i32.const 0))
        (loop $lk
          (local.set $acc (f64.add (local.get $acc)
            (f64.mul
              (f64.load (i32.shl (i32.add (i32.mul (local.get $i) (local.get $n)) (local.get $k)) (i32.const 3)))
              (f64.load (i32.add (local.get $b) (i32.shl (i32.add (i32.mul (local.get $k) (local.get $n)) (local.get $j)) (i32.const 3)))))))
          (br_if $lk (i32.lt_u (local.tee $k (i32.add (local.get $k) (i32.const 1))) (local.get $n))))
        (f64.store (i32.add (local.get $c) (i32.shl (i32.add (i32.mul (local.get $i) (local.get $n)) (local.get $j)) (i32.const 3))) (local.get $acc))
        (br_if $lj (i32.lt_u (local.tee $j (i32.add (local.get $j) (i32.const 1))) (local.get $n))))
      (br_if $li (i32.lt_u (local.tee $i (i32.add (local.get $i) (i32.const 1))) (local.get $n))))
    (f64.load (i32.add (local.get $c) (i32.const 8)))))`;

// 3. A large synthetic module for compile-time measurements: F functions of straight-line integer arithmetic with
// a branch every 16 operations, roughly what a code generator emits for unoptimized code.
function bigModule(F, ops) {
  let s = '(module\n';
  let seed = 7;
  const rnd = () => (seed = (seed * 1103515245 + 12345) >>> 0) >>> 8;
  const binops = ['i32.add', 'i32.sub', 'i32.mul', 'i32.xor', 'i32.and', 'i32.or', 'i32.shl', 'i32.shr_u', 'i32.rotl'];
  for (let f = 0; f < F; f++) {
    s += `(func $f${f} (export "f${f}") (param $a i32) (param $b i32) (result i32) (local $t i32)\n (local.set $t (local.get $a))\n`;
    for (let k = 0; k < ops; k++) {
      const op = binops[rnd() % binops.length];
      s += ` (local.set $t (${op} (local.get $t) (i32.const ${rnd() % 1000})))\n`;
      if (k % 16 === 15) s += ` (if (i32.gt_u (local.get $t) (local.get $b)) (then (local.set $t (i32.sub (local.get $t) (local.get $b)))))\n`;
    }
    s += ' (local.get $t))\n';
  }
  return s + ')';
}

const sizes = {
  rand32: emit('rand32', randomAccess(false)),
  rand64: emit('rand64', randomAccess(true), { memory64: true }),
  scan32: emit('scan32', scan(false)),
  scan64: emit('scan64', scan(true), { memory64: true }),
  matmul: emit('matmul', matmul),
  big: emit('big', bigModule(2000, 160)),
};
writeFileSync(join(out, 'sizes.json'), JSON.stringify(sizes, null, 1));
console.log('built', sizes);
