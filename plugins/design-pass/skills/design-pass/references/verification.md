# Verification recipes

Concrete ways to prove a finding on the rendered page. Each recipe proves one kind of claim;
put the numbers, the viewport and the theme in the report, and keep screenshots for anything
observed rather than measured.

The snippets are plain JavaScript to paste into whatever runs script in the page: the
built-in browser pane's JavaScript tool, Chrome DevTools MCP `evaluate_script`, Playwright
`page.evaluate`, or the DevTools console. They only read the page. Each returns a small JSON
result; it is a lead to confirm, not a verdict, and the caveats under each one say where it
can be wrong.

## Driving the browser

| Need | Built-in browser pane | Chrome DevTools MCP | Playwright |
|------|----------------------|---------------------|------------|
| Viewport | `resize_window` with width and height; under 768 it also emulates a touch phone | `emulate` with `viewport: "375x812x3,mobile,touch"` | `page.setViewportSize` |
| Dark or light | `resize_window` with `colorScheme` | `emulate` with `colorScheme` | `page.emulateMedia({ colorScheme })` |
| Reduced motion | Not available; use the stylesheet check below | Not available; same | `page.emulateMedia({ reducedMotion: 'reduce' })` |
| High contrast | Not available; use the focus log's `shadowOnly` flag | Not available; same | `page.emulateMedia({ forcedColors: 'active' })` |
| Slow network | Not available | `emulate` with `networkConditions` | Route or CDP throttling |
| Keyboard | `computer` with `key: "Tab"` | `press_key` | `page.keyboard.press('Tab')` |
| Screenshot | `computer` screenshot or zoom | `take_screenshot` | `page.screenshot` |
| Accessibility audit | Not available | `lighthouse_audit` (accessibility category) | axe-core, if the project has it |

Reset viewport and color scheme emulation when you're done. Reload after changing the
viewport so layout that is computed once at load runs again.

**Check the browser is actually painting.** A browser pane or window that is hidden or behind
another window may stop producing frames. Screenshots then time out, and anything that waits
for a frame stalls: `scroll-behavior: smooth` never scrolls to the focused element, and
scroll-triggered reveals leave content invisible. A tab opened in the background may be
throttled to a frame or two a second, with the same effect. That looks like a site bug and
isn't. Count frames over half a second; a painting page gives around 30:

```js
new Promise(r => { let n = 0; const t = performance.now();
  const f = () => { n++; performance.now() - t < 500 ? requestAnimationFrame(f) : r(n); };
  requestAnimationFrame(f); setTimeout(() => r(n), 1500); })
```

If it's in single digits, bring the window or tab to the front, or set
`document.documentElement.style.scrollBehavior = 'auto'` for the keyboard walk and say so in
the report.

**Load lazy content before measuring.** Images with `loading="lazy"` measure 0x0 until they
load, which fakes clipped and zero-size findings and hides real shifts. Scroll through the
page in steps with instant scrolling, wait at each step, and check
`[...document.images].every(i => i.complete)` before running the snippets.

A Lighthouse or axe run is a useful cross-check and a quick way to find leads, but it is not
the pass. It misses focus visibility, obscured focus, reflow at your breakpoints and anything
state-dependent, and it reports contrast it couldn't compute as "needs review".

## Contrast

Computes text contrast from the page's computed colors, blending translucent backgrounds up
the ancestor chain. Colors are resolved through a canvas, so `oklch()`, `color-mix()` and
named colors all work.

