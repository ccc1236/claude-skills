# Stack gotchas

Read only the section for the stack Step 0 detected. Each item is a common cause of a
checklist failure in that stack, with where to look. They are leads for Step 3, not findings:
confirm on the rendered page before reporting.

Several stacks can apply at once (a SvelteKit app styled with Tailwind); read each matching
section.

## Plain HTML, CSS and JavaScript

- **Focus styles removed globally.** `*:focus { outline: none }` or `outline: 0` in a reset,
  with nothing added back. Grep for `outline: *(none|0)` and check there is a
  `:focus-visible` rule after it.
- **Viewport meta missing or zoom disabled.** Every page needs
  `<meta name="viewport" content="width=device-width, initial-scale=1">`; look for
  `user-scalable=no` or `maximum-scale=1`. Check every HTML file, not just `index.html`.
- **Images without dimensions.** `<img>` without `width` and `height` attributes shifts the
  layout as it loads. The attributes can stay with CSS `height: auto`; they set the aspect
  ratio.
- **`100vh` on mobile.** Full-height sections cut off behind the browser toolbar; `100dvh` or
  `min-height: 100svh` fixes it.
- **Hand-written toggles.** Menus and accordions built on `div` with a click handler aren't
  focusable or announced. Use `button` with `aria-expanded`, or `details` and `summary`.
- **Fixed pixel widths.** `width: 1200px` on a wrapper instead of `max-width` is the usual
  cause of horizontal scroll at 375.
- **Web fonts.** `@font-face` without `font-display: swap` hides text while loading; with it,
  a fallback of very different width shifts the layout. `size-adjust` on the fallback reduces
  the shift.
- **Smooth scrolling for everyone.** `html { scroll-behavior: smooth }` applies to users who
  asked for reduced motion too. Put it inside `@media (prefers-reduced-motion: no-preference)`,
  or reset it to `auto` under `reduce`.
- **Pixel root font size.** `html { font-size: 16px }` (or `10px` for easier `rem` maths)
  overrides the reader's browser text size setting. Use a percentage, or leave it unset.
- **Focus rings drawn with `box-shadow`.** They disappear in Windows High Contrast; pair the
  shadow with `outline: 2px solid transparent`.
- **Embeds without a title.** Map, video and form iframes pasted from a provider usually
  come without a `title`; add one that names the content.
- **Several pages, one stylesheet.** A fix to a shared class changes every page; check the
  others before calling it done.

## Server-rendered templates (Flask or FastAPI with Jinja, Django templates)

- **Base template owns the head.** Viewport meta, theme color, font loading and the skip link
  belong in the base layout (`base.html`, `layout.html`). Check it once, and check pages that
  don't extend it.
- **Flash messages and form errors.** Errors are often rendered in one block at the top of the
  page, far from the field. Check that each field shows its own error and the input is kept
  after a failed submit.
- **Autoescape off.** `|safe` or `{% autoescape false %}` on user content is a security issue
  first; hand it to ship-audit rather than treating it as design.
- **Tables from the database.** Admin-style list pages are the usual horizontal-scroll
  offenders at 375. Wrap wide tables in a container with `overflow-x: auto` and a visible
  label, or reflow rows into cards on narrow screens.
- **Real data lengths.** Templates are designed with short demo values. Check with the longest
  names and numbers the database actually holds, read-only.
- **No build step.** CSS and JS are often served unversioned; after a fix, a hard reload is
  needed to see it, and users may see the old file until caches expire. Check which version
  you're looking at.

## React and Next.js

- **Icon buttons from a library.** `<IconButton>` or a Lucide icon inside a `<button>` with no
  `aria-label`. Find the shared component and fix it there.
- **Click handlers on `div`.** `onClick` on a non-interactive element isn't reachable by
  keyboard. Grep for `<div[^>]*onClick`.
- **Focus management in client routing.** After a client-side navigation, focus stays on the
  old link or resets to `body`; screen reader users aren't told the page changed. Check what
  gets focus after navigating.
- **`next/image`.** Needs `width` and `height`, or `fill` inside a sized parent, or it shifts
  layout. `fill` without `sizes` downloads oversized images.
- **`next/font`.** Prevents most font swap shift; hand-rolled `<link>` to Google Fonts in a
  Next app loses that.
