# HarmonyOS 7 UI Design Skill

简体中文 · [English](./README.en.md)

用 `harmony-ui-design` 给 AI 编程助手一套可查证的鸿蒙界面设计依据。你可以让它设计页面、在现有项目里实现交互，或检查一张截图里的布局和可读性问题。

技能覆盖 ArkTS / ArkUI、React Web、Flutter、KMP / Compose Multiplatform 和 KuiklyUI。仓库提供设计规范、参数和评测题，不包含可直接导入的 UI 组件库。

## 开始使用

```sh
git clone https://github.com/helywin/harmony-ui-design.git
cd harmony-ui-design
```

用支持 Agent Skills 的编程助手打开仓库。能直接选择技能时，调用 `$harmony-ui-design`。也可以让助手先读 [SKILL.md](./.agents/skills/harmony-ui-design/SKILL.md)，再描述要做的事。

**在其他项目里使用**时，让助手同时能访问本仓库，给出 `.agents/skills/harmony-ui-design/SKILL.md` 的完整路径。若本机装了多个同名技能，可以让助手先确认实际读取的路径。

保留仓库目录结构。单独复制技能文件夹会漏掉根目录下的设计参数、字体、图标和原始文档。阅读和使用技能无需运行 Python 脚本。

## 可以这样问

**调整卡片留白**

> 用 $harmony-ui-design 看看这张行程卡。文字离卡边很远，右侧的收藏图标看起来也偏左。请算一算正文还能用多宽，给出调整后的尺寸。

在 360 vp 宽的手机上，页面两侧各留 16 vp，卡宽就是 328 vp。普通文字卡再各留 16 vp，正文还剩 296 vp。图文卡要另外扣掉图片和间隔，设置卡则要看每行已有的留白。参见[怎样决定卡片内边距](./.agents/skills/harmony-ui-design/references/philosophy.md#怎样决定卡片内边距)。

![课程页示例，页面左右边距和文字卡内边距各 16 vp，卡片间距与图文间距各 12 vp](./.agents/skills/harmony-ui-design/assets/card-spacing.svg)

**设计页面**

> 用 $harmony-ui-design 设计一个相册。手机上先看到照片网格，平板上可以边选边看。说明切换窗口大小时如何保留选中的照片和滚动位置。

**实现交互**

> 用 $harmony-ui-design 改当前 React 项目的搜索页。点搜索框进入全屏搜索，按 Esc 返回。保留已有主题，支持键盘和减少动态效果。请实际跑一遍并说明测了什么。

**检查现有界面**

> 用 $harmony-ui-design 评审这两张深色模式截图。指出文字或图标难辨认的位置，区分必须修改和建议调整的地方。只评审，不改代码。

提供已有界面、目标设备、窗口尺寸和输入方式，能让建议更具体。截图能说明外观，转场、焦点和触控行为还需要运行记录。

## 查设计依据

| 想查什么 | 从这里开始 |
|---|---|
| 颜色、字号、圆角、间距与断点 | [视觉基础](./.agents/skills/harmony-ui-design/references/visual-foundations.md) · [设计参数](./tokens/README.md) |
| 沉浸光感用在哪、效果如何降级 | [材质与交互](./.agents/skills/harmony-ui-design/references/immersive-light.md) · [光学参数](./tokens/immersive-light.spec.json) |
| 控件状态、响应式布局和跨端实现 | [42 个控件](./.agents/skills/harmony-ui-design/references/components.md) · [布局与设备](./.agents/skills/harmony-ui-design/references/layout-and-devices.md) · [框架映射](./.agents/skills/harmony-ui-design/references/cross-framework-bridge.md) |
| 转场、焦点、大字体和系统能力 | [动效与交互](./.agents/skills/harmony-ui-design/references/motion-and-hmi.md) · [系统特性](./.agents/skills/harmony-ui-design/references/system-features.md) · [UX 检查表](./.agents/skills/harmony-ui-design/references/ux-audit-rubric.md) |
| 华为原始文档、字体和图标 | [197 篇文档索引](./docs/INDEX.md) · [资源清单与下载说明](./resources/README.md) |

本仓库是独立整理的资料集。归档日期和来源见各目录索引，部分文档插图仍需联网加载。原生渲染参数和 Web 近似值分开记录，具体效果以目标设备上的实际表现为准。

## 修改技能后怎么验证

在仓库根目录使用 Python 3.10 或更新版本，只需标准库。

```sh
python -X utf8 scripts/validate_skill.py
python -X utf8 scripts/run_eval.py --check-skill
```

第一条检查文件、链接、资源和关键参数。第二条检查技能资料是否覆盖 34 道题的关键词。要看模型能否实际用好技能，先导出不附带答案清单的题面。

```sh
python -X utf8 scripts/run_eval.py --export-prompts evals/runs/tmp/prompts --blind
```

让模型逐题作答，把同名回答文件放到 `evals/runs/tmp/answers/`，再运行评分命令。

```sh
python -X utf8 scripts/run_eval.py --score evals/runs/tmp/answers
```

脚本按字面匹配，近义词和不同语言的表述可能漏计。[评测指南](./evals/README.md)和[评分标准](./evals/rubric.md)说明了如何复核回答、检查原型行为和记录真机证据。

<details>
<summary>维护归档资料</summary>

以下操作需要联网。普通使用和本地校验可以跳过。

- `python -X utf8 scripts/sync_docs.py` 重新抓取指南和技术文档，更新归档、索引和清单。
- `python -X utf8 scripts/sync_resources.py --list` 查看官网当前资源。分类下载见[资源说明](./resources/README.md)。
- `python -X utf8 scripts/download_doc_images.py` 缓存文档配图。加上 `--rewrite` 会改写 Markdown 图片链接，改写后的本地副本依赖未纳入版本控制的图片目录。

</details>
