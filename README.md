# Hinton Atlas — Geoffrey Hinton Quotes

> Hinton Atlas: a traceable, verifiable, agent-ready corpus of Geoffrey Hinton's public English quotes — with an Agent Skill for retrieval.

**English** | [简体中文](README.zh-CN.md)

This repository is built around **verbatim English quotes**. Every quote can be traced back to a primary transcript, a lecture or paper, or a word-for-word media record, and comes with a date, venue, locator, source tier, and topic tags. The repo also ships [`SKILL.md`](SKILL.md) so that an AI agent searches the corpus before answering "what did Hinton say": if there is a match, it quotes the English text with its source; if not, it says so.

**Current release: v1.55 corpus — 4639 quotes (686 tier A, 3953 tier B; each checked against the source text)**, drawn from 436 verified sources, covering 13 thematic clusters plus 9 cross-cutting tags (22 tags in total) and spanning 1986-10-09 → 2026-12-27. The field spec, validator, topic/timeline views, and Skill rules are all in place.

## Language policy

- **English is the repository's primary language.** Code, comments, script output, documentation, metadata, and quote entries are all in English.
- [`README.zh-CN.md`](README.zh-CN.md) is the Simplified Chinese translation of this README and the only localized document.
- The original Chinese research draft is kept unchanged for provenance at [`docs/research-notes.zh-CN.md`](docs/research-notes.zh-CN.md). It is an unchecked working document; `quotes.md` is the canonical corpus.

## Design conventions

- **Markdown-only storage**: every quote lives in a single file, [`quotes.md`](quotes.md), one `## Qxxxx` entry per quote. No audio, video, full transcripts, or screenshots are stored — only original links and locators.
- **English source text only**: `quote_en` is copied verbatim; there is currently no translation field, and `venue` / `locator` / `topics` / `note` are written in English too.
- **Original link for every quote**: `source_url` + `locator` are required so each quote can be traced to a specific place in the source.
- **Text files only in the repo**: material fetched for checking is temporary and never committed.

## Why this exists

- "Hinton quotes" circulating online are often paraphrased, misdated, truncated, or have no traceable source.
- Most existing summaries are second-hand retellings or role-play, without per-quote verification.
- This project does one thing: **fix "what exactly Hinton said, when, and where" as verifiable data**.

## Repository layout

```text
.
├── README.md                # English README (primary)
├── README.zh-CN.md          # Simplified Chinese README
├── LICENSE                  # MITNC-1.1 (MIT + No Capture License)
├── SCHEMA.md                # Fields, tiers, topic vocabulary
├── SKILL.md                 # Agent Skill: retrieval rules and workflow
├── CONTRIBUTING.md          # Contribution guide
├── appendix.md              # Tier D uncertain items (currently empty)
├── quotes.md                # Main data: all quotes, Markdown format
├── references/
│   ├── quotes-by-topic.md   # Topic view (auto-generated)
│   ├── timeline.md          # Timeline view (auto-generated)
│   └── sources.md           # Verified source list and source notes
├── scripts/
│   ├── validate.py          # Validate quotes.md
│   └── build_views.py       # Regenerate the topic and timeline views
└── docs/
    └── research-notes.zh-CN.md  # Original Chinese research draft (unchanged)
```

## What the data looks like

One entry in [`quotes.md`](quotes.md):

```markdown
## Q0001

> I believe in the end, we're going to have computers, where the hardware and the software are not separate. And that's what I call mortal computers.

- **date**: 2022-04-12
- **venue**: Theory and Practice Podcast (GV) — Geoffrey Hinton on the Exploration of Thought
- **medium**: podcast
- **source_url**: https://podcast.gv.com/what-is-a-thought/
- **locator**: Geoff 22:34
- **topics**: ["Mortal Computers", "Digital & Biological Intelligence"]
- **tier**: A
- **note**: On future computers where hardware and software are not separate. ...
```

