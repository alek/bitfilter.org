// Browser layer: <k-display>, <k-icon> and the grid overlay.
import { DEFAULTS, displaySVG, iconSVG, patternSVG, stripSVG } from './index.js';

const reduced = () => matchMedia('(prefers-reduced-motion: reduce)').matches;
const list = (s) => (s ? s.trim().split(/[\s,]+/).map(Number) : []);

class KDisplay extends HTMLElement {
  static observedAttributes = ['text', 'weight', 'gap', 'kerning', 'distance', 'optical', 'fracture', 'shear', 'sharpness', 'softness', 'seed', 'indent', 'construction', 'unit'];

  connectedCallback() {
    if (!this.hasAttribute('text')) this.setAttribute('text', this.textContent.trim());
    this.render();
    if (this.getAttribute('animate') === 'grow' && !reduced()) this.#observe();
  }

  attributeChangedCallback() {
    if (this.isConnected) this.render();
  }

  #opts() {
    const num = (n, d) => (this.hasAttribute(n) ? Number(this.getAttribute(n)) : d);
    return {
      weight: num('weight', undefined),
      gap: num('gap', 0.5),
      kerning: this.hasAttribute('kerning') ? this.getAttribute('kerning') !== 'off' : undefined,
      distance: num('distance', undefined),
      optical: num('optical', undefined),
      fracture: num('fracture', 0),
      shear: num('shear', 0),
      sharpness: num('sharpness', undefined),
      softness: num('softness', undefined),
      seed: num('seed', 1),
      indent: list(this.getAttribute('indent')),
      construction: this.hasAttribute('construction'),
      unit: this.getAttribute('unit') || undefined,
    };
  }

  render(overrides) {
    this.innerHTML = displaySVG(this.getAttribute('text') ?? '', Object.fromEntries(Object.entries({ ...this.#opts(), ...overrides }).filter(([, v]) => v !== undefined)));
  }

  #observe() {
    this.render({ weight: 0.05, construction: true });
    const io = new IntersectionObserver(([entry]) => {
      if (!entry.isIntersecting) return;
      io.disconnect();
      this.grow();
    });
    io.observe(this);
  }

  /** The pen thickens in hard steps from the construction lines to the final weight. */
  grow({ steps = 9, interval = 70 } = {}) {
    const target = { weight: DEFAULTS.weight, ...Object.fromEntries(Object.entries(this.#opts()).filter(([, v]) => v !== undefined)) };
    let i = 0;
    clearInterval(this._timer);
    this._timer = setInterval(() => {
      i += 1;
      if (i >= steps) {
        clearInterval(this._timer);
        this.render();
        return;
      }
      this.render({ weight: (target.weight * i) / steps, construction: true });
    }, interval);
  }

  disconnectedCallback() {
    clearInterval(this._timer);
  }
}

class KIcon extends HTMLElement {
  static observedAttributes = ['name', 'weight', 'label'];
  connectedCallback() {
    this.render();
  }
  attributeChangedCallback() {
    if (this.isConnected) this.render();
  }
  render() {
    const weight = this.hasAttribute('weight') ? Number(this.getAttribute('weight')) : 1;
    this.innerHTML = iconSVG(this.getAttribute('name'), { weight, label: this.getAttribute('label') || undefined });
  }
}

const numeric = (el, names) => Object.fromEntries(names.filter((n) => el.hasAttribute(n)).map((n) => [n, Number(el.getAttribute(n))]));

class KPattern extends HTMLElement {
  static observedAttributes = ['cols', 'rows', 'density', 'chaos', 'seed', 'softness', 'sharpness'];
  connectedCallback() { this.render(); }
  attributeChangedCallback() { if (this.isConnected) this.render(); }
  render() { this.innerHTML = patternSVG(numeric(this, KPattern.observedAttributes)); }
}

class KStrip extends HTMLElement {
  static observedAttributes = ['length', 'seed'];
  connectedCallback() { this.render(); }
  attributeChangedCallback() { if (this.isConnected) this.render(); }
  render() { this.innerHTML = stripSVG(numeric(this, KStrip.observedAttributes)); }
}

if (!customElements.get('k-pattern')) customElements.define('k-pattern', KPattern);
if (!customElements.get('k-strip')) customElements.define('k-strip', KStrip);
if (!customElements.get('k-display')) customElements.define('k-display', KDisplay);
if (!customElements.get('k-icon')) customElements.define('k-icon', KIcon);

/** Press g to show the 12 column grid. Ignored while typing. */
export function enableGridOverlay() {
  const overlay = document.createElement('div');
  overlay.className = 'k-overlay';
  overlay.hidden = true;
  overlay.setAttribute('aria-hidden', 'true');
  overlay.innerHTML = '<div></div>'.repeat(12);
  document.body.append(overlay);
  addEventListener('keydown', (e) => {
    if (e.key !== 'g' || e.metaKey || e.ctrlKey || e.altKey) return;
    if (e.target.closest?.('input, textarea, select, [contenteditable]')) return;
    overlay.hidden = !overlay.hidden;
  });
}
