---
name: design-pass
description: "Pre-ship design pass over a running web UI: checks it at real breakpoints, measures contrast, focus, target size, overflow and layout shift, and proves each finding with screenshots and numbers. Keeps a design decisions ledger so settled choices aren't re-raised. Use when the user wants a site or app UI checked before launch, asks for a polish or QA pass on something they built, or says it looks off on mobile. Not for choosing an aesthetic, styling charts, or native apps."
---

# A design pass before you ship a UI

Most UI defects that reach users are not taste problems. They are a focus ring someone
removed, grey text that measured 3.9:1, a chip that clips at 375px, a banner that pushes the
page down after load. Each one is measurable, and each one survives code review because the
code reads fine and the author only ever looked at it on their own screen.

So the job is not to give opinions about the design. It is to run the real thing, look at it
the way its users will, measure what can be measured, and prove each finding before saying it
out loud. Taste belongs to whoever is designing; this pass checks that the design survives
contact with real screens, keyboards and eyes.

Generic UI checklists mislead the same way generic security checklists do: they assume one
kind of product, so half the items don't apply and what matters for yours is missing. Use
Step 0 to decide what is in scope.

## What this pass is not

Say which of these applies and hand off, rather than half-doing it here:

- **Choosing a look** - palette, typefaces, layout concept, "make it feel less generic". That
  is design direction, not verification. Use the frontend-design skill if it's available.
- **Chart styling** - series colors, chart forms, legends. Use the dataviz skill if it's
  available; this pass only checks that a chart's container reflows and its text is readable.
- **Mockups with nothing running** - a Figma file or a screenshot can be critiqued but not
  measured. Say so, and offer a critique labelled as judgement.
- **Native apps** - iOS, Android, desktop toolkits. The verification here relies on a browser
  engine. Electron, Tauri, PWAs and anything else a browser engine renders are in scope.
- **Security, backend, infrastructure** - out of scope, even when the UI exposes them.

## Step 0 - Establish the shape

Settle these before checking anything, and state the answers. Ask if unclear.

**What is it?**
Marketing or content site · web app with signed-in users · internal tool · dashboard ·
embedded widget

**How does it run?**
A deployed URL · a dev server command · static files · a build you have to produce first.
Prefer a local or staging build; a production URL is fine for looking, not for submitting
forms.

**What stack?** Detect it, never assume it: `package.json` dependencies (react, next, vue,
nuxt, svelte, @sveltejs/kit, astro, tailwindcss), `requirements.txt` or `pyproject.toml` with
Flask, FastAPI or Django plus a templates folder, plain `index.html` with no build. If nothing
settles it and it matters for a fix, ask.

**Who uses it, on what?**
Touch-first phones · desktop with mouse and keyboard · both. Touch-first raises the bar on
target size and hover-dependent interactions.

**Which themes?** Light only · dark only · both, and whether it follows the system setting.

**What does a bad day look like?**
A visitor can't read or operate it (accessibility) · it breaks on a phone (reflow) · it
jumps around while loading (stability) · it looks inconsistent and untrustworthy (drift from
its own design decisions).

Then read `references/stacks.md` for the section matching the detected stack, and only that
section.

Rule out Step 3 categories the shape settles. No forms means no form checks; a single light
theme means no theme parity check. Say so with the reason; "no dark mode, the site sets only
a light palette" is a finding, not a gap. Only rule out what the shape settles; if you'd need
to look at the page to know, it stays in.

## Step 1 - Get it running and list what to look at

Don't pass judgement on a UI you haven't seen rendered. Start it, open it in a browser you can
drive (the built-in browser pane, Chrome DevTools MCP, or Playwright all work), and confirm
you're looking at the current code, not a stale build or a cached deploy.

Then confirm the browser is really rendering: that it is painting frames and that lazy
images have loaded. A hidden or background tab can stall smooth scrolling, reveals and lazy
loading, and each of those produces convincing fake findings. `references/verification.md`
has the checks.

Then list the pages and the states that matter. The happy path with tidy demo content is the
least informative state there is. For each key page, look for:

- **Content extremes** - the longest real name, title or number; an empty list; one item;
  hundreds of items.
- **Async states** - loading, error, slow network. Throttle if the tool allows.
- **User states** - signed out and signed in, first visit and returning, with and without
  permissions.
- **Interactive states** - open menus, dialogs, toasts, validation errors, disabled controls.

Pick a representative set and say which pages and states you covered. A pass over three
pages that says so beats a pass over "the site" that silently looked at one.

## Step 2 - Read the design ledger before reporting anything

Look for recorded design decisions: `design-system/MASTER.md` and
`design-system/pages/*.md` (see `references/ledger.md`), then design notes in `CLAUDE.md`,
`README.md`, a style guide, or comments on the tokens themselves.

A decision recorded there is settled. If the project accepted 3:1 for its large display
headings, acknowledge it in a line rather than reporting it as a discovery. But if the
decision's reason no longer holds (the "large" headings shrank to 18px on mobile), that is
worth raising.

Check the ledger's facts too. A token the ledger lists that no longer exists in the CSS, a
breakpoint it names that the code no longer uses, a page override for a page that was
deleted: flag them as stale so the ledger can be pruned.

If there is no ledger, note what the code already treats as the system: CSS custom
properties, the Tailwind theme, a tokens file. That is the baseline for the consistency
checks, and it is what a new ledger would record in Step 6.

## Step 3 - The pass, in priority order

Work top to bottom and don't let a lower category crowd out a higher one. Thresholds and the
measurement for each check are in `references/checklist.md`; the recipes are in
`references/verification.md`.

For detail on a specific concern, search `references/data/ux-guidelines.csv` with Grep
rather than reading it whole: search the `Issue` or `Category` column for the concern
("focus", "Target Size", "truncat", "skeleton"). Each row has do, don't, good and bad code,
and a severity. It is guidance to check against, not a list to report from.

1. **Accessibility and interaction.** Keyboard reachability and order, visible focus, text
   and non-text contrast, target size, accessible names on icon-only controls, form labels,
   no information by color alone, reduced motion honoured, focus that survives high-contrast
   mode, and the page basics (language, title, iframe names). These decide whether someone
   can use the thing at all.
2. **Layout and reflow.** No horizontal scroll at 320 (the WCAG reflow width), 375, 768, 1024
   and 1440 CSS px; nothing
   clipped or overlapping; sticky bars not covering content or focus; readable at 200% zoom;
   long words and user content wrap.
3. **Stability.** Layout shift during load, images and embeds without reserved space, font
   swaps that move text, content that jumps when data arrives.
4. **States and feedback.** Loading, empty and error states exist and say something useful;
   errors appear next to the field they belong to; destructive actions confirm; disabled
   controls look disabled.
5. **Consistency with its own system.** Colors, spacing, radii, type sizes and icons come from
   the project's tokens or ledger, not one-off values. One icon family; no emoji standing in
   for icons in navigation or controls.
6. **Theme parity.** Every check above that involves color, repeated in each theme the
   product ships. Never infer dark-mode contrast from light-mode values.
7. **Product fit.** Things that erode trust for this kind of product: playful motion and neon
   gradients on a banking or health screen, dense data tables on a marketing page, stock
   "AI" purple gradients on anything. This category is judgement; label it that way and rank
   it below anything measured.

## Step 4 - Prove every finding before reporting it

The credibility of the whole pass rests here. A design review that reports "contrast looks
low" and turns out to be 4.8:1 teaches the reader to ignore the rest.

**Every finding carries one of three labels:**

- **Measured** - a number from the running page: a contrast ratio, a bounding box, a
  `scrollWidth`, a layout shift score. Give the number, the threshold and where.
- **Observed** - seen in a screenshot or a keyboard walk, and not reducible to a number: focus
  lands on a hidden element, a dialog opens behind a sticky header. Keep the screenshot.
- **Judgement** - taste, fit, hierarchy. Allowed, but labelled, and never ranked above a
  measured or observed finding.

