---
name: harmony-ui-design
description: >-
  Use when designing, specifying, translating, reviewing, or auditing HarmonyOS 7
  (HarmonyOS NEXT / HDC 2026) user interfaces, components, multi-device layouts,
  or HarmonyOS Immersive Light (沉浸光感) visual systems across any UI framework or
  language (including React, KMP / Compose Multiplatform, KuiklyUI, ArkTS, and Flutter).
  Grounded in Huawei's official Design Philosophy (One Harmonious Universe),
  visual tokens, 42 official components, multi-modal HMI, and App UX Experience Standards.
---

# HarmonyOS 7 UI Design Skill（跨语言 / 全场景鸿蒙设计规范）

本 Skill 用于指导任意语言与 UI 框架（**React、KMP / Compose Multiplatform、KuiklyUI、ArkTS、Flutter** 等）设计并产出**美学风格高度一致、具备 HarmonyOS 7 沉浸光感（Immersive Light）质感、且通过官方 UX 体验标准**的鸿蒙界面。

> **核心原则**：本仓库不预设特定语言的实现 Demo，而是以**官方归档文档 + 语言无关 Design Token + 跨框架渲染原语契约**作为唯一事实来源（Single Source of Truth）。

---

## 一、最高设计准绳：One Harmonious Universe

所有视觉取舍、光感克制与多端演化均以《设计理念》（`design-concepts-0000001795698445`）为终局裁决，执行任何设计前先对照三条铁律（详阅 [references/philosophy.md](./references/philosophy.md)）：

1. **One（万物归一 · 以人为本）**：一切由严谨人因结论驱动——清晰易读的字号与对比度、几何亲和的 Symbol 图标、自然直觉的层级与可交互暗示（Affordance）、零学习负担的主动适配（无障碍大字体、智感握姿、事件归一）。
2. **Harmonious（一生为二 · 平衡共生）**：虚与实、阴与阳、内容与浮层和谐交融——将物理世界的光影材质与弹性记忆映射入数字界面；在 **HarmonyOS 7** 中体现为**沉浸光感（Immersive Light）**，内容全出血铺底，悬浮控件以通透光学介质轻盈分离 Z 轴层级。
3. **Universe（三生万物 · 演化自如）**：天生面向全场景多设备——用统一视觉与交互基因降低学习成本（一致性），同时针对手机、双/三/阔折叠屏、平板、电脑、智能座舱、穿戴与智慧屏的尺寸、视距和输入方式深度差异化演化（差异性），兼顾全球化（RTL/膨胀预留）、无障碍与数字健康。

---

## 二、按需渐进加载路由（Progressive Disclosure）

根据当前任务类型，**只读取相关参考文档**，避免无意义上下文膨胀：

| 任务场景 | 必读核心规范（`references/`） | 机读 Token / 归档资产 |
|---|---|---|
| **所有设计/评审任务起点** | [references/philosophy.md](./references/philosophy.md) | `tokens/harmonyos-7.tokens.json` |
| **色彩 / 深色模式 / 字体排版 / 圆角 / 间隔 / 图标** | [references/visual-foundations.md](./references/visual-foundations.md) | `resources/fonts/harmonyos-sans/` · `resources/symbols/` |
| **HarmonyOS 7 沉浸光感（材质/折射/流光/反色/降级）** | [references/immersive-light.md](./references/immersive-light.md) | `tokens/immersive-light.spec.json` |
| **具体控件设计与状态规格（42 控件全集）** | [references/components.md](./references/components.md) | `docs/design-guides/02-components/`（深度查原件） |
| **断点 / 栅格 / 手机·折叠·平板·PC·座舱·穿戴·电视适配** | [references/layout-and-devices.md](./references/layout-and-devices.md) | `docs/design-guides/06-multi-device/` |
| **物理弹簧 / 一镜到底 / 键鼠焦点手势 / 文案 / 全球化 / 隐私** | [references/motion-and-hmi.md](./references/motion-and-hmi.md) | `docs/design-guides/01-general-foundations/motion/` · `03-hmi/` |
| **实况窗 / 闪控球 / 卡片 / 多窗口 / 平行视界 / 元服务** | [references/system-features.md](./references/system-features.md) | `docs/design-guides/04-system-features-and-capabilities/` |
| **翻译至 React / KMP / KuiklyUI / ArkTS / Flutter** | [references/cross-framework-bridge.md](./references/cross-framework-bridge.md) | `resources/brand-icons/` · `resources/manifest.json` |
| **UI 走查 / UX 体验标准打分 / 迭代评测** | [references/ux-audit-rubric.md](./references/ux-audit-rubric.md) | `docs/design-guides/08-ux-standards/` |

