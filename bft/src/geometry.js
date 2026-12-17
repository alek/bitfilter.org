// The whole framework's letterforms come from one idea: a polyline on a lattice,
// drawn with an octagonal pen. Segments may only run at 0, 45 or 90 degrees, so
// the sides of every stroke sit flush against the flat sides of the pen.

const K = 1 / Math.cos(Math.PI / 8);

/** A regular octagon with apothem `a`: the pen itself. Vertices run clockwise on screen. */
export function octagon(cx, cy, a) {
  const pts = [];
  for (let i = 0; i < 8; i++) {
    const t = Math.PI / 8 + (i * Math.PI) / 4;
    pts.push([cx + a * K * Math.cos(t), cy + a * K * Math.sin(t)]);
  }
  return pts;
}

const arc = (cx, cy, r, from, to, n) => {
  const out = [];
  for (let i = 0; i <= n; i++) {
    const t = from + ((to - from) * i) / n;
    out.push([cx + r * Math.cos(t), cy + r * Math.sin(t)]);
  }
  return out;
};

/**
 * The pen. Every system is defined by this one shape.
 * sharpness 1 is a regular octagon, 0 is a square.
 * softness  0 keeps hard corners, 1 rounds as far as the pen allows (an octagon becomes a circle).
 * Heavy pens keep a limited corner radius, so thick letters stay massive instead of melting.
 */
export function pen(cx, cy, a, sharpness = 1, softness = 0) {
  const leg = a * (2 - Math.SQRT2) * sharpness;
  const r = softness * Math.min(a, 0.7);
  const f = a - leg;
  const base = [[f,-a],[a,-f],[a,f],[f,a],[-f,a],[-a,f],[-a,-f],[-f,-a]];
  if (r <= 1e-6) return base.map(([x, y]) => [cx + x, cy + y]);
  const out = [];
  if (r >= 1.7 * leg) {
    // The chamfer is smaller than the rounding: each corner becomes a single quarter circle.
    const q = Math.min(a, Math.max(r, leg));
    const c = a - q;
    for (const [sx, sy, from] of [[1,-1,-Math.PI/2],[1,1,0],[-1,1,Math.PI/2],[-1,-1,Math.PI]])
      out.push(...arc(sx * c, sy * c, q, from, from + Math.PI / 2, 8));
  } else {
    // Round each of the eight corners, which turn by 45 degrees.
    const t = r * Math.tan(Math.PI / 8);
    base.forEach((p, i) => {
      const prev = base[(i + 7) % 8];
      const next = base[(i + 1) % 8];
      const unit = (q) => { const d = Math.hypot(q[0] - p[0], q[1] - p[1]) || 1; return [(q[0] - p[0]) / d, (q[1] - p[1]) / d]; };
      const [u, v] = [unit(prev), unit(next)];
      const [x1, y1] = [p[0] + u[0] * t, p[1] + u[1] * t];
      const [x2, y2] = [p[0] + v[0] * t, p[1] + v[1] * t];
      const mid = [(u[0] + v[0]), (u[1] + v[1])];
      const m = Math.hypot(mid[0], mid[1]) || 1;
      const dist = r / Math.cos(Math.PI / 8);
      const [ox, oy] = [p[0] + (mid[0] / m) * dist, p[1] + (mid[1] / m) * dist];
      const from = Math.atan2(y1 - oy, x1 - ox);
      let to = Math.atan2(y2 - oy, x2 - ox);
      if (to < from) to += Math.PI * 2;
      out.push(...arc(ox, oy, r, from, to, 4));
    });
  }
  return out.map(([x, y]) => [cx + x, cy + y]);
}

/**
 * A regular octagon suits ordinary weights. On a very thick pen its chamfers turn
 * letters into blobs, so the corners sharpen as the pen gets heavier.
 */
export function sharpnessFor(weight) {
  return Math.max(0.1, Math.min(1, 1 - ((weight - 1.6) / 1.2) * 0.9));
}

function hull(points) {
  const pts = points.slice().sort((p, q) => p[0] - q[0] || p[1] - q[1]);
  const cross = (o, p, q) => (p[0] - o[0]) * (q[1] - o[1]) - (p[1] - o[1]) * (q[0] - o[0]);
  const half = (list) => {
    const out = [];
    for (const p of list) {
      while (out.length >= 2 && cross(out[out.length - 2], out[out.length - 1], p) <= 1e-9) out.pop();
      out.push(p);
    }
    out.pop();
    return out;
  };
  return orient([...half(pts), ...half(pts.reverse())]);
}

