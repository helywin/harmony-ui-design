# HarmonyOS 7 语言无关设计 Token 体系（Tokens）

本目录提供从华为官方 HarmonyOS 7（HDC 2026 / API 26）归档文档中严格提炼的结构化、语言无关设计 Token，可直接供 **React、KMP (Compose Multiplatform)、KuiklyUI、ArkTS、Flutter** 或任意设计工具消费：

- [`harmonyos-7.tokens.json`](./harmonyos-7.tokens.json)：全量基础与语义设计 Token（Light/Dark/Wearable 色彩、对比度与防眩红线、HarmonyOS Sans 15 级排版阶梯、16 级圆角、33 级间隔与多设备边距、5 级断点与 4/8/12 栅格、组件宽度上限、热区底线、贝塞尔与物理弹簧动效参数）。
- [`immersive-light.spec.json`](./immersive-light.spec.json)：HarmonyOS 7 沉浸光感（Immersive Light）专项机读规范（5 档厚度、3 档用户强度、3 档算力降级、5 种空间光效原语、组件耦合参数与 8 条硬约束）。

> 维护约定：所有数值均须可溯源至 `docs/` 本地归档文档；每次更新官网资料后，通过 `python scripts/validate_skill.py` 校验 Token 完整性与一致性。
