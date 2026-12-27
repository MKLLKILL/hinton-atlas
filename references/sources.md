# 已核验来源（v1：65 条）

> 核对日期：2026-12-28。仅列当前 `quotes.md` 实际引用的来源；每条引文均已与本次抓取的页面正文逐字比对，正文只存于 `quotes.md`（仅统一空白与弯撇号/弯引号；个别由归属语导致的引号内逗号规范化在对应 `note` 注明）。调研底稿中的其余语源尚未逐条核验，核验后再加入本表。

| 来源 | 日期 | 类型 | 分级 | 链接 | 使用条目 |
|---|---|---|---|---|---|
| Theory and Practice Podcast (GV) — *Geoffrey Hinton on the Exploration of Thought* | 2022-04-12 | 播客文字稿 | A | <https://podcast.gv.com/what-is-a-thought/> | Q0001, Q0043–Q0047 |
| CBS News — *"Godfather of artificial intelligence" weighs in on the past and potential of AI*（Brook Silva-Braga 访谈） | 2023-03-25 | 媒体报道中的直接引语 | B | <https://www.cbsnews.com/news/godfather-of-artificial-intelligence-weighs-in-on-the-past-and-potential-of-artificial-intelligence/> | Q0035–Q0036 |
| CNN *Fareed Zakaria GPS* | 2023-09-03 | 电视访谈文字稿 | B | <https://transcripts.cnn.com/show/fzgps/date/2023-09-03/segment/01> | Q0002–Q0003, Q0037 |
| CBS *60 Minutes* — Geoffrey Hinton on the promise, risks of artificial intelligence | 2023-10-08 | 电视访谈文字稿 | B | <https://www.cbsnews.com/news/geoffrey-hinton-ai-dangers-60-minutes-transcript/> | Q0004–Q0007, Q0038–Q0042 |
| Nobel Prize interview with Geoffrey Hinton | 2024-12-06 | 官方访谈文字稿 | A | <https://www.nobelprize.org/prizes/physics/2024/hinton/1925103-interview-transcript/> | Q0008–Q0010, Q0032–Q0034 |
| Geoffrey Hinton – Nobel Prize banquet speech | 2024-12-10 | 官方演讲原文 | A | <https://www.nobelprize.org/prizes/physics/2024/hinton/speech/> | Q0011 |
| Nobel Prize Conversations — Geoffrey Hinton | 2025-05-15 | 官方播客文字稿 | A | <https://www.nobelprize.org/prizes/physics/2024/hinton/podcast/> | Q0016–Q0031 |
| One Decision Podcast — *The AI Threat No One Knows How to Stop* | 2025-07-24 | 官方播客文字稿 | A | <https://onedecision.com/the-ai-threat-no-one-knows-how-to-stop> | Q0012, Q0048–Q0056 |
| Machine Learning: How Did We Get Here? (Stanford Digital Economy Lab) — *Five Decades of Neural Networks with Geoffrey Hinton* | 2026-02-23 | 播客页文字稿（语音识别，逐行标注后还原） | B | <https://share.transistor.fm/s/bdf7111e> | Q0057–Q0060 |
| NBC News — “Godfather of AI” warns Congress has “maybe a year” left to regulate AI | 发言 2026-09-16 / 报道 2026-09-17 | 媒体报道中的直接引语 | B | <https://www.nbcnews.com/politics/congress/godfather-ai-warns-congress-maybe-year-left-regulate-ai-rcna598330> | Q0013–Q0014 |
| The Hinton Lectures 2026 — opening introduction by Geoffrey Hinton（Singju Post 转录） | 2026-11-09（页面发布 2026-11-10） | 第三方讲座文字稿 | B | <https://singjupost.com/paul-christiano-ai-alignment-whats-working-and-whats-not-the-hinton-lectures-2026-transcript/> | Q0015, Q0061–Q0065 |

## 来源质量备注

- **CBS News（2023-03-25 文章）**：文章引用的两段辛顿直接引语在归属语前以引号内逗号收尾（`...," Hinton said`），入库时按句末逗号→句号规范化，并已在对应 `note` 注明。
- **CNN**：页面页首自注 “THIS IS A RUSH TRANSCRIPT. THIS COPY MAY NOT BE IN ITS FINAL FORM AND MAY BE UPDATED.” 引文可能带有速记错误，引用时以 `note` 提示为准。
- **CBS 60 Minutes**：页面注明为 2023-10-08 首播内容的更新版文字稿；`date` 取首播日期。
- **Nobel Prize Conversations（2025-05-15）**：诺奖官网说明该文字稿由语音识别软件生成、经人工转写员审阅，仍可能含错误；引文按页面印出的措辞照录。
- **Transistor / Stanford Digital Economy Lab（2026-02-23）**：节目页文字稿为逐行标注的语音识别稿（存在 `twenty twelve`、`mNIST` 等转写特征）；本库还原为连续发言后逐字核对，引文保留页面印出的措辞。
- **NBC News**：文中称辛顿在周三晚（2026-09-16）闭门简报后对记者发言，页面发布时间为 2026-09-17 15:45 EDT；`date` 取发言日期 2026-09-16。Q0014 的引语中省略号为 NBC 报道原文自带。
- **Singju Post / Hinton Lectures 2026**：活动官网信息显示 2026 年 Hinton Lectures 于 11 月 9–11 日在多伦多举行，辛顿在首晚做开场致辞；Singju Post 为第三方转录，页面发布 2026-11-10。`date` 取开场当晚 2026-11-09。

## 与调研底稿的校正

1. **GV 播客的日期与标题**：底稿写作 2024-01-25《GV “What is a Thought”》；页面 `<title>` 为 *Geoffrey Hinton on the Exploration of Thought*（Theory and Practice Podcast），`datePublished` 为 **2022-04-12**。本库按页面元数据记为 2022-04-12，并在 Q0001 的 `note` 中说明。
2. **NBC 答问的日期**：底稿记为 2026-09-17；NBC 文中明确发言在 “Wednesday evening”，即 **2026-09-16**，报道发布于 09-17。本库 `date` 取发言日 2026-09-16，`note` 写明报道发布日期。
3. **NBC 示例引文的拼接**：底稿示例用省略号把 NBC 报道中的两段引语（“AI has now reached the point where AI is designing better AI,” 与 “That’s called recursive self-improvement. ...”）拼成一条。本库要求单条为单一连续引文，Q0014 只收录第二段完整引文，并在 `note` 中交代前一句。
4. **Hinton Lectures 2026 日期**：底稿记为 2026-11-09，与活动官网公布的 11 月 9–11 日档期一致；Singju Post 页面发布日为 11-10，`note` 已注明。
5. **Transistor 节目标题**：底稿记为 “Five Decades of Neural Networks”；页面标题为 *Machine Learning: How Did We Get Here?*，该期节目标题为 *Five Decades of Neural Networks with Geoffrey Hinton*，制作方为 Stanford Digital Economy Lab，日期 2026-02-23。

> 以上校正只针对已核验并入库的条目；底稿其余链接与日期（如 TVO、Theories of Everything、StarTalk、X 原帖等）尚未取得可靠文字稿，后续扩充时逐条处理。
