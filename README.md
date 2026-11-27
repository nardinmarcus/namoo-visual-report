# Namoo Visual Report

把在线文档、文字、表格、图片、AI 研究、会议和讨论记录，重构为**内容保真、可视化、响应式的 HTML 报告**。Skill 包自带 Report IR、组件库、SVG 图表、HTML Composer、资源适配器与检查脚本，不需要安装其他渲染 Skill。

## 你能得到什么

- 四种内容模式：`document`、`research`、`meeting`、`discussion`。
- 默认生成离线单文件 HTML，CSS、JavaScript、SVG 和本地图片内联。
- 也可生成 `HTML + assets/`，或显式选择 Namoo、Catbox、0x0、自定义图床。
- 没有图床 API Key 也能使用；不会静默上传匿名公共服务。
- 结构检查、可选真实浏览器检查，以及显式 QuickShare 创建与幂等恢复。

## 安装

通过 [skills CLI](https://skills.sh) 一键安装（推荐）：

```bash
npx skills add nardinmarcus/namoo-visual-report
```

或手动克隆到你的 Agent skills 目录：

```bash
git clone https://github.com/nardinmarcus/namoo-visual-report.git
```

（上游源码在 `nardinmarcus/namoo-agents` 的 `skills/namoo-visual-report` 维护，并同步公开发布到独立仓库 `nardinmarcus/namoo-visual-report`。）

## 你可以直接这样说

- “把这个在线文档整理成可视化 HTML 报告，保留表格和海报。”
- “把这份 AI 研究做成结论先行的研究报告，数据用图表呈现。”
- “把会议记录做成 recap，分开已决定事项、行动项和未决问题。”
- “把讨论记录整理成方案对比报告，并生成 QuickShare 链接。”
- “生成离线报告，不要上传任何图片。”

## 工作方式

1. Agent 盘点材料并区分事实、推断和建议。
2. 按 `references/report-ir.md` 编写 Report IR JSON。
3. 先校验 Report IR，再用包内渲染器生成 HTML：

```bash
python3 scripts/build_report.py /absolute/path/report.json --validate
python3 scripts/build_report.py /absolute/path/report.json \
  -o /absolute/path/report.html --asset-mode offline
```

4. 检查最终文件：

```bash
python3 scripts/check_report.py /absolute/path/report.html --offline --json
python3 scripts/browser_check.py /absolute/path/report.html --offline --shots /absolute/path/report-check
```

5. 浏览器检查优先使用 Playwright，否则使用已安装的 Chromium 系浏览器；两者都没有时返回 `BLOCKED` 并明确标记视觉证据缺失。
6. 只有用户明确要求时才上传图片或创建 QuickShare 链接。

## 输出

默认输出：

```text
report.json          # 工作用 Report IR，视任务需要保留
report.html          # 自包含视觉报告
report.assets.json   # 图片策略与体积收据
```

`local` 模式另有 `assets/`。公开链接只来自显式上传后的成功响应。

## 前置条件与风险边界

- 核心渲染：Python 3.9+，仅标准库。
- `browser_check.py`：Playwright，或任一已安装的 Chrome / Chromium / Edge / Brave（可用 `VISUAL_REPORT_BROWSER` 指定）；都没有时返回 `BLOCKED`。
- 在线文档：需要可读 URL、用户授权会话或导出内容，不绕过登录。
- 图床与 QuickShare：均为可选网络服务，需要相应配置或显式匿名上传同意。
- 公共图床有可见性、保留期与地区可用性风险；敏感内容优先离线或本地目录。
- 当前未验证 QuickShare 对超大内联报告的服务端限制；超限时应改用图床或目录交付。

## Troubleshooting

### 没有 `IMAGE_HOST_API_KEY`

无需处理。默认使用 `inline`；也可选 `local`。只有指定 `--image-provider namoo` 时才需要 Namoo 配置。

### 报告图片在离线模式下被拒绝

先把用户授权的图片下载到本地，再构建；或在分享模式下使用稳定公共直链/明确选择图床。

### HTML 太大

先减少不必要的图片、转换文字表格，或设置 `--max-inline-bytes` 获得明确停止信号。随后由用户选择图床、`local` 目录或图片优化，不会自动上传公共服务。

### 浏览器检查返回 `BLOCKED`

安装 Chrome、Chromium、Edge、Brave 之一或 Playwright 后重试，也可用 `VISUAL_REPORT_BROWSER` 指向浏览器可执行文件；否则只报告结构检查结果，并保留“视觉与交互验收未执行”的说明。

### 上传结果不确定

QuickShare 使用 `python3 scripts/quickshare.py --resume`。图片上传不要盲目重试，以免产生重复对象。

## 开发验证

在包目录运行：

```bash
python3 tests/test_report.py -v
python3 tests/test_adapters.py -v
python3 evals/test_contract.py
python3 /path/to/namoo-skill-creator/scripts/validate_skill.py .
python3 /path/to/namoo-skill-creator/scripts/trigger_eval.py . \
  --cases evals/trigger_cases.json --output reports/trigger-eval.json
```

外部参考与许可证边界见 `NOTICE.md`、`reports/prior-art-research.md`。当前没有 provider-backed 输出对比或人工盲评证据。
