# Asset Strategy

自包含指 Skill 的代码与渲染能力完整，不等于所有图片字节必须内联。资源模式必须显式，上传必须获得授权。

## Content-aware handling

1. 文字和表格图片在可靠辨认时转为 HTML。
2. 数据图有可靠数据时重画；无法准确还原时保留原图。
3. 海报、照片、插画、Logo 和复杂视觉作品保留图片，并附 alt/图注。
4. 小图标和简单图形优先使用 inline SVG。

## Delivery modes

| mode | 本地图片 | 已有公共 URL | 适用 |
|---|---|---|---|
| `offline` | data URI 内联 | 先由授权流程下载为本地文件，再内联 | 单文件离线报告，默认 |
| `share` | 内联或所选 provider 上传 | 验证后可保留直链 | QuickShare 或公开网页 |
| `local` | 复制到输出旁 `assets/` | 不作为离线资源 | 目录交付、ZIP、静态部署 |

`share + auto`：本地图片在检测到 Namoo 配置时使用 `namoo`，否则使用 `inline`。没有配置时仍可生成。`--max-inline-bytes N` 超限时停止并让用户选择，不自动改用公共上传。

## Providers

| provider | 配置 | 边界 |
|---|---|---|
| `inline` | 无 | 零配置；base64 增加体积，必要时先优化图片 |
| `existing-url` | 已有 HTTP(S) 图片 | 只用于可公开访问且允许复用的稳定地址 |
| `namoo` | `IMAGE_HOST_API_KEY` 或权限为 0600 的 Namoo config | 单图最大 20 MiB；也可读 `IMAGE_HOST_BASE_URL` |
| `catbox` | 无需 Key | 匿名公共第三方；需显式公共上传确认；保留策略与地区可用性需验证 |
| `0x0` | 无需 Key | 临时公共托管；需显式公共上传确认；不适合长期报告 |
| `custom` | `VISUAL_REPORT_UPLOAD_URL` | 可选 `VISUAL_REPORT_UPLOAD_FIELD`、`VISUAL_REPORT_UPLOAD_RESPONSE_FIELD`、`VISUAL_REPORT_UPLOAD_TOKEN` |

公共 provider 的命令还需 `--confirm-public-upload`。直接上传工具为：

```bash
python3 scripts/image_host.py image.png --provider namoo --json
python3 scripts/image_host.py poster.png --provider catbox --confirm-public --json
```

上传只支持 `image/*`。网络结果不确定时不自动重试，以免产生重复对象；只使用本次响应中的 HTTP(S) URL，并在最终浏览器检查中确认图片加载。

## Privacy and fallback

- 生成 HTML 本身不授权上传图片。只有用户要求上传、图床或在线分享时才选择网络 provider。
- 私有图片不上传匿名公共服务；敏感内容优先 `offline` 或 `local`。
- QuickShare 不支持目录和任意二进制资源，因此无图床时，单文件在线分享仍需内联；超出服务端限制时改为目录交付或请用户选择图床。
- 图片托管 URL 的长期有效性由服务策略决定，不能声称永久可用。

## Completion criteria

`.assets.json` 中每张图片的处理策略明确；最终 HTML 中不存在临时鉴权 URL、意外远程资源、缺失本地文件或未经许可的上传。
