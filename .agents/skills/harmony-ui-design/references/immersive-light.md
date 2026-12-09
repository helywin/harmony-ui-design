# HarmonyOS 7 沉浸光感（Immersive Light）完整设计、光学与跨端规范

> **原始官方依据**：
> - 设计语言：[`immersivelight.md`](../../../../docs/design-guides/01-general-foundations/visual-style/immersivelight.md)（`immersivelight-0000002612101053`）
> - 技术与约束规范：`docs/immersive-light-specs/` 全量 15 篇（ArkUI API 26.0.0 `uiMaterial` & UI Design Kit `hdsMaterial`）
> - 组件耦合规则：`docs/design-guides/02-components/` 中 22 个已适配沉浸光感的官方控件规范
> - 机读光学规范：[`tokens/immersive-light.spec.json`](../../../../tokens/immersive-light.spec.json)

---

## 一、光设计语言与美学本质

**HarmonyOS 7 沉浸光感（Immersive Light）不是“加一层高斯模糊 + 白边”，而是一次从“视觉层”到“感知层”的空间体验跃迁**：

1. **消除割裂，虚实共生（源自《设计理念》Harmonious）**：
   - 内容区完整延展至屏幕边缘、标题栏下方（`STACK` 叠层模式）与底部页签下方（`barOverlap=true`）；
   - 悬浮交互控件不再是实色填充或生硬阴影的平面块，而是具备**光学扩散、动态透光、边缘折射与漫反射**的数字介质，如薄雾般轻盈悬浮在内容之上。
2. **两大核心支柱**：
   - **沉浸式系统材质（Immersive System Material）**：由 **5 层物理光学叠构**组成——① 背景材质滤镜（高斯模糊 + 亮度/饱和度调谐）② 边缘光学折射（将周边背景色微弱折射入容器边框）③ 边缘高光与环境流光（Specular Rim Light）④ 可选半透明材质赋色（`materialColor`）⑤ 空间悬浮阴影（`applyShadow`）+ 动态前景反色（`colorInvert`）。
   - **沉浸式空间动效（Immersive Spatial Motion）**：将光的行为凝练为 **3 种空间动效** + **2 种触控交互反馈**：
     - **非线性形变**：弹窗（Dialog / ActionSheet）与菜单（Menu）弹出时打破生硬规整矩形边界的有机形变生长；
     - **边缘流光**：环境光沿浮层轮廓柔和流转，引导视线焦点与空间层级；
     - **发光粒子动画**：滑动条（Slider）拖拽等连续调参时以光点粒子具象传递数值变化；
     - **交互形变（`interactive`）**：指尖按压触发容器弹性微形变，松手物理回弹；
     - **指尖点光源跟随（`lightEffect`）**：手指作为光源与受力点，触碰及滑动时在介质表面投射光晕并沿距离衰减点亮容器边缘（替代传统实色按压态与悬停态）。

---

## 二、三维自适应矩阵（厚度 × 用户强度 × 设备算力）

### 2.1 五档材质厚度枚举（`ImmersiveStyle` — 设计师与开发者唯一需要声明的语义层）

| 厚度档位 | 光学特征 | 典型空间位置与组件 | 自动反色 (`colorInvert`) | 推荐视觉参考参数（跨端仿真基准，Balanced 均衡档） |
|---|---|---|---|---|
| **`ULTRA_THIN`** | 极高通透、强边缘折射、轻薄雾感 | **顶部悬浮组件**：Navigation 标题栏按钮、浮动工具栏、下拉按钮（Select 触发器）、子页签（ChipGroup） | **支持**（强烈建议开启） | 模糊半径 `12–16 vp`，饱和度 `1.35–1.5`，Light 底叠 `rgba(255,255,255,0.22)` / Dark `rgba(40,44,52,0.28)`，边缘高光 `1px` 渐变亮边 + 强折射 |
| **`THIN`** | 较高通透、均衡折射、清晰边界 | **底部悬浮组件**：悬浮底部页签（Bottom Tab 56vp 胶囊）、搜索框、分段按钮背板 | **支持**（强烈建议开启） | 模糊半径 `18–24 vp`，饱和度 `1.30–1.45`，Light 底叠 `rgba(255,255,255,0.36)` / Dark `rgba(40,44,52,0.42)`，边缘柔和流光 |
| **`REGULAR`** | 常规透光与磨砂厚度 | 标题栏/底栏内通用局部信息容器、中等独立度浮层 | 不生效（材质自身对比度已足够） | 模糊半径 `24–32 vp`，饱和度 `1.20–1.30`，Light 底叠 `rgba(255,255,255,0.52)` / Dark `rgba(42,45,50,0.58)` |
| **`THICK`** | 强模糊、弱折射、高背景隔离度 | **任意位置弹出非驻留小浮层**：菜单（Menu）、下拉菜单、即时反馈（Toast）、即时操作（SnackBar）、气泡提示（Popup/Tips）、索引条提示弹窗、文本选择菜单 | 不生效 | 模糊半径 `36–48 vp`，饱和度 `1.15–1.25`，Light 底叠 `rgba(248,250,252,0.72)` / Dark `rgba(38,40,44,0.76)`，弱边缘折射 |
| **`ULTRA_THICK`** | 极强模糊、极高内容可读性 | **大面积高信息密度浮层**：弹出框（Dialog / PickerDialog / ActionSheet）、半模态面板（BindSheet） | 不生效 | 模糊半径 `56–72 vp`，饱和度 `1.10–1.18`，Light 底叠 `rgba(248,250,252,0.84)` / Dark `rgba(34,36,40,0.86)`，稳定阅读底板 |

