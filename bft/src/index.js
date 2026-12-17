// Pure functions: no DOM. Safe to call in Node, a build step, or a desktop shell.
// Nothing here is specific to one design: configure() swaps the whole system.
import { octagon, pen, rng, strokes, hinge, toPath } from './geometry.js';
import { GLYPHS } from './glyphs.js';
import { ICONS } from './icons.js';
import { DEFAULTS } from './defaults.js';
import { inkProfile, pairAdvance } from './kerning.js';

export { GLYPHS } from './glyphs.js';
export { ICONS } from './icons.js';
export { DEFAULTS } from './defaults.js';
export { octagon, pen, sharpnessFor, rng, strokes, hinge, toPath } from './geometry.js';

const active = { glyphs: GLYPHS, icons: ICONS, ...DEFAULTS };
const profiles = new Map();

/** Replace any part of the active system: glyphs, icons, lattice, weight, softness, sharpness. */
export function configure(system) {
  Object.assign(active, system);
  profiles.clear();
}

/** Folds case and diacritics onto the glyph set. Returns null for anything else. */
export function glyphFor(ch) {
  const key = ch.normalize('NFD').replace(/\p{M}/gu, '').toUpperCase();
  return active.glyphs[ch] ?? active.glyphs[ch.toUpperCase()] ?? active.glyphs[key] ?? null;
}

function hash(str) {
  let h = 2166136261;
  for (const c of str) h = Math.imul(h ^ c.codePointAt(0), 16777619);
  return h >>> 0;
}

/**
 * Lay out text on the monospaced cell grid.
 *
 * weight    pen width in lattice units. 0.9 reads as text, 1.5 as display. Near 3.5 the
 *           counters close to slits and the letter stops working as a letter.
 * gap       space between lines. With kerning off, also the space between cells.
 * kerning   true places letters by their ink. false keeps every letter in an equal cell.
 * distance  space between letters when kerning, in lattice units, measured on the ink. Stays the same at any weight.
 * optical   0..1. 0 sets the closest points exactly at distance. 1 evens out the space between them by eye.
 * fracture  0..1. Removes and trims strokes.
 * shear     0..1. Cuts each glyph and leans the halves.
 * sharpness 0..1. 1 is an octagonal pen, 0 a square one. Defaults to sharper as weight rises.
 * seed      any integer. The same seed always gives the same result.
 * indent    cells to indent each line by, for example [2, 0, 2, 2].
 */
export function layout(text, opts = {}) {
  const { weight: rawWeight = active.weight, gap = 0.5, kerning = active.kerning ?? true, distance = active.distance ?? 0.6, optical = active.optical ?? 0.5, fracture = 0, shear = 0, seed = 1, indent = [], sharpness = active.sharpness, softness = active.softness } = opts;
  const [CELL_W, CELL_H] = active.lattice;
  const weight = rawWeight * (active.weightScale ?? 1);
  const a = weight / 2;
  const stepX = CELL_W + weight + gap;
  const stepY = CELL_H + weight + gap;
  const lines = String(text).split(/\n|\|/);
  const polys = [];
  const construction = [];
  let width = 0;
  const penOpts = { weight, softness, sharpness: sharpness ?? undefined };
  const profileOf = (ch, glyph) => {
    const key = `${ch}|${weight}|${softness}|${sharpness}`;
    if (!profiles.has(key)) profiles.set(key, inkProfile(glyph, penOpts, CELL_H));
    return profiles.get(key);
  };

  lines.forEach((line, row) => {
    const offset = indent[row] ?? 0;
    const chars = [...line];
    let prev = null; // the last letter placed: its origin and ink profile
    let spaces = 0;
    chars.forEach((ch, col) => {
      const glyph = glyphFor(ch);
      const ink = kerning && glyph?.length ? profileOf(ch, glyph) : null;
      if (kerning && !ink) { spaces += 1; return; }
      if (!kerning && (!glyph || !glyph.length)) return;
      let x;
      if (!kerning) x = (col + offset) * stepX + a;
      else if (!prev) x = (offset + spaces) * stepX - ink.minX; // ink starts flush with the margin
      else if (spaces) x = prev.x + prev.ink.maxX - ink.minX + distance + spaces * (CELL_W * 0.75 + distance);
      else x = prev.x + pairAdvance(prev.ink, ink, { distance, optical });
      if (kerning) {
        prev = { x, ink };
        spaces = 0;
        width = Math.max(width, x + ink.maxX);
      }
      const y = row * stepY + a;
      const random = rng(seed * 7919 + hash(ch) + col * 31 + row * 131);
      let parts = strokes(glyph, { weight, fracture, random, sharpness, softness });
      if (shear > 0 && random() < 0.35 + shear * 0.65) {
        const cut = Math.round(CELL_H * (0.33 + random() * 0.34));
        const lean = () => (random() - 0.5) * 0.8 * shear;
        parts = hinge(parts, cut, lean(), lean());
      }
      for (const p of parts) polys.push(p.map(([px, py]) => [px + x, py + y]));
      const big = CELL_W / 2;
      construction.push(octagon(x + big, y + big, big), octagon(x + big, y + CELL_H - big, big));
      for (const l of glyph) for (const [px, py] of l) construction.push(octagon(x + px, y + py, a));
    });
    if (!kerning) width = Math.max(width, (chars.length + offset) * stepX - gap);
  });

  return {
    polys,
    construction,
    width: Math.max(0, width),
    height: Math.max(0, lines.length * stepY - gap),
  };
}

