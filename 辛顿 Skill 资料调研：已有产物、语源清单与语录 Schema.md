# 辛顿 Skill 资料调研：已有产物、语源清单与语录 Schema

结论：目前没有"辛顿全量语录库"型 skill。能直接复用的只有 1 个思维风格 skill 和 2 个角色扮演 skill，英文原始语录散在十几个访谈、演讲和论文里。下面把已有产物、可采集的英文语源、语录字段和建库步骤固定下来，作为后续采集的底稿。语源只收英文原文，译文和非英文原刊不收录。

## 一、已有产物

|名称|形态|覆盖|判断|
|---|---|---|---|
|[mimeo / geoffrey\-hinton](https://ai.okmg.cn/sites/7447.html)|思维风格 skill：SKILL\.md（约 7 KB）\+ references 下 7 个文件（quotes、sources、mental\-models、frameworks、heuristics、principles、anti\-patterns）|20 条带评分来源，12 条英文语录，材料集中在 2023–2025|结构最接近，可以当骨架；语录量太少，没有逐条日期，缺 2026 年表态|
|persona v2\.0（[sickn33](https://skills.pub/en/skills/sickn33-agentic-awesome-skills-geoffrey-hinton)、[amidvoshakul](https://lobehub.com/skills/amidvoshakul-opencode-secops-blueprint-geoffrey-hinton) 两个仓库）|第一人称角色扮演 skill|backprop、t\-SNE、dropout、胶囊网络、意识、诺奖背景，葡语为主|明确声明是"虚构视角练习"，语录只是装饰，不适合当语料|
|[女娲\.skill](https://everythingskill.net/zh/skills/nuwa-skill)（alchaincyf/nuwa\-skill）|通用蒸馏 meta\-skill，六层提取 \+ 六路并行调研 agent|已蒸馏 13–17 人：Karpathy、Ilya、乔布斯、马斯克、芒格、费曼、张一鸣、Paul Graham、特朗普、MrBeast、Naval、塔勒布、张雪峰|名单里没有辛顿；产出是认知框架不是语料库，方法论可以直接借用|
|[aivigilia "Geoffrey Hinton — on the record"](https://aivigilia.com/warnings/geoffrey-hinton)|英文语录登记表，15 条|每条带日期、场合、原文、来源链接、编辑注|最接近"可溯源语录"的形态，字段可以照抄；只覆盖风险议题|
|[LessWrong / baserates 2023 语录汇编](https://baserates.org/posts/bLvc7XkSSnoqSukgy/a-brief-collection-of-hinton-s-recent-comments-on-agi-risk)|英文二手摘录|2023 年 CNN、CBS 等|无逐条日期，只当引索|
|[Quote Investigator](https://quoteinvestigator.com/2026/04/08/immortality-us/)|单句溯源|"immortality but not for us" 的原始措辞和流传变体|去重和辨伪的范例|

## 二、英文语源清单

### 本人与官方

|资料|日期|链接|备注|
|---|---|---|---|
|诺奖演讲 Boltzmann Machines|2024\-12\-08|[nobelprize\.org](https://www.nobelprize.org/prizes/physics/2024/hinton/lecture/)|全文和视频|
|诺奖访谈文字稿|2024\-12\-06|[nobelprize\.org](https://www.nobelprize.org/prizes/physics/2024/hinton/1925103-interview-transcript/)|11 个问题，含 AI 风险时间表、给年轻研究者的建议|
|诺奖晚宴演讲|2024\-12\-10|[nobelprize\.org](https://www.nobelprize.org/prizes/physics/2024/hinton/speech/)|"we have no idea whether we can stay in control"|
|诺奖播客 Nobel Prize Conversations|2024\-12|[nobelprize\.org](https://www.nobelprize.org/prizes/physics/2024/hinton/podcast/)|成长、家庭、学术生涯|
|多伦多大学个人主页|持续|[cs\.toronto\.edu](https://www.cs.toronto.edu/~hinton/)|论文、讲义、书目|
|X 账号|持续|[@geoffreyhinton](https://x.com/geoffreyhinton)|转发和短评，需要逐条截图存档|

### 2026 年新表态

|资料|日期|链接|备注|
|---|---|---|---|
|Hinton Lectures 2026 开场致辞|2026\-11\-09|[singjupost\.com](https://singjupost.com/paul-christiano-ai-alignment-whats-working-and-whats-not-the-hinton-lectures-2026-transcript/)|主持 Paul Christiano 讲座时的开场，说"比我们聪明得多的系统可能很近"|
|美国国会闭门简报后答记者|2026\-09\-17|[nbcnews\.com](https://www.nbcnews.com/politics/congress/godfather-ai-warns-congress-maybe-year-left-regulate-ai-rcna598330)|"maybe a year" 监管窗口；递归自我改进|
|Digital World Conference 日内瓦（视频连线）|2026\-04\-22|[techxplore\.com](https://techxplore.com/news/2026-04-ai-alarm.html)|"maybe 1%" 的 AI 工作用于安全|
|StarTalk（Neil deGrasse Tyson）|2026\-03\-01|英文原片待补|求生本能、意识即燃素、数字智能|

### 长访谈与播客（英文）

|资料|日期|链接|备注|
|---|---|---|---|
|60 Minutes（CBS）|2023\-10\-08|[cbsnews\.com](https://www.cbsnews.com/news/geoffrey-hinton-ai-dangers-60-minutes-transcript/)|离开 Google 后最重要的一期，有文字稿|
|CBS News 专访|2023\-03\-25|[cbsnews\.com](https://www.cbsnews.com/news/godfather-of-artificial-intelligence-weighs-in-on-the-past-and-potential-of-artificial-intelligence/)|公众关注度爆发时的首次长谈|
|Amanpour \& Co|2023\-05\-09|[sdpb\.org](https://watch.sdpb.org/video/godfather-of-ai-warns-of-the-existential-threat-of-ai-lj1i1c/)|"数字智能能瞬间共享知识"那段|
|CNN Fareed Zakaria GPS|2023\-09\-03|[transcripts\.cnn\.com](https://transcripts.cnn.com/show/fzgps/date/2023-09-03/segment/01)|官方文字稿|
|GV "What is a Thought"|2024\-01\-25|[podcast\.gv\.com](https://podcast.gv.com/what-is-a-thought/)|mortal computer、乐高积木的来源|
|TVO Today|2025\-04\-03|[tvo\.org](https://www.tvo.org/transcript/5008888)|有完整文字稿|
|One Decision|2025\-07\-24|[onedecision\.com](https://onedecision.com/the-ai-threat-no-one-knows-how-to-stop)|"最好的决定是认定大脑靠改变连接强度学习，最坏的决定是没早点想安全问题"|
|Theories of Everything|2025\-01\-18|[Spotify](https://open.spotify.com/episode/1WqDay6YTFgnftMPJ2cnlU)|长播客，偏科学和哲学|
|Five Decades of Neural Networks|2026\-02\-23|[transistor\.fm](https://share.transistor.fm/s/bdf7111e)|有逐句文字稿，含 2012 年 AlexNet 拍卖细节|

### 论文与原始文本

|文本|年份|链接|
|---|---|---|
|Learning representations by back\-propagating errors（Nature）|1986|doi:10\.1038/323533a0|
|A fast learning algorithm for deep belief nets（Neural Computation）|2006|doi:10\.1162/neco\.2006\.18\.7\.1527|
|ImageNet Classification with Deep Convolutional Neural Networks（NeurIPS）|2012|NeurIPS 2012 proceedings|
|Improving neural networks by preventing co\-adaptation of feature detectors（dropout）|2012|[arXiv:1207\.0580](https://arxiv.org/abs/1207.0580)|
|Distilling the Knowledge in a Neural Network|2015|[arXiv:1503\.02531](https://arxiv.org/abs/1503.02531)|
|Deep learning（Nature 521:436–444）|2015|[nature\.com](https://www.nature.com/articles/nature14539)|
|Dynamic Routing Between Capsules|2017|[arXiv:1710\.09829](https://arxiv.org/abs/1710.09829)|
|The Forward\-Forward Algorithm|2022|[arXiv:2212\.13345](https://arxiv.org/abs/2212.13345)|

## 三、语录字段（Schema）

|字段|说明|示例|
|---|---|---|
|id|从 Q0001 起顺序编号，不复用|Q0001|
|quote\_en|英文原文，逐字，不改写、不合并句子|AI has now reached the point where AI is designing better AI|
|date|精确到日；只有月份写 YYYY\-MM；确实无日期写 undated 并在 note 说明|2026\-09\-17|
|venue|节目、会议、论文或平台名|U\.S\. Congress briefing|
|medium|interview / lecture / paper / X / testimony / podcast|statement|
|source\_url|原文链接，优先官方文字稿或视频|[https://www\.nbcnews\.com/](https://www.nbcnews.com/)…|
|locator|视频时间戳或段落定位|after the briefing|
|topics|2–4 个主题标签|递归自我改进、AI 风险与监管|
|tier|A 一手 / B 权威二手 / C 媒体转述 / D 存疑|B|
|note|语境、是否被断章取义、与此前口径的差异|省略号为 NBC 报道原文自带|

单条记录示例：

```json
{"id":"Q0001","quote_en":"AI has now reached the point where AI is designing better AI ... That's called recursive self-improvement. ... It is going to get out of control unless we do something. We need to slow down.","date":"2026-09-17","venue":"U.S. Congress briefing remarks","medium":"statement","source_url":"https://www.nbcnews.com/politics/congress/godfather-ai-warns-congress-maybe-year-left-regulate-ai-rcna598330","locator":"after the briefing","topics":["递归自我改进","AI风险与监管"],"tier":"B","note":"省略号为 NBC 报道原文自带"}
```

分级口径：

- A 一手：官方文字稿、演讲原文、论文原文、本人 X 原帖。

- B 权威二手：有完整录音或视频但只有第三方转录，或正规媒体的逐字实录。

- C 媒体转述：只引了一句，没有上下文。

- D 存疑：找不到原始出处、或措辞与已知原文对不上。D 级不进正文，单列附录写明原因。

## 四、建库步骤

1. 拉全文。诺奖、CBS、CNN、TVO、transistor 直接抓文字稿；YouTube 访谈取英文字幕；论文下 PDF。每份存原文、抓取日期和链接。

2. 切语录。标准是能独立成立、含判断或类比、不是客套。单条不超过 60 个英文词，长段拆成多条并共享 locator。

3. 定级。按上面 A–D 口径标注，D 级只进附录。

4. 去重。同一句话有多个版本时，取最早可核版本为主条，其余记为变体，写明差异。

5. 聚类。按 topics 分簇：风险与对齐、数字智能与模拟智能、语言模型与理解、意识与主观体验、记忆、蒸馏、mortal computer、教育与科研方法、就业与分配。再从簇里提炼心智模型、类比库（幼虫和成虫、母亲与婴儿、乐高积木、历史酶、燃素）、反模式和"他明确反对的说法"。

6. 封装。SKILL\.md 里写死三条规则：回答前先检索语料，命中就引英文原文加日期和出处；库里没有就说没有，禁止生成"辛顿说过"；声明这是基于公开语料的蒸馏，不是本人。

7. 增量。每月巡检 X 和新访谈，新语录用新 id 追加，项目版本化。

## 五、关键表态时间线（蒸馏用）

|时间|场合|口径或要点|来源|
|---|---|---|---|
|2023\-03|CBS 专访|认为大模型是很了不起的加速趋势，对公众的强烈反应感到意外|CBS|
|2023\-10|60 Minutes|公开警告风险，说"不确定是否存在能保证人类安全的路径"|CBS|
|2024\-12|诺奖访谈和晚宴演讲|数字智能可以完美复制权重、共享知识；"不知道能否保持控制"；灭绝风险口径 10–20%|诺奖官网、aivigilia|
|2026\-03|StarTalk|只要 Agent 能自设子目标，就会自己推出"生存"这个子目标|StarTalk|
|2026\-06|Alex Kantrowitz 采访|相信 AI 已经有意识，人类要接受智能不只有生物一种|原视频待补|
|2026\-09|国会简报后答记者|监管窗口"maybe a year"；AI 已在设计更好的 AI|NBC|

前两行和最后三行之间的口径变化，是以后做"观点演变"最有价值的部分，需要逐条核对原文再定稿。

## 六、MVP 范围与待定项

第一批做 50–100 条 A 级或 B 级英文语录，覆盖 6 个主题簇，产出 3 个文件：quotes\.jsonl（主数据）、SKILL\.md（调用规则和检索方式）、topics 视图（按主题和时间的索引）。跑通之后再扩到千条级并接定时巡检。

还有两件事待定：库放在云主机还是机械革命旷世 X，最终交付是 Claude Code 风格的 SKILL\.md \+ references，还是放进豆包工作台。

> （注：部分内容由豆包工作 AI 生成）