> **关键设计原则**：设计时**只定义逻辑厚度档位**，绝不为用户三档强度写三套割裂设计；跨端非 ArkUI 引擎实现时，应将三档强度与三档算力封装为统一的 Theme / Token 乘数系数。

### 2.2 用户三档个性化强度（`User Intensity`）

| 强度档位 | 视觉与感知策略 | 透明度 / 折射 / 特效调制 |
|---|---|---|
| **强档（Strong）** | 浓郁深邃沉浸感与强烈立体纵深 | 透明度提高、边缘折射与高光明显强化，叠加边缘流光、非线性形变与粒子流转特效（注：官网组件示意图中多数醒目效果图展示的是强档） |
| **均衡档（Balanced · 系统默认）** | **通透感与对比度的黄金平衡** | 轻盈薄透质感，环境光沿边缘柔和流转，日常阅读清晰度与精致度兼顾 |
| **弱档（Weak）** | 轻盈克制与高对比度优先 | 显著提高不透明度、收敛折射与流光特效，确保核心信息在任何复杂背景下锐利清晰，亦服务视觉敏感与无障碍人群 |

### 2.3 设备算力三档自适应降级（`MaterialLevel`）

| 算力等级 | 对应设备能力 | 渲染管线行为（全引擎降级契约） |
|---|---|---|
| **`EXQUISITE`（高算力·精美）** | 旗舰 GPU / 高性能渲染管线 | 完整 5 层：实时背景模糊滤镜 + 光学折射 + 动态边缘流光/点光源 + 空间形变/粒子动效 + 动态自动反色 + 悬浮阴影 |
| **`GENTLE`（中算力·轻柔）** | 中端 GPU / Web 普通硬件加速 | 实时背景模糊滤镜 + 轻柔高光与静态微折射 + 自动反色 + 悬浮阴影（收敛高耗能粒子/实时折射采样） |
| **`SMOOTH`（低算力·流畅）** | 低端机 / 省电模式 / 无实时 Backdrop 引擎 | **优雅降级**：关闭实时背景模糊与自动反色，自动退化为高质感**实色/微半透明背板**（如有 `materialColor` 则直接作背景色）+ **精致 `1px` 描边** + **柔和悬浮阴影**，严禁卡顿掉帧 |

---

## 三、全量组件沉浸光感适配与耦合规范（22+ 官方控件）

### 3.1 顶部与底部悬浮延展层（极易遗漏的细节！）
- **顶部悬浮（Title Bar）**：使用 **`ULTRA_THIN`**；标题栏下方必须配一层延伸 **`+32 vp`** 的**渐变模糊层（Gradient Blur）**，染色与页面背景色统一，消除滚动内容切入标题栏的断层；若标题栏内嵌搜索框、子页签或分段按钮，**必须整区同步开启沉浸光感**保持顶部一体感。
- **底部悬浮（Bottom Tab）**：悬浮式胶囊高 **`56 vp`**，使用 **`THIN`**（满足 `barOverlap=true`、横向、底部三条件）；底部须配一层延伸 **`+16 vp`** 高于底部内容顶边的**渐变颜色蒙层（Color Gradient Scrim，匹配页面背景色，而非模糊层）**；支持指尖滑动切换页签时的光感形变交互。