const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' })[c]);

/** Render display type to an SVG string. It is filled with currentColor. */
export function displaySVG(text, opts = {}) {
  const { polys, construction, width, height } = layout(text, opts);
  const label = String(text).replace(/[|\n]/g, ' ');
  const size = opts.unit ? ` style="width:calc(${width.toFixed(2)} * ${opts.unit})"` : '';
  const guide = opts.construction
    ? `<path class="k-construction" d="${toPath(construction)}" fill="none" vector-effect="non-scaling-stroke"/>`
    : '';
  // Sheared halves lean out of their cells; the extra viewBox room keeps them visible.
  const pad = opts.shear ? 1.5 * opts.shear : 0;
  return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="${-pad} 0 ${(width + pad * 2).toFixed(2)} ${height.toFixed(2)}" role="img" aria-label="${esc(label)}"${size}><path d="${toPath(polys)}" fill="currentColor"/>${guide}</svg>`;
}

/** Render an icon to an SVG string. Weight is in lattice units, on an 8 unit lattice. */
export function iconSVG(name, { weight = 1, label, softness = active.softness, sharpness = active.sharpness } = {}) {
  const lines = active.icons[name];
  if (!lines) throw new Error(`Unknown icon "${name}". Available: ${Object.keys(active.icons).join(', ')}`);
  const a = weight / 2;
  const a11y = label ? `role="img" aria-label="${esc(label)}"` : 'aria-hidden="true"';
  return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="${-a} ${-a} ${8 + weight} ${8 + weight}" ${a11y}><path d="${toPath(strokes(lines, { weight, softness, sharpness }))}" fill="currentColor"/></svg>`;
}

/**
 * A field of pen stamps on a square grid, for backgrounds and image-like areas.
 * density 0..1 is how many cells are filled. chaos 0..1 varies their size.
 */
export function patternSVG({ cols = 12, rows = 6, density = 0.6, chaos = 0.5, seed = 1, softness = active.softness, sharpness = 1 } = {}) {
  const random = rng(seed * 104729);
  const polys = [];
  for (let y = 0; y < rows; y++) {
    for (let x = 0; x < cols; x++) {
      const on = random() < density;
      const size = 0.5 - chaos * random() * 0.42;
      if (on) polys.push(pen(x + 0.5, y + 0.5, size, sharpness, softness));
    }
  }
  return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${cols} ${rows}" aria-hidden="true"><path d="${toPath(polys)}" fill="currentColor"/></svg>`;
}

/** A strip of ticks driven by a seed, like the data edge on a print sheet. Decorative. */
export function stripSVG({ length = 120, height = 6, seed = 1 } = {}) {
  const random = rng(seed * 15485863);
  const parts = [];
  let x = 0;
  while (x < length) {
    const w = 0.3 + random() * (random() < 0.15 ? 2.4 : 0.5);
    const h = random() < 0.2 ? height * 0.5 : height;
    parts.push(`M${x.toFixed(2)} 0h${w.toFixed(2)}v${h}h${(-w).toFixed(2)}z`);
    x += w + 0.3 + random() * 0.9;
  }
  return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${length} ${height}" preserveAspectRatio="none" aria-hidden="true"><path d="${parts.join('')}" fill="currentColor"/></svg>`;
}
