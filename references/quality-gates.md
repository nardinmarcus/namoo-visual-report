# Quality Gates

## Report IR lint

构建前运行：

```bash
python3 scripts/build_report.py report.json --validate
```

- **errors**：一次列出所有无法渲染的 block（带序号和类型）和顶层字段错误；有 error 时不生成文件。
- **warnings**：把克制规则变成可见提示——超过 6 个指标卡、关键发现不是 3–5 条、一段里超过 3 处强调、表格一行超过 2 个着色单元格、整句塞进胶囊、不认识的状态词、被忽略的未知字段、超过 3 个 callout、标题很多却没有 `heading`、`sources` 为空、`lang` 或 `eyebrow` 与正文主语言不一致。warning 不阻断构建，同样写进 `.assets.json` 的 `warnings`；保留某条 warning 要有内容上的理由。

## Deterministic checks

对最终 HTML 运行：

```bash
python3 scripts/check_report.py report.html --offline --json
```

分享模式省略 `--offline`。检查包括：单一 h1/main/title、viewport、重复 ID、断裂锚点、图片 alt、未渲染的模板占位符、脚本注入、外部脚本和主动网络 API。离线模式还禁止远程图片；分享模式只允许声明过的远程图片，不允许远程脚本、样式和字体。

`local` 模式会检查相对图片是否存在。HTML 超过 5 MiB 只产生体积警告，不伪装成上传失败。

## Real-browser checks

运行（`--engine auto` 为默认：有 Playwright 用 Playwright，否则用已安装的 Chrome、Chromium、Edge 或 Brave；`VISUAL_REPORT_BROWSER` 可指定浏览器路径）：

```bash
python3 scripts/browser_check.py report.html --offline --shots report-check
```

- 390×844 和 1440×1000 两个视口。
- 控制台错误、页面异常、失败请求、意外网络请求。
- 页面横向溢出、图片加载失败。
- 保存实际最终 HTML 的全页截图并人工查看；自动 PASS 不证明内容或审美正确。

回退引擎 `chromium-cli` 把报告放进精确视口宽度的 iframe 里测量，结果里的 `limits` 列出它与 Playwright 的差别：探针运行在临时副本上、网络请求来自 resource timing、窄于 500px 的截图右侧带灰边。报告验收结果时写明所用 `engine`。

`BLOCKED` 表示既没有 Playwright 也没有可用浏览器，不是通过。此时明确写出“视觉与交互验收未执行”。

## Content and accessibility review

- 数字、日期、单位、决定、行动项与来源一致。
- observed、inferred、proposed 没有混淆。
- 主要结论在静态页面可见，不依赖折叠、hover 或 JS。
- 标题层级、键盘焦点、非颜色提示、图片 alt 和图表数据表可用。
- 手机正文无横向溢出；宽表和图表只在局部区域滚动。
- 打印保留阅读顺序，折叠内容可展开。

## Publishing gate

只有用户明确要求链接后才运行 `quickshare.py`。上传前检查：

1. 用户批准分享的准确文件就是刚通过检查的文件。
2. 不包含密钥、私密原文、内部 URL、无关日志或未经批准的公开图片。
3. 远程图片在浏览器中实际加载，并理解其公开可见性。
4. `--protected` 仅在用户明确要求时使用。
5. 网络结果不确定时运行 `python3 scripts/quickshare.py --resume`，不要创建第二次。

QuickShare 当前适配器只创建新 Share，不更新、恢复或删除已有 Share。服务返回失败时保留本地交付，报告错误，不输出链接。

## Completion criteria

结构检查通过；内容抽查通过；浏览器检查通过且截图已审阅，或明确记录 missing evidence；如果发布，URL 来自本次确认成功的 API 响应。
