#!/usr/bin/env python3
"""Flag likely AI-writing tells in a text (patterns from Wikipedia:Signs of AI writing).

Usage:
    python3 scan.py FILE        # scan a file
    python3 scan.py -           # scan stdin
    python3 scan.py FILE --json # machine-readable output

Hits are candidates, not verdicts. Read each one in context.
Exit code: 0 if no hits, 1 if hits found.
"""
import json
import re
import sys

W = r"\b"

VOCAB = [
    "delve", "delves", "delving", "tapestry", "testament", "pivotal", "underscore",
    "underscores", "underscored", "underscoring", "meticulous", "meticulously",
    "intricate", "intricacies", "interplay", "bolster", "bolstered", "bolstering",
    "garner", "garnered", "garnering", "showcase", "showcases", "showcased",
    "showcasing", "foster", "fosters", "fostered", "fostering", "enhance", "enhances",
    "enhanced", "enhancing", "crucial", "vibrant", "enduring", "robust",
    "deep dive", "align with", "aligns with", "aligned with", "landscape",
    "valuable insights", "resonate with", "resonates with", "seamless", "seamlessly",
    "leverage", "leveraging", "realm", "multifaceted", "navigate the",
]

PUFFERY = [
    "stands as", "serves as", "stand as", "serve as", "functions as", "is a testament",
    "a testament to", "is a reminder", "key role", "pivotal role", "crucial role",
    "vital role", "significant role", "key moment", "pivotal moment", "reflects broader",
    "broader trend", "broader movement", "setting the stage", "marking a shift",
    "marks a shift", "represents a shift", "key turning point", "evolving landscape",
    "focal point", "indelible mark", "deeply rooted", "enduring legacy", "lasting legacy",
    "boasts", "nestled", "in the heart of", "groundbreaking", "renowned", "diverse array",
    "commitment to", "natural beauty", "rich history", "rich heritage", "rich cultural",
    "active social media presence", "independent coverage", "media outlets",
    "trade publications", "profiled in", "featured in",
]

ASSOC = ["associated with", "in association with", "connected with", "connected to",
         "in connection with"]

WEASEL = ["experts argue", "experts say", "experts believe", "observers have",
          "observers note", "critics argue", "some critics", "industry reports",
          "several sources", "many believe", "it is widely", "widely regarded"]

CHATBOT = [
    "i hope this helps", "certainly!", "of course!", "great question",
    "you're absolutely right", "you are absolutely right", "let me know if",
    "feel free to", "would you like me to", "is there anything else", "here is a",
    "here's a", "i hope this message finds you well", "i hope this email finds you well",
    "i am writing to", "i'm writing to", "happy to help",
]

DISCLAIMER = [
    "as of my last", "my knowledge cutoff", "last training update",
    "based on available information", "details are limited", "details are scarce",
    "not widely documented", "not widely available", "not publicly available",
    "maintains a low profile", "should be treated as", "as an ai",
    "it's important to note", "it is important to note", "worth noting",
    "it's worth noting", "important to remember", "may vary",
]

CLOSERS = ["in summary", "in conclusion", "overall,", "to sum up", "ultimately,",
           "despite these challenges", "faces several challenges", "future outlook",
           "awards and recognition"]

STIFF = {"utilize": "use", "utilizes": "uses", "utilized": "used", "authored": "wrote",
         "relocated": "moved", "attempted": "tried", "passed away": "died",
         "commence": "start", "commenced": "started", "facilitate": "help"}

LEAKS = [r"oaicite", r"contentReference", r"oai_citation", r"turn0(search|image|news|file)\d+",
         r"attributableIndex", r"\[cite:\s*\d", r"start_span", r"end_span", r"grok_card",
         r"grok_render", r"【\d+†", r"\[attached_file:\d+\]", r"\[web:\d+\]",
         r"ppl-ai-file-upload", r"utm_source=(chatgpt|openai|copilot)", r"referrer=grok",
         r":::writing"]

PLACEHOLDER = [r"\[[A-Z][A-Za-z' ]*(Name|Company|Title|Date|Link|URL)[A-Za-z' ]*\]",
               r"\b20\d\d-(xx|XX)-(xx|XX)\b", r"\((add|insert)[^)]*here\)", r"\bTBD\b",
               r"\bXXX+\b"]

NEG_PARALLEL = [
    r"\bnot (only|just|merely|simply)\b[^.?!]{0,80}\bbut\b",
    r"\b(it|this|that)(?:'s| is| was) not (just |only |merely )?[^.?!,;]{1,60}[,;]\s*(it|this|that)(?:'s| is| was)\b",
    r"\b(it|this|that)(?:'s| is| was)n't (just |only |about )?[^.?!,;]{1,60}[,;—-]+\s*(it|this|that)(?:'s| is| was)\b",
    r"\bno [^,.;]{1,30}, no [^,.;]{1,30}, just\b",
    r"\brather than\b",
    r"\bisn't about\b[^.?!]{0,80}\bit's about\b",
]

TAILING_ING = r",\s+(highlighting|underscoring|emphasizing|ensuring|reflecting|symbolizing|contributing to|cultivating|fostering|encompassing|enhancing|showcasing|solidifying|cementing|marking|paving the way)\b"