### 3.2 组件级特殊耦合规则（官方实测要点）
| 组件 | 推荐档位 | 生效范围 | 必须遵守的耦合细则 |
|---|---|---|---|
| **Navigation 标题栏** | `ULTRA_THIN` | 顶部悬浮区 | 配合 `STACK` 叠层让内容透底；作用于返回键与非自定义菜单按钮；下方 `+32vp` 渐变模糊 |
| **底部悬浮页签（Tabs）** | `THIN` | 底部悬浮区 | 56vp 胶囊 + 下方 `+16vp` 渐变色蒙层；禁叠设 `barBackgroundColor` / `barBackgroundBlurStyle`；开启 `colorInvert` |
| **子页签 / 搜索框** | `ULTRA_THIN` / `THIN` | 顶部/底部悬浮区 | 与标题栏并置时必须同步启用沉浸光感 |
| **分段按钮（SegmentButton）** | `THIN` | 顶部/底部悬浮区 | 材质作用于**整体容器背板**；选中胶囊块须使用 **`< 20%` 不透明度**且距容器边缘内缩 **`4 vp`**；开启后支持手指拖拽滑块跟手切换（多选胶囊型不支持沉浸光感） |
| **按钮 / 状态按钮 / 操作块** | `ULTRA_THIN` / `THIN` | 仅限顶部标题栏或底部悬浮 TabBar 内 | 彩色悬浮按钮必须通过 **`materialColor`（带透明度）** 赋色，严禁设不透明 `backgroundColor`；启用 `lightEffect` 后取代默认按压态与悬停态 |
| **下拉按钮（Select）** | 按钮 `ULTRA_THIN` + 菜单 `THICK` | **全页面生效** | 触发按钮与下拉菜单材质独立控制；触发按钮默认开启 `interactive` + `lightEffect` |
| **开关（Toggle Switch）** | 组件内置预设 | **全页面生效** | 仅 `Switch` 与 `Button` 类型适配（`Checkbox` 未适配）；增添悬浮光感效果并支持**拖拽切换** |
| **滑动条（Slider）** | 组件内置预设 | **全页面生效** | 拖拽滑块触发**悬浮光感 + 发光粒子效果**（仅默认滑块样式生效） |
| **导航点（Swiper）** | `ULTRA_THIN` / `THIN` | 沉浸场景悬浮 | 包裹在光感胶囊容器内，支持超长滚动与 Symbol 图标替代圆点 |
| **菜单 / Toast / SnackBar / Popup / Tips / 索引条弹窗 / 文本选择菜单** | **`THICK`** | **全页面生效** | Menu 叠加非线性形变 + 边缘流光；索引条/Toast/文本选择菜单为默认开启；高对比度保障任意背景可读 |
| **弹出框（Dialog / PickerDialog / ActionSheet）** | **`ULTRA_THICK`** | **全页面生效** | 默认开启 + 非线性形变 + 边缘流光；严禁接近全屏超大弹窗开启（动效开销过高） |
| **半模态面板（BindSheet）** | **`ULTRA_THICK`** | **全页面生效** | **三大强约束**：① 面板内复杂嵌套卡片背景不透明度必须 **`< 60%`**；② 内嵌标题栏须同步沉浸光感（滚叠时用通用均匀模糊）；③ **关闭按钮必须同步开启沉浸光感** |

---

## 四、沉浸光感八大硬红线（违背即判定不合格）

1. **稀缺资源原则（面积与区域限制）**：严禁把沉浸光感铺满整页背景、铺满滚动列表中的大量普通卡片或非重叠内容块；除弹窗类与 `Slider / Toggle / Select` 外，通用组件**只允许在顶部悬浮标题栏与底部悬浮导航区**使用。
2. **严禁材质嵌套**：同一视图子树中**只允许最外层容器设置一次**沉浸光感材质；内层卡片改用半透明微层次（如 `<60%` 或 `<20%`），绝不玻璃叠玻璃。
3. **严禁重复模糊**：沉浸式材质已内置背景滤镜，**绝不可再叠加**普通毛玻璃/背景模糊滤镜（双重采样功耗暴增且画质发灰）。
4. **严禁不透明底色与冲突阴影遮盖**：
   - 启用材质的宿主容器底层背景必须为**透明（Transparent）**，赋色调色须使用带透明度的 `materialColor`（传入不透明色会完全杀掉滤镜）；
   - 默认自带空间阴影（`applyShadow=true`），如需自定义阴影必须先显式关闭材质默认阴影，避免双阴影脏污。