**Measure the rendered page, not the source.** A color in the stylesheet can be overridden,
layered under a translucent overlay, or never applied. Read computed styles from the page,
and when a background is an image or gradient, sample the actual pixels in a screenshot
instead of trusting a declared color.

**Reproduce at the size where it fails.** "Breaks on mobile" is not a finding; "at 375px the
pricing table overflows by 112px (screenshot)" is. Record the viewport for every layout
finding.

**Test safely.** Don't submit real forms, send email, create accounts or place orders on a
production site to see an error state. Use a local or staging build, or reason from the code
and say that's what you did.

**Distrust the code's intentions.** A `:focus-visible` rule doesn't prove focus is visible;
something later can override it, or the focused element can sit under a sticky header. The
rendered page is the evidence.

**When you find one, look for siblings.** An icon button without a label usually has
siblings built from the same component. A clipped badge at one breakpoint is usually the same
component on every page that uses it. Check the other instances before reporting, and report
the component rather than each instance.

**Have someone else try to disprove it.** For measured and observed findings that would
change what gets fixed first, hand a fresh sub-agent only the claim, the page, the viewport
and the evidence, and ask it to reproduce or disprove it. Keep what it confirms; drop what it
disproves. If sub-agents aren't available, re-check the finding yourself as if someone else
had made it, and say it was self-verified.

## Step 5 - Report

Rank by how many people it stops and how badly, in this product's shape. A control nobody can
reach by keyboard outranks an off-token grey; a phone layout that scrolls sideways outranks a
misaligned icon on desktop.

- **Covered** - the pages, states, viewports and themes you checked. Real information: a
  reader needs to know what was not looked at.
- **Clean** - categories that came back genuinely fine, briefly.
- **Findings**, ranked, each with its label (measured, observed, judgement), where it happens
  (page, state, viewport, theme), the evidence, whether it was independently verified, and
  what fixing it takes, ideally the component or token to change.
- **Not applicable** - what you skipped and why.
- **Decisions needed** - choices rather than defects: accept a lower contrast for a brand
  color, drop a feature on mobile, adopt a ledger. Present the tradeoff; don't pick silently.

Then give one clear recommendation for what to fix first, and why. One recommendation beats a
ranked list of ten.

## Step 6 - Fix and record on approval

Don't fix during the pass. Report first, let the user choose, then work through what they
pick.

- **Fix the cause.** Change the token or the component, not each page that uses it.
- **Prefer the platform fix.** Several common findings have a small CSS fix that holds up
  better than script:
  - focus hidden under a sticky header: `scroll-padding-top` on the scroll container
  - text that shifts when a web font loads: `font-size-adjust` or `size-adjust` on the
    fallback
  - small targets on touch only: enlarge them inside `@media (pointer: coarse)`
  - focus rings that vanish in high contrast: add `outline: 2px solid transparent`

  If the modern-web-guidance skill is installed, look up the current implementation and
  browser support for a fix there before writing it. Don't install it as part of the pass.
- **Re-measure each fix** the way you measured the finding, at the same viewport and theme,
  and check you didn't break a neighbour: a larger target can wrap a toolbar.
- **Preserve deliberate choices.** A deviation recorded in the ledger stays unless the user
  says otherwise.
- **Write decisions to the ledger only with approval.** Read the existing ledger first, show
  the change, and never overwrite it wholesale. See `references/ledger.md`.
- **Record what you didn't fix**, with the reason, in the ledger's accepted deviations or the
  project's `TODO.md`. An unfixed finding with a reason is a decision; without one it is a
  finding the next pass rediscovers.

## Anti-patterns

- Reporting a finding from the stylesheet without looking at the rendered page
- Checking only the desktop viewport and the demo content
- Presenting taste as if it were a measurement
- Inventing a new palette or typeface as a "fix" for a contrast finding, instead of adjusting
  the existing token
- Re-raising a deviation the ledger already accepted
- Overwriting a ledger instead of amending it
- Reporting every instance of one broken component as a separate finding
- Submitting real forms or creating accounts on production to see a state
- Fixing during the pass, so the user never sees the whole picture
