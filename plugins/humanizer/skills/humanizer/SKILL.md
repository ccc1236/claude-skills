---
name: humanizer
description: Write or rewrite text so it doesn't read as AI-generated, using the patterns catalogued on Wikipedia's "Signs of AI writing" page. Use this whenever drafting prose the user will send or publish as their own (emails, messages, posts, bios, reports, cover letters, replies, docs), whenever the user says "humanize", "make it sound human", "doesn't sound like AI", "less robotic", "less ChatGPT", or asks why text sounds AI-written, and whenever reviewing or editing someone's draft for tone. Also use it when checking a piece of text for AI tells.
---

# Humanizer

Text reads as AI-written mostly because it is vague and inflated, and only secondarily because of surface tics. Wikipedia's editors put it well: the signs point to deeper problems, and scrubbing the signs alone just makes bad writing harder to spot. So the job has two layers, in this order:

1. **Say specific, true things.** Replace generic praise with the actual fact. "A revolutionary titan of industry" is worse than "invented the first train-coupling device". If you don't know the specific fact, don't paper over it with significance language; leave it out or ask.
2. **Remove the tells.** Then scan for the surface patterns below and fix them.

## Workflow

1. Draft (or read the user's draft).
2. Rewrite for substance: concrete nouns, plain verbs, claims you can back up, nothing added just to sound important.
3. Run the scanner on the result:
   ```bash
   python3 <skill-dir>/scripts/scan.py draft.txt     # or: echo "text" | python3 scan.py -
   ```
   It flags vocabulary, em dashes, curly quotes, bold-header bullets, negative parallelisms, filler openers/closers, and more. It can't judge meaning, so read every hit and decide; a flagged word used literally and once is often fine.
4. Do a final read-through against the checklist in this file. For edge cases or the full list with examples, read `references/patterns.md`.
5. Deliver only the finished text (plus a short note if the user asked what changed). Don't narrate the cleanup.

When the user asks you to *check* text rather than rewrite it, report the hits grouped by type with the offending phrase quoted, and suggest a fix for each.

## Core checklist

**Content**
- No puffery about significance or legacy: stands as, serves as a testament, pivotal/crucial/key role, underscores its importance, reflects broader trends, evolving landscape, indelible mark, deeply rooted, setting the stage.
- No notability name-dropping ("featured in national outlets", "active social media presence") in place of saying what was actually said or done.
- No tacked-on "-ing" analysis at sentence end: ", highlighting...", ", ensuring...", ", fostering...", ", contributing to...".
- No brochure tone: boasts, vibrant, rich, nestled, in the heart of, groundbreaking, renowned, diverse array, commitment to, showcasing.
- State relationships directly ("was CEO of X"), not "associated with" / "connected to".
- No weasel attributions ("experts argue", "observers note", "several sources" when there is one).
- No "Despite its X, it faces challenges... Despite these challenges..." formula, no "Future outlook" wrap-up, no "Awards and recognition" style headings.

**Language**
- Avoid the AI vocabulary cluster: additionally (as an opener), align with, bolster, crucial, deep dive, delve, emphasize, enduring, enhance, foster, garner, highlight (verb), interplay, intricate, key (adj), landscape (abstract), meticulous, pivotal, robust, showcase, tapestry, testament, underscore, valuable, vibrant. One isolated use isn't a crime; a cluster is the tell.
- Use plain "is/are/has". Don't swap them for serves as, functions as, represents, features, offers, boasts.
- No negative parallelisms: "not just X but Y", "it's not X, it's Y", "no X, no Y, just Z", "Y rather than X". Claude in particular leans on these; just state the positive claim.
- Break the rule of three. Use the number of items that actually exist.
- Don't cycle synonyms to avoid repeating a word. Repeat the word.
- Prefer simple verbs (used, wrote, moved, tried, died) over utilized, authored, relocated, attempted, passed away.
- Hedges and plain intensifiers that humans use (very, perhaps, tends to) are fine. Definite statements are fine when true.

**Formatting**
- No em dashes. Use a comma, colon, parentheses, or a new sentence. (A 2026 study found Claude is the model that still overuses them.)
- Straight quotes and apostrophes, not curly.
- Sentence-case headings, not Title Case. No heading that just restates the title. No heading that only holds other headings.
- No bullet lists with **Bold header:** text. Write prose unless the content is a real list.
- Bold sparingly, never every instance of a term.
- No emoji as bullets or heading decoration. No tables for two or three facts. No horizontal rules between sections.
- Match the destination's markup. Don't put Markdown into plain-text email, Slack, wikitext, etc.

**Chatbot residue**
- No "I hope this helps", "Certainly!", "Great question", "You're absolutely right", "Let me know if...", "Would you like me to...", "Here is a...", "I hope this message finds you well", "I am writing to...".
- No cutoff or availability disclaimers ("based on available information", "details are limited", "not widely documented", "should be treated as X rather than Y").
- No "it's important to note", "worth noting", "in summary", "in conclusion", "overall" closers that restate what was just said.
- No leftover placeholders ([Name], 2025-xx-xx, "add link here"). Fill them or ask.
- No leaked tool markup (oaicite, turn0search, [cite: 1], utm_source=chatgpt.com, etc.).

## Don't overcorrect

Avoiding these patterns can produce its own tells. Keep these in mind:
- Banning a word doesn't mean its synonyms are fine or bad; the list is literal. Don't replace "delve" with a thesaurus parade.
- Transition words in isolation are normal. Perfect grammar is normal. Formal register is normal when the context is formal.
- Don't add fake typos, slang, or forced casualness. Human writing is specific, not sloppy.
- Match the user's own voice when you have samples of it; their habits beat this list.

## Source

Based on Wikipedia:Signs of AI writing (WikiProject AI Cleanup), read in full October 2026. The page is descriptive, not a rulebook, and some signs (wikitext, citations, edit summaries) are Wikipedia-specific; those are in `references/patterns.md` under their own heading.