See [`SCHEMA.md`](SCHEMA.md) for all fields. Key points:

- `quote_en`: one continuous verbatim quote, no paraphrase or stitching, ≤ 60 English words.
- `tier`: `A` primary / `B` authoritative secondary / `C` media paraphrase; `D` goes to `appendix.md` only.
- `topics`: 2–4 controlled English tags from the vocabulary in `SCHEMA.md`.
- `source_url` + `locator`: every quote can be traced to a specific place in its source.

## Quick start

Only the Python 3 standard library is required (3.9+ recommended):

```bash
python3 scripts/validate.py     # structure, fields, enums, word limit, duplicates, statistics
python3 scripts/build_views.py  # regenerate the topic and timeline views from quotes.md
```

Current statistics: 4639 quotes (686 tier A, 3953 tier B), 436 verified sources, 22 topics (13 clusters + 9 cross-cutting tags), 1986-10-09 to 2026-12-27. See [`references/quotes-by-topic.md`](references/quotes-by-topic.md), [`references/timeline.md`](references/timeline.md), and [`references/sources.md`](references/sources.md).

## Use as an Agent Skill

Use this repository directory as a skill directory (or copy `SKILL.md`, `quotes.md`, `SCHEMA.md`, `references/`, `appendix.md` into one). After reading `SKILL.md`, an agent follows three hard rules:

1. Search the corpus before answering.
2. On a hit, quote the English text verbatim, with its date and source.
3. If the corpus has no match, say so; never invent "Hinton said ...".

`SKILL.md` uses the common `name` + `description` YAML frontmatter, so it works with Agent Skill loaders that read `SKILL.md`.

## Progress and roadmap