- **Hydration flash of theme.** A theme read from `localStorage` in an effect paints the
  default theme first. Look for a flash of light theme when reloading in dark; the fix is a
  blocking inline script or a cookie read on the server.
- **Portals.** Modals and toasts rendered into a portal need focus moved into them and back,
  and `aria-modal`; a sticky header with a higher `z-index` can sit on top of them.
- **Recharts and other chart libraries.** Fixed pixel widths on `ResponsiveContainer`'s
  parent or on the chart itself cause overflow at 375. Chart styling goes to dataviz; overflow
  is in scope here.

## Tailwind CSS

- **`outline-none` without a replacement.** `focus:outline-none` on inputs and buttons with
  no `focus-visible:ring-*`. Grep for `outline-none` and check each hit. Note that `ring-*`
  is a `box-shadow`, so it vanishes in Windows High Contrast; `outline-hidden` (Tailwind 4)
  keeps a transparent outline for forced colors, while `outline-none` removes it.
- **Dynamic class names.** Classes built by string concatenation (`bg-${color}-500`) are
  purged from the build and silently render unstyled. Check the rendered element, not the
  source.
- **Grey text scale.** With Tailwind 3's default palette on white, `text-gray-400` is about
  2.5:1, `text-slate-400` about 2.6:1 and `text-gray-500` about 4.8:1; secondary text often
  lands on the failing shade. Tailwind 4's oklch palette and custom palettes differ, so
  measure.
- **`dark:` variants half-applied.** Components with `dark:bg-*` but no `dark:text-*`, or
  borders that vanish in dark mode. Check each component in both themes.
- **`h-screen`.** Same `100vh` problem as plain CSS; `h-dvh` or `min-h-svh` in current
  versions.
- **Arbitrary values.** `text-[13px]`, `p-[7px]`, `bg-[#123456]` are where token drift lives.
  Grep for `-\[` to list them.
- **Tailwind 4 moved config.** Tokens may be in a CSS `@theme` block rather than
  `tailwind.config.*`; check both before reporting drift.

## Svelte and SvelteKit

- **Compiler a11y warnings.** Svelte warns about missing `alt`, click handlers on
  non-interactive elements and missing labels at build time. Run the build or `svelte-check`
  and read the warnings; people silence them with `<!-- svelte-ignore -->`, so grep for that
  too.
- **Transitions ignore reduced motion.** `transition:fly` and `in:fade` run regardless of
  `prefers-reduced-motion` unless the code checks it and passes `duration: 0`.
- **Client-side navigation.** SvelteKit announces route changes and resets focus by default;
  check a custom layout hasn't broken it (focus should land at the top of the new page).
- **Scoped styles and global resets.** Component styles are scoped, so a focus style defined
  in one component doesn't reach others; a global reset in `app.css` does. Check where focus
  styles actually come from.
- **`{#await}` blocks.** Without a pending branch there is no loading state; without a
  `{:catch}` branch there is no error state.

## Vue and Nuxt

- **`v-html`.** Renders unescaped content: a security issue first, hand it to ship-audit.
- **`<Transition>` without reduced motion.** As with Svelte, route and component transitions
  run unless the CSS includes a `prefers-reduced-motion` override.
- **Nuxt UI and other kits.** Icon-only `UButton` and similar need `aria-label`; check the
  wrapper component rather than each use.
- **Hydration mismatch.** Theme or viewport-dependent rendering on the server produces a flash
  or a jump on hydration; look for layout shift attributed to the first paint.
- **Route focus.** Vue Router doesn't move focus on navigation; check what screen reader and
  keyboard users get after a route change.

## Vite with vanilla TypeScript or JavaScript

- **Everything is hand-built.** No framework means no default focus handling, no route
  announcements and no a11y lint. Treat it like plain HTML, plus the client-rendered
  concerns: content inserted after load needs reserved space, and dynamically created
  controls need names.
- **Canvas and WebGL.** Anything drawn on a `<canvas>` is invisible to assistive technology
  and to the contrast snippet. Provide text equivalents and check canvas text contrast with
  a screenshot.
- **Dev versus build.** `vite` dev and `vite build` output can differ in CSS order. Check the
  built output (`vite preview`) before reporting a cascade issue.
