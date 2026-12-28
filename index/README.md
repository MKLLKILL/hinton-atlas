# Hinton Atlas index

> 4858 verbatim English quotes by Geoffrey Hinton, from 474 verified sources, 1986-10-09 — 2026-12-27. Every quote lives in exactly one page under `quotes/`; this directory holds the cross-cutting indexes.

## Browse

| Index | What it gives you |
|---|---|
| [by topic](by-topic.md) | 22 tags, with one page per tag |
| [by year](by-year.md) | one row per year, with the page(s) that hold the quotes |
| [by source](by-source.md) | one row per verified source, with its quote IDs |
| [sources.md](../references/sources.md) | full source list, verification notes, corrections |

## Search

- GitHub search: `repo:MKLLKILL/hinton-atlas Q0123` finds one quote; `repo:MKLLKILL/hinton-atlas path:quotes mortal computer` searches the pages.
- Local grep: `grep -ril "mortal computer" quotes/`
- JSONL: `jq -c 'select(.tier == "A" and (.topics | index("AI Risk & Alignment"))) | {id, date, quote_en}' data/quotes.jsonl`
- JSONL by topic: `jq -r 'select(.primary_topic == "Mortal Computers") | "\(.id) \(.date) \(.quote_en)"' data/quotes.jsonl`

## Machine-readable data

| File | Rows | Fields |
|---|---|---|
| [data/quotes.jsonl](../data/quotes.jsonl) | 4858 | id, quote_en, date, venue, medium, source_url, locator, topics, tier, note, year, primary_topic, page |
| [data/sources.jsonl](../data/sources.jsonl) | 474 | source, date, type, tier, url, quote_ids |
| [data/topics.json](../data/topics.json) | 22 | per-tag counts, slug, index page |
| [data/index.json](../data/index.json) | 1 | totals, per-year and per-topic counts |

## Layout

`quotes/` — 125 pages, one canonical home per quote
`index/` — this directory plus one page per tag
`data/` — JSONL and JSON exports