5. **严禁固定悬停在视频 / GIF / 高频动态画面之上**：实时逐帧采样折射与模糊会导致 GPU 功耗飙升与发热；动态视频层上的常驻控条改用深色渐变蒙层或实色轻浮层。
6. **严控自动反色（`colorInvert`）条件与范围**：仅在 `ULTRA_THIN` / `THIN` + 中高算力有效；前景文字/图标**必须绑定语义化可反色系统色 Token**（硬编码色值不会自动反色！）；仅包住必要标题/图标节点，禁止包住整个长列表。
7. **保持材质参数与子树稳定**：严禁在定时器或高频帧回调中反复修改 `style` / `materialColor` 或增删材质内子节点。
8. **材质几何边界与可视圆角严格对齐**：组件渲染形状（圆形/胶囊/圆角矩形）必须与材质裁剪半径完全一致，防止圆形图标或胶囊进度条外露矩形玻璃框。

---

## 五、跨渲染引擎还原契约（让 React / KMP / KuiklyUI / ArkTS / Flutter 长得一模一样）

> 不提供具体业务 Demo 代码，仅定义**各引擎必须映射到的底层渲染原语**，确保同一套 `tokens/immersive-light.spec.json` 在所有平台呈现一致的 HarmonyOS 7 沉浸光感气质：

| 光学层 | ArkTS / ArkUI（原生基准） | React / Web（CSS + Canvas/SVG） | Flutter（Impeller / Skia） | KMP（Compose Multiplatform） | KuiklyUI（跨端原生渲染） |
|---|---|---|---|---|---|
| **① 实时背景滤镜** | `uiMaterial.ImmersiveMaterial({ style })` 或 `hdsMaterial`（`ADAPTIVE`） | `backdrop-filter: blur(R) saturate(S) brightness(B)`，宿主背景透明 | `ClipRRect` + `BackdropFilter(ImageFilter.blur + ColorFilter.matrix)` | Android 12+/iOS/Desktop 用原生 `RenderEffect`/Metal/Skia blur（或 Haze 类分层模糊）；低版本自动降级 `SMOOTH` | 调用端侧平台模糊材质视图/backdrop 能力，低端机自动走 `SMOOTH` 降级 |
| **② 边缘光学折射** | 系统材质管线原生着色器计算 | 边缘 `1–2px` 亮色内描边 + 轻度局部高饱和 `backdrop-filter` 环边（或 WebGL/SVG displacement 弱折射），`THICK+` 关闭 | 自定义 `FragmentShader`（边缘径向 UV 微偏移采样）或内圈高光描边模拟 | `RuntimeShader`（AGSL/SkSL 边缘折射）或内描边双层亮边模拟 | 端侧支持着色器则启用微折射，否则用边缘微亮高光描边等效模拟 |
| **③ 高光与指尖点光源** | `lightEffect: { color }` + `interactive: true` | 指针/触控坐标驱动 CSS 变量 `--lx/--ly` 渲染顶部高光梯度 + 径向 `radial-gradient` 边缘流光 + 弹簧按压微缩放 | 触控手势坐标驱动 `RadialGradient` 边框/前景光晕 + `SpringSimulation` 弹性形变 | `pointerInput` 跟踪坐标驱动 `Brush.radialGradient` 描边高光 + `animateFloatAsState(spring)` | 触控回调驱动渐变高光层 + 物理弹簧缩放/形变 |
| **④ 赋色与反色** | `materialColor`（半透明）+ `colorInvert: true`（配合 `sys.color.*`） | 半透明叠层 `background` + 采样底层明度或主题态切换前景语义 Token（`font_primary` ↔ `font_on_primary`） | `DecoratedBox` 半透明叠色 + 滚动位置/采样亮度触发语义色平滑过渡 | 半透明 `background` 叠层 + 明度感知切换语义 `ColorScheme` | 半透明着色叠层 + 背景明暗感知切换前景语义 Token |
| **⑤ 延展渐变与降级** | 顶部 `GRADIENT_BLUR (+32vp)` / 底部 `渐变色蒙层 (+16vp)`；低算力 `SMOOTH` 自动降级 | 顶部 `mask-image` 渐隐模糊层 (`+32px`) / 底部线性渐变色蒙层 (`+16px`)；`@supports not (backdrop-filter)` 或 `prefers-reduced-transparency` 自动切 `SMOOTH` 实色 + 1px 描边 + 阴影 | 顶部渐进模糊 Shader / 底部 `LinearGradient` 蒙层；低端帧率探测自动切换 `SMOOTH` | 顶部渐变遮罩模糊 / 底部 `Brush.verticalGradient`；API <31 或省电模式自动切换 `SMOOTH` | 顶部渐变模糊 + 底部颜色渐变；依据设备算力档自动切换 `SMOOTH` 实底+描边+阴影 |
