# Full pattern list

Condensed from Wikipedia:Signs of AI writing (read October 2026). Grouped as on the source page. Use SKILL.md for the working checklist; read this for edge cases and the Wikipedia-specific signs.

## Contents
1. Content
2. Language and grammar
3. Style and formatting
4. Communication meant for the user
5. Markup and citations (mostly Wikipedia)
6. Comments and edit summaries (Wikipedia)
7. Miscellaneous
8. Historical (older models)
9. What human writing tends to have
10. Weak indicators (don't chase these)

## 1. Content

The underlying habit is regression to the mean: specific, unusual facts get replaced by generic positive statements that would fit any subject. The subject becomes less specific and more exaggerated at once.

- **Undue significance, legacy, broader trends.** stands/serves as, is a testament/reminder, crucial/pivotal/vital/significant/key role or moment, underscores/highlights its importance, reflects broader, symbolizing its enduring/lasting, contributing to the, setting the stage for, marking/shaping the, represents a shift, key turning point, evolving landscape, focal point, indelible mark, deeply rooted. Also: placing the subject amid "debates" or "public discussions"; hedging that a topic is minor, then stressing its importance anyway; overstating ecological links and conservation efforts for species.
- **Canned notability and media coverage.** independent coverage, local/regional/national media outlets, trade publications, cited/featured/profiled in, written by a leading expert, active social media presence, was identified by. Describes the sources instead of what they say.
- **Superficial analysis.** Sentence-final participle clauses: highlighting/underscoring/emphasizing..., ensuring..., reflecting/symbolizing..., contributing to..., cultivating/fostering..., encompassing..., enhancing..., valuable insights, align/resonate with. Newer models attach these to real named sources who never said it.
- **Promotional language.** boasts a, vibrant, rich, profound, enhancing, showcasing, exemplifies, commitment to, natural beauty, nestled, in the heart of, groundbreaking, renowned, featuring, diverse array. Cultural-heritage topics get constant importance reminders; people and companies get press-release tone. Newer models are subtler and skip "the best".
- **Vague connection.** in connection with, connected to, in association with, associated with, often stacked ("widely associated with leadership of").
- **Vague attribution / overgeneralization.** industry reports, observers have cited, experts argue, some critics argue, several sources (when few), "such as" before an exhaustive list, multiple "scholars" when one is cited.
- **Challenges/future-prospects formula.** "Despite its [praise], X faces several challenges...", "Despite these challenges", "Challenges and Legacy", "Future Outlook". The formula is the tell, not mentioning challenges.
- **"Awards and recognition"** and other "X and Y" headings.

## 2. Language and grammar

- **AI vocabulary.** Era clusters:
  - 2023 to mid-2024 (GPT-4): additionally, boasts, bolstered, crucial, delve, emphasizing, enduring, garner, intricate/intricacies, interplay, key, landscape, meticulous, pivotal, underscore, tapestry, testament, valuable, vibrant.
  - Mid-2024 to mid-2025 (GPT-4o): align with, bolstered, crucial, emphasizing, enhance, enduring, fostering, highlighting, pivotal, showcasing, underscore, vibrant.
  - Mid-2025 on (GPT-5): emphasizing, enhance, highlighting, showcasing, plus notability/coverage phrasing.
  - Grok: causal, empirical, correlate, underscore.
  - Also listed: deep dive, robust, showcase. Take the list literally; synonyms are not implicated. Density is what matters.
- **Avoiding copulas.** serves as / stands as / marks / functions as / operates as / represents, boasts / features / maintains / offers instead of has, refers to (treating the subject as a term), elaborate versions like "ventured into politics as a candidate" instead of "was a candidate".
- **Negative parallelisms.** "Not only... but also", "It's not just X, it's Y", "It's not X, it's Y", "no X, no Y, just Z", and the reversed "Y rather than X" (common in Grok, also ChatGPT and Claude). Can span sentences ("X was renowned... X's life, however, took a path...").
- **Leads treating a list or generic title as a proper noun.**
- **Rule of three.** adjective, adjective, adjective; short phrase, short phrase, and short phrase. Strongest where nobody would bother with flourishes.

## 3. Style and formatting

- Title heading repeated above content.
- Title Case in section headings.
- Headings containing only sub-headings.
- Overuse of boldface, bolding every instance of a phrase, "key takeaways" style.
- Inline-header vertical lists: bullet + **Bold header:** + text. Odd bullet characters (•, –, #, emoji), literal "1." numbering.
- Em dashes where commas, parentheses, or colons fit, often spaced. As of a July 2026 study, Claude is the only contemporary model using them more than professional writers.
- Emoji decorating headings or bullets.
- Small tables better written as a sentence.
- Curly quotes/apostrophes (ChatGPT, DeepSeek; Claude and Gemini usually don't). Not proof alone: Word and macOS convert automatically.
- Skipped heading levels, level-1 heading overuse, thematic breaks (---) between sections.

## 4. Communication meant for the user

- Collaborative chatter pasted as content: I hope this helps, Of course!, Certainly!, You're absolutely right!, Would you like..., is there anything else, let me know, more detailed breakdown, here is a...
- Knowledge-cutoff and availability disclaimers: up to my last training update, while specific details are limited/scarce, not widely available/documented/disclosed, in the provided sources/search results, based on available information. Speculation about what the info "likely" is; "maintains a low profile". Usage disclaimers: "should be treated as X rather than Y".
- Phrasal templates and placeholders: [Entertainer's Name], (Add your URL here), dates like 2025-xx-xx, "Add if available with citation" comments.

## 5. Markup and citations (mostly Wikipedia)

- Markdown where another markup is expected; Markdown code fences (```wikitext) around attempted wikitext; ## headings that render as numbered lists.
- Broken wikitext; hallucinated categories and templates.
- Leaked tool markup: ChatGPT contentReference / oaicite / oai_citation / turn0search0 / turn0image0 / attributableIndex; Gemini [cite: 1], [span_1](start_span); Grok grok_card, grok_render_citation_card_json; DeepSeek 【85†L261-269】; Perplexity [attached_file:1], [web:1], ppl-ai-file-upload; unclassified :::writing{variant="document"}.
- Dead links not in any archive; invalid ISBN checksums; unresolvable DOIs or DOIs pointing to unrelated papers; book citations with no page or with pages that don't support the claim.
- Odd reference reuse, ↩ characters, utm_source=chatgpt.com / openai / copilot.com, referrer=grok.com, named references defined but unused.

## 6. Comments and edit summaries (Wikipedia)

- Long comments split into titled sections; misquoted policies and fake shortcuts; claiming effort to comply; asking critics for exact fixes; dismissing AI concerns as speculation. Openers: "I understand your concern regarding AI-generated...", "Dear Editorial Team", "I am writing to...", "I hope this message finds you well."
- Edit summaries: canned compliance (ensured, refined, enhanced, streamlined, improved clarity/flow/neutrality/encyclopedic tone, complies with guidelines); listing what was preserved/retained/avoided; stressing that content is "sourced" or from "independent/secondary" sources instead of naming the content; itemized parameter names; "addressed reviewer feedback".

## 7. Miscellaneous

- Sudden shift in someone's style or grammar; English variety mismatched to writer or topic (US spelling by default).
- AfC "submission statements" to reviewers; pre-placed decline or maintenance templates; canned user pages (About Me, My Interests, Let's Connect!, emoji); permissions gaming with mass AI edits.
- Model differences: ChatGPT and Grok push broader context more; Claude and Gemini are more concise.

## 8. Historical (older models)

- Didactic disclaimers: it's important/critical/crucial to note/remember/consider, worth noting, may vary.
- Section summaries: In summary, In conclusion, Overall; "Conclusion" sections; restating the paragraph's point at its end.
- Prompt refusals: as an AI language model, I'm sorry, I cannot... but I can...
- Abrupt cut-offs; stale access dates.
- Elegant variation (synonym cycling from repetition penalties). Note non-native writers are often taught this too.

## 9. What human writing tends to have

Empirically more common in human-written Wikipedia text than AI text:
- Simple is/has phrases: there is a, it has a.
- Plain words over stiff synonyms: wrote/authored, moved/relocated, used/utilized, tried/attempted, died/passed away.
- Superlative or definitive statements: one of the best, the only, the first.
- Hedges and intensifiers: very, perhaps, tends to.
- Some wordy constructions: as a result of, in order to, all of the, the fact that.

## 10. Weak indicators (don't chase these)

Perfect grammar; mixed casual/formal register; "bland" or "fancy" prose in general; transition words in isolation; unsourced content; bizarre wikitext artifacts; correct wikitext. None of these reliably mean AI, so don't "fix" them for that reason.
