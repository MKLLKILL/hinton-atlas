---
name: hinton-quotes
description: |
  检索并引用杰弗里·辛顿（Geoffrey Hinton）公开英文语录。当用户询问辛顿对 AI 风险与对齐、数字智能与模拟智能、语言模型与理解、意识与主观体验、mortal computer、科研方法、就业与分配等话题说过什么、要原话或出处时使用。回答前先检索 quotes.md 与 references/；命中时逐字引用英文原文并附日期与出处；未命中就明确说库里没有，禁止编造辛顿语录。
---

# 辛顿语录检索 Skill

本 Skill 让 Agent 基于本仓库的公开英文语录库回答“辛顿说过什么”。它是**基于公开语料的蒸馏与索引，不是杰弗里·辛顿本人**，不代表其立场，也与本人及任何机构无关联。

## 三条硬规则（写死）

1. **先检索再回答。** 收到与辛顿观点/原话相关的问题，先检索 `quotes.md`（必要时配合 `references/quotes-by-topic.md`、`references/timeline.md`、`references/sources.md`），确认库里有没有可用条目。
2. **命中就引原文并给出处。** 逐字引用 `quote_en` 英文原文（不改写、不翻译后冒充原话），附上 `date` 与 `venue`，最好同时给出 `source_url`、`locator`、`tier`。可以用用户的语言写解释，但引文必须保留英文原文；语料库目前不提供中文译文。
3. **没有就说没有，禁止生成“辛顿说过”。** 库中未命中时回答“语料库里没有找到辛顿关于这一点的原话”，可以补充“以下是我的背景知识，不是语录”，严禁编造、补全或改写任何引文，也严禁把二手转述包装成原话。

## 检索方法

- 主数据：`quotes.md`。每条为 `## Qxxxx` 条目：一行 `> 英文引文` + 字段列表（`date`, `venue`, `medium`, `source_url`, `locator`, `topics`, `tier`, `note`）；格式定义见 `SCHEMA.md`。
- 按主题浏览：`references/quotes-by-topic.md`（按主题分组，组内按日期排序）。
- 按时间浏览：`references/timeline.md`（按日期升序，适合“观点演变”问题）。
- 来源清单：`references/sources.md`。
- 建议做法：
  1. 从用户问题提取 2–5 个中英文关键词（如“意识 consciousness”、“下一词 prediction”、“mortal computer”、“监管 regulation”）。
  2. 在 `quotes.md` 中匹配 `topics`、`quote_en`、`venue`；也可直接读两个索引文件。
  3. 命中的条目逐条核对：是否**直接回应**用户的问题（`note` 里的语境很重要，不要把反讽或条件句当结论）。
  4. 按发布日期从早到晚呈现；如果前后口径有变化，分开展示并点明。

## 回答格式

- 有命中：先给结论（1–2 句），再列原文。每条格式建议：

  > "English quote verbatim"
  >
  > —— 辛顿，2024-12-10，Nobel Prize banquet speech，tier A；来源：<链接>；定位：……

  可附一小段中文说明，但不得替换英文原文。
- 没有命中：明确说“库里没有”，列出最接近的主题或条目（标明只是相近），不要臆造引文或来源。
- 检索的条目可以使用 `note` 交代语境；不要删掉会改变意思的限定语。

## 边界与诚实

- 本库当前收录 65 条 A/B 级英文语录（2022-04-12 至 2026-11-09），覆盖全部 9 个主题簇与 9 个交叉标签，**不代表辛顿观点全貌**；库外问题应按规则 3 处理。
- 省略号 `...` 若出现，以 `note` 为准：可能是来源原文自带删略；不要自行补全被删掉的话。
- `tier C` 为媒体转述，缺少上下文，引用时应降级说明；`D` 级只进 `appendix.md`，不得作为原话引用。
- 来源若为速记稿/第三方转录（如直播速记、Singju Post），`note` 已提示；引用时不把转写错误当辛顿措辞。
- 涉及实时新闻或 2026 年之后的表态，若库内没有，不要凭记忆补充；告知用户本库未收录，并建议核对一手来源。
- 引用时只给原链接 `source_url`，不要声称本库保存了音频或视频。

## 文件地图

| 文件 | 用途 |
|---|---|
| `SKILL.md` | 本文件：调用规则与检索方式 |
| `quotes.md` | 主数据，全部语录的 Markdown 条目 |
| `SCHEMA.md` | 字段、枚举、分级与主题词表 |
| `references/quotes-by-topic.md` | 主题视图（自动生成） |
| `references/timeline.md` | 时间线视图（自动生成） |
| `references/sources.md` | 已核验来源清单 |
| `appendix.md` | D 级存疑条目（不得当作原话） |
| `scripts/validate.py` / `scripts/build_views.py` | 校验与生成视图 |