```js
(() => {
  const cv = document.createElement('canvas'); cv.width = cv.height = 1;
  const cx = cv.getContext('2d', { willReadFrequently: true });
  const rgba = c => { cx.clearRect(0, 0, 1, 1); cx.fillStyle = '#000'; cx.fillStyle = c;
    cx.fillRect(0, 0, 1, 1); const d = cx.getImageData(0, 0, 1, 1).data;
    return [d[0], d[1], d[2], d[3] / 255]; };
  const over = (top, under) => top.slice(0, 3).map((v, i) => v * top[3] + under[i] * (1 - top[3]));
  const lum = c => { const [r, g, b] = c.map(v => { v /= 255;
    return v <= 0.04045 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4; });
    return 0.2126 * r + 0.7152 * g + 0.0722 * b; };
  const ratio = (a, b) => { const [x, y] = [lum(a), lum(b)].sort((m, n) => n - m);
    return (x + 0.05) / (y + 0.05); };
  const bgOf = el => { const layers = []; let img = null;
    for (let n = el; n; n = n.parentElement) { const s = getComputedStyle(n);
      if (s.backgroundImage !== 'none' && !img) img = n;
      const c = rgba(s.backgroundColor); if (c[3] > 0) layers.push(c); if (c[3] === 1) break; }
    let base = [255, 255, 255];
    for (const c of layers.reverse()) base = over(c, base);
    return { base, img }; };
  const out = [], unsure = new Map(), seen = new Set();
  const tag = n => n.tagName.toLowerCase() + (n.id ? '#' + n.id : '') +
    ((n.getAttribute('class') || '').trim() ? '.' + n.getAttribute('class').trim().split(/\s+/)[0] : '');
  const walk = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  while (walk.nextNode()) { const t = walk.currentNode, el = t.parentElement;
    if (!el || seen.has(el) || !t.textContent.trim()) continue; seen.add(el);
    const s = getComputedStyle(el), r = el.getBoundingClientRect();
    if (s.visibility === 'hidden' || s.display === 'none' || r.width === 0 || r.height === 0) continue;
    const { base, img } = bgOf(el);
    const paint = el instanceof SVGElement && !s.fill.startsWith('url') ? s.fill : s.color;
    const fg = over(rgba(paint), base);
    // SVG text is scaled with its viewBox; use the rendered size, not the declared one.
    const scale = el instanceof SVGElement && el.getScreenCTM ? Math.abs(el.getScreenCTM().a) : 1;
    const px = +(parseFloat(s.fontSize) * scale).toFixed(1), bold = parseInt(s.fontWeight) >= 700;
    const need = px >= 24 || (bold && px >= 18.66) ? 3 : 4.5;
    const cr = ratio(fg, base);
    if (img) { const k = tag(img); unsure.set(k, (unsure.get(k) || 0) + 1); }
    else if (cr < need) out.push({ text: t.textContent.trim().slice(0, 40), tag: el.tagName.toLowerCase(),
      cls: (el.getAttribute('class') || '').slice(0, 40), ratio: +cr.toFixed(2), need,
      px }); }
  return { failures: out.length, sample: out.slice(0, 40),
    checkPixelsIn: Object.fromEntries(unsure) };
})()
```

Caveats, and how to settle them:

- **Background images, gradients and video** are not sampled. Regions with a background image
  or gradient are listed under `checkPixelsIn` with a count of text elements, whether or not
  that text passes against the fallback color, because the fallback isn't what users see.
  Subtle decorative gradients rarely matter; photos, video and strong gradients do. A `<video>` or `<img>` positioned behind text isn't an ancestor, so
  its text isn't listed; include hero sections in the pixel check. Save a screenshot to a file (DevTools `take_screenshot`
  with a file path, or Playwright) and sample the pixels around the text with a short script,
  taking the background pixel closest to the text color. Eyeballing a screenshot is not a
  measurement: if you can't sample pixels, report it as observed.
- **`opacity` and filters** on an ancestor are ignored and make the real contrast lower.
- **Text over positioned siblings** (a heading laid over a hero image that is a separate
  element) is measured against the wrong background. The screenshot decides.
- **Placeholder text, disabled controls and logos** are exempt from 1.4.3. Report
  placeholders only if they carry information the label doesn't.

Run it once per theme and per state that changes colors (hover and focus need the state
applied first).

## Horizontal overflow and clipping

Run at each viewport width after a reload.

