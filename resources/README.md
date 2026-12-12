# HarmonyOS 字体、图标和设计资源

[返回首页](../README.md) · [本地清单](./manifest.json) · [华为设计资源](https://developer.huawei.com/consumer/cn/design/resource/) · [HarmonyOS Symbol 图标库](https://developer.huawei.com/consumer/cn/design/harmonyos-symbol/)

清单同步于 `2026-12-09T08:30:29Z`。仓库随附常用字体和图标。设计模板和设备外框等资源可以按需下载。

## 使用本地资源

需要系统图标时，按动作语义查[名称和镜像码位](./symbols/name_map_new.json)，再从 [HMSymbol.ttf](./symbols/HMSymbol.ttf) 读取字形。多色图标可参考[分层配置](./symbols/layer_config.json)。账号登录和分享等品牌入口请使用下表对应的图标包。

| 资源名称 | 格式 | 本地目录 | 说明 |
|---|---|---|---|
| HarmonyOS Symbol 系统图标字体与分层映射 | TTF + JSON | [`resources/symbols`](./symbols/) | 534 条图标名称映射 |
| 华为品牌资源 | SVG, PNG (989 KB) | [`resources/brand-icons/huawei-brand`](./brand-icons/huawei-brand) | 2026/06/12 更新 |
| 华为分享图标 | SVG, PNG (158 KB) | [`resources/brand-icons/huawei-share-icon`](./brand-icons/huawei-share-icon) | 2026/06/12 更新 |
| 使用华为账号登录 | SVG, PNG (27.7 KB) | [`resources/brand-icons/huawei-id-login`](./brand-icons/huawei-id-login) | 2026/06/12 更新 |
| 华为支付图标 | SVG, PNG (298 KB) | [`resources/brand-icons/huawei-pay-icon`](./brand-icons/huawei-pay-icon) | 2026/06/12 更新 |
| 元服务静默登录默认头像 | SVG, PNG (12.2 KB) | [`resources/brand-icons/atomic-service-default-avatar`](./brand-icons/atomic-service-default-avatar) | 2026/06/12 更新 |
| 华为应用市场图标 | SVG, PNG (171 KB) | [`resources/brand-icons/appgallery-icon`](./brand-icons/appgallery-icon) | 2026/06/12 更新 |
| HarmonyOS Sans 字体 | TTF (21.6 MB) | [`resources/fonts/harmonyos-sans`](./fonts/harmonyos-sans) | 2026/06/12 更新 |

## 按需下载

清单包含 63 个 ZIP 包，其中 56 个为可选资源。在仓库根目录运行下列命令。它们均需联网。下载操作会更新本页和清单，可选资源保存在 `resources/optional-packs/`。

```bash
# 只查看官网当前清单
python -X utf8 scripts/sync_resources.py --list

# 下载设计组件，其他分类见下表
python -X utf8 scripts/sync_resources.py --category design-components

# 更新核心资源并下载所有可选包，数据量较大
python -X utf8 scripts/sync_resources.py --all
```

### 资源分类

| 分类参数 | 分类名称 | 资源包数量 | 示例 |
|---|---|---:|---|
| `design-components` | 设计组件 | 6 | 手机/折叠屏/平板/电脑、穿戴 等 |
| `system-features` | 系统能力特征 | 18 | 通知、实况窗 等 |
| `device-frames` | 产品机框 | 28 | Mate X6、Mate XT 等 |
| `brand-and-product` | 品牌与产品 | 9 | 华为品牌资源、华为分享图标 等 |
| `fonts-and-icons` | 字体与图标 | 2 | HarmonyOS Sans 字体、HarmonyOS 应用图标 等 |