def find_phrases(text, phrases, kind, out, flags=re.I):
    for p in phrases:
        for m in re.finditer(W + re.escape(p).replace(r"\ ", r"\s+") + (W if p[-1].isalnum() else ""), text, flags):
            out.append((m.start(), kind, m.group(0)))


def find_regex(text, patterns, kind, out, flags=re.I):
    for p in patterns:
        for m in re.finditer(p, text, flags):
            out.append((m.start(), kind, m.group(0)))


def line_col(text, pos):
    line = text.count("\n", 0, pos) + 1
    return line


def scan(text):
    hits = []
    find_phrases(text, VOCAB, "ai-vocabulary", hits)
    find_phrases(text, PUFFERY, "puffery/significance", hits)
    find_phrases(text, ASSOC, "vague-connection", hits)
    find_phrases(text, WEASEL, "weasel-attribution", hits)
    find_phrases(text, CHATBOT, "chatbot-residue", hits)
    find_phrases(text, DISCLAIMER, "disclaimer/didactic", hits)
    find_phrases(text, CLOSERS, "formulaic-closer", hits)
    find_phrases(text, list(STIFF), "stiff-word", hits)
    find_regex(text, LEAKS, "leaked-tool-markup", hits, flags=0)
    find_regex(text, PLACEHOLDER, "placeholder", hits, flags=0)
    find_regex(text, NEG_PARALLEL, "negative-parallelism", hits)
    find_regex(text, [TAILING_ING], "tacked-on-ing-analysis", hits)
    find_regex(text, [r"^\s*\w[^.\n]{0,40}\bAdditionally\b", r"(^|[.!?]\s+)(Additionally|Moreover|Furthermore|Notably),"],
               "stock-transition-opener", hits, flags=re.M)

    # punctuation and formatting
    find_regex(text, ["—", r"\s--\s"], "em-dash", hits, flags=0)
    find_regex(text, ["[“”‘’]"], "curly-quote", hits, flags=0)
    find_regex(text, [r"^[ \t]*(?:[-*•–#]|\d+\.)\s+\*\*[^*\n]+\*\*\s*:?"], "bold-header-bullet", hits, flags=re.M)
    find_regex(text, [r"^[ \t]*(?:[-*•]|\d+\.)?[ \t]*[\U0001F300-\U0001FAFF☀-➿]"], "emoji-bullet/heading", hits, flags=re.M)
    find_regex(text, [r"^\s*-{3,}\s*$|^\s*\*{3,}\s*$|^\s*_{3,}\s*$"], "horizontal-rule", hits, flags=re.M)

    # Title Case headings (markdown headings with 3+ words, most capitalized)
    small = {"a", "an", "the", "and", "or", "of", "in", "on", "to", "for", "with", "at", "by", "vs"}
    for m in re.finditer(r"^#{1,6}\s+(.+)$", text, re.M):
        words = [w for w in re.findall(r"[A-Za-z][\w'-]*", m.group(1))]
        content = [w for w in words[1:] if w.lower() not in small]
        if len(content) >= 2 and all(w[0].isupper() for w in content):
            hits.append((m.start(), "title-case-heading", m.group(0).strip()))

    # bold density
    bolds = re.findall(r"\*\*[^*\n]+\*\*", text)
    words_total = max(1, len(re.findall(r"\w+", text)))
    notes = []
    if len(bolds) >= 4 and len(bolds) / words_total > 0.02:
        notes.append(f"heavy boldface: {len(bolds)} bold spans in {words_total} words")

    # rule of three: "X, Y, and Z" lists of short items
    triples = re.findall(r"\b\w+(?: \w+){0,2}, \w+(?: \w+){0,2},? and \w+(?: \w+){0,2}\b", text)
    if len(triples) >= 3:
        notes.append(f"rule of three: {len(triples)} 'X, Y, and Z' lists (check whether each list really has three items)")

    # vocabulary density
    vocab_hits = sum(1 for h in hits if h[1] == "ai-vocabulary")
    if vocab_hits >= 3:
        notes.append(f"AI-vocabulary density: {vocab_hits} hits (clusters are the strong tell)")

    hits.sort()
    # de-duplicate identical positions/kinds
    seen, uniq = set(), []
    for h in hits:
        key = (h[0], h[1])
        if key not in seen:
            seen.add(key)
            uniq.append(h)
    return uniq, notes, text


def main():
    sys.stdin.reconfigure(encoding="utf-8")
    sys.stdout.reconfigure(encoding="utf-8")
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    as_json = "--json" in sys.argv
    if not args or args[0] == "-":
        text = sys.stdin.read()
    else:
        with open(args[0], encoding="utf-8") as f:
            text = f.read()
    hits, notes, text = scan(text)
    if as_json:
        print(json.dumps({
            "hits": [{"line": line_col(text, p), "type": k, "match": s} for p, k, s in hits],
            "notes": notes,
        }, ensure_ascii=False, indent=2))
    else:
        if not hits and not notes:
            print("No tells found.")
        for p, k, s in hits:
            print(f"line {line_col(text, p):>4}  {k:<26} {s!r}")
        for n in notes:
            print(f"note: {n}")
        if hits:
            print(f"\n{len(hits)} hit(s). Review each in context; not every hit needs changing.")
    sys.exit(1 if (hits or notes) else 0)


if __name__ == "__main__":
    main()
