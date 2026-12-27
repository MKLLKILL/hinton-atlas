#!/usr/bin/env python3
"""Validate quotes.md against SCHEMA.md (Python 3 standard library only)."""
from __future__ import annotations

import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
QUOTES_PATH = ROOT / "quotes.md"
MAX_WORDS = 60

REQUIRED_FIELDS = [
    "date", "venue", "medium", "source_url",
    "locator", "topics", "tier", "note",
]
MEDIA = [
    "interview", "lecture", "paper", "x",
    "testimony", "podcast", "statement", "speech",
]
TIERS = ["A", "B", "C"]
TOPICS = [
    # thematic clusters
    "AI Risk & Alignment",
    "Digital & Biological Intelligence",
    "Language Models & Understanding",
    "Consciousness & Experience",
    "Memory",
    "Distillation",
    "Mortal Computers",
    "Education & Research Method",
    "Jobs & Distribution",
    "Learning Algorithms",
    "AI History",
    "AI Benefits",
    "Human Nature & Society",
    # cross-cutting tags
    "Governance & Regulation",
    "Recursive Self-Improvement",
    "Control Problem",
    "Uncertainty",
    "Timelines",
    "Analogy",
    "Research Career",
    "Independent Thinking",
    "Evolving Views",
]

ID_RE = re.compile(r"^Q\d{4}$")
DATE_RE = re.compile(r"^(?:\d{4}-\d{2}-\d{2}|\d{4}-\d{2}|undated)$")
URL_RE = re.compile(r"^https?://\S+$")
ENTRY_RE = re.compile(r"^## (Q\d{4})\s*$")
FIELD_RE = re.compile(r"^- \*\*([a-z_]+)\*\*:\s*(.*)$")


def parse_entries():
    """Parse quotes.md into a list of dicts; return (entries, parse_errors)."""
    text = QUOTES_PATH.read_text(encoding="utf-8")
    raw_entries = []
    errors = []
    current = None
    for lineno, raw in enumerate(text.splitlines(), 1):
        line = raw.rstrip()
        m = ENTRY_RE.match(line)
        if m:
            if current is not None:
                raw_entries.append(current)
            current = {"id": m.group(1), "line": lineno, "quote": None, "quote_line": None, "fields": {}}
            continue
        if current is None:
            continue
        if line.startswith(">"):
            value = line[1:].strip()
            if current["quote"] is None:
                current["quote"] = value
                current["quote_line"] = lineno
            else:
                errors.append(f"quotes.md:{lineno}: entry {current['id']} has more than one quote line; quote_en must be a single line")
            continue
        fm = FIELD_RE.match(line)
        if fm:
            key, value = fm.group(1), fm.group(2).strip()
            if key in current["fields"]:
                errors.append(f"quotes.md:{lineno}: entry {current['id']} has duplicate field {key!r}")
            else:
                current["fields"][key] = (value, lineno)
            continue
        if line.strip() and line.strip() != "---":
            errors.append(f"quotes.md:{lineno}: unparseable line: {line!r}")
    if current is not None:
        raw_entries.append(current)

    entries = []
    for raw in raw_entries:
        entry = {
            "id": raw["id"],
            "quote_en": raw["quote"] if raw["quote"] is not None else "",
            "_line": raw["line"],
        }
        for key, (value, lineno) in raw["fields"].items():
            if key == "topics":
                try:
                    parsed = json.loads(value)
                except json.JSONDecodeError as exc:
                    errors.append(f"quotes.md:{lineno}: entry {raw['id']} topics is not a valid JSON array: {exc}")
                    entry["topics"] = value
                else:
                    if isinstance(parsed, list):
                        entry["topics"] = parsed
                    else:
                        errors.append(f"quotes.md:{lineno}: entry {raw['id']} topics must be a JSON array")
                        entry["topics"] = value
            else:
                entry[key] = value
        entries.append(entry)
    return entries, errors


