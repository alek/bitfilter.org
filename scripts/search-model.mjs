// Fetches the model2vec static embedding model minishlab/potion-retrieval-32M (MIT licence,
// https://huggingface.co/minishlab/potion-retrieval-32M) and converts it into the compact files search reads:
//   server/search/model/vocab.txt   one WordPiece token per line, in id order
//   server/search/model/emb.i8      int8 embeddings, 512 per token, row-major
//   server/search/model/scale.f32   one float32 scale per token (embedding = int8 * scale)
// The files are git-ignored. The build runs this when they are missing, and deploy.sh runs it on the server,
// so the model is downloaded once per machine (about 130 MB from Hugging Face, 33 MB after conversion).
// Usage: node scripts/search-model.mjs [hugging face model id]
import { readFileSync, writeFileSync, mkdirSync, existsSync } from 'node:fs';
import { join, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';

const MODEL = 'minishlab/potion-retrieval-32M';
const out = join(dirname(fileURLToPath(import.meta.url)), '../server/search/model');

export async function ensureModel(id = MODEL) {
  const done = join(out, 'config.json');
  if (existsSync(done) && JSON.parse(readFileSync(done, 'utf8')).source === id) return false;
  const get = async (f) => {
    const res = await fetch(`https://huggingface.co/${id}/resolve/main/${f}`);
    if (!res.ok) throw new Error(`${id}/${f}: HTTP ${res.status}`);
    return Buffer.from(await res.arrayBuffer());
  };
  convert(id, JSON.parse((await get('tokenizer.json')).toString('utf8')), await get('model.safetensors'));
  return true;
}

function convert(id, tok, buf) {
  const vocab = Object.entries(tok.model.vocab).sort((a, b) => a[1] - b[1]).map(([t]) => t);
  vocab.forEach((t, i) => { if (tok.model.vocab[t] !== i) throw new Error('vocab ids are not dense'); });

  // safetensors: 8-byte little-endian header length, a JSON header, then the raw tensors.
  const headerLen = Number(buf.readBigUInt64LE(0));
  const header = JSON.parse(buf.subarray(8, 8 + headerLen).toString('utf8'));
  const [name, info] = Object.entries(header).find(([k]) => k !== '__metadata__');
  if (info.dtype !== 'F32') throw new Error(`expected F32, got ${info.dtype}`);
  const [rows, dim] = info.shape;
  if (rows !== vocab.length) throw new Error(`${rows} rows for ${vocab.length} tokens`);
  const start = 8 + headerLen + info.data_offsets[0];
  const f32 = new Float32Array(buf.buffer.slice(buf.byteOffset + start, buf.byteOffset + start + rows * dim * 4));

  const i8 = new Int8Array(rows * dim);
  const scale = new Float32Array(rows);
  for (let r = 0; r < rows; r++) {
    let max = 0;
    for (let c = 0; c < dim; c++) max = Math.max(max, Math.abs(f32[r * dim + c]));
    scale[r] = max / 127 || 1;
    for (let c = 0; c < dim; c++) i8[r * dim + c] = Math.round(f32[r * dim + c] / scale[r]);
  }
  mkdirSync(out, { recursive: true });
  writeFileSync(join(out, 'vocab.txt'), vocab.join('\n'));
  writeFileSync(join(out, 'emb.i8'), i8);
  writeFileSync(join(out, 'scale.f32'), new Uint8Array(scale.buffer));
  // Written last: its presence marks a complete conversion.
  writeFileSync(join(out, 'config.json'), JSON.stringify({ source: id, tensor: name, rows, dim, license: 'MIT' }, null, 1));
  console.log(`search model: ${id}, ${rows} tokens x ${dim}`);
}

if (process.argv[1] === fileURLToPath(import.meta.url)) await ensureModel(process.argv[2]);
