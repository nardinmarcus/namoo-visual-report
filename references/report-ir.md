# Report IR

Report IR 是模型与确定性渲染器之间的唯一输入契约。模型负责语义整理；脚本不重新分析文章。

## Top-level fields

```json
{
  "mode": "document|research|meeting|discussion",
  "title": "报告标题",
  "summary": "先给读者的一条核心结论（也支持行内片段数组）",
  "summary_pills": ["可选关键词胶囊", {"text": "+1.68pp", "tone": "good"}],
  "description": "可选副标题：内容范围与用途",
  "lang": "zh-CN",
  "theme": "editorial|brief|contrast|ddmc",
  "eyebrow": "可选栏目标签；省略时按模式与 lang 自动生成",
  "meta": {"日期": "可选", "读者": "可选"},
  "footer": "可选页脚；省略时为“标题 · meta 各项”",
  "blocks": [],
  "sources": [{"title": "来源名称", "url": "https://example.com/optional"}],
  "limitations": ["未知、未验证和范围限制；没有则留空数组"]
}
```

`title`、`summary` 和非空 `blocks` 必填。`sources`、`limitations` 必须是数组；两者均不单独成章、不进目录，而是合并在页脚上方的同一段落内以灰色小字展示（两项均存在时以分号分隔、不换行；某项为空时省略该部分，两项均为空时不渲染该区域）。图片路径相对于 JSON 所在目录，也可使用绝对路径。所有文本按纯文本转义，不支持在字段中注入 HTML。

`description` 省略时标题下不显示副标题，不要为了填充而写。`lang` 决定渲染器自带文案与默认栏目标签的语言：`zh*` 输出中文（如“文档报告 / 研究简报 / 会议纪要 / 讨论复盘 / 核心结论 / 关键发现 / 来源 / 局限与说明”），其他值输出英文；报告正文不会被翻译。整篇报告须保持单语一致——中文报告设 `zh-CN` 且 `eyebrow`、`meta` 键名与标题使用中文；英文报告设 `en` 且全程使用英文，避免中英混杂。

目录规则：存在两个及以上 `heading` 时，目录只列章节标题；否则列出所有带标题的 block。长报告应使用 `heading` 划分章节，让目录保持可扫读。只要出现 `heading`，它渲染为带分隔线的章标题，其后各 block 的 `title` 自动降一级，不要再用 block 标题充当章节。

## Block vocabulary

每个 block 是一个对象，`type` 必填，`title` 和 `caption` 按组件可选。

| type | 必需字段 | 用途与约束 |
|---|---|---|
| `heading` | `title`；可选 `collapsed` | 独立章节标题。`collapsed: true` 把该章到下一个 `heading` 之前的内容默认折叠，只用于附录、完整明细表等参考材料；结论、指标、决定、行动项不放进折叠章 |
| `prose` | `text` | 纯文本；空行或字符串数组分段 |
| `key_findings` | `items[]` | 3–5 条具体发现，不写章节主题；每条支持字符串或行内片段数组 |
| `pills` | `items[]` | 一组关键词或关键数字胶囊；每项为字符串或 `{text,tone?}` |
| `metrics` | `items[{label,value,note?,tone?,pill?}]` | 有来源的少量关键数字；可选 `tone` 底色与 `pill` 变化/状态胶囊 |
| `callout` | `text`；`kind=note/good/warn/bad` | 重点、建议、风险（纯柔和色块，无单边粗边框）；可选 `label` |
| `list` | `items[]` | 普通列表；每条支持字符串或行内片段数组 |
| `table` | `columns[]`、`rows[][]`；可选 `highlight[]`、`total_rows[]` | 每行单元格数必须等于列数；`highlight` 列加粗作为重点列；`total_rows` 用从 1 开始的行号标出小计/合计行（整行加粗并加底色），不要逐格写 `strong` |
| `comparison` | 同 table | 方案或维度对比；同组维度，同一抽象层级 |
| `diverging_bars` | `items[{label,value}]`；`good_when=up/down`；可选 `unit` | 同比/环比等带正负的变化，向右为正、向左为负，颜色直接标出向好/向差；成本、VOC 等指标用 `good_when: "down"` |
| `grouped_bars` | `groups[{label}]`、`series[{name,values[]}]` | 多个大区/区域在同一组指标上的横向对比，1–12 组、1–4 序列，非负值 |
| `donut` | `items[{label,value}]` | 2–6 个部分的占比，中心显示合计 |
| `sparkline`（单元格） | 表格单元格 `{"sparkline": [..]}` | 宽表行内趋势，可带 `tone` |
| `cards` / `decisions` | `items[{title,text,status?,pills?}]` | 同级方案或决定；状态使用真实来源；可选 `pills` 关键词/数字胶囊。`status` 用 `accepted/done/proposed/open/rejected/blocked` 或其常见中文说法（已确认、已完成、提案、进行中、已否决、受阻等）才有语义色；跨语言状态词会自动对齐到报告 `lang`，其他写法原样显示为中性色 |
| `actions` | `items[{action,owner?,due?,status?}]` | 缺失 owner/due 显示“未明确”，不得补造；状态自动以胶囊展示；手机端每条行动项排成一张卡片 |
| `open_questions` | `items[]` | 未决问题，不伪装成决定 |
| `timeline` | `items[{date,title,text?}]` | 有日期或阶段顺序的事件 |
| `steps` / `flow` | `items[{title,text?}]` | 顺序步骤或流程 |
| `quote` | `text`；可选 `attribution` | 原文观点或讨论共识，不能伪造引语 |
| `image` | `src`、`alt`；可选 `caption` | 保留视觉图片；资源由 asset mode 处理 |
| `bar_chart` | `items[{label,value}]` | 1–24 个非负数值；柱长严格等比；默认按数值降序，`"order": "input"` 保持输入顺序 |

