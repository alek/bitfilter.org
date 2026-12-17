# bft

Fine type and thin lines in bone on charcoal.

Pen: weight 0.7, softness 0.8. Signal: #dd7a2b.


bft is a method first and a code library second. It comes from studying how Kurppa Hosk works, not from copying their work. Do not reproduce STS Mono Display, their hand alphabet or their logo. Use the method and make your own marks.

## The idea

Strict structure, then deliberately push one thing until it nearly breaks. A page with only structure is corporate. A page with only chaos is noise. You need both in the same view.

## Letter spacing

Display type is kerned from its ink. Set one distance for the system (`pen.distance` in the studio) and every pair follows it at every weight. Use `distance` and `optical` on a `<k-display>` only for a deliberate exception, and `kerning="off"` for equal cells, such as a counter that must not shift as its digits change. The installable font stays monospaced. `gap` sets the space between lines.

## Eight rules

1. **One pen.** Display type, numerals, icons and marks all come from the same octagonal pen. Nothing is drawn with anything else.
2. **Two voices.** Text is either withdrawn (12 to 15px) or enormous. Avoid the comfortable middle. Hierarchy comes from the jump in size, not from many steps.
3. **One grid, and let it show.** Everything starts on one of 12 columns. Press `g` to check. Show the columns as rules when the content is dense.
4. **One signal.** Black, white or a neutral ground, plus one colour per product. Use it as a flat field. Never use a second accent for decoration.
5. **Spend chaos once.** Each screen gets one disturbed element. Everything around it stays strictly in control.
6. **Say it twice.** If a big form stops being readable, the same words appear in small type and in the accessible label.
7. **Data is decoration.** Use real numbers, dates and facts instead of ornament. Never invent filler to fill the layout.
8. **One softness.** Corners come from three tokens and the pen's softness, so a whole system softens or hardens together. No shadows, gradients or blur. Motion is short and answers what someone did.

## How far to push the pen

| Weight | Use |
|---|---|
| 0.4 to 0.9 | Delicate marks, or bft Mono as a label |
| 1.1 to 1.6 | Default display. Always readable |
| 1.6 to 2.5 | Posters and heroes. Short words only |
| 2.5 to 3.9 | Image, not text. Rule 6 applies |

`fracture` above 0.3 and `shear` above 0.3 do the same thing: they trade reading for looking. Do not use them on anything someone has to act on, such as buttons, form labels, errors and table data.

## Choosing a ground

| Register | Ground | Use |
|---|---|---|
| Specimen | `ink` | Identity, marketing, tools for specialists |
| Document | `paper` or `stone` | Products used for hours, reports, posters |
| Campaign | `signal` | One loud screen. Display tone on tone with `.k-tone`, never for text people must read |

## Layout habits

- Start a page with a row of tiny notes across the columns, then one big form.
- Stagger lines of display type with `indent`. Break words with a hyphen when it makes a better shape.
- Align everything to the left edge of a column. Do not centre.
- Leave one large area empty. Put the emptiness to one side, not evenly around everything.
- Indent the first line of a second paragraph rather than leaving a gap (`.k-note` does this).
- Use sentence case. Avoid capitalised labels, except display type, which has one case.

## Accessibility floors

These are not optional, and some are where this framework departs from the references:

- Small text stops at 12px. The source posters go lower because they are print.
- All text colours pass WCAG AA. `npm test` checks them. `.k-tone` on a signal ground is decorative and exempt, so only use it on large display text with the same words elsewhere.
- `<k-display>` always has an accessible label. Reduced motion skips animation.
- Every control has a visible keyboard focus state.

## Adapting it

Make your own version in the studio (`npm run studio`): redraw letters, change the pen, soften or harden corners, configure buttons and build it as its own framework.
