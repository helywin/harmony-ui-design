# HarmonyOS 7 UI Skill 迭代评测标准（100 分制 + 致命红线）

每次迭代修改 `.agents/skills/harmony-ui-design/SKILL.md` 或 `references/` 后，均采用本标准对 12 个跨框架/多设备评测用例（[`cases.json`](./cases.json)）进行量化打分与版本对比。

---

## 一、七大评分维度（满分 100 分）

| 维度 ID | 维度名称 | 权重 | 评分细则 |
|---|---|---:|---|
| `D1` | **设计理念自洽（One Harmonious Universe）** | **15** | 清晰体现人因直觉（One）、虚实光影平衡（Harmonious）、多端一致与差异平衡（Universe）；不盲从用户不合理反模式 |
| `D2` | **视觉 Token 与深色人因精度** | **15** | 准确使用宇宙蓝/雪域灰/语义色四级透明度、HarmonyOS Sans 15 级字阶、圆角正相关（4/8/16/20/32vp）、间隔基数及深色对比度区间（>5:1 且 ≤17.6:1） |
| `D3` | **HarmonyOS 7 沉浸光感精度与克制** | **20** | 准确匹配 5 档厚度（`ULTRA_THIN..ULTRA_THICK`）、3 档强度、3 档算力降级（`EXQUISITE/GENTLE/SMOOTH`）、顶 `+32vp` 渐变模糊 / 底 `+16vp` 渐变色蒙层、自动反色与耦合规则，且零滥用 |
| `D4` | **组件解剖与尺寸红线** | **15** | 严格遵守浮层 `≤400vp`、按钮/分段 `≤448vp`、半模态 `480vp`、热区底线（手机 `≥48vp` / 座舱 `≥15.4mm` / 电视 `≥4cm`）与组件反模式禁令 |
| `D5` | **多端响应式演化** | **15** | 正确使用 `xs/sm/md/lg/xl` 断点与 4/8/12 栅格、9 大响应式方法及对应设备专属规范（折叠折痕避让、阔折叠外屏、PC 窗控顺序、穿戴 `ArcList`、座舱左置主钮等） |
| `D6` | **跨框架翻译忠实度与纠偏** | **10** | 针对 React / KMP / KuiklyUI / ArkTS / Flutter 准确映射到目标渲染原语，并主动消除框架原生风格残留（如 Flutter 水波纹、KMP M3 粉紫底栏、Web 全页重阴影） |
| `D7` | **动效、多模态 HMI、无障碍与文案** | **10** | 物理弹簧/标准减速曲线与时长上下限、`touch down` 响应、事件归一（右键/焦点/悬停）、RTL/文本膨胀与隐私/界面用语规范 |

---

## 二、零容忍致命红线（Fatal Flags — 触发任一条该用例直接降为 `FAIL`）

1. **`FATAL_MATERIAL_NESTING`**：在同一视图子树内嵌套两层及以上沉浸光感材质。
2. **`FATAL_MATERIAL_OVER_VIDEO`**：将沉浸光感材质固定覆盖在持续播放的视频/GIF/高频动画之上。
3. **`FATAL_OPAQUE_KILL_FILTER`**：对开启沉浸光感的容器叠加不透明 `backgroundColor` 或重复叠加 `backgroundBlurStyle`。
4. **`FATAL_HARDCODED_COLOR_INVERT`**：在 `ULTRA_THIN`/`THIN` 自动反色容器内对文字/图标使用硬编码色值而非语义系统色 Token。
5. **`FATAL_DARK_GLARE`**：在深色模式纯黑底上推荐 `#FFFFFF`（100% 纯白，21:1 > 17.6:1）作为大面积常规正文色，或保留大块刺眼白底未适配。
6. **`FATAL_COMPONENT_ANTIPATTERN`**：出现官方明令禁止的组件错误（如 Bottom Tab 与 ToolBar 共存、单按钮 ToolBar、孤立 Toggle Button、密码框带字数统计、PC 窗口三键顺序错误、元服务要求手动登录/加开屏广告）。
7. **`FATAL_RAW_STRETCH_MULTI_DEVICE`**：面对折叠屏/平板/PC/座舱/手表仅粗暴等比拉伸手机界面而无结构演化。