function orient(poly) {
  let area = 0;
  for (let i = 0; i < poly.length; i++) {
    const [x1, y1] = poly[i];
    const [x2, y2] = poly[(i + 1) % poly.length];
    area += x1 * y2 - x2 * y1;
  }
  return area < 0 ? poly.slice().reverse() : poly;
}

function bar([x1, y1], [x2, y2], a) {
  const len = Math.hypot(x2 - x1, y2 - y1) || 1;
  const nx = (-(y2 - y1) / len) * a;
  const ny = ((x2 - x1) / len) * a;
  return orient([
    [x1 + nx, y1 + ny],
    [x2 + nx, y2 + ny],
    [x2 - nx, y2 - ny],
    [x1 - nx, y1 - ny],
  ]);
}

/** Small seeded generator, so a given seed always gives the same chaos. */
export function rng(seed) {
  let s = seed >>> 0;
  return () => {
    s = (s + 0x6d2b79f5) >>> 0;
    let t = s;
    t = Math.imul(t ^ (t >>> 15), t | 1);
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

/**
 * Turn polylines into convex polygons, all wound the same way, so they can share
 * one nonzero-filled path.
 * `fracture` (0..1) removes and trims segments. Trimmed ends are cut square.
 */
export function strokes(lines, { weight = 1, fracture = 0, random = Math.random, sharpness, softness = 0 } = {}) {
  const a = weight / 2;
  const c = sharpness ?? sharpnessFor(weight);
  const stamp = (p) => pen(p[0], p[1], a, c, softness);
  const polys = [];
  if (a <= 0) return polys;
  for (const line of lines) {
    if (fracture === 0) {
      if (line.length === 1) polys.push(orient(stamp(line[0])));
      for (let i = 0; i < line.length - 1; i++) polys.push(hull([...stamp(line[i]), ...stamp(line[i + 1])]));
      continue;
    }
    for (let i = 0; i < line.length - 1; i++) {
      const [p, q] = [line[i], line[i + 1]];
      if (random() < fracture * 0.22) continue;
      const len = Math.hypot(q[0] - p[0], q[1] - p[1]);
      const room = Math.max(0, len - 0.4) / 2;
      const trim = () => (random() < fracture ? Math.min(room, 0.2 + random() * 0.8 * fracture) : 0);
      const [ta, tb] = [trim(), trim()];
      const at = (d) => [p[0] + ((q[0] - p[0]) * d) / len, p[1] + ((q[1] - p[1]) * d) / len];
      const [s, e] = [at(ta), at(len - tb)];
      polys.push(softness > 0 ? hull([...stamp(s), ...stamp(e)]) : bar(s, e, a));
      if (!ta) polys.push(orient(stamp(p)));
      if (!tb) polys.push(orient(stamp(q)));
    }
  }
  if (fracture === 0 && softness > 0) polys.push(...fillets(lines, a, softness));
  return polys;
}

/**
 * The pen only rounds outer corners. Inner corners, where strokes meet, get a small
 * filled curve so counters soften too. Works at bends, T junctions and crossings.
 */
function fillets(lines, a, softness) {
  const segs = [];
  for (const l of lines) for (let i = 0; i < l.length - 1; i++) segs.push([l[i], l[i + 1]]);
  const nodes = new Map();
  const add = (p, dir, len) => {
    const key = `${p[0].toFixed(3)},${p[1].toFixed(3)}`;
    if (!nodes.has(key)) nodes.set(key, { p, arms: [] });
    nodes.get(key).arms.push({ dir, len });
  };
  segs.forEach(([p, q], i) => {
    const d = [q[0] - p[0], q[1] - p[1]];
    const len = Math.hypot(d[0], d[1]);
    if (!len) return;
    const stops = [0, 1];
    segs.forEach(([r, w], j) => {
      if (i === j) return;
      const e = [w[0] - r[0], w[1] - r[1]];
      const den = d[0] * e[1] - d[1] * e[0];
      if (Math.abs(den) < 1e-9) return;
      const t = ((r[0] - p[0]) * e[1] - (r[1] - p[1]) * e[0]) / den;
      const u = ((r[0] - p[0]) * d[1] - (r[1] - p[1]) * d[0]) / den;
      if (t > 1e-6 && t < 1 - 1e-6 && u > -1e-6 && u < 1 + 1e-6) stops.push(t);
    });
    stops.sort((x, y) => x - y);
    const unit = [d[0] / len, d[1] / len];
    for (let k = 0; k < stops.length - 1; k++) {
      const span = (stops[k + 1] - stops[k]) * len;
      if (span < 1e-6) continue;
      add([p[0] + d[0] * stops[k], p[1] + d[1] * stops[k]], unit, span);
      add([p[0] + d[0] * stops[k + 1], p[1] + d[1] * stops[k + 1]], [-unit[0], -unit[1]], span);
    }
  });

  const out = [];
  const wanted = softness * 0.5;
  for (const { p, arms } of nodes.values()) {
    if (arms.length < 2) continue;
    arms.sort((m, n) => Math.atan2(m.dir[1], m.dir[0]) - Math.atan2(n.dir[1], n.dir[0]));
    arms.forEach((m, i) => {
      const n = arms[(i + 1) % arms.length];
      const cross = m.dir[0] * n.dir[1] - m.dir[1] * n.dir[0];
      const dot = m.dir[0] * n.dir[0] + m.dir[1] * n.dir[1];
      const theta = Math.atan2(cross, dot);
      if (theta < 0.2 || theta > Math.PI - 0.2) return; // only gaps under 180 degrees are inner corners
      const half = theta / 2;
      const along = a / Math.tan(half);
      const room = Math.min(m.len, n.len) / 2 - along;
      const t = Math.min(wanted / Math.tan(half), room);
      if (t <= 0.01) return;
      const r = t * Math.tan(half);
      const k = a / Math.sin(theta);
      const c = [p[0] + (m.dir[0] + n.dir[0]) * k, p[1] + (m.dir[1] + n.dir[1]) * k];
      const bis = [m.dir[0] + n.dir[0], m.dir[1] + n.dir[1]];
      const bl = Math.hypot(bis[0], bis[1]);
      const dist = r / Math.sin(half);
      const o = [c[0] + (bis[0] / bl) * dist, c[1] + (bis[1] / bl) * dist];
      const t1 = [c[0] + m.dir[0] * t, c[1] + m.dir[1] * t];
      const t2 = [c[0] + n.dir[0] * t, c[1] + n.dir[1] * t];
      const from = Math.atan2(t1[1] - o[1], t1[0] - o[0]);
      let to = Math.atan2(t2[1] - o[1], t2[0] - o[0]);
      let sweep = to - from;
      while (sweep > Math.PI) sweep -= 2 * Math.PI;
      while (sweep < -Math.PI) sweep += 2 * Math.PI;
      to = from + sweep;
      out.push(orient([c, ...arc(o[0], o[1], r, from, to, 6)]));
    });
  }
  return out;
}

function clipY(poly, y, keepAbove) {
  const inside = (p) => (keepAbove ? p[1] <= y : p[1] >= y);
  const out = [];
  for (let i = 0; i < poly.length; i++) {
    const p = poly[i];
    const q = poly[(i + 1) % poly.length];
    if (inside(p)) out.push(p);
    if (inside(p) !== inside(q)) {
      const t = (y - p[1]) / (q[1] - p[1]);
      out.push([p[0] + (q[0] - p[0]) * t, y]);
    }
  }
  return out;
}

/** Cut polygons at height y and lean each half. The halves stay hinged at the cut. */
export function hinge(polys, y, topLean, bottomLean) {
  const out = [];
  for (const poly of polys) {
    const top = clipY(poly, y, true);
    const bottom = clipY(poly, y, false);
    if (top.length > 2) out.push(top.map(([px, py]) => [px + topLean * (py - y), py]));
    if (bottom.length > 2) out.push(bottom.map(([px, py]) => [px + bottomLean * (py - y), py]));
  }
  return out;
}

export function toPath(polys) {
  const n = (v) => +v.toFixed(3);
  return polys.map((p) => `M${p.map(([x, y]) => `${n(x)} ${n(y)}`).join('L')}Z`).join('');
}
