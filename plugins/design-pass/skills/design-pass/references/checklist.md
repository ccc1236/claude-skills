# Checklist: thresholds and how each is proven

The categories from Step 3 with the threshold for each check, where the threshold comes from,
and what counts as proof. Recipes for the measurements are in `verification.md`.

Two kinds of threshold appear here, and the report must keep them apart:

- **Requirement** - a WCAG 2.2 level A or AA success criterion. Missing it is a defect.
- **Recommendation** - AAA criteria, platform guidance and widely used practice. Missing it is
  worth raising, labelled as a recommendation, and ranked below requirements.

For more detail on any concern, Grep `data/ux-guidelines.csv` by keyword. Treat its severity
column as a hint; rank by this product's shape.

## 1. Accessibility and interaction

| Check | Threshold | Source | Proof |
|-------|-----------|--------|-------|
| Everything operable by keyboard | Every control reachable with Tab and usable with Enter, Space or arrows; no trap | WCAG 2.1.1, 2.1.2 (A) | Keyboard walk, list of unreachable controls |
| Focus order | Follows reading order; no jumps into hidden or off-screen elements | WCAG 2.4.3 (A) | Keyboard walk log |
| Focus visible | A visible indicator on every focused control | WCAG 2.4.7 (AA) | Screenshot per focus stop that fails |
| Focus not hidden | The focused control is not entirely covered by sticky headers, banners or overlays | WCAG 2.4.11 (AA) | Screenshot plus bounding boxes |
| Focus in high contrast | Focus rings use `outline` (a transparent one is fine), not `box-shadow` alone, which forced-colors mode removes | WCAG 2.4.7 (AA) in Windows High Contrast | Focus log `shadowOnly`, or a forced-colors screenshot |
| Focus indicator strength | At least 2 CSS px outline-equivalent and 3:1 against the unfocused state | WCAG 2.4.13 (AAA), recommendation | Measured contrast of indicator |
| Text contrast | 4.5:1; 3:1 for large text (at least 24px, or 18.66px bold) | WCAG 1.4.3 (AA) | Measured ratio, element, theme |
| Non-text contrast | 3:1 for control boundaries, meaningful icons, focus indicators and state (checked, selected) against adjacent colors | WCAG 1.4.11 (AA) | Measured ratio |
| Target size | At least 24x24 CSS px, or enough spacing that a 24px circle on each target doesn't overlap another. Inline links in text are exempt | WCAG 2.5.8 (AA) | Bounding boxes of failing targets |
| Touch target size | 44x44 CSS px on touch-first products | WCAG 2.5.5 (AAA), Apple HIG; recommendation | Bounding boxes |
| Accessible names | Icon-only buttons and links have a name; images that carry meaning have alt text; decorative images have empty alt | WCAG 1.1.1, 4.1.2 (A) | Accessibility tree or DOM query listing unnamed controls |
| Form labels | Every input has a programmatic label; placeholder alone doesn't count | WCAG 3.3.2, 1.3.1 (A) | DOM query |
| Color alone | Errors, status and required fields are not signalled by color only | WCAG 1.4.1 (A) | Screenshot in grayscale or description |
| Skip link or landmarks | A way to bypass repeated navigation | WCAG 2.4.1 (A) | First Tab stop, landmark list |
| Moving content | Anything that moves or auto-advances for more than 5 seconds can be paused | WCAG 2.2.2 (A) | Observation |
| Reduced motion | Non-essential animation reduced or removed under `prefers-reduced-motion: reduce` | WCAG 2.3.3 (AAA), recommendation; required in spirit for large parallax or auto-play motion | Emulated setting, or a stylesheet check showing no such rule |
| Sign-in | Paste and password managers work; no puzzle-only step | WCAG 3.3.8 (AA) | Observation on a test account |
| Page language | `lang` on `<html>` set to the page's language | WCAG 3.1.1 (A) | Page basics snippet |
| Page title | A non-empty, specific `<title>` on every page, updated on client-side navigation | WCAG 2.4.2 (A) | Page basics snippet |
| Iframe names | Every visible iframe has a `title` describing its content | WCAG 4.1.2 (A) | Page basics snippet |
| Smooth scroll | `scroll-behavior: smooth` only under `prefers-reduced-motion: no-preference`, or reset under `reduce` | Practice; recommendation | Page basics snippet |

## 2. Layout and reflow

