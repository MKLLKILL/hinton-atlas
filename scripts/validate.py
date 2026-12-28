#!/usr/bin/env python3
"""Validate the Hinton Atlas corpus (Python 3 standard library only).

Checks, in order:
  1. every page under quotes/ parses, and every entry satisfies SCHEMA.md
  2. no duplicate IDs, no duplicate quote text
  3. the derived artifacts (data/, index/, llms.txt) match the pages exactly

Run: python3 scripts/validate.py
"""
from __future__ import annotations

import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from corpus_lib import (
    DATA_DIR,
    DATE_RE,
    ID_RE,
    INDEX_DIR,
    MAX_WORDS,
    MEDIA,
    QUOTES_DIR,
    REQUIRED_FIELDS,
    ROOT,
    TIERS,
    TOPICS,
    URL_RE,
    anchor_for,
    entry_year,
    parse_text,
    parse_topics,
    primary_topic,
    rel,
    slugify,
)


def collect_entries():
    entries = []
    errors = []
    if not QUOTES_DIR.exists():
        return entries, [f"missing directory {rel(QUOTES_DIR)}"]
    for path in sorted(QUOTES_DIR.rglob("*.md")):
        found, errs = parse_text(path.read_text(encoding="utf-8"), source=rel(path))
        entries.extend(found)
        errors.extend(errs)
    return entries, errors


def validate_entries(entries):
    errors = []
    seen_ids = {}
    seen_quotes = {}
    for entry in entries:
        eid = entry.get("id", "?")
        where = f"{entry.get('source', '?')}:{entry.get('line', '?')} (entry {eid})"
        if not ID_RE.match(str(eid)):
            errors.append(f"{where}: id must look like Q0001")
        if eid in seen_ids:
            errors.append(f"{where}: id {eid} duplicates the entry at {seen_ids[eid]}")
        else:
            seen_ids[eid] = where

        for field in REQUIRED_FIELDS:
            value = entry.get("fields", {}).get(field)
            if value is None or (isinstance(value, str) and not value.strip()):
                errors.append(f"{where}: missing or empty field {field!r}")
        allowed = set(REQUIRED_FIELDS)
        for key in entry.get("fields", {}):
            if key not in allowed:
                errors.append(f"{where}: unexpected field {key!r}")

        quote = entry.get("quote_en", "")
        if not isinstance(quote, str) or not quote.strip():
            errors.append(f"{where}: missing single-line quote_en block")
        else:
            if quote != quote.strip():
                errors.append(f"{where}: quote_en must not have leading or trailing whitespace")
            if "  " in quote:
                errors.append(f"{where}: quote_en must not contain double spaces")
            words = len(quote.split())
            if words > MAX_WORDS:
                errors.append(f"{where}: quote_en has {words} words, above the {MAX_WORDS}-word limit")
            key = quote.lower()
            if key in seen_quotes:
                errors.append(f"{where}: quote_en duplicates {seen_quotes[key]}")
            else:
                seen_quotes[key] = eid

        date = entry.get("fields", {}).get("date")
        if isinstance(date, str) and not DATE_RE.match(date):
            errors.append(f"{where}: date must be YYYY-MM-DD, YYYY-MM or undated, got {date!r}")
        medium = entry.get("fields", {}).get("medium")
        if medium not in MEDIA:
            errors.append(f"{where}: medium {medium!r} is not in {MEDIA}")
        tier = entry.get("fields", {}).get("tier")
        if tier not in TIERS:
            errors.append(f"{where}: tier {tier!r} is not in {TIERS} (tier D belongs in appendix.md only)")
        url = entry.get("fields", {}).get("source_url")
        if isinstance(url, str) and url.strip() and not URL_RE.match(url):
            errors.append(f"{where}: source_url must start with http:// or https:// and contain no spaces")

        topics = parse_topics(entry)
        raw_topics = entry.get("fields", {}).get("topics", "")
        if not raw_topics.startswith("["):
            errors.append(f"{where}: topics must be a JSON array")
        else:
            if not (2 <= len(topics) <= 4):
                errors.append(f"{where}: topics must have 2-4 entries, got {len(topics)}")
            if len(set(topics)) != len(topics):
                errors.append(f"{where}: topics has duplicates")
            for topic in topics:
                if topic not in TOPICS:
                    errors.append(f"{where}: unknown topic {topic!r} (see the vocabulary in SCHEMA.md)")
    return errors


