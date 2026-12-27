# 数据规范（Schema v1）

本文件描述 `quotes.md` 的结构、字段、取值与校验口径。校验脚本为 `scripts/validate.py`。

## 存储形态

- **所有语录只以 Markdown 存放在 `quotes.md`**：一条语录一个 `## Qxxxx` 条目；不存音频、视频、整篇转录或截图，只保留原链接 `source_url` 与定位 `locator`。
- **只收英文原文**：当前不设中文翻译字段；条目内的 `venue` / `locator` / `note` 用英文，`topics` 用英文受控标签。
- 每条语录固定 1 行引用块 + 8 个字段；字段名小写，不允许多余字段。
- `references/quotes-by-topic.md`、`references/timeline.md` 由脚本生成，不手工编辑。

## 条目格式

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

解析规则（`scripts/validate.py`）：

- 条目以行首 `## Q` + 4 位数字开始，`id` 取自标题；从 `Q0001` 起顺序编号，不复用。
- `quote_en` 为该条目下**唯一一行**以 `> ` 开头的引用块，必须单行。
- 其余字段每行一条 `- **field**: value`；`topics` 必须是合法 JSON 字符串数组，如 `["Mortal Computers", "Uncertainty"]`。
- 条目之间用 `---` 分隔（分隔线会被解析器忽略）。

## 字段

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `id` | string | 是 | 取自条目标题，格式 `Q0001` |
| `quote_en` | string | 是 | 英文原文，单一连续引文，逐字照录，不改写、不拼接；≤ 60 个英文词 |
| `date` | string | 是 | 发言/发表日期：`YYYY-MM-DD`、`YYYY-MM`，确实无日期写 `undated` |
| `venue` | string | 是 | 节目、会议、论文、平台或答问场合全称 |
| `medium` | string | 是 | 见下方枚举 |
| `source_url` | string | 是 | 原文链接，优先官方文字稿、视频页或论文页 |
| `locator` | string | 是 | 引文定位：时间戳、小标题、问答位置或段落 |
| `topics` | array[string] | 是 | 2–4 个互不重复的英文主题标签，只能取词表 |
| `tier` | string | 是 | `A` / `B` / `C`；`D` 级不进 `quotes.md` |
| `note` | string | 是 | 语境、删略说明、转写稿注意事项或元数据校正；不得为空 |

### quote_en 的照录规则

1. 只取来源中**连续**的一段话。不同引语不拼接；来源本身用省略号删略的，保留原样并在 `note` 说明。
2. 不改写、不纠正语法、不把口语改成书面语；不加中文翻译。
3. 统一处理只限：空白压成单个空格；弯引号/弯撇号转为 ASCII `'` 或 `"`。其余拼写、大小写、标点保持原样。另：来源在引号内用逗号接归属语（如 `...," he said`）时，入库可把句末逗号规范为句号，并在 `note` 说明。
4. 单条不超过 60 个英文词（按空白切分）；长段拆成多条，共享 `locator`。
5. 同一句话有多个版本时，取最早可核版本为主条；变体写进 `note`，必要时另立条目。

### date 的取法

- 优先取**实际发言或发表当日**。
- 仅有月份的写 `YYYY-MM`；确实无日期写 `undated`，并在 `note` 说明检索过程。
- 媒体报道答问时，`date` 取发言日期，报道发布日期与星期核对写入 `note`。

### medium 枚举

| 值 | 含义 |
|---|---|
| `interview` | 电视、广播、报纸、网站等访谈 |
| `lecture` | 讲座、学术报告、会议开场致辞 |
| `paper` | 论文或预印本 |
| `x` | 本人 X 账号原帖 |
| `testimony` | 听证会证词 |
| `podcast` | 播客单集 |
| `statement` | 面向记者或公众的简短声明、答问 |
| `speech` | 演讲、致辞（如诺奖晚宴演讲） |

> 调研底稿列出的 medium 为 `interview / lecture / paper / X / testimony / podcast`，但其示例使用了 `statement`。v1 将 `statement` 与 `speech` 正式纳入枚举，统一小写。

### tier 分级

| 值 | 口径 | 是否进 quotes.md |
|---|---|---|
| `A` | 一手：官方文字稿、演讲原文、论文原文、本人 X 原帖 | 是 |
| `B` | 权威二手：有完整录音/视频但只有第三方转录；或正规媒体的逐字实录、直接引语报道 | 是 |
| `C` | 媒体转述：只引一句、缺少上下文 | 是（`note` 说明局限） |
| `D` | 存疑：找不到原始出处，或措辞与已知原文对不上 | 否，只进 `appendix.md` |

### topics 词表

调研底稿的主题标签为中文；为保持语录条目全英文，v1 改为英文标签，对应关系如下。

主题簇（9 个）：

| 标签 | 中文对应 |
|---|---|
| `AI Risk & Alignment` | 风险与对齐 |
| `Digital & Biological Intelligence` | 数字智能与模拟智能 |
| `Language Models & Understanding` | 语言模型与理解 |
| `Consciousness & Experience` | 意识与主观体验 |
| `Memory` | 记忆 |
| `Distillation` | 蒸馏 |
| `Mortal Computers` | mortal computer |
| `Education & Research Method` | 教育与科研方法 |
| `Jobs & Distribution` | 就业与分配 |

交叉标签（9 个）：

| 标签 | 中文对应 |
|---|---|
| `Recursive Self-Improvement` | 递归自我改进 |
| `Control Problem` | 生存/控制难题 |
| `Governance & Regulation` | 监管与治理 |
| `Uncertainty` | 明确表达“不知道/无法保证” |
| `Timelines` | 时间表预测 |
| `Analogy` | 类比与比喻 |
| `Research Career` | 科研经历 |
| `Independent Thinking` | 独立思考 |
| `Evolving Views` | 观点演变 |

## 目录约定

- `quotes.md`：主数据（唯一语录存储文件）。
- `references/quotes-by-topic.md`、`references/timeline.md`：由 `scripts/build_views.py` 自动生成。
- `references/sources.md`：已核验来源清单与说明（手工维护）。
- `appendix.md`：D 级存疑条目。

## 校验与生成

```bash
python3 scripts/validate.py     # 结构、字段、枚举、词数、去重、统计
python3 scripts/build_views.py  # 重新生成主题与时间线视图
```

校验通过后才能提交。字段或词表变更属于 Schema 版本变更，需要同步更新：`SCHEMA.md`、`scripts/validate.py`（`TOPICS`/`MEDIA` 常量）、`SKILL.md`、`CONTRIBUTING.md` 与本文件末尾记录。

## 版本记录

- **v1（2026-12-28）**：初版。按维护者要求：语录全部以 Markdown 存于 `quotes.md`；只收英文原文，不设中文翻译字段；不存音视频，只留原链接；`medium` 增加 `statement`、`speech`；确定 9 个主题簇 + 8 个交叉标签；`quotes.md` 不收 D 级。
- **v1.1（2026-12-28）**：新增交叉标签 `Governance & Regulation`（共 9 个交叉标签）；允许将引号内接归属语的句末逗号规范为句号并在 `note` 说明；语料由 15 条扩充至 65 条，9 个主题簇全部有用例。
