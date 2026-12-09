# HarmonyOS 官方设计资源本地归档

> 同步时间：`2026-12-09T08:30:29Z`  
> 官方来源：[华为开发者联盟 · 设计资源](https://developer.huawei.com/consumer/cn/design/resource/) · [HarmonyOS Symbol 图标库](https://developer.huawei.com/consumer/cn/design/harmonyos-symbol/)

## 一、已直接本地归档的核心开发/设计资源（Core Tier）

| 资源名称 | 格式 | 本地目录 | 说明 |
|---|---|---|---|
| HarmonyOS Symbol 系统图标字体与分层映射 | TTF + JSON | [`resources/symbols`](./symbols/) | 官方 Symbol 矢量字体 + 分层配置 + 名称码位表（共 `534` 条映射） |
| 华为品牌资源 | SVG, PNG (989 KB) | [`resources/brand-icons/huawei-brand`](./brand-icons/huawei-brand) | 已解压归档（50 个文件，更新于 2026/06/12） |
| 华为分享图标 | SVG, PNG (158 KB) | [`resources/brand-icons/huawei-share-icon`](./brand-icons/huawei-share-icon) | 已解压归档（15 个文件，更新于 2026/06/12） |
| 使用华为账号登录 | SVG, PNG (27.7 KB) | [`resources/brand-icons/huawei-id-login`](./brand-icons/huawei-id-login) | 已解压归档（4 个文件，更新于 2026/06/12） |
| 华为支付图标 | SVG, PNG (298 KB) | [`resources/brand-icons/huawei-pay-icon`](./brand-icons/huawei-pay-icon) | 已解压归档（5 个文件，更新于 2026/06/12） |
| 元服务静默登录默认头像 | SVG, PNG (12.2 KB) | [`resources/brand-icons/atomic-service-default-avatar`](./brand-icons/atomic-service-default-avatar) | 已解压归档（2 个文件，更新于 2026/06/12） |
| 华为应用市场图标 | SVG, PNG (171 KB) | [`resources/brand-icons/appgallery-icon`](./brand-icons/appgallery-icon) | 已解压归档（5 个文件，更新于 2026/06/12） |
| HarmonyOS Sans 字体 | 立即下载 (21.6 MB) | [`resources/fonts/harmonyos-sans`](./fonts/harmonyos-sans) | 已解压归档（9 个文件，更新于 2026/06/12） |

## 二、官网其余资源清单（按需同步）

官网 `/design/resource/` 共收录 **63 个 ZIP 资源包**（其中 56 个为 Sketch/PIX 设计模板、应用图标包与 PSD/PNG 产品机框，合计约 1.08 GB）。完整元数据与官方直链已归档在 [`manifest.json`](./manifest.json)，可通过脚本一键按需拉取至 `resources/optional-packs/`：

```bash
# 查看全部资源清单
python scripts/sync_resources.py --list

# 按分类下载（可选：design-components / system-features / device-frames / fonts-and-icons / brand-and-product）
python scripts/sync_resources.py --category design-components

# 全量下载官网全部 63 个资源 ZIP 包
python scripts/sync_resources.py --all
```

### 按分类统计

| 分类 Slug | 分类名称 | 资源包数量 | 代表内容 |
|---|---|---:|---|
| `design-components` | 设计组件 | 6 | 手机/折叠屏/平板/电脑、穿戴 等 |
| `system-features` | 系统能力特征 | 18 | 通知、实况窗 等 |
| `device-frames` | 产品机框 | 28 | Mate X6、Mate XT 等 |
| `brand-and-product` | 品牌与产品 | 9 | 华为品牌资源、华为分享图标 等 |
| `fonts-and-icons` | 字体与图标 | 2 | HarmonyOS Sans 字体、HarmonyOS 应用图标 等 |
