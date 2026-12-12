# 如何评测 harmony-ui-design

[回到首页](../README.md) · [题库](./cases.json) · [评审标准](./rubric.md) · [配图与来源](./assets/README.md)

先确定要回答的问题。检查技能里有没有某条规范、看模型能不能用对、验证做出来的界面，分别需要不同的证据。

| 目的 | 做法 | 能得到什么 |
|---|---|---|
| 检查仓库 | `validate_skill.py` | 必需文件、相对链接、部分设计参数和题库结构是否完整 |
| 检查资料覆盖 | `run_eval.py --check-skill` | 技能、参考文档和 JSON 是否包含题目要求的词项 |
| 评估模型回答 | 导出原题，用指定模型回答，再运行 `--score` | 每题命中、遗漏和触发的禁用短语。质量还需按原文复核 |
| 验证原型 | 在目标环境操作，保存截图、测量或轨迹 | 交互结果、渲染质量和宿主能力各自的验证结论 |

所有命令在仓库根目录执行，使用 Python 3.10 或更新版本。脚本不会调用模型、启动浏览器或调节推理强度。

## 1. 选题并检查资料

```sh
python -X utf8 scripts/validate_skill.py
python -X utf8 scripts/run_eval.py --list
python -X utf8 scripts/run_eval.py --check-skill
```

题库 v2.12 有 34 题，其中核心 14 题、扩展 20 题。按框架统计时一题可属于多个框架。用相同筛选条件导出和评分，省略筛选条件即选全部题目。

```sh
python -X utf8 scripts/run_eval.py --list --framework React --tier core
python -X utf8 scripts/run_eval.py --list --category immersive-light --difficulty advanced
python -X utf8 scripts/run_eval.py --list --category visual-foundations
python -X utf8 scripts/run_eval.py --check-skill --ids HUI-15,HUI-16,HUI-26,HUI-30
```

## 2. 用模型作答

```sh
python -X utf8 scripts/run_eval.py --export-prompts evals/runs/tmp/prompts --blind
```

每轮使用独立的空目录。`--blind` 只导出题目原文。省略它会附带预期词项和视觉检查清单，适合给评审者或做有提示练习。两种结果应分开报告。

1. 在运行模型的工具里选好模型和推理强度，如 `medium`。记录实际生效的设置、技能版本、环境和分组方式。
2. 让模型读取[技能入口](../.agents/skills/harmony-ui-design/SKILL.md)和原题，按需查阅技能资料。盲测时隔离题库、检查清单、历史回答和评分结果。
3. 把每份回答保存到 `evals/runs/tmp/answers/`，文件名与问题对应，如 `HUI-01.md`。原型源代码、构建和录屏保存在仓库外。

## 3. 检查回答

```sh
python -X utf8 scripts/run_eval.py --score evals/runs/tmp/answers
```

单题按必需词项的命中比例计分，每命中一个禁用短语扣 25 分，最低 0 分。缺失或空白回答标记为 `MISSING`。整轮需收齐回答、平均分至少 85 且无禁用命中，命令才成功退出。查看逐题状态才能知道哪些回答仍有遗漏。

脚本按字面匹配，忽略大小写、空白和部分横线差异。否定一个反例也可能命中禁用短语，近义表述或换语言可能漏计。复核时保留原始分数，另记语义判断。人工评分见[七项标准](./rubric.md)。

## 4. 验证交互和视觉

v2.12 共 85 条检查，React 涉及 26 题、66 条。先固定构建和输入，尽量复用[归档配图](./assets/README.md)。每条检查保留真实入口、输入、预期、结果和对应截图或轨迹。改过原型或脚本后，在最终构建上重跑所选范围。