| Check | Threshold | Source | Proof |
|-------|-----------|--------|-------|
| Reflow | No horizontal scroll at 320 CSS px wide for normal content (tables, maps and diagrams may scroll in their own container) | WCAG 1.4.10 (AA) | `scrollWidth` vs viewport, screenshot |
| Common breakpoints | Same at 375, 768, 1024 and 1440 | Practice | As above, per width |
| Zoom | Readable and operable at 200% browser zoom | WCAG 1.4.4 (AA) | Screenshot at zoom, or emulate 640px wide at 2x |
| Text spacing | No clipping when line height 1.5, paragraph spacing 2x, letter spacing 0.12em and word spacing 0.16em are applied | WCAG 1.4.12 (AA) | Inject the spacing CSS, look for clipped or overlapping text |
| Clipping and overflow | No clipped labels, chips, badges or buttons; no overlapping elements | Practice | Overflow scan, screenshot |
| Long content | Long words, URLs, names and numbers wrap or truncate with the full text available | Practice | Test with a long real value |
| Sticky elements | Fixed headers and bars don't cover content, anchors or focus | Practice, and WCAG 2.4.11 for focus | Screenshot after jumping to an anchor |
| Mobile inputs | Input font size at least 16px, or iOS Safari zooms the page on focus | Platform behaviour; recommendation | Computed `font-size` of inputs |
| Line length | Body text roughly 45 to 80 characters per line on desktop | Practice; recommendation | Measured width in characters |
| User text size | No pixel `font-size` on `html` or `:root`; type sized in `rem` so the user's browser or OS text size applies | Practice; recommendation | Page basics snippet |
| Viewport meta | `width=device-width`, and zoom not disabled (`user-scalable=no`, `maximum-scale=1`) | WCAG 1.4.4 in effect | Read the tag |

## 3. Stability

| Check | Threshold | Source | Proof |
|-------|-----------|--------|-------|
| Layout shift | CLS at most 0.1 across a normal load | Core Web Vitals "good" | PerformanceObserver total, or Lighthouse |
| Media without dimensions | Images, video and embeds declare width and height or an aspect ratio | Practice | DOM query |
| Font swap | Web fonts don't cause a visible reflow of above-the-fold text; fallback metrics close to the web font | Practice | Shift entries attributed to text |
| Async content | Space reserved for content that arrives after load (ads, banners, cookie notices, data) | Practice | Shift entries, before and after screenshots |

## 4. States and feedback

| Check | Threshold | Source | Proof |
|-------|-----------|--------|-------|
| Loading | Something visible within about 1 second for any wait; controls that start work show they are busy and can't be double-submitted | Practice | Observation with throttling |
| Empty | An empty list says what it is and what to do next | Practice | Screenshot of the state |
| Errors | Error text next to the field, saying what's wrong and how to fix it; input kept | WCAG 3.3.1, 3.3.3 (A, AA) | Screenshot after an invalid submit on a non-production build |
| Destructive actions | Confirm or allow undo | Practice | Observation |
| Disabled | Looks disabled and is not focusable or is marked `aria-disabled` | Practice | Screenshot, DOM |

## 5. Consistency with its own system

| Check | Threshold | Source | Proof |
|-------|-----------|--------|-------|
| Off-token values | Colors, font sizes, spacing and radii come from the project's tokens or ledger | The project itself | List of computed values not in the token set, with counts |
| Icon family | One icon set and one style (outline or filled) per hierarchy level | Practice | Screenshot of the mix |
| Emoji as icons | No emoji standing in for icons in navigation, buttons or status | Practice | Screenshot; emoji render differently per platform |
| Type scale | A small set of sizes used consistently for the same role | Practice | Count of distinct computed font sizes |

Report a drift once, at the token or component level, with the count of places it occurs.

## 6. Theme parity

Repeat every color check from categories 1 and 5 in each shipped theme. Also check:

- Borders, dividers and focus indicators still visible in the dark theme.
- Images and logos with transparent backgrounds still legible on the dark surface.
- The theme follows `prefers-color-scheme` if the product says it does, and there is no flash
  of the wrong theme on load.

## 7. Product fit (judgement)

Label everything here as judgement. Common trust breakers:

- **Money, health, legal, government**: playful motion, neon or "AI" purple and pink
  gradients, novelty fonts, dark patterns around consent or cancellation.
- **Internal and data tools**: decorative hero sections that push the working area below the
  fold; low-density layouts that force scrolling through data.
- **Marketing and content**: dense tables and controls without explanation; body text smaller
  than the navigation.
- **Anything**: stock illustration or generated imagery that contradicts the product's own
  screenshots; placeholder copy left in.

Don't propose a new aesthetic here. Name the mismatch and hand direction to whoever owns the
design.