> 若需查证某垂类行业（影音、社交、新闻、电商、金融、出行、办公等 13 行业）或原生细节，直接检索仓库内 `docs/INDEX.md` 定位对应的 184 篇官方原件。

---

## 三、标准设计工作流（6 步闭环）

### Step 1：明确场景、目标设备与目标 UI 库
- 识别页面类型（浏览型 / 效率型 / 沉浸型 / 元服务）、目标设备形态（单端还是多端演化）以及目标渲染引擎（React / KMP / KuiklyUI / ArkTS / Flutter）。
- 若用户未指定主题与强度，默认同时给出 **Light + Dark 双态 Token** 及沉浸光感 **均衡档（Balanced）** 设计方案。

### Step 2：奠定视觉基石（禁止凭空编造色值与尺寸）
- **色彩**：严守宇宙蓝（Light `#0A59F7` / Dark `#317AF7`）+ 雪域灰（Light `#F1F3F5` / Dark `#000000` 画布 + `#191A1C`/`#202224`/`#2E3033` 阶梯抬升），前景按 90%/60%/40%/20% 四级语义透明度分层；深色模式正文对比度 **> 5:1 且 ≤ 17.6:1**（防暗室眩光）。
- **排版**：使用 `HarmonyOS Sans`（数值开启 `tnum`）与官方 15 级阶梯（`Display` / `Title` / `Subtitle` / `Body` / `Caption`），预留无障碍大字体与多语种膨胀空间。
- **形态与节奏**：严格遵守 `8vp/4vp` 栅格、圆角层级正相关（`4 → 8 → 16 → 20 → 32 vp` + 同心嵌套公式）及设备安全边距（含底部 **`28 vp`** 导航条避让）。
- **图标**：优先引用官方 `HarmonyOS Symbol` 语义名（可查 `resources/symbols/name_map_new.json`，RTL 切 `mirror_unicode`），遵循 `24vp` 网格与 `1.5vp` 圆头描边。

### Step 3：正确设计 HarmonyOS 7 沉浸光感（Immersive Light）
严格按 [references/immersive-light.md](./references/immersive-light.md) 落实：
1. **选对位置与五档厚度**：
   - 顶部悬浮标题栏（`STACK` 透底 + 下方 **`+32 vp` 渐变模糊**）及耦合搜索/子页签 → **`ULTRA_THIN`**；
   - 底部悬浮页签（`56 vp` 胶囊 + 下方 **`+16 vp` 渐变颜色蒙层**）与悬浮分段按钮 → **`THIN`**；
   - 菜单 / Toast / SnackBar / Popup / 索引条浮泡 / 文本选择菜单 → **`THICK`**；
   - 弹出框 Dialog / 半模态 BindSheet → **`ULTRA_THICK`**；
   - 全页交互特例：`Slider`（悬浮光感 + 发光粒子）、`Toggle Switch`（悬浮光感 + 拖拽切换）、`Select`。
2. **落实关键耦合细则**：
   - 薄材质（`ULTRA_THIN`/`THIN`）必须启用**动态反色（`colorInvert`）**并绑定语义系统色 Token（严禁硬编码前景色）；
   - 半模态内嵌套卡片底色不透明度 **`< 60%`**，且关闭按钮同步开启沉浸光感；
   - 分段按钮选中胶囊不透明度 **`< 20%`** 且距容器边缘内缩 **`4 vp`**；
   - 彩色光感按钮必须用带透明度的 **`materialColor`**，严禁设不透明底色遮盖滤镜。
