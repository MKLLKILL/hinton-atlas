# Hinton Atlas（辛顿语录 · Geoffrey Hinton Quotes）

[![validate](https://github.com/MKLLKILL/hinton-atlas/actions/workflows/validate.yml/badge.svg)](https://github.com/MKLLKILL/hinton-atlas/actions/workflows/validate.yml)

> Hinton Atlas：可溯源、可校验、可给 Agent 用的杰弗里·辛顿公开英文语录库与检索 Skill。

[English](README.md) | **简体中文**

> 本仓库以英语为主语言：所有文档、脚本与语录元数据均使用英文；本文件仅为 README 的简体中文副语言版本。

这是一个以**英文原文**为核心的辛顿语录整理项目：每条语录都能回溯到一手文字稿、演讲/论文原文，或权威媒体的逐字实录，并带有日期、场合、定位、分级和主题标签。仓库同时提供 [`SKILL.md`](SKILL.md)，让 AI Agent 在回答“辛顿说过什么”之前先检索语料，命中就引原文与出处，没命中就明说没有。

**当前版本：v1.62 语料（4997 条，A 级 960、B 级 4037，已逐条与来源正文核对）**，来自 498 个已核验来源，覆盖 13 个主题簇 + 9 个交叉标签（共 22 个标签），时间跨度 1986-10-09 → 2026-12-27；字段规范、校验脚本、主题/时间线视图和 Skill 调用规则均已跑通。

## 语言约定

- **英语是仓库主语言**：代码、注释、脚本输出、文档、元数据与语录条目均为英文。
- [`README.zh-CN.md`](README.zh-CN.md) 是本 README 的简体中文副语言版本，也是仓库唯一的中文本地化文档。
- 仓库只保留已核验语料：`quotes/` 下的页面是唯一权威版本，未核验的调研底稿不入库；核对依据记录在每条的 `note` 与 [`references/sources.md`](references/sources.md) 中。

## 设计约定

- **Markdown 存储，一条语录只有一个归属页面**：每条语录只存在于 [`quotes/`](quotes/) 下的一个页面——按年分页，超过 300 条的年份再按主主题拆分；不存音频、视频、整篇转录或截图，只保留原链接与定位。
- **只收英文原文**：`quote_en` 逐字照录；目前不设中文翻译字段，条目内的 `venue`/`locator`/`topics`/`note` 也统一用英文。
- **每条必有原链接**：`source_url` + `locator` 必填，能定位到原文具体位置。
- **本地只留仓库文本文件**：核对用的抓取内容只作临时处理，不入库、不留副本。
- **机器可读导出**：[`data/quotes.jsonl`](data/quotes.jsonl) 每行一条语录（字段同上，另加 `year`、`primary_topic`、`page`），Agent 或爬虫一次抓取即可过滤全量语料。
- **索引均为生成物**：[`index/`](index/)、[`data/`](data/) 与 [`llms.txt`](llms.txt) 全部由 `scripts/build_pages.py` 生成；要改的是语录页面，不是索引。

## 为什么做这个

- 网上流传的“辛顿语录”常有改写、错配日期、断章取义，甚至查无出处。
- 已有总结多为二手转述或角色扮演，缺少逐条可核验的原文。
- 本项目只做一件事：**把“辛顿究竟说过什么、什么时候、在哪里说的”固定成可验证的数据**。

## 目录结构

```text
.
├── README.md                # 英文 README（主语言）
├── README.zh-CN.md          # 简体中文 README（本文件）
├── LICENSE                  # MITNC-1.1（MIT + No Capture License）
├── SCHEMA.md                # 字段、分级、主题词表与页面布局约定
├── SKILL.md                 # Agent Skill：调用规则与检索方式
├── CONTRIBUTING.md          # 贡献指南
├── appendix.md              # D 级存疑条目（当前为空）
├── llms.txt                 # 爬虫与 LLM Agent 的入口文件
├── quotes/                  # 语料本体：124 个页面，一条语录只属于一个页面
│   ├── 1986.md              #   按年分页，页内按主主题分组
│   ├── ...
│   └── 2026/                #   超过 300 条的年份：按主题再分
│       └── ai-risk-and-alignment.md
├── index/                   # 自动生成的交叉索引
│   ├── README.md            #   入口页，含检索方法
│   ├── by-topic.md          #   22 个主题标签及计数
│   ├── by-topic/            #   每个标签一页
│   ├── by-year.md           #   每年一行
│   └── by-source.md         #   每个已核验来源一行
├── data/                    # 自动生成的机器可读导出
│   ├── quotes.jsonl         #   每行一条语录
│   ├── sources.jsonl        #   每行一个来源
│   ├── topics.json          #   标签计数、slug 与索引页
│   └── index.json           #   总量与按年/按标签计数
├── references/
│   └── sources.md           # 已核验来源清单与来源备注（手工维护）
├── scripts/
│   ├── corpus_lib.py        # 共用解析器与词表
│   ├── validate.py          # 校验页面、字段与跨文件一致性
│   └── build_pages.py       # 规范化页面并重建 index/ 与 data/
```

## 怎么查一条语录

仓库是按“可被检索”来设计的：浏览器里人工翻、本地 `grep`/`jq`，或爬虫直接抓取都能用。

| 需求 | 去哪里 |
|---|---|
| 按主题浏览 | [`index/by-topic.md`](index/by-topic.md)，再进入单个标签页 |
| 按时间浏览 | [`index/by-year.md`](index/by-year.md)，每行给出对应页面 |
| 看某个来源收了哪些语录 | [`index/by-source.md`](index/by-source.md) |
| 用 GitHub 自带搜索 | `repo:MKLLKILL/hinton-atlas Q0123`，或 `repo:MKLLKILL/hinton-atlas path:quotes "mortal computer"` |
| 本地过滤全量语料 | [`data/quotes.jsonl`](data/quotes.jsonl) 配合 `jq` |
| 直接取某条语录及出处 | `quotes/2022.md#user-content-q0001`，每条语录都有稳定锚点 |

```bash
# 取所有 A 级、带 “AI Risk & Alignment” 标签的语录（JSON 输出）
jq -c 'select(.tier == "A" and (.topics | index("AI Risk & Alignment"))) | {id, date, quote_en}' data/quotes.jsonl

# 主主题为 “Mortal Computers” 的全部语录及其页面链接
jq -r 'select(.primary_topic == "Mortal Computers") | "\(.id) \(.date) \(.page)"' data/quotes.jsonl

# 直接 grep 语录页面
grep -ril "mortal computer" quotes/
```

## 数据长什么样

[`quotes/`](quotes/) 下某个页面（例如 [`quotes/2022.md`](quotes/2022.md)）里，一条语录就是一个 Markdown 条目：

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

字段说明见 [SCHEMA.md](SCHEMA.md)。要点：

- `quote_en`：单一连续引文，逐字照录，不改写、不拼接，不超过 60 个英文词。
- `tier`：`A` 一手 / `B` 权威二手 / `C` 媒体转述；`D` 存疑只进 `appendix.md`。
- `topics`：2–4 个受控英文标签，词表见 SCHEMA。
- `source_url` + `locator`：每条都能回到原文的具体位置。

## 快速开始

只依赖 Python 3 标准库（建议 3.9+）：

```bash
python3 scripts/validate.py     # 校验页面、字段、枚举、词数、去重与跨文件一致性
python3 scripts/build_pages.py  # 规范化页面，并重建 index/ 与 data/
```

当前统计：4997 条（A 级 960、B 级 4037），分布在 125 个页面，498 个已核验来源，22 个主题标签（13 个主题簇 + 9 个交叉标签），1986-10-09 至 2026-12-27。主题分布见 [`index/by-topic.md`](index/by-topic.md)，时间分布见 [`index/by-year.md`](index/by-year.md)，来源清单见 [`references/sources.md`](references/sources.md)。

## 作为 Agent Skill 使用

把本仓库目录作为一个 skill 目录（或复制 `SKILL.md`、`quotes/`、`data/quotes.jsonl`、`index/`、`SCHEMA.md`、`references/sources.md`、`appendix.md` 到 skill 目录）。Agent 读入 `SKILL.md` 后会遵守三条硬规则：

1. 回答前先检索语料；
2. 命中就逐字引用英文原文，并附日期与出处；
3. 库里没有就说没有，禁止生成“辛顿说过……”。

`SKILL.md` 使用通用的 `name` + `description` YAML frontmatter，适用于读取 `SKILL.md` 的 Agent Skill 机制。

## 当前进度与路线图

- [x] 仓库骨架、SCHEMA、MITNC 许可证、校验/视图脚本、`SKILL.md`
- [x] v1 语料：65 条 A/B 级英文语录，覆盖最初 9 个主题簇，2022-04-12 至 2026-11-09
- [x] 仓库文档改为英语主语言，并新增简体中文 README
- [x] v1.2 扩充：134 条、14 个来源；新增 `Learning Algorithms`、`AI History`、`AI Benefits`、`Human Nature & Society` 主题；新增两篇 arXiv 论文（2015、2022）作为一手来源
- [x] v1.3 扩充：215 条、17 个来源；新增 2024 年诺贝尔演讲、2024 年 AI for Good 主题访谈、2025 年 TVO Today 访谈，以及 2015、2022 两篇 arXiv 论文正文引文
- [x] v1.4 扩充：236 条、25 个来源；新增 8 篇经典辛顿论文（1986–2021）摘要引文，时间跨度上溯至 1986 年
- [x] v1.5 扩充：265 条、26 个来源；新增 2025 年 Theories of Everything 播客访谈
- [x] v1.6 扩充：348 条、31 个来源；新增 2019 年图灵奖演讲、2023 年 PBS NewsHour 与 CNN Amanpour 访谈、2026 年加拿大参议院证词、2026 年 Maxwell 讲座
- [x] v1.7 扩充：469 条、36 个来源；新增 CBS Mornings、两期 Nayeema Raza 访谈、The Atlantic 访谈与 PBS Firing Line
- [x] v1.8 扩充：494 条、37 个来源；新增 Channel 4 News 访谈（2026-12-18）
- [x] v1.9 扩充：644 条、43 个来源；新增六场官方 YouTube 演讲/讲座（Martin Lecture、IASEAI 2025、Royal Institution、Ewan Lecture、IASEAI 2026、TED）
- [x] v1.10 扩充：669 条、44 个来源；新增 Alex Kantrowitz 访谈（2026-06-04）
- [x] v1.11 扩充：710 条、55 个来源；新增 11 篇辛顿论文（1995–2017）摘要引文
- [x] v1.12 扩充：770 条、60 个来源；新增 ABC News、CNN（两段）、ITV Peston 与 EU on AI 视频访谈
- [x] v1.13 扩充：851 条、67 个来源；新增 MIT Technology Review、The Guardian（2023、2026）、BBC News、WIRED、CBC News 与 CBC Ideas 文字访谈
- [x] v1.14 扩充：858 条、69 个来源；新增两篇 2010 年作品（ReLU 论文、RBM 训练实用指南）
- [x] v1.15 扩充：874 条、73 个来源；新增四篇经典论文（Connectionist Learning Procedures、Netflix RBMs、高效 DBM 学习、Fast Weights）
- [x] v1.16 扩充：900 条、84 个来源；新增 11 篇论文（2000–2012，取自辛顿论文主页）
- [x] v1.17 扩充：1097 条、95 个来源；新增 11 个 YouTube 访谈与演讲（Diary Of A CEO、TU Wien、RCIScience、U Manitoba、Hook Global、StarTalk Plus、NDTV、CNN-News18、Future of Life、LBC、ALDE）
- [x] v1.18 扩充：1190 条、99 个来源；新增 4 个 YouTube 讲座与访谈（牛津 Romanes 讲座 2024、Valence 2024、City of Hobart 2026、WQLN PBS / Jefferson 2026）
- [x] v1.19 扩充：1305 条、104 个来源；新增 5 个 YouTube 来源（Google Tech Talk 2007、Google I/O 2019、The Weekly Show 2025、StarTalk 2026、Financial Express 2026）
- [x] v1.20 扩充：1441 条、118 个来源；新增 14 个英文文字来源（New Yorker、TIME、MIT Sloan、CBC、CP24、多伦多大学新闻网、CNN、IEEE Spectrum、Fortune 以及辛顿 X 帖文存档）
- [x] v1.21 扩充：1464 条、119 个来源；新增 2025 年 GITEX AI Europe 与辛顿的台上对话
- [x] v1.22 扩充：1471 条、120 个来源；新增多伦多大学 2025-04-21「Meet a Nobel laureate」对话
- [x] v1.23 扩充：1537 条、123 个来源；新增 3 个 YouTube 来源（The Robot Brains 播客 2023、VinFuture Prize 2024、King's Entrepreneurship Lab 2026）
- [x] v1.24 扩充：1551 条、124 个来源；新增 LBC 2026-01-28 访谈
- [x] v1.25 扩充：1569 条、125 个来源；新增 2010 年 Google Tech Talk「Recent Developments in Deep Learning」
- [x] v1.26 扩充：1638 条、143 个来源；新增 18 篇辛顿合著论文（1990–2026），包括 Adaptive Mixtures of Experts、Nature 2015 综述《Deep Learning》、SimCLR、Sparse MoE、Matrix Capsules、Stacked Capsule Autoencoders、Backpropagation and the Brain 以及 2025 年 Reviews of Modern Physics 诺奖讲座
- [x] v1.27 扩充：1772 条、156 个来源；新增 13 个英文文字来源（NYT、The Daily、NPR、WBUR On Point、Reuters、WIRED Plaintext、Global News、Business Insider、AFP、BBC、The Guardian 以及辛顿发表于 TIME 的客座文章）
- [x] v1.28 扩充：1855 条、160 个来源；新增多伦多大学与李飞飞对谈（2023）、FT Live 圆桌（2025）、MIT Judith Richter 讲座（2026）与 WBUR/NPR Here & Now（2026）
- [x] v1.29 扩充：1896 条、162 个来源；新增 2017 年《纽约时报》对辛顿的访谈以及 2025 年 Katie Couric 访谈
- [x] v1.30 扩充：1921 条、163 个来源；新增 METR 与辛顿的问答（2024-06-27）
- [x] v1.31 扩充：1946 条、164 个来源；新增 Bernie Sanders 与辛顿的现场对话（2025-11-19）
- [x] v1.32 扩充：2014 条、168 个来源；新增 BBVA 基金会领奖演讲（2017）、The Robot Brains 第二季（2022）、CBC News（2026）与 euronews（2026）
- [x] v1.33 扩充：2127 条、174 个来源；新增 2014 年 MIT 报告、2019 年 CACM 问答、2021 年 IIT Bombay 毕业典礼演讲、2023 年剑桥与 MIT 讲座，以及 2026 年 Scientific American 访谈
- [x] v1.34 扩充：2172 条、176 个来源；新增 2019 年爱丁堡皇家学会会长讲座，以及 2025 年 NeurIPS 上与 Jeff Dean 的 Radical Talks 对话
- [x] v1.35 扩充：2320 条、187 个来源；新增 2017 年 Fields 研究所讲座及 2023–2026 年十个文字来源（Toronto Life、The Logic、环球邮报、The Naked Scientists、独立报、CIFAR、CNN State of the Union、BetaKit、每日电讯报）
- [x] v1.36 扩充：2398 条、191 个来源；新增 2024 年 Bloomberg Wall Street Week 访谈、2026 年两段 BBC Newsnight 采访与 2026 年 CBC Hanomansing Tonight 采访
- [x] v1.37 扩充：2454 条、194 个来源；新增 SpeechLib 转录的 2020 AAAI 胶囊网络讲座、2022 年 CMU Dickson 奖快权重讲座，以及 2022 年 MoroccoAI 前向-前向学习讲座
- [x] v1.38 扩充：2514 条、197 个来源；新增 SpeechLib 转录的 2013 年 UBC 杰出讲座、2016 年斯坦福反向传播讲座与 2020 年 SIGIR 主题演讲
- [x] v1.39 扩充：2627 条、211 个来源；新增 2016–2019 年十四个早期文字来源，来自 Fortune、多伦多大学新闻网、CBC、环球邮报、纽约时报、MIT 科技评论、WIRED、BBC 与 Global News/美联社
- [x] v1.40 扩充：2708 条、236 个来源；新增 25 篇辛顿合著论文（1987–2022）的作者托管 PDF 摘要引文
- [x] v1.41 扩充：2932 条、246 个来源；新增 2022–2026 年十个官方 YouTube 来源：斯坦福 CS25 GLOM 讲座、剑桥国王学院、多伦多大学对谈与诺贝尔新闻发布会、Valence、环球邮报、Kara Swisher 播客、CIC Graham 讲座、Sana AI Summit 与 Existential Risk Observatory
- [x] v1.42 扩充：3044 条、278 个来源；新增 32 篇辛顿合著论文（1998–2022）的作者托管 PDF 摘要引文
- [x] v1.43 扩充：3168 条、292 个来源；新增 14 个文字/论文来源（2023–2026），含 2026 年 arXiv 论文摘要、Variety 问答、Computerworld 问答及国际/校园报道
- [x] v1.44 扩充：3277 条、302 个来源；新增 10 个国际与行业媒体文字来源（2023–2026），涵盖日本、中国/香港、印度、澳大利亚、新西兰及爱尔兰报道
- [x] v1.45 扩充：3362 条、319 个来源；新增 10 个正式/第一手来源（2018–2026）：归档 X 帖文、多伦多大学关于辛顿讲座与诺奖活动的报道、TIME 观点文章及 MIT 讲座摘要
- [x] v1.46 扩充：3541 条、327 个来源；新增 8 个带英文字幕的 YouTube 来源（2025–2026）：Atlantic Re:think、彭博 Wall Street Week、国王学院创业实验室、Nayeema Raza、CNN 联合国报道、Starmus VIII、第四频道新闻与 ALDE 都柏林论坛
- [x] v1.47 扩充：3741 条、336 个来源；新增 9 个 2023 年前带英文字幕的 YouTube 讲座与访谈（2010–2019）：约翰霍普金斯 CLSP、IPAM、剑桥研讨会、TVO、CIFAR 晚宴演讲、BBVA、多伦多大学新闻、RE•WORK 与多伦多全球论坛
- [x] v1.48 扩充：3825 条、359 个来源；新增 23 篇辛顿合作论文、预印本与序言（1990–2026），含 International AI Safety Report 2025/2026 与 Managing extreme AI risks amid rapid progress
- [x] v1.49 扩充：3940 条、369 个来源；新增 10 个播客/电视文字稿及 2023 年前文字来源（2015–2026）：CNN 四档节目文字稿、CTV/加通社、Fortune、Maclean’s、MIT Technology Review、诺贝尔电话采访文字稿与 U of T Magazine
- [x] v1.50 扩充：4046 条、383 个来源；新增 14 个 2023 年前英文文字访谈与特写（2004–2022）：环球邮报、U of T Magazine、WIRED、Nature、KDnuggets AMA、多伦多星报、Forbes、每日电讯报、Toronto Life、MIT Technology Review 及 4 篇 U of T News 报道
- [x] v1.51 扩充：4133 条、397 个来源；新增 14 个区域、校园与专业媒体文字来源（2024–2026），含 Armenpress、UM Today、悉尼先驱晨报、LBC、Legal Cheek、Forbes Australia、National Post、Defense One、UN News 与 TechPolicy.Press
- [x] v1.52 扩充：4349 条、407 个来源；新增 10 个带英文字幕的 YouTube 来源（2025–2026），含 Hinton Lectures 2025 第三夜、诺贝尔马德里对谈、Persuasion、GZERO World、多伦多科技周、AI4 2026 小组及 2026 年美国众议院中共问题特设委员会听证（testimony）
- [x] v1.53 扩充：4385 条、418 个来源；新增 11 个 @geoffreyhinton 的 X/Twitter 归档来源（2019–2026 帖文，经 Wayback 个人时间线快照、sotwe/TwStalker 镜像与单帖归档）
- [x] v1.54 扩充：4461 条、428 个来源；新增 10 个文字来源（2023–2026），含 CNN Fareed Zakaria GPS 文字稿、三篇 Collision 2023 报道、CBC/加通社、Global News、CTV 诺贝尔周报道、Science Canada、CNBC 与诺贝尔官方对谈文字稿
- [x] v1.55 扩充：4639 条、436 个来源；新增 8 个带英文字幕的 YouTube 来源（2023–2026），含 Schwartz Reisman Institute 讲座、MS NOW、The Brand Called You、RNZ《30 with Guyon Espiner》、英国皇家学会（Royal Institution）、Common Wealth Canada、UNRISD 2026 与 Starmus 2026 小组
- [x] v1.56 扩充：4671 条、447 个来源；新增 11 篇取自 arXiv 摘要页的辛顿合作论文，含首份 International AI Safety Report 及其 2025 年首次关键更新
- [x] v1.57 扩充：4803 条、473 个来源；新增 26 篇辛顿经典合作论文（1993-2011）的摘要引文，取自作者自托管 PDF 与 NeurIPS 官方论文集摘要页
- [x] v1.58 扩充：4858 条、474 个来源；新增诺贝尔奖官方访谈实录与 Nobel Prize Conversations 播客的 53 条引文，以及 BBVA 2017 年访谈报道中的 2 条引文
- [x] v1.59 扩充：4943 条、488 个来源；新增 14 个英文文本来源中记录辛顿 2026 年 9 月至 12 月言论的 85 条引文
- [x] v1.60 修正：4940 条、488 个来源；撤回 3 条与语料库既有措辞重复的 2026 年末条目，并在修复合并脚本映射缺陷后重新生成 50 个来源行的引文 ID 列表
- [x] v1.61 扩充：4972 条、494 个来源；新增 6 篇辛顿合作论文（1989-2010），以及 2026 年《第四次去中心化革命》一文的又一段引文
- [x] v1.62 扩充：4997 条、498 个来源；新增 4 篇辛顿合作论文（1993-2003）的摘要引文，取自作者自托管 PDF
- [ ] 继续向 4997 条以上扩充：YouTube 访谈、X 原帖、国会证词实录、更多讲座与更早年代
- [ ] 每月巡检 X 与新访谈，新语录用新 `id` 追加并版本化
- [ ] 如需中文译文，另立独立字段或文件，不混入英文原文条目

## 来源与核验

语料最初整理自一份中文调研底稿，随后逐条与一手来源核对，该底稿不再随仓库保留。**`quotes/` 下的页面是权威版本**：每条的 `note` 记录了核对方式，以及来源与早期底稿不一致之处；核验时做出的校正见 [`references/sources.md`](references/sources.md) 末尾。

## 许可证与版权

- **仓库原创内容**（整理结构、文档、脚本、元数据）采用 **MITNC-1.1（MIT + No Capture License）**，见 [LICENSE](LICENSE)。注意：MITNC 不是 OSI 认可的开源协议，属于 source-available 许可证；`NC` 指 No Capture，不是“非商业”。上游协议：<https://github.com/the-shop/mitnc>。
- **英文语录**的著作权归 Geoffrey Hinton 及各原发布方所有。本项目仅收录短篇引文并附出处，不保存音频、视频或整篇转录，用于评论、研究与检索，不对引文本身主张版权；引用者请自行遵守原出处条款。
- 本项目与 Geoffrey Hinton 本人及任何机构无关联；`SKILL.md` 是基于公开语料的蒸馏与索引，不代表本人立场。

## 参与贡献

欢迎补充语录、修正错误或改进脚本，请先读 [CONTRIBUTING.md](CONTRIBUTING.md) 与 [SCHEMA.md](SCHEMA.md)。
