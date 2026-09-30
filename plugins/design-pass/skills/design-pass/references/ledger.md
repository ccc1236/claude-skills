# The design ledger

A short record of the design decisions a project has settled, kept in the repo so the next
pass (or the next person) doesn't relitigate them. It records what the project already is and
what it chose; it is not a place to invent a new design.

## Where it lives

```
design-system/
├── MASTER.md          # decisions that apply everywhere
└── pages/
    └── <page>.md      # overrides for one page or area, only where it differs
```

In a monorepo with more than one UI, add a level: `design-system/<app>/MASTER.md`. If the
project already keeps design notes somewhere else (a `docs/design.md`, a section in
`CLAUDE.md`), use that instead of creating a second source of truth, and say so.

When building or checking a page, read `MASTER.md`, then the page's override if one exists.
The override wins where they disagree.

## Rules for writing it

- **Read before writing.** Always read the existing ledger in full first.
- **Amend, never regenerate.** Change the lines that changed. Never replace the file
  wholesale, even if you'd organise it differently; someone else's decisions are in there.
- **Only with approval.** Show the proposed change (a diff or the new lines) and write it only
  after the user says yes. A pass that finds no ledger proposes one; it doesn't create it
  unasked.
- **Record the reason.** A decision without a reason can't be re-evaluated when things
  change. "Brand orange #E8590C on white is 3.6:1; used only for 24px+ headings, where 3:1
  applies" can be checked; "orange is fine" can't.
- **Record what exists, not what you'd like.** Tokens come from the code. If the code and the
  ledger disagree, that is a finding (stale ledger or drifted code), not something to quietly
  fix in the ledger.
- **Date entries** so stale ones are easy to spot.

## MASTER.md template

Keep it short; a ledger nobody reads is no ledger. Leave out sections that don't apply.

```markdown
# Design ledger: <project>

Last reviewed: <YYYY-MM-DD>

## Tokens
Source of truth: <file, e.g. styles.css :root, tailwind.config.ts, src/lib/tokens.ts>

| Role | Token | Value | Notes |
|------|-------|-------|-------|
| Text | --text | #1a1a1a | 17.4:1 on --bg |
| Muted text | --text-muted | #5c5c5c | 6.7:1 on --bg; don't use on --surface-2 |
| Background | --bg | #ffffff | |
| Accent | --accent | #0b6bcb | 5.3:1 on --bg, OK for body text |

Type scale: <sizes and roles, e.g. 14 / 16 / 20 / 28 / 40>
Spacing scale: <e.g. 4 / 8 / 12 / 16 / 24 / 32 / 48>
Radii: <e.g. 4 for inputs, 8 for cards, full for pills>
Icons: <family and style, e.g. Lucide, outline, 20px in buttons>

## Supported
Breakpoints checked: <e.g. 320 / 375 / 768 / 1024 / 1440>
Themes: <light only / light and dark, follows system>
Input: <touch-first / desktop-first / both>
Target size policy: <24px minimum everywhere; 44px for primary touch controls>

## Decisions
- <YYYY-MM-DD> <decision>. Reason: <why>.

## Accepted deviations
Known departures from the checklist, with the reason and who accepted them.
- <YYYY-MM-DD> <what>, on <where>. Reason: <why>. Revisit if: <condition>.

## Avoid
Things that were tried or proposed and rejected for this product, with the reason.
- <what>. Reason: <why>.
```

## Page override template

```markdown
# <page>: overrides

Last reviewed: <YYYY-MM-DD>
Applies to: <routes or files>

Only what differs from MASTER.md.

- <decision or token override>. Reason: <why>.
```

## Keeping it honest

On each pass, check the ledger against the code (Step 2 of the skill): tokens that no longer
exist, breakpoints the CSS no longer uses, deviations whose "revisit if" condition has come
true, overrides for pages that are gone. Propose removing or updating them, with the same
approval rule as any other change.