表格中除首列外，整列都是数字（可带正负号、千分位、`%`/`pp`/`万` 等单位）的列自动右对齐；同一列的数字保持同一种写法即可生效。
| `line_chart` | `labels[]`、`series[{name,values[]}]` | 1–4 条序列；每条 1–60 点且与 labels 等长 |

## 单元格标记与胶囊（Pill）

表格、`comparison`、`actions` 的单元格可以是字符串，也可以是对象：

```json
{"text": "+24.3%", "tone": "good", "pill": true}
{"pill": "核心仓"}
{"text": "−4.83%", "tone": "bad"}
{"text": "0.0%", "tone": "medium"}
{"text": "217899", "strong": true}
{"runs": ["3 公里重叠 ", {"pill": "81 家", "tone": "bad"}]}
{"sparkline": [50.3, 42.9, 55.2, 58.4], "tone": "good"}
```

`tone` 表示"结果向好/中等/向差"，而不是数值正负：在 `ddmc` 主题下分别渲染为青色、爱马仕橙、朱砂红柔和底色并加粗（无单边粗边框）；其他主题使用各自语义色。只给真正承载结论的差异着色，一行通常 1–2 个单元格；`strong` 用于需要强调但不做好坏判断的数字。`metrics` 的每一项也接受 `tone` 与 `pill`。

胶囊（`pill`）可用于突出短关键词、关键数字、同比/环比或状态词：

- **独立/附属胶囊组**：顶层 `summary_pills`、`pills` block、`cards[].pills`、`metrics[].pill`，每项支持纯字符串或 `{"text": "...", "tone": "good|medium|bad"}`。
- **行内强调与胶囊**：`summary`、`prose`、`key_findings`、`list`、`callout`、`cards[].text` 及单元格 `runs` 除纯字符串外，也接受片段数组，支持三种轻重层次（需克制，每段合计不超过 1–3 处）：
  - 加粗：`{"text": "费用侧", "strong": true}`
  - 改色强调：`{"text": "全周期口径", "accent": true}` 或 `{"text": "唯一恶化项", "tone": "bad", "strong": true}`（只改字色，无底色块）
  - 行内胶囊：`{"pill": "+1.68pp", "tone": "good"}`
- 所有胶囊与行内片段文本均按纯文本转义，不可注入 HTML。

## Example

```json
{
  "mode": "meeting",
  "title": "产品方案评审",
  "summary": "会议确认先完成离线报告，再验证公开分享。",
  "blocks": [
    {"type": "decisions", "title": "已确认决定", "items": [
      {"title": "渲染器随包交付", "status": "accepted", "text": "不依赖其他 Skill。"}
    ]},
    {"type": "actions", "title": "行动项", "items": [
      {"action": "完成浏览器验收", "owner": "工程", "due": null, "status": "open"}
    ]},
    {"type": "open_questions", "title": "待确认", "items": ["公开图床的地区可用性"]}
  ],
  "sources": [{"title": "评审会议记录"}],
  "limitations": ["行动项截止日期未在原文中明确。"]
}
```

## Completion criteria

- 所有重要数字、引语、决定和行动项都能回指输入材料。
- 原始材料中的未知项仍可见，没有为了填满组件而编造内容。
- 每个 block 都有存在理由；去掉重复表达同一结论的组件。
- JSON 可由 `build_report.py` 直接读取，且生成结果不含模板占位符。