- **菜单、助手和相册**（HUI-15、16）。分别采集进场、退场和中途取消，检查大图返回原照片、菜单自然离开与模态层归焦。
- **短窗口**（HUI-26）。在浅深两态下组合 320×430 vp、320% 字号和 RTL 长选项，逐行核对滚动后可读性，再验证提交结果。
- **卡片详情与搜索**（HUI-30）。检查双向转场、进场中取消、背景隔离和关闭后焦点。重复减少动态效果路径，时序按题目另测。
- **普通卡片留白**（HUI-33、34）。先让模型独立完成行程页，再给出排版审查题。用同一文案和图片核对卡边、文字、操作热区与可见图形的距离。检查窄屏和大字下的实际可读性。允许符合[分组与对齐原则](../.agents/skills/harmony-ui-design/references/philosophy.md#怎样决定卡片内边距)的不同取值。

测开关时，先量按钮和可见轨道各自的边界。再在轨道水平中线上，分别从左右端向内 2 vp 点按，核对只有对应开关切换。最后点行名，确认不会误开。Web 原型若仅一端失效，检查按钮默认内边距是否把轨道推出了热区。

按[四层证据](./rubric.md)分别汇报。实测违例记为 `FAIL`，缺证记为 `UNVERIFIED`。缺少系统宿主或真机证据的能力标记为 `UNVERIFIED_HOST`。只做文字题时注明未运行原型。

## 5. 比较同口径的结果

```sh
python -X utf8 scripts/run_eval.py --check-skill --save-baseline local-knowledge
python -X utf8 scripts/run_eval.py --diff evals/baselines/v2.12-knowledge.json evals/baselines/local-knowledge.json
```

`--save-baseline` 在 [baselines](./baselines/) 中写入同名 JSON，重名会覆盖。比较前核对题号、词项、评分方式和是否给过提示。v2.12 保留 v2.11 前 32 题的原题与词项，新增两道卡片题，并补充了原型检查。题号集合不同时，`--diff` 只计算共同题目的分差，用 `ADDED` 和 `REMOVED` 标出增删。原型结论以当次实测为准。

## v2.12 试跑记录

2026-12-12 使用 `gpt-6.3-astra`、`medium` 推理强度，按 01–17、18–32、33–34 三组独立作答。模型可查技能与归档，题面由 `--blind` 导出。最后一轮收齐 34 份回答，词项均分 **89.46%**，11 题 `PASS`、18 题 `WARN`、5 题 `FAIL`，未命中禁用短语。单次抽样结果会波动。[知识覆盖基线](./baselines/v2.12-knowledge.json)只记录资料覆盖率。

HUI-33 的回答写了“页面左右各 16 vp”和“三张卡之间各 12 vp”，未出现“外边距”和“卡间距”两个原词，因此词项得分为 66.7%。实测时，320 vp 窗口中图旁可用 180 vp，设置文字可用 196 vp。双倍字号的六字标签实占 192 vp，能与开关同行。

这轮在无界面 Edge 上测了 2 个窗口宽度、2 种字号和 2 种站名长度的组合，另检查了开关的左右端。目视复核仍发现大字下检票口另起一行后靠右，留下大块空白。随后在设计理念里补充了换行对齐和可见轨道命中的检查，保留本轮原分。未做全题库原型验收或鸿蒙真机测试。

## 历史记录 · React v2.11

冻结构建 `7590e863556ef5bc14286d5d67be7f98dc02228ec7f554d5cb92ff71ec13db0c` 覆盖 24 题、59 条检查。初次自动运行记录 58 项通过、1 项缺证。独立复审结果为 **56 项通过、2 项失败、1 项缺证**。

- **HUI-30.1** 卡片详情和搜索在返回、关闭或进场中取消时直接卸载。搜索关闭后焦点丢失，打开时 Tab 可以进入背景。
- **HUI-26.2** 在 320×430 vp 的 RTL 长标签下，选项可以提交，末两行仍不可见。
- **补测发现** HUI-15 的菜单和助手直接收起，HUI-16 的大图进出为单帧切换。两项均在当时的检查范围外。
- **缺证** HUI-19.2 缺少真实吸管取色成功回执。原生宿主与真机能力均为 `UNVERIFIED_HOST`。
