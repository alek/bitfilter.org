// Optical kerning, measured from the ink of each letter at the current pen weight. All lengths are lattice units.
// A pair of straight stems always ends up exactly `distance` apart, at any weight.
import { strokes } from './geometry.js';

const RES = 12; // scanlines per lattice unit
const FLOOR = 0.6; // full optical correction may bring the closest points to this share of the distance
const MAX_TUCK = 1; // how far one letter may slide into the other's open space
const OPEN = 2; // open space counts up to this far beyond the distance

/** The left and right edge of the ink on each scanline. Returns null if the letter has no ink. */
export function inkProfile(lines, { weight, softness, sharpness }, height) {
  const a = weight / 2;
  const polys = strokes(lines, { weight, softness, sharpness });
  const rows = Math.ceil((height + weight) * RES) + 1;
  const left = new Array(rows).fill(Infinity);
  const right = new Array(rows).fill(-Infinity);
  let minX = Infinity;
  let maxX = -Infinity;
  for (const poly of polys) {
    poly.forEach(([x1, y1], i) => {
      const [x2, y2] = poly[(i + 1) % poly.length];
      minX = Math.min(minX, x1);
      maxX = Math.max(maxX, x1);
      const from = Math.max(0, Math.ceil((Math.min(y1, y2) + a) * RES));
      const to = Math.min(rows - 1, Math.floor((Math.max(y1, y2) + a) * RES));
      for (let r = from; r <= to; r++) {
        const y = r / RES - a;
        const x = y1 === y2 ? null : x1 + ((y - y1) / (y2 - y1)) * (x2 - x1);
        for (const v of x === null ? [x1, x2] : [x]) {
          left[r] = Math.min(left[r], v);
          right[r] = Math.max(right[r], v);
        }
      }
    });
  }
  return minX === Infinity ? null : { left, right, minX, maxX };
}

/** The smallest advance that keeps every point of the two letters at least `clear` apart. */
function clearance(p, q, clear) {
  let advance = -Infinity;
  const reach = Math.ceil(clear * RES);
  p.right.forEach((edge, i) => {
    if (edge === -Infinity) return;
    for (let j = Math.max(0, i - reach); j <= Math.min(q.left.length - 1, i + reach); j++) {
      if (q.left[j] === Infinity) continue;
      const dy = (i - j) / RES;
      const dx = Math.sqrt(Math.max(0, clear * clear - dy * dy));
      advance = Math.max(advance, edge - q.left[j] + dx);
    }
  });
  return advance;
}

/** The average space between the letters, row by row, with open space capped. */
function averageSpace(p, q, advance, distance) {
  let sum = 0;
  let count = 0;
  const cap = distance + OPEN;
  p.right.forEach((edge, i) => {
    const hasP = edge !== -Infinity;
    const hasQ = q.left[i] !== Infinity;
    if (!hasP && !hasQ) return;
    count += 1;
    sum += hasP && hasQ ? Math.min(cap, Math.max(0, advance + q.left[i] - edge)) : cap;
  });
  return count ? sum / count : cap;
}

/**
 * How far from the origin of letter p to place the origin of letter q.
 * optical 0 sets the closest points exactly `distance` apart. 1 evens out the space between them by eye.
 */
export function pairAdvance(p, q, { distance, optical }) {
  const outer = p.maxX - q.minX + distance;
  const lowest = outer - MAX_TUCK;
  const exact = Math.max(lowest, clearance(p, q, distance));
  if (optical <= 0 || distance <= 0) return exact;
  let lo = Math.max(lowest, clearance(p, q, distance * FLOOR));
  let hi = exact;
  if (averageSpace(p, q, lo, distance) < distance) {
    for (let i = 0; i < 18; i++) {
      const mid = (lo + hi) / 2;
      if (averageSpace(p, q, mid, distance) < distance) lo = mid;
      else hi = mid;
    }
  }
  return exact + (lo - exact) * Math.min(1, optical);
}
