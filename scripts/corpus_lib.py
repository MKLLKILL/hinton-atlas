#!/usr/bin/env python3
"""Shared corpus utilities for the Hinton Atlas repository (Python 3 standard library only).

Parses the paged quote corpus under `quotes/` and provides the field vocabulary,
slug rules and path helpers shared by:

- scripts/validate.py       schema, statistics and cross-file parity checks
- scripts/build_pages.py    normalizes pages, regenerates data/ and index/
- scripts/add_quote.py      inserts a new entry into the right page
- scripts/split_corpus.py   one-time v1.55 (single quotes.md) -> v2 page migration
"""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
QUOTES_DIR = ROOT / "quotes"
INDEX_DIR = ROOT / "index"
DATA_DIR = ROOT / "data"
REFERENCES_DIR = ROOT / "references"
SOURCES_PATH = REFERENCES_DIR / "sources.md"
APPENDIX_PATH = ROOT / "appendix.md"

MAX_WORDS = 60
SPLIT_THRESHOLD = 300
EXCERPT_CHARS = 90

MEDIA = [
    "interview",
    "lecture",
    "paper",
    "x",
    "testimony",
    "podcast",
    "statement",
    "speech",
]
TIERS = ["A", "B", "C"]

CLUSTER_TOPICS = [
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
]
CROSSCUT_TOPICS = [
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
TOPICS = CLUSTER_TOPICS + CROSSCUT_TOPICS

REQUIRED_FIELDS = [
    "date",
    "venue",
    "medium",
    "source_url",
    "locator",
    "topics",
    "tier",
    "note",
]

ID_RE = re.compile(r"^Q\d{4}$")
DATE_RE = re.compile(r"^(?:\d{4}-\d{2}-\d{2}|\d{4}-\d{2}|undated)$")
URL_RE = re.compile(r"^https?://\S+$")
ENTRY_RE = re.compile(r"^#{2,3} (Q\d{4})\s*$")
HEADING_RE = re.compile(r"^(#{1,6})\s+(.*)$")
FIELD_RE = re.compile(r"^- \*\*([a-z_]+)\*\*:\s*(.*)$")


def slugify(text: str) -> str:
    """Filesystem- and URL-safe slug: 'AI Risk & Alignment' -> 'ai-risk-and-alignment'."""
    value = text.lower().replace("&", " and ")
    value = re.sub(r"[^a-z0-9]+", "-", value)
    return value.strip("-")


def rel(path: Path) -> str:
    """Repository-relative POSIX path."""
    return path.relative_to(ROOT).as_posix()


def anchor_for(entry_id: str) -> str:
    """Fragment that jumps to a '### Q0123' heading on GitHub.

    GitHub renders heading anchors with a 'user-content-' prefix and strips
    hand-written anchor elements, so links must use that form to jump.
    """
    return "#user-content-" + entry_id.lower()


def parse_text(text: str, source: str = "<text>"):
    """Parse quote entries out of Markdown.

    Returns (entries, errors). Entry headings are '## Q0001' or '### Q0001';
    any other heading closes the current entry and is treated as page structure.
    """
    entries = []
    errors = []
    current = None

    def close():
        nonlocal current
        if current is not None:
            entries.append(current)
            current = None

    for lineno, raw in enumerate(text.splitlines(), 1):
        line = raw.rstrip()
        heading = HEADING_RE.match(line)
        if heading:
            entry_match = ENTRY_RE.match(line)
            if entry_match:
                close()
                current = {
                    "id": entry_match.group(1),
                    "line": lineno,
                    "source": source,
                    "quote_en": "",
                    "fields": {},
                }
            else:
                close()
            continue
        if current is None:
            continue
        if line.startswith(">"):
            value = line[1:].strip()
            if current["quote_en"]:
                errors.append(
                    f"{source}:{lineno}: entry {current['id']} has more than one quote line; "
                    "quote_en must be a single line"
                )
            else:
                current["quote_en"] = value
            continue
        field_match = FIELD_RE.match(line)
        if field_match:
            key = field_match.group(1)
            value = field_match.group(2).strip()
            if key in current["fields"]:
                errors.append(
                    f"{source}:{lineno}: entry {current['id']} has duplicate field {key!r}"
                )
            else:
                current["fields"][key] = value
            continue
        if line.strip() and line.strip() != "---":
            errors.append(f"{source}:{lineno}: unparseable line: {line!r}")
    close()
    return entries, errors


def parse_topics(entry) -> list:
    """Topics of an entry as a list of strings."""
    raw = entry["fields"].get("topics", "")
    try:
        value = json.loads(raw)
    except (json.JSONDecodeError, TypeError):
        return []
    return [str(item) for item in value] if isinstance(value, list) else []


def entry_year(entry) -> str:
    """Year bucket of an entry ('undated' when no usable date)."""
    date = entry["fields"].get("date", "")
    match = re.match(r"^(\d{4})", date)
    return match.group(1) if match else "undated"


def primary_topic(entry) -> str:
    """First tag of an entry: the canonical bucket for page layout."""
    topics = parse_topics(entry)
    return topics[0] if topics else "Uncategorized"


def sort_key(entry):
    date = entry["fields"].get("date", "")
    if date == "undated":
        date = "9999-99-99"
    return (date, entry["id"])


def render_entry(entry) -> str:
    """Render an entry back to the canonical Markdown block."""
    lines = ["### " + entry["id"], "", "> " + entry["quote_en"], ""]
    for key, value in entry["fields"].items():
        lines.append(f"- **{key}**: {value}")
    return "\n".join(lines)


def render_page(title: str, intro: str, entries, grouped: bool) -> str:
    """Render a full page: title, intro quote, then entries (optionally per topic)."""
    parts = [f"# {title}", "", f"> {intro}", ""]
    if grouped:
        groups = {}
        for entry in entries:
            groups.setdefault(primary_topic(entry), []).append(entry)
        for topic in sorted(groups):
            parts.append(f"## {topic}")
            parts.append("")
            for entry in sorted(groups[topic], key=sort_key):
                parts.append(render_entry(entry))
                parts.append("")
                parts.append("---")
                parts.append("")
    else:
        for entry in sorted(entries, key=sort_key):
            parts.append(render_entry(entry))
            parts.append("")
            parts.append("---")
            parts.append("")
    text = "\n".join(parts).rstrip() + "\n"
    return text


def excerpt(text: str, limit: int = EXCERPT_CHARS) -> str:
    """Short preview of a quote, cut on a word boundary."""
    flat = " ".join(text.split())
    if len(flat) <= limit:
        return flat
    cut = flat[:limit]
    space = cut.rfind(" ")
    if space > limit * 0.6:
        cut = cut[:space]
    return cut.rstrip(",;:.- ") + " ..."


def escape_cell(text: str) -> str:
    """Make a string safe for a Markdown table cell."""
    return text.replace("|", "\\|").replace("\n", " ")
