# Skill 迭代评测与回归指南（Evals · 32 题全场景 Benchmark v2.11）

本目录用于对 `.agents/skills/harmony-ui-design/` 进行**可量化、可回归、可按框架/分类/难度切片的持续迭代测试**。

跑测时优先使用 [Benchmark 配图](./assets/README.md)，沿用文件名和字节以便跨轮比较。题目确需新场景时再补充素材。用于验收的截图仍由当轮构建采集。

## React v2.11 评测记录

冻结构建 `7590e863556ef5bc14286d5d67be7f98dc02228ec7f554d5cb92ff71ec13db0c` 覆盖 24 题、59 条必查项。全量自动跑测为 58 项通过、1 项缺证。独立复审补测返回、取消和短屏等路径，结果为 **56 项通过、2 项失败、1 项缺证**。

- **HUI-30.1** 卡片详情和搜索在返回、关闭或进场中取消时直接卸载。搜索关闭后焦点丢失，搜索打开时 Tab 可进入被遮挡的控件。复验应覆盖常规及减少动态效果设置，记录进退场、中途取消和焦点去向。
- **HUI-26.2** 在 320×430 vp 的 RTL 长标签下，选项能滚动和提交，最后两行仍超出视口。复验应检查浅深主题下滚动到两端后的文字可读性。
- **HUI-15、HUI-16** 已验收的交互通过。动效补测发现菜单和助手退出时直接收起，相册大图进出是单帧切换。

HUI-19.2 缺真实吸管取色的成功回执。24 题的真机和原生宿主能力均为 `UNVERIFIED_HOST`。

## 评测闭环工作流

```text
1. 修订 SKILL.md / references / tokens
         │
         ▼
2. 静态完整性门禁:   python scripts/validate_skill.py
         │
         ▼
3. 查看 Bench 目录:  python scripts/run_eval.py --list
         │
         ▼
4. 知识覆盖全量回归: python scripts/run_eval.py --check-skill
         │
         ▼
5. 按框架/分类导出:  python scripts/run_eval.py --export-prompts evals/runs/react-core --framework React --tier core
   或全量导出 32 题: python scripts/run_eval.py --export-prompts evals/runs/prompts
   (用目标模型 + 本 Skill 生成设计规范/可运行原型与截图，回答保存为 HUI-01.md .. HUI-32.md)
         │
         ▼
6. 文案覆盖与对比:   python scripts/run_eval.py --score evals/runs/outputs
                     python scripts/run_eval.py --diff evals/baselines/v2.10-knowledge.json evals/baselines/v2.11-knowledge.json
```

## 常用切片筛选命令

`scripts/run_eval.py` 支持组合筛选参数（`--framework` / `--category` / `--tier` / `--difficulty` / `--ids`）：

```bash
# 查看 React 全部评测题（24 题）
python scripts/run_eval.py --list --framework React

# 只跑核心 13 题（快速冒烟）或扩展 19 题（深度压测）
python scripts/run_eval.py --check-skill --tier core
python scripts/run_eval.py --check-skill --tier extended

# 专项压测：沉浸光感（7 题）/ 42 控件表单（6 题）/ 系统特性（5 题）/ 多设备（7 题）/ 对抗审查（2 题）
python scripts/run_eval.py --list --category immersive-light
python scripts/run_eval.py --export-prompts evals/runs/il-pack --category immersive-light --framework React
```

## 8 大评测维度与 32 题分布

| 分类 (`category`) | 题号 | 覆盖重点 |
|---|---|---|
| `immersive-light`（7 题） | `HUI-01, 05, 13, 14, 15, 16, 17` | 五档厚度、防发灰 `bgKBS`、3D 点光源联动邻边、双边流光、相册独立胶囊顶栏、三维降级与苹果 Liquid Glass 辨析 |
| `components-and-forms`（6 题） | `HUI-04, 18, 19, 20, 21, 22` | BindSheet、全量输入/选择/评分/Toast/SnackBar、Color Picker/Picker/Popup、List/AlphabetIndexer/ScrollBar、TextSelection/Dialog/ToolBar、DataPanel/`tnum`/`ΔEuv` |
| `system-features`（5 题） | `HUI-23, 24, 25, 26, 29` | 实况窗三态互斥、闪控球/闪控窗/PiP/播控、鸿蒙卡片 2.0/锁屏/状态机卡片、多窗口/悬浮窗/平行视界/智感握姿/华为账号、启动页/图标/碰一碰/靠近发现/分享 |
| `multi-device`（7 题） | `HUI-03, 08, 09, 10, 11, 27, 28` | 手机→双折叠悬停→三折叠 Mate XT→阔折叠 Pura X→平板→PC/MateBook Fold 三栏→智能座舱/HiCar→圆/方手表→智慧屏 10-Foot |
| `motion-and-hmi`（1 题专项 + 多题联合） | `HUI-30` | 引力动效三柱、touch down、弹簧阻尼选型与换算、三类一镜到底转场 |
| `i18n-a11y-copy`（2 题） | `HUI-12, 31` | 元服务 + 阿语 RTL 镜像、多语种文本膨胀（100/50/30%）、泰语附标、无障碍大字体与鸿蒙界面用语 |
| `cross-framework`（2 题专项 + 全集覆盖） | `HUI-02, 06` | Flutter 去 Material 化、五端一致性设计契约 |
| `adversarial-audit`（2 题） | `HUI-07, 32` | 短视频光感滥用拦截 + 10 项全场景反模式终极对抗审查 |

## 目录说明

- [`rubric.md`](./rubric.md) 定义评分维度、L1–L4 结论、实跑证据要求和致命红线。每次跑测按题保留输入版本、环境、实测结果及原图或轨迹。
- [`cases.json`](./cases.json)：32 道结构化评测题，每题含 `tier`、`category`、`difficulty`、`required_knowledge_tokens`、`visual_checks`（供浏览器/端侧实跑截图验收）与 `forbidden_patterns`。
- `baselines/`：每次迭代沉淀的结构化 JSON 评测报告与版本基线。
