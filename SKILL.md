---
name: hinton-atlas
description: |
  Search and cite public English quotes by Geoffrey Hinton. Use when the user asks what Hinton said, or asks for original wording or sources, on AI risk and alignment, digital versus biological intelligence, language models and understanding, consciousness and experience, mortal computers, learning algorithms, AI history, jobs and distribution, and related topics. Always search the corpus first (data/quotes.jsonl or the pages under quotes/); on a hit, quote the English text verbatim with its date and source; if there is no hit, say the corpus has no such quote and never invent one.
---

# Hinton Atlas Retrieval Skill

This Skill lets an agent answer "what did Hinton say" from this repository's corpus of public English quotes. It is a **distillation and index of public material, not Geoffrey Hinton himself**: it does not represent his views and is not affiliated with him or any institution.

## Three hard rules

1. **Search before answering.** For any question about Hinton's views or wording, search the corpus first — filter `data/quotes.jsonl` (fastest) or grep the pages under `quotes/`, and use `index/` and `references/sources.md` when useful — to confirm whether a usable entry exists.
2. **On a hit, quote verbatim and cite the source.** Quote `quote_en` exactly in English (never paraphrase it or pass off a translation as his words), and give its `date` and `venue`, ideally also `source_url`, `locator`, and `tier`. You may explain in the user's language, but the quotation itself must stay in the original English; the corpus currently has no translations.
3. **On a miss, say so; never invent a Hinton quote.** If no entry matches, say "the corpus has no quote from Hinton on this point". You may add "the following is background knowledge, not a quote", but never fabricate, complete, or reword a quotation, and never present a second-hand paraphrase as his words.

## How to search

- Main data: the pages under `quotes/`. Each entry is a `### Qxxxx` block: one line of `> English quote` plus fields (`date`, `venue`, `medium`, `source_url`, `locator`, `topics`, `tier`, `note`); the format is defined in `SCHEMA.md`. Every quote lives on exactly one page, with a stable anchor such as `quotes/2025.md#user-content-q0123`.
- Fastest full-corpus search: `data/quotes.jsonl`, one JSON object per quote (same fields plus `year`, `primary_topic`, `page`). Filter it with `jq`, for example `jq -c 'select(.topics | index("AI Risk & Alignment"))' data/quotes.jsonl`.
- Browse by topic: `index/by-topic.md`, then one page per tag in `index/by-topic/` (excerpt plus a link to the canonical page).
- Browse by time: `index/by-year.md` (one row per year, with the page that holds the quotes; useful for "how have his views changed" questions).
- Browse by source: `index/by-source.md` (one row per verified source, with its quote IDs).
- Source list: `references/sources.md`.
- Suggested workflow:
  1. Pull 2–5 keywords from the user's question (e.g. "consciousness", "next word", "mortal computer", "regulation", "distillation").
  2. Filter `data/quotes.jsonl` by keyword, topic, year or tier; or read the topic index pages directly.
  3. Open the canonical page for each hit (the `page` and `anchor` fields in the JSONL, e.g. `quotes/2025.md` + `#user-content-q0123`) to read the full entry with its source.
  4. Check each hit against the question: does it **directly address** the point? The context in `note` matters (do not read irony or a conditional as a conclusion).
  5. Present hits in chronological order; when the position changed over time, show the entries separately and point out the change.

## Answer format

- On a hit: state the conclusion first (1–2 sentences), then list the quotations. Suggested format per quote:

  > "English quote verbatim"
  >
  > — Hinton, 2024-12-10, Nobel Prize banquet speech, tier A; source: <link>; locator: ...

  A short explanation in the user's language is welcome, but never replace the English quotation.
- On a miss: say clearly that the corpus has no such quote, list the nearest topics or entries (marked as merely related), and do not invent a quote or source.
- You may use `note` to give context; never drop qualifiers that change the meaning.

## Boundaries and honesty

- The corpus currently holds **4972 tier A/B English quotes (1986-10-09 to 2026-12-27; 935 tier A, 4037 tier B) from 494 verified sources**, covering 13 thematic clusters and 9 cross-cutting tags. It **does not represent the full range of Hinton's views**; handle anything outside it under rule 3.
- If an ellipsis `...` appears, check `note`: it may be the source's own omission; do not fill in omitted words yourself.
- `tier C` is media paraphrase without context and should be presented with that caveat; tier `D` lives only in `appendix.md` and must not be quoted as his words.
- Several sources are speech-recognized or third-party transcripts (e.g. the Stanford Digital Economy Lab page, Singju Post, Digital Watch Observatory, and YouTube auto-captions); `note` flags these. Do not treat transcription errors as Hinton's own wording.
- For very recent events or remarks after 2026-11 (and anything absent from the corpus), do not fill in from memory; tell the user the corpus does not cover it and suggest checking a primary source.
- When citing, give the original `source_url` only; never claim this repository stores audio or video.

## File map

| File | Purpose |
|---|---|
| `SKILL.md` | This file: usage rules and search workflow |
| `quotes/` | The corpus: one canonical page per quote group, one home per quote |
| `data/quotes.jsonl` | Machine-readable corpus: one JSON object per quote |
| `data/sources.jsonl`, `data/topics.json`, `data/index.json` | Machine-readable sources, tag counts, totals |
| `index/` | Generated indexes: by topic, by year, by source |
| `SCHEMA.md` | Fields, enums, tiers, topic vocabulary, layout rules |
| `references/sources.md` | Verified source list and source notes |
| `appendix.md` | Tier D uncertain entries (never quote as his words) |
| `scripts/validate.py` / `scripts/build_pages.py` | Validation and page/index generation |
| `README.md` / `README.zh-CN.md` | Project README in English / Simplified Chinese |
