# 如何查设计参数

[返回首页](../README.md) · [视觉基础](../.agents/skills/harmony-ui-design/references/visual-foundations.md) · [沉浸光感](../.agents/skills/harmony-ui-design/references/immersive-light.md)

两个 JSON 文件分别记录通用设计参数和沉浸光感的渲染参数。先按组件和设备选规则，再读对应字段。布局使用 `vp`，字号使用随系统缩放的 `fp`，时长使用 `ms`。涉及物理尺寸时以字段标注的 `mm` 或 `cm` 为准。

## 通用参数

在 [harmonyos-7.tokens.json](./harmonyos-7.tokens.json) 里按以下路径查找。

| 需要确定的值 | 字段 | 读法 |
|---|---|---|
| 主题与对比度 | `color.semantic.brand`、`color.contrast_guardrails` | 先选浅色、深色或穿戴主题，再以实际前景和背板检查对比度 |
| 字号与字重 | `typography.scale`、`typography.font_weights` | 按标题、正文和辅助信息的角色选字阶 |
| 圆角与间距 | `corner_radius`、`spacing` | 先确定容器层级和设备，再取对应尺寸 |
| 窗口断点 | `layout.horizontal_breakpoints_vp` | 下界包含，上界不含。宽度正好是 600 vp 时进入 `md`，用 8 列 |
| 控件和热区 | `layout.component_width_ceilings_vp`、`layout.touch_target_floors` | 区分可见宽度和操作区域。`mandatory` 表示下限，`recommended` 表示推荐值 |
| 动效 | `motion.durations_ms`、`motion.bezier_curves`、`motion.springs` | 结合运动距离、屏幕尺寸和手势选择时长与曲线 |

例如，`spacing.semantic_gaps_vp.phone_card_gap` 表示手机上两张卡片之间的间隔。卡内留白可从 `spacing.padding_scale_vp` 选取，具体取值和宽度计算见[卡片内边距](../.agents/skills/harmony-ui-design/references/philosophy.md#怎样决定卡片内边距)。

## 沉浸光感

在 [immersive-light.spec.json](./immersive-light.spec.json) 里分别查厚度 `material_thickness_tiers`、用户强度 `user_intensity_tiers` 和算力档位 `compute_material_levels`。这三项可以独立变化。

例如，浅色菜单使用 `THICK`。在 `material_thickness_tiers.THICK` 下，`rosen_grounded_params` 记录原生管线的参数，`cross_engine_balanced_reference` 给出无着色器时的均衡档近似。前者的亮度曲线常数 `B = 0.80` 与后者的蒙层不透明度 `0.78` 含义不同。降至 `SMOOTH` 时关闭实时滤镜。

文件中的 `source_docs` 和 `openharmony_engine_references` 可用于追溯来源。修改参数后，在仓库根目录运行 `python -X utf8 scripts/validate_skill.py`，再根据[评测指南](../evals/README.md)检查对应控件的渲染效果。