def load_jsonl(path):
    records = []
    errors = []
    if not path.exists():
        return records, [f"missing file {rel(path)}"]
    for lineno, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip():
            continue
        try:
            records.append(json.loads(line))
        except json.JSONDecodeError as exc:
            errors.append(f"{rel(path)}:{lineno}: invalid JSON: {exc}")
    return records, errors


def validate_parity(entries):
    """Derived artifacts must match the pages exactly."""
    errors = []
    pages = {}
    for entry in entries:
        pages[entry["id"]] = entry

    records, errs = load_jsonl(DATA_DIR / "quotes.jsonl")
    errors.extend(errs)
    by_id = {}
    for record in records:
        if record.get("id") in by_id:
            errors.append(f"data/quotes.jsonl: duplicate id {record.get('id')}")
        by_id[record.get("id")] = record

    if set(by_id) != set(pages):
        missing = sorted(set(pages) - set(by_id))
        extra = sorted(set(by_id) - set(pages))
        if missing:
            errors.append(f"data/quotes.jsonl: {len(missing)} page entries missing from JSONL: {missing[:5]}")
        if extra:
            errors.append(f"data/quotes.jsonl: {len(extra)} JSONL entries missing from pages: {extra[:5]}")

    for eid, entry in pages.items():
        record = by_id.get(eid)
        if record is None:
            continue
        fields = entry["fields"]
        if record.get("quote_en") != entry["quote_en"]:
            errors.append(f"{eid}: quote_en differs between page and data/quotes.jsonl")
        for field in REQUIRED_FIELDS:
            if field == "topics":
                if record.get("topics") != parse_topics(entry):
                    errors.append(f"{eid}: topics differ between page and data/quotes.jsonl")
            elif record.get(field) != fields.get(field):
                errors.append(f"{eid}: field {field!r} differs between page and data/quotes.jsonl")
        if record.get("year") != entry_year(entry):
            errors.append(f"{eid}: year differs between page and data/quotes.jsonl")
        if record.get("primary_topic") != primary_topic(entry):
            errors.append(f"{eid}: primary_topic differs between page and data/quotes.jsonl")
        page = record.get("page", "")
        if not (ROOT / page).exists():
            errors.append(f"{eid}: JSONL page path {page} does not exist")
        if record.get("anchor") != anchor_for(eid):
            errors.append(f"{eid}: JSONL anchor {record.get('anchor')!r} does not match the entry id")

    topics_path = DATA_DIR / "topics.json"
    if not topics_path.exists():
        errors.append("missing file data/topics.json")
    else:
        data = json.loads(topics_path.read_text(encoding="utf-8"))
        counted = Counter(topic for entry in entries for topic in parse_topics(entry))
        for tag, meta in data.get("tags", {}).items():
            if counted.get(tag, 0) != meta.get("quotes"):
                errors.append(f"data/topics.json: tag {tag!r} count {meta.get('quotes')} != {counted.get(tag, 0)}")
            index_page = meta.get("index", "")
            if index_page and not (ROOT / index_page).exists():
                errors.append(f"data/topics.json: index page {index_page} does not exist")
        if set(data.get("tags", {})) != set(counted):
            errors.append("data/topics.json: tag list differs from the corpus")

    index_path = DATA_DIR / "index.json"
    if not index_path.exists():
        errors.append("missing file data/index.json")
    else:
        data = json.loads(index_path.read_text(encoding="utf-8"))
        totals = data.get("totals", {})
        if totals.get("quotes") != len(entries):
            errors.append(f"data/index.json: quotes total {totals.get('quotes')} != {len(entries)}")
        by_year = Counter(entry_year(entry) for entry in entries)
        if data.get("by_year", {}) != dict(sorted(by_year.items())):
            errors.append("data/index.json: by_year differs from the corpus")

    sources, errs = load_jsonl(DATA_DIR / "sources.jsonl")
    errors.extend(errs)
    for source in sources:
        for qid in source.get("quote_ids", []):
            if qid not in pages:
                errors.append(f"data/sources.jsonl: quote id {qid} is not in the corpus")

    for topic_dir in sorted((INDEX_DIR / "by-topic").glob("*.md")) if (INDEX_DIR / "by-topic").exists() else []:
        text = topic_dir.read_text(encoding="utf-8")
        for qid in re.findall(r"\[(Q\d{4})\]", text):
            if qid not in pages:
                errors.append(f"{rel(topic_dir)}: link to unknown quote {qid}")

    for name in ["index/by-year.md", "index/by-source.md", "index/by-topic.md", "index/README.md"]:
        if not (ROOT / name).exists():
            errors.append(f"missing file {name}")

    llms_path = ROOT / "llms.txt"
    if not llms_path.exists():
        errors.append("missing file llms.txt")
    else:
        text = llms_path.read_text(encoding="utf-8")
        if str(len(entries)) not in text:
            errors.append(f"llms.txt: quote count {len(entries)} not mentioned")
    return errors


