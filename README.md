# bitfilter zine

A template for an online zine, built on the bft theme from the studio in `../system`. Generated pages link the sources; `npm run build` bundles those into `dist/` for publishing.

```sh
npm start       # http://localhost:4190
npm run build   # bundles CSS and JS into dist/ and points the pages at it (deploy runs this)
npm run deploy  # publishes to bitfilter.org
npm run lint    # checks pages against the theme's rules (needs ../system)
npm run theme   # rebuilds bft/ after changing the theme in the studio
```

## Make an issue

1. Copy `issues/0/articles/_blank` to `issues/N/articles/MM`. Issues hold 12 articles each and start at 0; article N.MM lives at `/issues/N/articles/MM/`. Add it to `scripts/articles.json`; the build (`scripts/issues.mjs`) writes the homepage list and the issue page `/issues/N/`. Old addresses (`/issues/NN/`, `/issues/0/articles/17/` and later) are redirect pages. Write in American English (`python3 scripts/american.py FILE` checks a page).
2. Edit its `index.html`. Comments there explain each kind of page.
3. Add the issue to the list in `/index.html`.

`issues/0/articles/01` is a sample of about 80 pages. Its images come from `scripts/moon.py` and `scripts/images.py`. Replace it, or keep it as a reference. Delete `issues/0/articles/_blank` from what you publish.

## What the template does for you

- **Contents and page numbers:** built from each spread's `data-title`. Add `data-part` to group long issues into parts.
- **Images:** any `<img data-bit="240">` is redrawn in the page's two colours with an ordered dither, so every picture matches. `data-method` picks the dither: `threshold`, `bayer2`, `bayer4`, `bayer8`, `floyd` or `atkinson`. Add a `data-bit-dial` slider to let readers change the resolution. Images from another site need CORS, or they show as plain greyscale.
- **Keys:** left and right arrows, or `j` and `k`, change page. `g` shows the grid.
- **Print:** each spread prints on its own page.

## Rules

`bft/` is generated, so don't edit it. `bft/STYLE.md` has the design rules. Layout for spreads lives in `zine/zine.css`, and it uses `--k-` tokens only, so a theme change carries through.

`k-display` has capitals, numerals and basic punctuation only: no `×`, for example.