def validate(entries):
    errors = []
    seen_ids = {}
    seen_quotes = {}
    for e in entries:
        eid = e.get("id", "?")
        where = f"quotes.md:{e.get('_line', '?')} (entry {eid})"
        if not ID_RE.match(str(eid)):
            errors.append(f"{where}: id must look like Q0001")
        if eid in seen_ids:
            errors.append(f"{where}: id {eid} duplicates the entry at line {seen_ids[eid]}")
        else:
            seen_ids[eid] = e.get("_line")

        for field in REQUIRED_FIELDS:
            value = e.get(field)
            if field not in e or (isinstance(value, str) and not value.strip()) or value is None:
                errors.append(f"{where}: missing or empty field {field!r}")
        allowed = set(REQUIRED_FIELDS) | {"id", "quote_en"}
        for key in e:
            if key.startswith("_"):
                continue
            if key not in allowed:
                errors.append(f"{where}: unexpected field {key!r}")

        quote = e.get("quote_en", "")
        if not isinstance(quote, str) or not quote.strip():
            errors.append(f"{where}: missing single-line quote_en block")
        else:
            if quote != quote.strip():
                errors.append(f"{where}: quote_en must not have leading or trailing whitespace")
            if "  " in quote or "\n" in quote:
                errors.append(f"{where}: quote_en must not contain double spaces or newlines")
            wc = len(quote.split())
            if wc > MAX_WORDS:
                errors.append(f"{where}: quote_en has {wc} words, above the {MAX_WORDS}-word limit")
            key = quote.lower()
            if key in seen_quotes:
                errors.append(f"{where}: quote_en duplicates {seen_quotes[key]}")
            else:
                seen_quotes[key] = eid

        date = e.get("date")
        if isinstance(date, str) and not DATE_RE.match(date):
            errors.append(f"{where}: date must be YYYY-MM-DD, YYYY-MM or undated, got {date!r}")
        medium = e.get("medium")
        if medium not in MEDIA:
            errors.append(f"{where}: medium {medium!r} is not in {MEDIA}")
        tier = e.get("tier")
        if tier not in TIERS:
            errors.append(f"{where}: tier {tier!r} is not in {TIERS} (tier D belongs in appendix.md only)")
        url = e.get("source_url")
        if isinstance(url, str) and url.strip() and not URL_RE.match(url):
            errors.append(f"{where}: source_url must start with http:// or https:// and contain no spaces")

        topics = e.get("topics")
        if not isinstance(topics, list):
            errors.append(f"{where}: topics must be a JSON array of strings")
        else:
            if not (2 <= len(topics) <= 4):
                errors.append(f"{where}: topics must have 2-4 entries, got {len(topics)}")
            if len(dict.fromkeys(map(str, topics))) != len(topics):
                errors.append(f"{where}: topics has duplicates")
            for t in topics:
                if not isinstance(t, str) or t not in TOPICS:
                    errors.append(f"{where}: unknown topic {t!r} (see the vocabulary in SCHEMA.md)")
    return errors


def main():
    if not QUOTES_PATH.exists():
        print(f"Error: cannot find {QUOTES_PATH}")
        return 1
    entries, parse_errors = parse_entries()
    errors = parse_errors + validate(entries)

    print(f"Checking {len(entries)} quotes ({QUOTES_PATH.name}):")
    if entries:
        tiers = Counter(e.get("tier") for e in entries)
        mediums = Counter(e.get("medium") for e in entries)
        dates = sorted(e["date"] for e in entries if isinstance(e.get("date"), str) and e.get("date") != "undated" and DATE_RE.match(e["date"]))
        words = [len(e["quote_en"].split()) for e in entries if isinstance(e.get("quote_en"), str) and e["quote_en"].strip()]
        topic_counts = Counter(t for e in entries if isinstance(e.get("topics"), list) for t in e["topics"] if isinstance(t, str))
        print(f"  tiers: {dict(sorted(tiers.items()))}")
        print(f"  media: {dict(sorted(mediums.items()))}")
        if dates:
            print(f"  date span: {dates[0]} -> {dates[-1]}")
        if words:
            print(f"  words: max {max(words)} (limit {MAX_WORDS})")
        print(f"  topics in use: {sum(1 for t in TOPICS if topic_counts.get(t))} / {len(TOPICS)}")
        for t in TOPICS:
            if topic_counts.get(t):
                print(f"    - {t}: {topic_counts[t]}")

    if errors:
        print(f"\nFAILED: {len(errors)} problem(s):")
        for err in errors:
            print(f"  - {err}")
        return 1
    print("\nOK: validation passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