```js
(() => {
  const vw = document.documentElement.clientWidth;
  const scroller = el => { for (let n = el.parentElement; n; n = n.parentElement) {
    const o = getComputedStyle(n).overflowX; if (o === 'auto' || o === 'scroll' || o === 'hidden') return true; }
    return false; };
  const wide = [], clipped = [];
  for (const el of document.body.querySelectorAll('*')) {
    const s = getComputedStyle(el); if (s.display === 'none' || s.visibility === 'hidden') continue;
    const r = el.getBoundingClientRect(); if (r.width === 0 || r.height === 0) continue;
    if ((r.right > vw + 1 || r.left < -1) && !scroller(el) && s.position !== 'fixed')
      wide.push({ el: el.tagName.toLowerCase() + (el.id ? '#' + el.id : ''),
        cls: (el.getAttribute('class') || '').slice(0, 40), left: Math.round(r.left), right: Math.round(r.right) });
    const clips = s.overflow !== 'visible' || s.overflowX !== 'visible' || s.overflowY !== 'visible';
    if (clips && el.children.length < 3 && el.textContent.trim() &&
        (el.scrollWidth > el.clientWidth + 1 || el.scrollHeight > el.clientHeight + 1) &&
        s.textOverflow !== 'ellipsis' && !['auto', 'scroll'].includes(s.overflowY) && !['auto', 'scroll'].includes(s.overflowX))
      clipped.push({ text: el.textContent.trim().slice(0, 40), tag: el.tagName.toLowerCase(),
        over: [el.scrollWidth - el.clientWidth, el.scrollHeight - el.clientHeight] }); }
  return { viewport: vw, pageScrollWidth: document.documentElement.scrollWidth,
    horizontalScroll: document.documentElement.scrollWidth > vw,
    offscreen: wide.slice(0, 20), clipped: clipped.slice(0, 20) };
})()
```

`horizontalScroll: true` is the finding; `offscreen` points at the likely causes (report the
outermost one). Elements parked off-screen on purpose, such as a closed drawer or a
skip link, show up in `offscreen` too; check they are hidden from focus when closed.
`clipped` lists text cut off by its own box; ellipsis truncation is excluded, but check that
the full text is available somewhere. Screenshot the viewport for anything you report.

## Target size

Lists interactive elements smaller than 24x24 CSS px that don't meet the spacing exception.
Set the threshold to 44 for a touch-first recommendation.

```js
((MIN = 24) => {
  const spacingException = MIN <= 24;   // WCAG 2.5.8 only; 2.5.5 (44px) has none
  const sel = 'a[href],button,input:not([type=hidden]),select,textarea,summary,[role=button],[role=link],[role=checkbox],[role=tab],[tabindex]:not([tabindex="-1"])';
  const els = [...document.querySelectorAll(sel)].filter(el => {
    const s = getComputedStyle(el), r = el.getBoundingClientRect();
    return s.visibility !== 'hidden' && s.display !== 'none' && r.width > 0 && r.height > 0; });
  const rects = els.map(el => el.getBoundingClientRect());
  const dist = (x, y, r) => Math.hypot(Math.max(r.left - x, 0, x - r.right), Math.max(r.top - y, 0, y - r.bottom));
  const inlineInText = el => getComputedStyle(el).display === 'inline' &&
    el.parentElement && el.parentElement.textContent.trim().length > el.textContent.trim().length + 20;
  const out = [];
  els.forEach((el, i) => { const r = rects[i]; if (r.width >= MIN && r.height >= MIN) return;
    if (inlineInText(el)) return;
    const cx = r.left + r.width / 2, cy = r.top + r.height / 2;
    const crowded = rects.some((o, j) => j !== i && !el.contains(els[j]) && !els[j].contains(el) &&
      (dist(cx, cy, o) < MIN / 2 || ((o.width < MIN || o.height < MIN) &&
        Math.hypot(cx - (o.left + o.width / 2), cy - (o.top + o.height / 2)) < MIN)));
    if (crowded || !spacingException) out.push({ el: el.tagName.toLowerCase(), name: (el.getAttribute('aria-label') || el.textContent).trim().slice(0, 30),
      w: Math.round(r.width), h: Math.round(r.height) }); });
  return { threshold: MIN, failures: out.length, sample: out.slice(0, 30) };
})()
```