- [x] Repository skeleton, SCHEMA, MITNC license, validation/view scripts, `SKILL.md`
- [x] v1 corpus: 65 tier A/B English quotes across all 9 initial clusters, 2022-04-12 to 2026-11-09
- [x] English as the primary repository language, with a Simplified Chinese README
- [x] v1.2 expansion: 134 quotes from 14 sources; added `Learning Algorithms`, `AI History`, `AI Benefits`, and `Human Nature & Society`; added two arXiv papers (2015, 2022) as primary sources
- [x] v1.3 expansion: 215 quotes from 17 sources; added the 2024 Nobel lecture, the 2024 AI for Good keynote interview and the 2025 TVO Today interview, plus body-text quotes from the 2015 and 2022 arXiv papers
- [x] v1.4 expansion: 236 quotes from 25 sources; added abstract quotes from eight classic Hinton papers (1986–2021), extending the corpus back to 1986
- [x] v1.5 expansion: 265 quotes from 26 sources; added the 2025 Theories of Everything interview
- [x] v1.6 expansion: 348 quotes from 31 sources; added the 2019 Turing Award lecture, 2023 PBS NewsHour and CNN Amanpour interviews, the 2026 Canadian Senate testimony, and the 2026 Maxwell Lecture
- [x] v1.7 expansion: 469 quotes from 36 sources; added CBS Mornings, both Nayeema Raza interviews, The Atlantic interview, and PBS Firing Line
- [x] v1.8 expansion: 494 quotes from 37 sources; added the Channel 4 News interview (2026-12-18)
- [x] v1.9 expansion: 644 quotes from 43 sources; added six official YouTube talks and lectures (Martin Lecture, IASEAI 2025, Royal Institution, Ewan Lecture, IASEAI 2026, TED)
- [x] v1.10 expansion: 669 quotes from 44 sources; added the Alex Kantrowitz interview (2026-06-04)
- [x] v1.11 expansion: 710 quotes from 55 sources; added abstract quotes from eleven more Hinton papers (1995–2017)
- [x] v1.12 expansion: 770 quotes from 60 sources; added ABC News, two CNN clips, ITV Peston and EU on AI video interviews
- [x] v1.13 expansion: 851 quotes from 67 sources; added text interviews from MIT Technology Review, The Guardian (2023, 2026), BBC News, WIRED, CBC News and CBC Ideas
- [x] v1.14 expansion: 858 quotes from 69 sources; added two 2010 works (ReLU paper, A Practical Guide to Training Restricted Boltzmann Machines)
- [x] v1.15 expansion: 874 quotes from 73 sources; added four more classic papers (Connectionist Learning Procedures, RBMs for Collaborative Filtering, Efficient DBM, Fast Weights)
- [x] v1.16 expansion: 900 quotes from 84 sources; added eleven more papers from Hinton's publication page (2000–2012)
- [x] v1.17 expansion: 1097 quotes from 95 sources; added eleven YouTube interviews and talks (Diary Of A CEO, TU Wien, RCIScience, U Manitoba, Hook Global, StarTalk Plus, NDTV, CNN-News18, Future of Life, LBC, ALDE)
- [x] v1.18 expansion: 1190 quotes from 99 sources; added four YouTube lectures and interviews (Oxford Romanes Lecture 2024, Valence 2024, City of Hobart 2026, WQLN PBS / Jefferson 2026)
- [x] v1.19 expansion: 1305 quotes from 104 sources; added five YouTube sources (Google Tech Talk 2007, Google I/O 2019, The Weekly Show 2025, StarTalk 2026, Financial Express 2026)
- [x] v1.20 expansion: 1441 quotes from 118 sources; added fourteen text sources (New Yorker, TIME, MIT Sloan, CBC, CP24, U of T News, CNN, IEEE Spectrum, Fortune, and Hinton's archived X posts)
- [x] v1.21 expansion: 1464 quotes from 119 sources; added the GITEX AI Europe 2025 on-stage conversation with Geoffrey Hinton
- [x] v1.22 expansion: 1471 quotes from 120 sources; added the University of Toronto 'Meet a Nobel laureate' conversation (2025-04-21)
- [x] v1.23 expansion: 1537 quotes from 123 sources; added three YouTube sources (The Robot Brains Podcast 2023, VinFuture Prize 2024, King's Entrepreneurship Lab 2026)
- [x] v1.24 expansion: 1551 quotes from 124 sources; added an LBC interview (2026-01-28)
- [x] v1.25 expansion: 1569 quotes from 125 sources; added the 2010 Google Tech Talk 'Recent Developments in Deep Learning'
- [x] v1.26 expansion: 1638 quotes from 143 sources; added eighteen more Hinton co-authored papers (1990–2026), including Adaptive Mixtures of Experts, Deep Learning (Nature 2015), SimCLR, Mixture-of-Experts, Matrix Capsules, Stacked Capsule Autoencoders, Backpropagation and the Brain, and the 2025 Reviews of Modern Physics Nobel Lecture
- [x] v1.27 expansion: 1772 quotes from 156 sources; added thirteen English text sources (NYT, The Daily, NPR, WBUR On Point, Reuters, WIRED Plaintext, Global News, Business Insider, AFP, BBC, The Guardian and Hinton's TIME guest essay)
- [x] v1.28 expansion: 1855 quotes from 160 sources; added the University of Toronto conversation with Fei-Fei Li (2023), FT Live panel (2025), MIT Judith Richter Lecture (2026) and WBUR/NPR Here & Now (2026)
- [x] v1.29 expansion: 1896 quotes from 162 sources; added the 2017 New York Times interview with Hinton and the 2025 Katie Couric interview
- [x] v1.30 expansion: 1921 quotes from 163 sources; added the METR Q&A with Geoffrey Hinton (2024-06-27)
- [x] v1.31 expansion: 1946 quotes from 164 sources; added Bernie Sanders' live conversation with Geoffrey Hinton (2025-11-19)
- [x] v1.32 expansion: 2014 quotes from 168 sources; added BBVA Foundation acceptance speech (2017), The Robot Brains Podcast S2 (2022), CBC News (2026) and euronews (2026)
- [x] v1.33 expansion: 2127 quotes from 174 sources; added Hinton's 2014 MIT colloquium talk, 2019 CACM Q&A, 2021 IIT Bombay convocation address, 2023 Cambridge and MIT lectures, and a 2026 Scientific American interview
- [x] v1.34 expansion: 2172 quotes from 176 sources; added Hinton's 2019 Royal Society of Edinburgh President's Lecture and his Radical Talks conversation with Jeff Dean at NeurIPS 2025
- [x] v1.35 expansion: 2320 quotes from 187 sources; added a 2017 Fields Institute lecture and ten text sources spanning 2023–2026 (Toronto Life, The Logic, The Globe and Mail, The Naked Scientists, The Independent, CIFAR, CNN State of the Union, BetaKit, The Telegraph)
- [x] v1.36 expansion: 2398 quotes from 191 sources; added a 2024 Bloomberg Wall Street Week segment, two 2026 BBC Newsnight interviews and a 2026 CBC Hanomansing Tonight interview
- [x] v1.37 expansion: 2454 quotes from 194 sources; added SpeechLib transcripts of Hinton's AAAI-20 capsule-talk, his 2022 CMU Dickson Prize lecture on fast weights, and his 2022 MoroccoAI talk on Forward-Forward learning
- [x] v1.38 expansion: 2514 quotes from 197 sources; added SpeechLib transcripts of Hinton's 2013 UBC distinguished lecture, 2016 Stanford back-propagation lecture, and 2020 SIGIR keynote
- [x] v1.39 expansion: 2627 quotes from 211 sources; added fourteen pre-2023 text sources (2016–2019) from Fortune, U of T News, CBC, The Globe and Mail, The New York Times, MIT Technology Review, WIRED, BBC News and Global News/AP
- [x] v1.40 expansion: 2708 quotes from 236 sources; added 25 more Hinton co-authored papers (1987–2022) quoted from author-hosted PDF abstracts
- [x] v1.41 expansion: 2932 quotes from 246 sources; added ten official YouTube uploads (2022–2026): Stanford CS25 GLOM lecture, King's College Cambridge, University of Toronto conversations and Nobel press conference, Valence, The Globe and Mail, On with Kara Swisher, CIC Graham Lecture, Sana AI Summit and Existential Risk Observatory
- [x] v1.42 expansion: 3044 quotes from 278 sources; added 32 more Hinton co-authored papers (1998–2022) quoted from author-hosted PDF abstracts
- [x] v1.43 expansion: 3168 quotes from 292 sources; added 14 text sources (2023–2026) including a 2026 arXiv paper abstract, Variety Q&A, Computerworld Q&A and international/campus reports
- [x] v1.44 expansion: 3277 quotes from 302 sources; added 10 international and trade-press text sources (2023–2026) from Japan, China/Hong Kong, India, Australia, New Zealand and Ireland coverage
- [x] v1.45 expansion: 3362 quotes from 319 sources; added 10 formal/first-party sources (2018–2026): archived X posts, U of T reports on Hinton talks and Nobel events, a TIME Ideas piece and an MIT lecture abstract
- [x] v1.46 expansion: 3541 quotes from 327 sources; added 8 English-captioned YouTube sources (2025–2026): Atlantic Re:think, Bloomberg Wall Street Week, King’s Entrepreneurship Lab, Nayeema Raza, CNN UN coverage, Starmus VIII, Channel 4 News and ALDE Dublin
- [x] v1.47 expansion: 3741 quotes from 336 sources; added 9 pre-2023 English-captioned YouTube talks and interviews (2010–2019): JHU CLSP, IPAM, Cambridge symposium, TVO, CIFAR dinner talk, BBVA, U of T News, RE•WORK and Toronto Global Forum
- [x] v1.48 expansion: 3825 quotes from 359 sources; added 23 more Hinton co-authored papers, preprints and prefaces (1990–2026), including the International AI Safety Report 2025/2026 and Managing extreme AI risks amid rapid progress
- [x] v1.49 expansion: 3940 quotes from 369 sources; added 10 podcast/transcript-page and pre-2023 text sources (2015–2026): four CNN transcripts, CTV/CP, Fortune, Maclean’s, MIT Technology Review, the Nobel phone-interview transcript and U of T Magazine
- [x] v1.50 expansion: 4046 quotes from 383 sources; added 14 pre-2023 English-language text interviews and features (2004–2022): Globe and Mail, U of T Magazine, WIRED, Nature, KDnuggets AMA, Toronto Star, Forbes, The Telegraph, Toronto Life, MIT Technology Review, and four U of T News pieces
- [x] v1.51 expansion: 4133 quotes from 397 sources; added 14 regional, campus and specialist text sources (2024–2026) incl. Armenpress, UM Today, Sydney Morning Herald, LBC, Legal Cheek, Forbes Australia, National Post, Defense One, UN News and TechPolicy.Press
- [x] v1.52 expansion: 4349 quotes from 407 sources; added 10 English-captioned YouTube sources (2025–2026) incl. Hinton Lectures 2025 Night 3, Nobel Prize Conversations Madrid, Persuasion, GZERO World, Toronto Tech Week, AI4 2026 panel and a 2026 US House Select Committee hearing as testimony
- [x] v1.53 expansion: 4385 quotes from 418 sources; added 11 archived @geoffreyhinton X/Twitter sources (2019–2026 posts via Wayback profile snapshots, sotwe and TwStalker mirrors, and individual archived posts)
- [x] v1.54 expansion: 4461 quotes from 428 sources; added 10 text sources (2023–2026) incl. CNN Fareed Zakaria GPS transcript, three Collision 2023 reports, CBC/CP, Global News, CTV Nobel-week report, Science Canada, CNBC and the official Nobel Prize Conversations AI transcript
- [x] v1.55 expansion: 4639 quotes from 436 sources; added 8 English-captioned YouTube sources (2023–2026) incl. Schwartz Reisman Institute lecture, MS NOW, The Brand Called You, RNZ 30 with Guyon Espiner, Royal Institution, Common Wealth Canada, UNRISD 2026 and a Starmus 2026 panel
- [ ] Keep expanding beyond 4639 quotes: YouTube interviews, X posts, congressional testimony transcripts, more lectures, and earlier decades
- [ ] Audit X and new interviews monthly; append new quotes with new IDs and version them
- [ ] If Chinese translations are wanted later, add them in a separate field or file, never mixed into the English quote entry

## About the original research draft

The original Chinese research draft is archived unchanged at [`docs/research-notes.zh-CN.md`](docs/research-notes.zh-CN.md). It notes that parts were generated by AI (Doubao), and some of its links, dates, and examples are unverified; **the verified `quotes.md` is authoritative**. Corrections made during verification are listed at the end of [`references/sources.md`](references/sources.md).

## License and copyright

- **Original repository content** (structure, documentation, scripts, metadata) is released under **MITNC-1.1 (MIT + No Capture License)**, see [LICENSE](LICENSE). Note: MITNC is not an OSI-approved open-source license; it is source-available. `NC` stands for No Capture, not "non-commercial". Upstream license: <https://github.com/the-shop/mitnc>.
- **The English quotes** remain the copyright of Geoffrey Hinton and the respective publishers. This project only collects short excerpts with citations, stores no audio, video, or full transcripts, and asserts no copyright over the quotations themselves; users should follow the terms of the original sources.
- This project is not affiliated with Geoffrey Hinton or any institution. `SKILL.md` is a distillation and index of public material and does not represent his views.

## Contributing

Contributions of new quotes, corrections, or script improvements are welcome. Please read [`CONTRIBUTING.md`](CONTRIBUTING.md) and [`SCHEMA.md`](SCHEMA.md) first.
