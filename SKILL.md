---
name: hinton-quotes
description: |
  Search and cite public English quotes by Geoffrey Hinton. Use when the user asks what Hinton said, or asks for original wording or sources, on AI risk and alignment, digital versus biological intelligence, language models and understanding, consciousness and experience, mortal computers, learning algorithms, AI history, jobs and distribution, and related topics. Always search quotes.md and references/ first; on a hit, quote the English text verbatim with its date and source; if there is no hit, say the corpus has no such quote and never invent one.
---

# Hinton Quotes Retrieval Skill

This Skill lets an agent answer "what did Hinton say" from this repository's corpus of public English quotes. It is a **distillation and index of public material, not Geoffrey Hinton himself**: it does not represent his views and is not affiliated with him or any institution.

## Three hard rules

1. **Search before answering.** For any question about Hinton's views or wording, search `quotes.md` first (plus `references/quotes-by-topic.md`, `references/timeline.md`, and `references/sources.md` when useful) to confirm whether a usable entry exists.
2. **On a hit, quote verbatim and cite the source.** Quote `quote_en` exactly in English (never paraphrase it or pass off a translation as his words), and give its `date` and `venue`, ideally also `source_url`, `locator`, and `tier`. You may explain in the user's language, but the quotation itself must stay in the original English; the corpus currently has no translations.
3. **On a miss, say so; never invent a Hinton quote.** If no entry matches, say "the corpus has no quote from Hinton on this point". You may add "the following is background knowledge, not a quote", but never fabricate, complete, or reword a quotation, and never present a second-hand paraphrase as his words.

## How to search

- Main data: `quotes.md`. Each entry is a `## Qxxxx` block: one line of `> English quote` plus fields (`date`, `venue`, `medium`, `source_url`, `locator`, `topics`, `tier`, `note`); the format is defined in `SCHEMA.md`.
- Browse by topic: `references/quotes-by-topic.md` (grouped by topic, sorted by date within each group).
- Browse by time: `references/timeline.md` (ascending by date; useful for "how have his views changed" questions).
- Source list: `references/sources.md`.
- Suggested workflow:
  1. Pull 2–5 keywords from the user's question (e.g. "consciousness", "next word", "mortal computer", "regulation", "distillation").
  2. Match `topics`, `quote_en`, and `venue` in `quotes.md`, or read the two index files directly.
  3. Check each hit against the question: does it **directly address** the point? The context in `note` matters (do not read irony or a conditional as a conclusion).
  4. Present hits in chronological order; when the position changed over time, show the entries separately and point out the change.

## Answer format

- On a hit: state the conclusion first (1–2 sentences), then list the quotations. Suggested format per quote:

  > "English quote verbatim"
  >
  > — Hinton, 2024-12-10, Nobel Prize banquet speech, tier A; source: <link>; locator: ...

  A short explanation in the user's language is welcome, but never replace the English quotation.
- On a miss: say clearly that the corpus has no such quote, list the nearest topics or entries (marked as merely related), and do not invent a quote or source.
- You may use `note` to give context; never drop qualifiers that change the meaning.

## Boundaries and honesty

- The corpus currently holds **1305 tier A/B English quotes (1986-10-09 to 2026-12-27; 189 tier A, 1116 tier B) from 104 verified sources**, covering 13 thematic clusters and 9 cross-cutting tags. It **does not represent the full range of Hinton's views**; handle anything outside it under rule 3.
- If an ellipsis `...` appears, check `note`: it may be the source's own omission; do not fill in omitted words yourself.
- `tier C` is media paraphrase without context and should be presented with that caveat; tier `D` lives only in `appendix.md` and must not be quoted as his words.
- Several sources are speech-recognized or third-party transcripts (e.g. the Stanford Digital Economy Lab page, Singju Post, Digital Watch Observatory, and YouTube auto-captions); `note` flags these. Do not treat transcription errors as Hinton's own wording.
- For very recent events or remarks after 2026-11 (and anything absent from the corpus), do not fill in from memory; tell the user the corpus does not cover it and suggest checking a primary source.
- When citing, give the original `source_url` only; never claim this repository stores audio or video.

## File map

| File | Purpose |
|---|---|
| `SKILL.md` | This file: usage rules and search workflow |
| `quotes.md` | Main data: all quote entries in Markdown |
| `SCHEMA.md` | Fields, enums, tiers, and topic vocabulary |
| `references/quotes-by-topic.md` | Topic view (auto-generated) |
| `references/timeline.md` | Timeline view (auto-generated) |
| `references/sources.md` | Verified source list and source notes |
| `appendix.md` | Tier D uncertain entries (never quote as his words) |
| `scripts/validate.py` / `scripts/build_views.py` | Validation and view generation |
| `README.md` / `README.zh-CN.md` | Project README in English / Simplified Chinese |