With `MIN = 44` every undersized target is listed, since 2.5.5 has no spacing exception.
The spacing test approximates WCAG 2.5.8 (a 24px circle centred on each small target must
not overlap another target or another small target's circle). The `inlineInText` exemption
is a heuristic for links inside sentences; confirm borderline cases in a screenshot. A
visually small icon inside a larger padded button passes, correctly: the box is what counts.

## Accessible names and labels

```js
(() => {
  const named = el => (el.getAttribute('aria-label') || '').trim() || el.getAttribute('aria-labelledby') ||
    (el.getAttribute('title') || '').trim() || el.textContent.trim() ||
    [...el.querySelectorAll('img[alt]')].some(i => i.alt.trim()) || el.querySelector('svg title');
  const unnamed = [...document.querySelectorAll('a[href],button,[role=button]')]
    .filter(el => el.getClientRects().length && !named(el))
    .map(el => ({ el: el.tagName.toLowerCase(), html: el.outerHTML.slice(0, 80) }));
  const unlabelled = [...document.querySelectorAll('input:not([type=hidden]):not([type=submit]):not([type=button]),select,textarea')]
    .filter(el => el.getClientRects().length && !el.labels.length && !el.getAttribute('aria-label') && !el.getAttribute('aria-labelledby'))
    .map(el => ({ el: el.tagName.toLowerCase(), type: el.type, placeholder: el.placeholder || null }));
  const imgs = [...document.images].filter(i => i.getClientRects().length && !i.hasAttribute('alt'))
    .map(i => i.currentSrc.split('/').pop().slice(0, 40));
  return { unnamed, unlabelled, imagesMissingAlt: imgs };
})()
```

This is a DOM approximation of the accessible name. When the tool can read the accessibility
tree (the built-in pane's `read_page`, DevTools `take_snapshot`), confirm there: a control
listed with an empty name is the finding. `alt=""` is correct for decorative images and is
not reported.

## Keyboard walk and focus

Install a logger, then press Tab with the real keyboard tool; `el.focus()` from script does
not reliably trigger `:focus-visible`, so it doesn't prove what users see.

```js
(() => {
  window.__focusLog = [];
  // Measure after the browser has scrolled the focused element into view.
  document.addEventListener('focusin', e => setTimeout(() => { const el = e.target, r = el.getBoundingClientRect(),
    s = getComputedStyle(el), cx = r.left + r.width / 2, cy = r.top + r.height / 2;
    if (document.activeElement !== el) return window.__focusLog.push({ i: window.__focusLog.length + 1,
      el: el.tagName.toLowerCase(), stale: 'focus moved on before measuring; press Tab more slowly' });
    const top = document.elementFromPoint(Math.min(Math.max(cx, 0), innerWidth - 1), Math.min(Math.max(cy, 0), innerHeight - 1));
    window.__focusLog.push({ i: window.__focusLog.length + 1, el: el.tagName.toLowerCase(),
      name: (el.getAttribute('aria-label') || el.textContent || el.value || '').trim().slice(0, 30),
      rect: [r.left, r.top, r.width, r.height].map(Math.round),
      offscreen: r.bottom < 0 || r.top > innerHeight || r.right < 0 || r.left > innerWidth,
      covered: !!top && !el.contains(top) && !top.contains(el),
      outline: s.outlineStyle === 'none' ? 'none' : s.outlineWidth + ' ' + s.outlineStyle + ' ' + s.outlineColor,
      shadow: s.boxShadow === 'none' ? null : s.boxShadow.slice(0, 60),
      // Forced colors (Windows High Contrast) removes box-shadow; an outline, even transparent, survives.
      shadowOnly: s.boxShadow !== 'none' && (s.outlineStyle === 'none' || parseFloat(s.outlineWidth) === 0) }); }, 400), true);
  return 'logging focus; press Tab, then read window.__focusLog';
})()
```

Press Tab one stop at a time with about half a second between presses (a burst of Tabs logs
elements after the page has scrolled on). Use Shift+Tab to check the reverse order,
screenshot each stop where the indicator is in doubt, then read `window.__focusLog`. Look
for:

- `stale` entries: focus had already moved on when the measurement ran, so nothing was
  measured. Redo those stops more slowly; never read them as missing focus.
- `outline: none` with no `shadow`: likely no visible focus. Confirm in the screenshot, since
  a border or background change can also be a valid indicator.
- `shadowOnly: true`: the focus ring is drawn only with `box-shadow`, which forced-colors
  mode (Windows High Contrast) removes, so high-contrast users see no focus. Where the tool
  can emulate forced colors, confirm with a screenshot; otherwise report it as inspected. The
  usual fix keeps the shadow and adds `outline: 2px solid transparent`, which forced colors
  paints in the system color.
- `covered: true`: something sits on top of the focused control, often a sticky header.
  Screenshot it (WCAG 2.4.11 fails only if it is entirely hidden).
- `offscreen: true` for something that isn't a skip link: focus went to hidden content, such
  as a closed menu.
- Controls you can see that never appear in the log: not reachable by keyboard.
- Order that jumps around the page compared with reading order.

Open each dialog and menu and check that focus moves into it, stays in it, Escape closes it,
and focus returns to the control that opened it.

## Page basics and user preferences

Cheap checks that a visual pass skips because nothing looks wrong: the page's language and
title, iframe names, a root font size that ignores the user's text size setting, and smooth
scrolling that ignores reduced motion.

```js
(() => {
  const html = document.documentElement;
  const rootPx = [], smooth = [];
  let smoothReset = false, forcedColorsRules = 0, unreadable = 0;
  const scan = (list, media) => { for (const r of list) {
    if (r.media) { const m = r.media.mediaText;
      if (/forced-colors/.test(m)) forcedColorsRules++;
      scan(r.cssRules, m); continue; }
    if (r.cssRules && !r.style) { scan(r.cssRules, media); continue; }
    if (!r.style || !r.selectorText) continue;
    const sel = r.selectorText;
    if (/(^|,)\s*(html|:root)\s*(,|$)/.test(sel) && /px$/.test(r.style.fontSize.trim()))
      rootPx.push(sel + ' { font-size: ' + r.style.fontSize + ' }' + (media ? ' @media ' + media : ''));
    const sb = r.style.scrollBehavior;
    if (sb === 'smooth' && !/prefers-reduced-motion:\s*no-preference/.test(media || '')) smooth.push(sel);
    if (sb === 'auto' && /prefers-reduced-motion:\s*reduce/.test(media || '')) smoothReset = true; } };
  for (const sh of document.styleSheets) { try { scan(sh.cssRules); } catch { unreadable++; } }
  const iframes = [...document.querySelectorAll('iframe')].filter(f => f.getClientRects().length)
    .map(f => ({ src: (f.getAttribute('src') || '').slice(0, 60),
      name: f.getAttribute('title') || f.getAttribute('aria-label') || null,
      hidden: f.getAttribute('aria-hidden') === 'true' }));
  return {
    lang: html.getAttribute('lang') || null,
    title: document.title.trim() || null,
    iframesWithoutName: iframes.filter(f => !f.name && !f.hidden),
    rootFontSizeInPx: rootPx,
    smoothScrollUnguarded: smoothReset ? [] : smooth,
    forcedColorsRules, crossOriginSheetsNotRead: unreadable };
})()
```

- `lang` or `title` null: WCAG 3.1.1 and 2.4.2 (both Level A). Check every page template,
  not just the home page.
- `iframesWithoutName`: an iframe needs a `title` naming its content (4.1.2, Level A),
  for example a map or a video embed.
- `rootFontSizeInPx`: a pixel font size on `html` or `:root` overrides the text size the
  user set in their browser or OS. Zoom still works, so it's a recommendation, not a 1.4.4
  failure. Percentages and `rem` keep the user's setting.
- `smoothScrollUnguarded`: smooth scrolling declared outside
  `prefers-reduced-motion: no-preference`, with no `reduce` override setting it back to
  `auto`. Jumping long distances in an animated scroll is the kind of motion reduced-motion
  users opt out of.
- `forcedColorsRules: 0` is not a finding on its own; most pages need none. It matters only
  alongside `shadowOnly` focus rings or information carried by background colors and images.

## Layout shift

Run after the page has finished loading (scroll to the bottom and back to trigger lazy
content first).

```js
new Promise(done => {
  let total = 0; const src = [];
  new PerformanceObserver(list => { for (const e of list.getEntries()) { if (e.hadRecentInput) continue;
    total += e.value; for (const s of e.sources || []) if (s.node && s.node.nodeType === 1)
      src.push({ value: +e.value.toFixed(4), el: s.node.tagName.toLowerCase() + (s.node.id ? '#' + s.node.id : ''),
        cls: (s.node.getAttribute('class') || '').slice(0, 40) }); } })
    .observe({ type: 'layout-shift', buffered: true });
  setTimeout(() => done({ cls: +total.toFixed(3), sources: src.slice(0, 15) }), 1000);
})
```

This sums all shifts rather than the worst session window, so it can overstate CLS on a long
page; for a borderline number, confirm with Lighthouse or a performance trace. The `sources`
are what moved, not what caused the move: look just above them for the late-arriving element.
Chromium only.

## Reduced motion

Where the tool can't emulate the setting, check whether the stylesheets respond to it at
all, then look at what animates.

```js
(() => {
  let rules = 0, unreadable = 0, anims = 0;
  const scan = list => { for (const r of list) { if (r.media && /prefers-reduced-motion/.test(r.media.mediaText)) rules++;
    if (r.cssRules) scan(r.cssRules); } };
  for (const sh of document.styleSheets) { try { scan(sh.cssRules); } catch { unreadable++; } }
  for (const el of document.querySelectorAll('*')) { const s = getComputedStyle(el);
    if (s.animationName !== 'none' || (s.transitionDuration !== '0s' && s.transitionProperty !== 'none')) anims++; }
  return { reducedMotionRules: rules, crossOriginSheetsNotRead: unreadable, elementsWithMotion: anims,
    matchesNow: matchMedia('(prefers-reduced-motion: reduce)').matches };
})()
```

No rules and meaningful motion (auto-playing carousels, parallax, large entrance animations)
is the finding; a few short hover transitions are not. JavaScript-driven animation
(GSAP, Framer Motion, `requestAnimationFrame`) must check `matchMedia` itself; grep the
source for `prefers-reduced-motion` or `useReducedMotion`. Report it as inspected, not
measured, unless you could emulate the setting.

## Text spacing

Apply the WCAG 1.4.12 spacing and look for clipped or overlapping text.

```js
(() => { const st = document.createElement('style'); st.id = '__textspacing';
  st.textContent = '*{line-height:1.5!important;letter-spacing:.12em!important;word-spacing:.16em!important}p{margin-bottom:2em!important}';
  document.head.appendChild(st); return 'applied; remove with document.getElementById("__textspacing").remove()'; })()
```

Screenshot at a narrow and a wide viewport, re-run the overflow snippet, then remove it.

## Token drift

Lists the colors and font sizes actually rendered, with counts, next to the custom
properties declared on `:root`. Values used once or twice that aren't in the token set are
the drift candidates.

```js
(() => {
  const tokens = {}; const rootStyle = getComputedStyle(document.documentElement);
  for (const sh of document.styleSheets) { let rs; try { rs = sh.cssRules; } catch { continue; }
    for (const r of rs) if (r.selectorText === ':root' || r.selectorText === 'html')
      for (const p of r.style) if (p.startsWith('--')) tokens[p] = rootStyle.getPropertyValue(p).trim(); }
  const tally = (m, k) => m.set(k, (m.get(k) || 0) + 1);
  const colors = new Map(), bgs = new Map(), sizes = new Map(), radii = new Map();
  for (const el of document.body.querySelectorAll('*')) { if (!el.getClientRects().length) continue;
    const s = getComputedStyle(el);
    if (el.childNodes.length && [...el.childNodes].some(n => n.nodeType === 3 && n.textContent.trim())) {
      tally(colors, s.color); tally(sizes, s.fontSize); }
    if (s.backgroundColor !== 'rgba(0, 0, 0, 0)') tally(bgs, s.backgroundColor);
    if (s.borderRadius !== '0px') tally(radii, s.borderRadius); }
  const top = m => [...m].sort((a, b) => b[1] - a[1]);
  return { tokens, textColors: top(colors), backgrounds: top(bgs), fontSizes: top(sizes), radii: top(radii) };
})()
```

Tokens are declared in authored form and computed values are resolved, so compare by
resolving the token (`rootStyle.getPropertyValue`) or by eye for a short list. Tailwind
projects: compare against the theme in `tailwind.config.*` or the `@theme` block instead.
Report drift at the token level ("7 greys in use, 3 in the token set"), not per element.

## Screenshots as evidence

- Name them by page, viewport, theme and state, for example `pricing-375-dark-menu-open.png`,
  and say where they are saved.
- Crop or zoom to the defect, with enough context to find it on the page.
- For pixel colors under text on images, sample a saved screenshot file with a script, for
  example Python with Pillow: `Image.open(p).convert('RGB').getpixel((x, y))`. If Pillow isn't
  installed, ask before installing it; a PNG can also be decoded with `zlib` from the
  standard library. Multiply CSS coordinates by the device pixel ratio.
- Sample the whole text box and report a low percentile (say the worst 5% of background
  pixels) next to the median. A median hides a busy background; the minimum is usually one
  anti-aliased edge pixel.
