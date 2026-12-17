# Page helpers for bitfilter articles (same markup as articles 03-10).
import re
P = []; part = None
def sec(title, body, extra='', cls=''):
    a = f' data-part="{part}"' if part else ''
    P.append(f'<section class="k-sheet z-spread {cls}" data-title="{title}"{a}{extra}>\n{body}\n</section>')
def head(t): return f'<h2 class="k-note k-quiet">{t}</h2>'
def D(t, **k):
    at = ' '.join(f'{a.replace("_", "-")}="{b}"' for a, b in k.items())
    return f'<k-display text="{t}" {at} aria-hidden="true"></k-display>'
def opener(n, name, big, line):
    global part; part = name
    ind = ' '.join(str(i % 3) for i in range(big.count('|') + 1))
    sec(name, f'<div class="k-grid k-note z-notes"><p class="k-ruled" style="--c:3;--m:6">Part {n}</p><p class="k-ruled k-quiet" style="--c:5;--m:12">{line}</p></div>\n<k-display class="z-end" text="{big}" indent="{ind}" gap="0.4" weight="1.2" aria-hidden="true"></k-display>')
def essay(t, big, paras, note=''):
    body = ''.join(f'<p>{x}</p>' for x in paras)
    aside = f'<aside class="k-note k-quiet k-ruled" style="--c:3;--m:12">{note}</aside>' if note else ''
    sec(t, f'<header class="k-stack">{head(t)}{D(big, indent="0 2 1", gap="0.4", weight="0.9")}</header>\n<div class="k-grid"><div class="z-prose" style="--c:6;--s:4;--m:12">{body}</div>{aside}</div>')
def image(t, img, dots, cap, method='floyd', square=False):
    r = ' style="--ratio:1"' if square else ''
    w, h = (480, 480) if square else (720, 480)
    sec(t, f'<figure class="z-bit z-bit--screen z-end"{r}><img loading="lazy" data-bit="{dots}" data-method="{method}" src="images/{img}.png" width="{w}" height="{h}" alt="{cap}">\n<figcaption class="k-grid k-note"><label class="z-dial" style="--c:6;--m:12"><span>Resolution</span><input class="k-range" type="range" min="40" max="480" step="10" value="{dots}" data-bit-dial><output></output></label><p class="k-quiet" style="--c:4;--s:9;--m:12">{cap}</p></figcaption></figure>')
def shout(t, big, loud=False):
    e = ' data-theme="signal"' if loud else ''
    sec(t, f'<h2 class="k-note">{t}</h2><k-display class="z-end k-tone" text="{big}" indent="0 3 1 2" gap="0.4" weight="1.4" aria-hidden="true"></k-display>', e)
def table(t, hdr, rows, note=''):
    th = ''.join(f'<th>{h}</th>' for h in hdr)
    tr = ''.join('<tr>' + ''.join(f'<td>{v}</td>' for v in r) + '</tr>' for r in rows)
    n = f'<p class="k-note k-quiet" style="max-width:60ch">{note}</p>' if note else ''
    sec(t, f'{head(t)}<div class="k-scroll z-end"><table class="k-table"><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>{n}')
def lines(t, rows):
    d = ''.join(f'<dt>{a}</dt><dd>{b}</dd>' for a, b in rows)
    sec(t, f'{head(t)}<dl class="k-dl z-end">{d}</dl>')
def quote(t, words, who):
    sec(t, f'{head(t)}<blockquote class="z-plate-quote z-end" style="max-width:40ch"><span></span><span>{words}</span></blockquote><p class="k-note k-quiet">{who}</p>')

def _link_in(chunk, phrase, url):
    # replace the first occurrence of phrase that is outside tags and outside existing links
    pos = 0
    while True:
        i = chunk.find(phrase, pos)
        if i < 0: return chunk, False
        before = chunk[:i]
        if before.rfind('<') > before.rfind('>') or before.rfind('<a ') > before.rfind('</a>'):
            pos = i + 1; continue
        return chunk[:i] + f'<a href="{url}">{phrase}</a>' + chunk[i + len(phrase):], True

def linkify(html, links):
    # pass 1: paragraphs; pass 2: definition lists and table cells; misses are reported
    miss = []
    for phrase, url in links:
        done = False
        for tag in ('p', 'dd|td'):
            for m in re.finditer(rf'<({tag})>(.*?)</\1>', html, re.S):
                new, ok = _link_in(m.group(2), phrase, url)
                if ok:
                    html = html[:m.start(2)] + new + html[m.end(2):]; done = True; break
            if done: break
        if not done: miss.append(phrase)
    for x in miss: print('not found:', x)
    return html

def page(num, date, title, sub, desc, cover_text, cover_alt, body):
    # num is 'issue.article' (e.g. '1.13'); a bare article number means issue 0.
    num = num if '.' in num else f'0.{num}'
    return f'''<!doctype html>
<html lang="en" data-theme="ink" data-issue="bitfilter {num}">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}: bitfilter {num}</title>
<meta name="description" content="{desc}">
<link rel="icon" href="/favicon.ico" sizes="48x48"><link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="stylesheet" href="../../../../bft/bft.css">
<link rel="stylesheet" href="../../../../zine/zine.css">
</head>
<body>

<section class="k-sheet z-spread" data-title="Cover" data-unlisted>
  <div class="k-grid k-note z-notes">
    <p class="k-ruled" style="--c:3;--m:6"><a href="/">bitfilter</a></p>
    <p class="k-ruled" style="--c:3;--m:6">Article {num}<br><span class="k-quiet">{date}</span></p>
    <h1 class="k-ruled" style="--c:6;--m:12">{title}<br><span class="k-quiet">{sub}</span></h1>
  </div>
  <div class="k-grid z-end" style="align-items:end">
    <k-display style="--c:7" text="{cover_text}" indent="0 1 0" gap="0.4" weight="1.1" animate="grow" aria-hidden="true"></k-display>
    <figure class="z-bit" style="--c:5;--s:8"><img data-bit="240" data-method="threshold" src="images/cover.png" width="720" height="480" alt="{cover_alt}"></figure>
  </div>
</section>

<section class="k-sheet z-spread" data-title="Contents" data-unlisted>
  <div class="k-grid"><h2 class="k-note k-quiet" style="--c:3">In this article</h2><ol data-contents style="--c:9"></ol></div>
</section>

{body}

<script type="module" src="../../../../zine/zine.js"></script>
</body>
</html>
'''

# Mathematics: TeX source in data-tex, rendered to static HTML by scripts/build.mjs (KaTeX).
# tex() is inline, texd() a display formula; math() is a sheet of labelled display formulas.
def _tex_attr(s): return s.replace('&', '&amp;').replace('"', '&quot;').replace('<', '&lt;').replace('>', '&gt;')
def tex(s): return f'<span class="z-tex" data-tex="{_tex_attr(s)}"><!--tex-->{_tex_attr(s)}<!--/tex--></span>'
def texd(s): return f'<div class="z-tex" data-tex="{_tex_attr(s)}"><!--tex-->{_tex_attr(s)}<!--/tex--></div>'
def math(t, rows, note=''):
    d = ''.join(f'<dt>{a}</dt><dd>{texd(b)}</dd>' for a, b in rows)
    n = f'<p class="k-note k-quiet" style="max-width:60ch">{note}</p>' if note else ''
    sec(t, f'{head(t)}<dl class="k-dl z-eqs z-end">{d}</dl>{n}')