LINK_RE = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")


def validate_links():
    """Every relative Markdown link in the repository must resolve."""
    errors = []
    checked = 0
    files = [path for path in ROOT.rglob("*.md") if ".git" not in path.parts]
    llms_path = ROOT / "llms.txt"
    if llms_path.exists():
        files.append(llms_path)
    for path in sorted(files):
        text = path.read_text(encoding="utf-8")
        for target in LINK_RE.findall(text):
            if target.startswith(("http://", "https://", "#", "mailto:")):
                continue
            checked += 1
            file_part = target.split("#", 1)[0]
            if not file_part:
                continue
            if not (path.parent / file_part).resolve().exists():
                errors.append(f"{rel(path)}: broken link {target}")
    return errors, checked


def print_stats(entries):
    tiers = Counter(entry["fields"].get("tier") for entry in entries)
    mediums = Counter(entry["fields"].get("medium") for entry in entries)
    dates = sorted(
        entry["fields"]["date"]
        for entry in entries
        if entry["fields"].get("date", "") != "undated"
    )
    words = [len(entry["quote_en"].split()) for entry in entries if entry["quote_en"].strip()]
    topic_counts = Counter(topic for entry in entries for topic in parse_topics(entry))
    years = Counter(entry_year(entry) for entry in entries)
    pages = len({rel(path) for path in QUOTES_DIR.rglob("*.md")})
    print(f"Checking {len(entries)} quotes in {pages} pages under {rel(QUOTES_DIR)}:")
    print(f"  tiers: {dict(sorted(tiers.items()))}")
    print(f"  media: {dict(sorted(mediums.items()))}")
    if dates:
        print(f"  date span: {dates[0]} -> {dates[-1]}")
    if words:
        print(f"  words: max {max(words)} (limit {MAX_WORDS})")
    print(f"  years covered: {len(years)}")
    print(f"  topics in use: {sum(1 for topic in TOPICS if topic_counts.get(topic))} / {len(TOPICS)}")
    for topic in TOPICS:
        if topic_counts.get(topic):
            print(f"    - {topic}: {topic_counts[topic]}")


def main() -> int:
    entries, parse_errors = collect_entries()
    if not entries:
        print("FAILED: no quote entries found. Run scripts/split_corpus.py once, then scripts/build_pages.py.")
        for err in parse_errors[:10]:
            print(f"  - {err}")
        return 1
    errors = parse_errors + validate_entries(entries)
    errors.extend(validate_parity(entries))
    link_errors, checked = validate_links()
    errors.extend(link_errors)
    print_stats(entries)
    print(f"  relative links checked: {checked}")
    if errors:
        print(f"\nFAILED: {len(errors)} problem(s):")
        for err in errors[:60]:
            print(f"  - {err}")
        return 1
    print("\nOK: validation passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
