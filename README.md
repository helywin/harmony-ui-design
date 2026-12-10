# HarmonyOS 7 UI Design Skill 仓库

面向全语言与全 UI 框架（**React、KMP / Compose Multiplatform、KuiklyUI、ArkTS、Flutter** 等）的 **HarmonyOS 7 美学 + 沉浸光感（Immersive Light）** AI 设计技能库、官方文档全量归档、官方设计资源归档与可迭代评测基准仓库。

> **核心定位**：
> - **资料完整归档**：全量本地归档华为官方 `doccenter-ux-design`（168 篇 UX 设计指南，含《设计理念》`design-concepts-0000001795698445`、HDC 2026 沉浸光感/圆角/间隔/全量 42 控件/多设备/UX 体验标准）与 29 篇 HarmonyOS 7 沉浸光感 / HDS 高级视效（点光源、双边流光、按压阴影）/ 系统材质 API 26 技术规范（共 197 篇），并结合 OpenHarmony `graphic_graphics_effect` 与 `arkui_ace_engine` 源码校准光学参数。
> - **资源本地归档**：归档官方 `HarmonyOS Sans` 可变字体、`HarmonyOS Symbol` 字体与分层/RTL 镜像码位表（534 图标、4,834 图层分组）、6 组官方品牌/系统 SVG/PNG 图标，并索引官网全部 63 个设计资源包支持一键按需同步。
> - **跨框架、无 Demo 代码**：本仓库**不存放任何特定语言的 UI Demo 代码**，通过语言无关的 `tokens/` 与 `cross-framework-bridge.md` 渲染原语映射契约，指导各 UI 框架产出高度一致的鸿蒙 7 美学组件。
> - **可迭代测试**：内置自动化完整性校验与 32 题全场景跨框架评测基准（覆盖 React 24 题 / ArkTS 18 题 / Flutter 17 题 / KuiklyUI 15 题 / KMP 14 题，支持按框架、分类、核心/扩展与难度切片），每次修改 Skill 均可量化打分与版本对比。

---

## 仓库目录结构

```text
harmony-ui-design/
├── .agents/skills/harmony-ui-design/   # 标准 Agent Skill（自动被 Antigravity / Agent Skills 生态发现）
│   ├── SKILL.md                        # 主技能入口（渐进式披露、6 步工作流、门禁检查）
│   └── references/                     # 9 份高密度精炼规范（吃透全部 197 篇官方原件 + Rosen 光学源码校准）
│       ├── philosophy.md               # 《设计理念》One Harmonious Universe 深度拆解
│       ├── visual-foundations.md       # 色彩/深色防眩/鸿蒙黑体/15级排版/圆角/间隔/Symbol
│       ├── immersive-light.md          # HarmonyOS 7 沉浸光感完整规范与跨引擎还原契约
│       ├── components.md               # 全量 42 个官方控件设计规范与沉浸光感耦合矩阵
│       ├── layout-and-devices.md       # 断点/栅格/9大响应式方法/7大设备差异规范
│       ├── motion-and-hmi.md           # 引力弹簧动效/一镜到底/事件归一/界面用语/全球化/隐私
│       ├── system-features.md          # 实况窗/闪控球窗/卡片/多窗口/平行视界/元服务
│       ├── cross-framework-bridge.md   # React/KMP/KuiklyUI/ArkTS/Flutter 原语翻译与纠偏指南
│       └── ux-audit-rubric.md          # 全量 8 篇官方《应用 UX 体验标准》审查表
├── docs/                               # 197 篇华为官方文档全量 Markdown 本地归档
│   ├── INDEX.md                        # 完整分类索引
│   ├── manifest.json                   # 全量元数据与 SHA256 清单
│   ├── design-guides/                  # 168 篇官方 doccenter-ux-design 全量原件
│   └── immersive-light-specs/          # 29 篇 ArkUI 沉浸光感 / HDS 视效 / 系统材质 API 参考规范
├── resources/                          # 官方设计资源本地归档
│   ├── README.md                       # 资源说明与按需下载命令
│   ├── manifest.json                   # 官网全部 63 个 ZIP 资源包 + Symbol 完整清单
│   ├── fonts/harmonyos-sans/           # HarmonyOS Sans 官方可变字体家族
│   ├── symbols/                        # HMSymbol.ttf + name_map_new.json + layer_config.json
│   └── brand-icons/                    # 官方品牌/分享/华为账号/支付/应用市场 SVG & PNG
├── tokens/                             # 语言无关 W3C Design Tokens 与沉浸光感机读规范
│   ├── harmonyos-7.tokens.json         # 全量视觉/排版/圆角/间隔/断点/动效/对比度 Token
│   └── immersive-light.spec.json       # 沉浸光感 5 档厚度 × 3 档强度 × 3 档算力机读规范
├── evals/                              # Skill 可迭代测试与回归评测基准
│   ├── README.md                       # 迭代评测与 Diff 指南
│   ├── rubric.md                       # 7 维度评分、四层验收与致命红线
│   ├── cases.json                      # 32 道覆盖 5 大框架 × 8 大维度 × 全设备与对抗拦截评测题（含 visual_checks）
│   ├── assets/                         # 可复用评测配图、来源与校验清单
│   └── baselines/                      # 历史迭代基线报告
└── scripts/                            # 零外部依赖（Python 3.10+ 标准库）自动化工具链
    ├── sync_docs.py                    # 同步华为官网全部 UX 指南与沉浸光感文档
    ├── sync_resources.py               # 归档核心资源或按需拉取官网全部 63 个资源包
    ├── download_doc_images.py          # 可选：离线下载 docs/ 中全部官方 CDN 配图
    ├── validate_skill.py               # 仓库完整性、Token 精度、死链与无 Demo 纯净度校验
    └── run_eval.py                     # 知识覆盖回归、评测包导出、响应自动打分与基线 Diff
```

---

## 快速上手

### 1. 使用 Skill
将本仓库作为工作区打开，或复制 [`.agents/skills/harmony-ui-design/`](./.agents/skills/harmony-ui-design/SKILL.md) 到任意项目的 `.agents/skills/`（或全局配置目录），Agent 即可按需渐进加载本技能。

### 2. 验证完整性与运行迭代测试

生成评测原型时优先复用 [已归档的配图](./evals/assets/README.md)。

```bash
# 1) 校验文档/资源/Token/链接/纯净度与评测集完整性
python scripts/validate_skill.py

# 2) 查看 32 题基准目录并运行 Skill 全量知识覆盖回归
python scripts/run_eval.py --list
python scripts/run_eval.py --check-skill

# 3) 按框架/分类导出实战测试题（支持 --framework / --category / --tier / --difficulty / --ids）
python scripts/run_eval.py --export-prompts evals/runs/react-prompts --framework React
python scripts/run_eval.py --score evals/runs/react-outputs --framework React
python scripts/run_eval.py --diff evals/baselines/v2.8-knowledge.json evals/baselines/v2.9-knowledge.json
```

### 3. 同步最新官方资料与按需拉取重型资源
```bash
# 增量/全量重新同步华为官网设计指南与沉浸光感文档
python scripts/sync_docs.py

# 查看官网全部 63 个设计资源包并按需下载（例如下载 Sketch/PIX 设计组件包）
python scripts/sync_resources.py --list
python scripts/sync_resources.py --category design-components

# 可选：将 docs/ 中所有官方 CDN 配图下载到本地并重写相对路径
python scripts/download_doc_images.py --rewrite
```