3. **强制声明三维降级**：同时说明 `EXQUISITE`（高算力全特效）/ `GENTLE`（中算力柔和模糊）/ `SMOOTH`（低算力实底 + 1px 描边 + 阴影）在目标引擎下的还原与降级映射。

### Step 4：布局、组件与多端响应式演化
- 按 `sm (<600)` / `md (600–840)` / `lg (840–1440)` / `xl (≥1440)` 与 4/8/12 列栅格（最大内容宽 `2220 vp`）设计断点切换：`<600` 堆栈+底栏、`≥600` 分栏（`4:6`）与居中半模态、`≥840` 侧边导航、`≥1440` 禁 2–3 项底栏。
- 严守通用组件宽度上限：**浮层 ≤ `400 vp`**、**按钮组/分段按钮 ≤ `448 vp`**、**居中半模态 `480 vp`**、**手机菜单 `224 vp`**。
- 若涉及 PC / 折叠屏 / 穿戴 / 智慧屏 / 智能座舱，按 [references/layout-and-devices.md](./references/layout-and-devices.md) 落实专属差异化（如 PC 小圆角+外描边+焦点阴影+最大化/最小化/关闭顺序；折叠悬停上 `16vp`/下 `40vp` 折痕避让；穿戴 `ArcList 108%` 中心缩放；座舱 `≥15.4mm` 宁缩宽不缩高且主按钮居左）。

### Step 5：动效、多模态交互与跨引擎翻译
- 动效优先物理弹簧（可打断、继承手势初速度），简单补间用标准曲线 `(0.4, 0, 0.2, 1)` 或减速入场 `(0, 0, 0.4, 1)`；点击必须在 **`touch down`** 瞬间响应；长距离 `≤350ms`、短距离 `≤250ms`、微动效 `≤150ms` 且全屏转场不低于屏幕对应下限（`200/250/300ms`）。
- 补齐多模态事件归一（长按上下文菜单同步右键/双指/`Shift+F10`、仅可交互元素可获焦、悬停与手形指针不重复）。
- 若输出面向特定 UI 库的设计方案或组件实现指导，按 [references/cross-framework-bridge.md](./references/cross-framework-bridge.md) 明确原语映射并主动纠偏该框架常见“非鸿蒙化”陷阱（如 Flutter 去水波纹与改圆形 Checkbox、React 去全页重阴影、KMP 去 M3 默认粉紫与 80dp 实色底栏、ArkTS 严守 `systemMaterial` 生效区）。

### Step 6：强制自检门禁（输出前必过）
交付任何设计规范或前端/客户端实现前，必须对照 [references/ux-audit-rubric.md](./references/ux-audit-rubric.md) 与以下八条红线逐项核对：
- [ ] **理念自洽**：是否体现 One（人因直觉）、Harmonious（虚实光感）、Universe（多端一致与差异）？
- [ ] **零材质滥用**：无全屏铺材质、无材质嵌套、无重复叠加背景模糊、无不透明底色遮盖材质、无固定悬停在视频/动图之上？
- [ ] **对比度合规**：浅色正文 >4.5:1、深色正文 >5:1 且 ≤17.6:1、控件底 ≥2.2:1、薄材质使用语义色支持自动反色？
- [ ] **热区与字号达标**：手机/平板热区 ≥48vp（硬底线 ≥40vp）、字号 ≥12vp（硬底线 ≥8vp）、导航条 `28vp` 避让与挖孔避让完备？
- [ ] **控件反模式清零**：无 Bottom Tab 与 ToolBar 共存、无单按钮 ToolBar、无孤立 Toggle Button、无空输入可点确认的 Dialog、无密码框字数统计？
- [ ] **跨框架保真**：目标 UI 库已按跨端契约消除了原生默认风格（Material/Web 通用模板）残留？
