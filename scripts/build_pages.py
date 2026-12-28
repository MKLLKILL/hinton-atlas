#!/usr/bin/env python3
"""Normalize the paged corpus and regenerate every derived artifact.

Run: python3 scripts/build_pages.py

Reads every page under quotes/, normalizes the layout (entries grouped by
primary topic; years above the split threshold are split into one page per
primary topic), then regenerates:

  data/quotes.jsonl    one JSON object per quote
  data/sources.jsonl   one JSON object per verified source
  data/topics.json     tag -> counts, slug, index page
  data/index.json      totals, per-year and per-topic counts
  index/README.md      landing page with search recipes
  index/by-topic.md    topic overview
  index/by-topic/*.md  one page per topic
  index/by-year.md     year overview
  index/by-source.md   source overview
  llms.txt             crawler / agent entry point
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from corpus_lib import (
    APPENDIX_PATH,
    CLUSTER_TOPICS,
    DATA_DIR,
    INDEX_DIR,
    QUOTES_DIR,
    ROOT,
    SOURCES_PATH,
    SPLIT_THRESHOLD,
    anchor_for,
    entry_year,
    escape_cell,
    excerpt,
    parse_text,
    parse_topics,
    primary_topic,
    rel,
    render_page,
    slugify,
)

BT = chr(96)
DASH = chr(8212)
SEP = " " + DASH + " "

CHECK_ONLY = False
CHANGES = []


def collect_entries():
    entries = []
    errors = []
    if not QUOTES_DIR.exists():
        return entries, [f"missing directory {rel(QUOTES_DIR)}"]
    for path in sorted(QUOTES_DIR.rglob("*.md")):
        text = path.read_text(encoding="utf-8")
        found, errs = parse_text(text, source=rel(path))
        entries.extend(found)
        errors.extend(errs)
    return entries, errors


def plan_layout(entries):
    """Decide the canonical page layout for every quote."""
    by_year = defaultdict(list)
    for entry in entries:
        by_year[entry_year(entry)].append(entry)

    plan = {}
    for year, items in sorted(by_year.items()):
        if len(items) <= SPLIT_THRESHOLD:
            plan[f"quotes/{year}.md"] = {
                "year": year,
                "topic": None,
                "part": None,
                "parts": 1,
                "entries": items,
            }
            continue
        groups = defaultdict(list)
        for entry in items:
            groups[primary_topic(entry)].append(entry)
        for topic, group in sorted(groups.items()):
            chunks = [
                group[index:index + SPLIT_THRESHOLD]
                for index in range(0, len(group), SPLIT_THRESHOLD)
            ]
            slug = slugify(topic)
            for number, chunk in enumerate(chunks, 1):
                name = (
                    f"quotes/{year}/{slug}.md"
                    if len(chunks) == 1
                    else f"quotes/{year}/{slug}-{number}.md"
                )
                plan[name] = {
                    "year": year,
                    "topic": topic,
                    "part": number if len(chunks) > 1 else None,
                    "parts": len(chunks),
                    "entries": chunk,
                }
    return plan


def page_text(path, spec):
    depth = path.count("/")
    prefix = "../" * depth
    year = spec["year"]
    topic = spec["topic"]
    entries = spec["entries"]
    if topic is None:
        title = f"Hinton Atlas {DASH} {year}"
        intro = (
            f"{len(entries)} quotes from {year}, grouped by primary topic. "
            f"Entry format: {BT}SCHEMA.md{BT}. Browse: "
            f"[all topics]({prefix}index/by-topic.md) {DASH} [all years]({prefix}index/by-year.md) "
            f"{DASH} [JSONL]({prefix}data/quotes.jsonl)."
        )
        return render_page(title, intro, entries, grouped=True)
    slug = slugify(topic)
    title = f"Hinton Atlas {DASH} {year}, {topic}"
    part_note = ""
    if spec.get("parts", 1) > 1:
        part_note = f" Part {spec['part']} of {spec['parts']}."
    intro = (
        f"{len(entries)} quotes from {year} whose primary topic is {BT}{topic}{BT}.{part_note} "
        f"These quotes are also listed in the [topic index]({prefix}index/by-topic/{slug}.md). "
        f"Entry format: {BT}SCHEMA.md{BT}."
    )
    return render_page(title, intro, entries, grouped=False)


def write_if_changed(path, text):
    """Write a generated file, or in --check mode only report the difference."""
    target = ROOT / path
    old = target.read_text(encoding="utf-8") if target.exists() else None
    if old == text:
        return False
    if CHECK_ONLY:
        CHANGES.append(path)
        return False
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text, encoding="utf-8")
    return True


def write_pages(plan):
    changed = []
    for path, spec in sorted(plan.items()):
        if write_if_changed(path, page_text(path, spec)):
            changed.append(path)
    return changed


def prune_stale(plan):
    removed = []
    for path in sorted(QUOTES_DIR.rglob("*.md")):
        relpath = rel(path)
        if relpath in plan:
            continue
        found, _ = parse_text(path.read_text(encoding="utf-8"), source=relpath)
        if not found:
            continue
        if CHECK_ONLY:
            CHANGES.append(f"{relpath} (stale page, should be removed)")
            continue
        path.unlink()
        removed.append(relpath)
    if not CHECK_ONLY:
        for directory in sorted(QUOTES_DIR.rglob("*"), reverse=True):
            if directory.is_dir() and not any(directory.iterdir()):
                directory.rmdir()
    return removed


def expand_ids(text):
    ids = []
    for part in re.split(r"[,;]", text or ""):
        part = part.strip()
        if not part:
            continue
        span = re.match(r"^(Q\d{4})\s*[-\u2013\u2014]\s*(Q\d{4})$", part)
        if span:
            start = int(span.group(1)[1:])
            end = int(span.group(2)[1:])
            ids.extend(f"Q{number:04d}" for number in range(start, end + 1))
        elif re.match(r"^Q\d{4}$", part):
            ids.append(part)
    return ids


def parse_sources():
    rows = []
    if not SOURCES_PATH.exists():
        return rows
    for line in SOURCES_PATH.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line.startswith("|"):
            continue
        cells = [cell.strip() for cell in line.strip("|").split("|")]
        if len(cells) < 6:
            continue
        if cells[0] == "Source" or set(cells[0]) <= {"-", ":", " "}:
            continue
        rows.append(
            {
                "source": cells[0].strip("* "),
                "date": cells[1],
                "type": cells[2],
                "tier": cells[3],
                "url": cells[4].strip("<>").strip(),
                "quote_ids": expand_ids(cells[5]),
            }
        )
    return rows


def span_text(records):
    dated = sorted(record["date"] for record in records if record["date"] and record["date"] != "undated")
    undated = sum(1 for record in records if record["date"] == "undated")
    if not dated:
        return "undated entries only", undated
    return f"{dated[0]} {DASH} {dated[-1]}", undated


def record_sort(record):
    date = record["date"]
    if date == "undated":
        date = "9999-99-99"
    return (date, record["id"])


def build_records(entries, page_of):
    records = []
    for entry in sorted(entries, key=lambda item: item["id"]):
        fields = entry["fields"]
        records.append(
            {
                "id": entry["id"],
                "quote_en": entry["quote_en"],
                "date": fields.get("date", ""),
                "venue": fields.get("venue", ""),
                "medium": fields.get("medium", ""),
                "source_url": fields.get("source_url", ""),
                "locator": fields.get("locator", ""),
                "topics": parse_topics(entry),
                "tier": fields.get("tier", ""),
                "note": fields.get("note", ""),
                "year": entry_year(entry),
                "primary_topic": primary_topic(entry),
                "page": page_of[entry["id"]],
                "anchor": anchor_for(entry["id"]),
            }
        )
    return records


def write_jsonl(path, records):
    lines = [json.dumps(record, ensure_ascii=False) for record in records]
    return write_if_changed(path, "\n".join(lines) + ("\n" if lines else ""))


def write_topic_overview(records, tag_counts):
    lines = [
        "# Quotes by topic",
        "",
        f"> {len(records)} quotes, {len(tag_counts)} tags. A quote carries 2-4 tags, so the "
        "tag counts add up to more than the number of quotes; "
        f"{BT}Primary{BT} counts only the quotes whose first tag is that topic.",
        "",
        f"[Back to index](README.md) {DASH} [years](by-year.md) {DASH} [sources](by-source.md) "
        f"{DASH} [JSONL](../data/quotes.jsonl)",
        "",
        "| Tag | Kind | Quotes | Primary | Page |",
        "|---|---|---|---|---|",
    ]
    for tag in sorted(tag_counts, key=lambda item: (-tag_counts[item]["quotes"], item)):
        kind = "cluster" if tag in CLUSTER_TOPICS else "cross-cutting"
        lines.append(
            f"| {tag} | {kind} | {tag_counts[tag]['quotes']} | {tag_counts[tag]['primary']} "
            f"| [open](by-topic/{slugify(tag)}.md) |"
        )
    lines.append("")
    return write_if_changed("index/by-topic.md", "\n".join(lines))


def write_topic_pages(records):
    by_tag = defaultdict(list)
    for record in records:
        for tag in record["topics"]:
            by_tag[tag].append(record)
    written = []
    for tag, items in sorted(by_tag.items()):
        slug = slugify(tag)
        lines = [
            f"# {tag} {DASH} {len(items)} quotes",
            "",
            f"> Every Hinton Atlas quote tagged {BT}{tag}{BT}. Excerpts are truncated to about "
            "90 characters; open the linked page for the full verbatim text with its date, "
            "venue and source.",
            "",
            f"[Back to index](../README.md) {DASH} [all topics](../by-topic.md) {DASH} "
            f"[years](../by-year.md) {DASH} [JSONL](../../data/quotes.jsonl)",
            "",
            "| ID | Date | Tier | Excerpt |",
            "|---|---|---|---|",
        ]
        for record in sorted(items, key=record_sort):
            lines.append(
                f"| [{record['id']}](../../{record['page']}{record['anchor']}) | {record['date']} "
                f"| {record['tier']} | {escape_cell(excerpt(record['quote_en']))} |"
            )
        lines.append("")
        if write_if_changed(f"index/by-topic/{slug}.md", "\n".join(lines)):
            written.append(f"index/by-topic/{slug}.md")
    return written


def write_by_year(records, plan):
    by_year = defaultdict(list)
    for record in records:
        by_year[record["year"]].append(record)
    pages_by_year = defaultdict(list)
    for path, spec in plan.items():
        pages_by_year[spec["year"]].append((path, spec))

    span, undated = span_text(records)
    undated_note = f" {undated} quotes carry no date." if undated else ""
    lines = [
        "# Quotes by year",
        "",
        f"> {len(records)} quotes, {span}.{undated_note} Every quote lives in exactly one page. "
        f"Years with more than {SPLIT_THRESHOLD} quotes are split into one page per primary topic, "
        f"and no page holds more than {SPLIT_THRESHOLD} quotes.",
        "",
        f"[Back to index](README.md) {DASH} [topics](by-topic.md) {DASH} [sources](by-source.md) "
        f"{DASH} [JSONL](../data/quotes.jsonl)",
        "",
        "| Year | Topic | Quotes | Page |",
        "|---|---|---|---|",
    ]
    for path in sorted(plan, key=lambda item: (plan[item]["year"], plan[item]["topic"] or "", item)):
        spec = plan[path]
        label = path.split("/")[-1][:-3]
        topic = spec["topic"] or "-"
        if spec.get("parts", 1) > 1:
            topic = f"{topic} (part {spec['part']}/{spec['parts']})"
        lines.append(
            f"| {spec['year']} | {topic} | {len(spec['entries'])} | [{label}](../{path}) |"
        )
    lines.append("")
    return write_if_changed("index/by-year.md", "\n".join(lines))


def write_by_source(sources, page_of):
    known = sum(1 for source in sources for qid in source["quote_ids"] if qid in page_of)
    lines = [
        "# Quotes by source",
        "",
        f"> {len(sources)} verified sources covering {known} quotes. The source list itself, with "
        "verification notes and corrections, is in "
        "[references/sources.md](../references/sources.md).",
        "",
        f"[Back to index](README.md) {DASH} [topics](by-topic.md) {DASH} [years](by-year.md) "
        f"{DASH} [JSONL](../data/quotes.jsonl)",
        "",
        "| Source | Date | Tier | Quotes |",
        "|---|---|---|---|",
    ]
    for source in sources:
        ids = [qid for qid in source["quote_ids"] if qid in page_of]
        links = SEP.join(f"[{qid}](../{page_of[qid]}{anchor_for(qid)})" for qid in ids)
        name = source["source"]
        if source["url"]:
            name = f"[{name}]({source['url']})"
        lines.append(f"| {name} | {source['date']} | {source['tier']} | {links} |")
    lines.append("")
    return write_if_changed("index/by-source.md", "\n".join(lines))


def write_index_landing(records, tag_counts, sources, plan):
    span, _ = span_text(records)
    lines = [
        "# Hinton Atlas index",
        "",
        f"> {len(records)} verbatim English quotes by Geoffrey Hinton, from {len(sources)} verified "
        f"sources, {span}. Every quote lives in exactly one page under "
        f"{BT}quotes/{BT}; this directory holds the cross-cutting indexes.",
        "",
        "## Browse",
        "",
        "| Index | What it gives you |",
        "|---|---|",
        "| [by topic](by-topic.md) | 22 tags, with one page per tag |",
        "| [by year](by-year.md) | one row per year, with the page(s) that hold the quotes |",
        "| [by source](by-source.md) | one row per verified source, with its quote IDs |",
        "| [sources.md](../references/sources.md) | full source list, verification notes, corrections |",
        "",
        "## Search",
        "",
        f"- GitHub search: {BT}repo:MKLLKILL/hinton-atlas Q0123{BT} finds one quote; "
        f"{BT}repo:MKLLKILL/hinton-atlas path:quotes mortal computer{BT} searches the pages.",
        f"- Local grep: {BT}grep -ril \"mortal computer\" quotes/{BT}",
        f"- JSONL: {BT}jq -c 'select(.tier == \"A\" and (.topics | index(\"AI Risk & Alignment\"))) "
        f"| {{id, date, quote_en}}' data/quotes.jsonl{BT}",
        f"- JSONL by topic: {BT}jq -r 'select(.primary_topic == \"Mortal Computers\") | "
        f"\"\\(.id) \\(.date) \\(.quote_en)\"' data/quotes.jsonl{BT}",
        "",
        "## Machine-readable data",
        "",
        "| File | Rows | Fields |",
        "|---|---|---|",
        f"| [data/quotes.jsonl](../data/quotes.jsonl) | {len(records)} | id, quote_en, date, venue, "
        "medium, source_url, locator, topics, tier, note, year, primary_topic, page |",
        f"| [data/sources.jsonl](../data/sources.jsonl) | {len(sources)} | source, date, type, tier, "
        "url, quote_ids |",
        f"| [data/topics.json](../data/topics.json) | {len(tag_counts)} | per-tag counts, slug, index page |",
        f"| [data/index.json](../data/index.json) | 1 | totals, per-year and per-topic counts |",
        "",
        "## Layout",
        "",
        f"{BT}quotes/{BT} {DASH} {len(plan)} pages, one canonical home per quote",
        f"{BT}index/{BT} {DASH} this directory plus one page per tag",
        f"{BT}data/{BT} {DASH} JSONL and JSON exports",
        "",
    ]
    return write_if_changed("index/README.md", "\n".join(lines))


def write_llms_txt(records, sources, tag_counts):
    span, undated = span_text(records)
    lines = [
        "# Hinton Atlas",
        "",
        f"> Geoffrey Hinton's public English quotes as a traceable, verifiable corpus: "
        f"{len(records)} verbatim quotes from {len(sources)} verified sources "
        f"({span}; {undated} more carry no date), each with date, venue, locator, source tier and topic tags. "
        "English only, no paraphrases. This corpus is a distillation of public material and is "
        "not affiliated with Geoffrey Hinton or any institution.",
        "",
        "## Start here",
        "",
        "- [Browse by topic](index/by-topic.md): 22 tags, each with a page of quote excerpts and links.",
        "- [Browse by year](index/by-year.md): one row per year, with the page that holds the quotes.",
        "- [Browse by source](index/by-source.md): one row per verified source, with its quote IDs.",
        "- [Quote corpus](quotes/): one page per year (large years are split by topic); every quote "
        "has a stable anchor such as quotes/2025.md#user-content-q0123.",
        "- [Field specification](SCHEMA.md): every field, tier and tag, with the rules.",
        "- [Agent Skill](SKILL.md): retrieval rules for AI agents answering questions about what "
        "Hinton said.",
        "",
        "## Machine-readable",
        "",
        "- [data/quotes.jsonl](data/quotes.jsonl): one JSON object per quote; id, quote_en, date, "
        "venue, medium, source_url, locator, topics, tier, note, year, primary_topic, page.",
        "- [data/sources.jsonl](data/sources.jsonl): one JSON object per verified source.",
        "- [data/topics.json](data/topics.json): tag counts, slugs and index pages.",
        "- [data/index.json](data/index.json): totals and per-year and per-tag counts.",
        "",
        "## Query recipes",
        "",
        f"{BT}{BT}{BT}bash",
        f"jq -c 'select(.tier == \"A\") | {{id, date, quote_en}}' data/quotes.jsonl",
        f"jq -r 'select(.topics | index(\"AI Risk & Alignment\")) | .id' data/quotes.jsonl",
        f"jq -r 'select(.year == 2026) | .page' data/quotes.jsonl | head",
        f"grep -rl 'mortal computer' quotes/",
        f"{BT}{BT}{BT}",
        "",
        "## Conventions",
        "",
        "- English only; quotes are verbatim and at most 60 words each.",
        "- Tier A is a primary source, B an authoritative secondary source, C a media paraphrase; "
        "tier D lives in appendix.md and must not be quoted as his words.",
        "- Each quote carries source_url and locator, so every statement can be traced back.",
        "- Repository content is MITNC-1.1; the quotations remain the copyright of their authors "
        "and publishers.",
        "",
    ]
    return write_if_changed("llms.txt", "\n".join(lines))


def main() -> int:
    global CHECK_ONLY

    parser = argparse.ArgumentParser(
        description="Normalize the paged corpus and regenerate index/ and data/."
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="do not write anything; exit 1 if the corpus, index/ and data/ are out of sync",
    )
    args = parser.parse_args()
    CHECK_ONLY = args.check

    entries, errors = collect_entries()
    if errors:
        print(f"FAILED: {len(errors)} parse error(s):")
        for err in errors[:20]:
            print(f"  - {err}")
        return 1
    if not entries:
        print(f"FAILED: no quote entries found under {rel(QUOTES_DIR)}")
        return 1

    plan = plan_layout(entries)
    page_of = {}
    for path, spec in plan.items():
        for entry in spec["entries"]:
            page_of[entry["id"]] = path

    changed = write_pages(plan)
    removed = prune_stale(plan)

    records = build_records(entries, page_of)
    sources = parse_sources()
    tag_counts = {}
    for record in records:
        for tag in record["topics"]:
            tag_counts.setdefault(tag, {"quotes": 0, "primary": 0})
            tag_counts[tag]["quotes"] += 1
        tag_counts.setdefault(record["primary_topic"], {"quotes": 0, "primary": 0})
        tag_counts[record["primary_topic"]]["primary"] += 1

    written = []
    written.append("data/quotes.jsonl") if write_jsonl("data/quotes.jsonl", records) else None
    written.append("data/sources.jsonl") if write_jsonl("data/sources.jsonl", sources) else None
    if write_if_changed(
        "data/topics.json",
        json.dumps(
            {
                "generated_by": "scripts/build_pages.py",
                "tags": {
                    tag: {
                        "slug": slugify(tag),
                        "kind": "cluster" if tag in CLUSTER_TOPICS else "cross-cutting",
                        "quotes": tag_counts[tag]["quotes"],
                        "primary": tag_counts[tag]["primary"],
                        "index": f"index/by-topic/{slugify(tag)}.md",
                    }
                    for tag in sorted(tag_counts)
                },
                "totals": {"quotes": len(records), "sources": len(sources), "tags": len(tag_counts)},
            },
            ensure_ascii=False,
            indent=2,
        )
        + "\n",
    ):
        written.append("data/topics.json")

    by_year = Counter(record["year"] for record in records)
    if write_if_changed(
        "data/index.json",
        json.dumps(
            {
                "generated_by": "scripts/build_pages.py",
                "totals": {
                    "quotes": len(records),
                    "sources": len(sources),
                    "tags": len(tag_counts),
                    "pages": len(plan),
                    "by_tier": dict(sorted(Counter(r["tier"] for r in records).items())),
                    "by_medium": dict(sorted(Counter(r["medium"] for r in records).items())),
                },
                "by_year": {year: by_year[year] for year in sorted(by_year)},
                "by_topic": {tag: tag_counts[tag]["quotes"] for tag in sorted(tag_counts)},
            },
            ensure_ascii=False,
            indent=2,
        )
        + "\n",
    ):
        written.append("data/index.json")

    if write_topic_overview(records, tag_counts):
        written.append("index/by-topic.md")
    written.extend(write_topic_pages(records))
    if write_by_year(records, plan):
        written.append("index/by-year.md")
    if write_by_source(sources, page_of):
        written.append("index/by-source.md")
    if write_index_landing(records, tag_counts, sources, plan):
        written.append("index/README.md")
    if write_llms_txt(records, sources, tag_counts):
        written.append("llms.txt")

    if CHECK_ONLY:
        if CHANGES:
            print(f"FAILED: {len(CHANGES)} generated path(s) are out of sync with the corpus:")
            for path in CHANGES:
                print(f"  - {path}")
            print("\nFix with: python3 scripts/build_pages.py")
            return 1
        print("OK: generated pages, index/ and data/ are in sync with the corpus")
        return 0

    print(f"quotes: {len(records)} entries in {len(plan)} pages")
    print(f"pages rewritten: {len(changed)}")
    for path in changed:
        print(f"  - {path}")
    if removed:
        print(f"stale pages removed: {len(removed)}")
        for path in removed:
            print(f"  - {path}")
    print(f"derived files written: {len(written)}")
    for path in written:
        print(f"  - {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
