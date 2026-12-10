# 跨语言 / 跨 UI 库设计翻译契约（Cross-Framework Bridge）

> **仓库铁律**：本仓库不存放特定语言或框架的业务 Demo 实现代码，但通过本契约将同一套 HarmonyOS 7 视觉 Token、沉浸光感光学层级、物理弹簧与多模态交互行为，精确映射到 **React (Web/RN)、KMP (Compose Multiplatform)、KuiklyUI、ArkTS (ArkUI) 与 Flutter** 五大技术栈的原生设计原语，保证不同技术栈产出的界面具有高度一致的鸿蒙美学基因。

---

## 一、五端基础能力与设计原语总映射表

| 设计维度 | 鸿蒙设计规范原语 | ArkTS / ArkUI（原生参考） | React / Web（CSS / DOM / SVG） | Flutter（Skia / Impeller） | KMP（Compose Multiplatform） | KuiklyUI（跨端原生渲染） |
|---|---|---|---|---|---|---|
| **密度无关尺寸** | `vp`（8vp/4vp 栅格） | `vp`（默认单位） | `px`（CSS 参考像素，1vp ≈ 1px @ 1x CSS） | 逻辑像素 `double`（1vp = 1 logical px） | `dp`（1vp = 1.dp） | `Float` 逻辑像素（端侧映射 dp/pt/vp） |
| **字体缩放单位** | `fp`（随系统大字体缩放） | `fp` | `rem`（锚定根字号 + `clamp()` 保护上限） | `TextScaler` / `MediaQuery.textScalerOf`（卡片限 `≤1.3×`） | `sp`（配合 `LocalDensity.fontScale` 上限裁剪） | 逻辑字号 + 宿主字体缩放回调（遵守卡片 `≤1.3×` 上限） |
| **系统字体** | HarmonyOS Sans 可变字重（100–900 + `tnum`） | 默认内置 `HarmonyOS Sans` | `@font-face` 加载本地 `resources/fonts/harmonyos-sans/`；数字加 `font-variant-numeric: tabular-nums` | `pubspec` 注册 `HarmonyOS Sans`；数字加 `FontFeature.tabularFigures()` | `FontFamily` 加载多字重/可变 TTF；`fontFeatureSettings = "tnum"` | 注册端侧自定义字体资源，数值文本启用等宽数字特性 |
| **系统图标** | HarmonyOS Symbol（24vp / 1.5vp 线宽 / 三色策略 / 9 动效 / RTL 镜像） | `SymbolGlyph` / `SymbolSpan` + `$r('sys.symbol.*')` | 加载 `resources/symbols/HMSymbol.ttf` + `name_map_new.json` 码位（RTL 切 `mirror_unicode`），多色分层可用 SVG 双层着色 + CSS 动画 | 加载 `HMSymbol.ttf`（`IconData` 映射 `name_map_new.json`）或分层矢量 `CustomPaint`/SVG，RTL 启用 `matchTextDirection` | 加载 `HMSymbol.ttf` 或分层 `ImageVector`，RTL 读取 `mirror_unicode` 或镜像变换 | 通过字体图标 / 分层矢量映射官方 Symbol 名称与码位，RTL 自动切镜像码位 |
| **语义色与深浅色** | 3 层 Token（Foundation → Semantic → Component），浅/深同名切值 | `$r('sys.color.*')` + `ThemeControl` | CSS Custom Properties（`--hm-brand` 等）+ `prefers-color-scheme` / `data-theme` 切全量语义表 | `ThemeExtension<HarmonyColors>` 挂入 `ThemeData.light/dark` 完整映射语义 Token | `CompositionLocalProvider(LocalHarmonyColors)` 映射 Light/Dark 语义 Token | 全局响应式主题对象映射 Light/Dark 语义色表（严禁在组件内硬编码十六进制） |
| **连续圆角层级** | `4 / 8 / 16 / 20 / 32 vp` + 同心嵌套 | `borderRadius`（连续曲率） | `border-radius`（进阶可用 SVG/CSS `clip-path` 或 `corner-shape` 模拟超椭圆连续曲率） | `RoundedSuperellipseBorder` / `ContinuousRectangleBorder`（优先于普通 `BorderRadius`！） | `RoundedCornerShape`（或自定义平滑超椭圆 `Shape`） | 平台连续圆角属性（或标准圆角严格按 `4/8/16/20/32` 阶梯对齐） |
| **沉浸光感材质** | 5 档厚度 × 3 档强度 × 3 档算力 + `BlurVibrancy` 防发灰提亮 + SDF 窄边微浮雕 + 方向双瓣高光 + 3D 点光源/邻边照亮 + `26vp` 轻投影（区别于苹果强鱼眼液态玻璃） | `uiMaterial.ImmersiveMaterial` / `hdsMaterial` + `hdsEffect`（`pointLight` / `DUAL_EDGE_FLOW_LIGHT`） | 高饱和提亮 `backdrop-filter(blur+saturate+brightness)` + 方向双瓣渐变环边（禁死板 `1px` 灰白边）+ 共享指针变量驱动泛光与邻边受光 + 真多段渐进模糊顶栏（`+32px`）+ `0 8px 26px rgba(5,5,5,0.08)` 投影；`SMOOTH` 降级实底+描边+阴影 | `FragmentShader` 复刻 `GEFrostedGlass`（`bgKBS` + SDF 窄边微浮雕 + `DiagonalFanMask`）与 `GEPointLight` 邻边受光 + `ContinuousRectangleBorder`；中端降级 `BackdropFilter`（`BindSheet` 降 `SMOOTH`） | Android 13+ AGSL / Desktop+iOS SkSL `RuntimeShader` 跑 `GEFrostedGlass` + 点光源着色器；中端降 `RenderEffect` + `ColorMatrix`；API <31 或省电切 `SMOOTH` | 桥接端侧 Rosen / Metal / AGSL 光感材质与点光源着色器；按算力档切换 `EXQUISITE / GENTLE / SMOOTH`，统一映射官方 `26vp/+8vp/8%` 投影 |
| **物理弹簧动效** | `interpolatingSpring(stiffness, damping, mass, velocity)` + 贝塞尔标准/减速曲线 | `curves.interpolatingSpring` / `springMotion` / `cubicBezierCurve` | Web Animations / Motion 弹簧物理引擎（传 `stiffness`/`damping`/`mass`/`velocity`），简单补间用 `cubic-bezier(0.4,0,0.2,1)` / `(0,0,0.4,1)` | `SpringSimulation(SpringDescription(mass, stiffness, damping))` + `Cubic(0.4, 0, 0.2, 1)` | `spring(stiffness, dampingRatio)` + `CubicBezierEasing(0.4f, 0f, 0.2f, 1f)` | 端侧物理弹簧插值器（透传刚度/阻尼/初速）+ 标准贝塞尔曲线 |
| **一镜到底转场** | 共享元素 / 共享容器 / 共享动势 | `geometryTransition` + `NavDestination` | View Transitions API / FLIP 布局插值 | `Hero` + 自定义 `PageRouteBuilder` 共享容器动画 | `SharedTransitionLayout` (`sharedElement` / `sharedBounds`) | 共享几何转场动画 + 容器宽高圆角连续补间 |
| **响应式断点** | `xs/sm/md/lg/xl`（320/600/840/1440）× 纵向高宽比 `0.8/1.2` + 4/8/12 栅格 | 窗口回调 `on('windowSizeChange')` + `GridRow/GridCol` | CSS Container Queries / Media Queries（以**当前窗口/容器宽**为基准，最大 `2220px`） | `LayoutBuilder`（以当前窗口约束为准而非仅看屏幕尺寸） | `WindowSizeClass` / `BoxWithConstraints`（按 600/840/1440 dp 切分栏与侧导航） | 容器实时宽高回调 + 断点驱动的栅格列数/边距/导航形态切换 |
| **安全区与导航条** | 顶部状态栏/挖孔 + 底部 **`28 vp`** 导航条避让 + 沉浸底色延伸 | `expandSafeArea` / `ignoreLayoutSafeArea` | `env(safe-area-inset-*)` + 沉浸底色全出血 + 滚动底端额外 `28px` padding | `MediaQuery.padding`（背景全出血，`SafeArea` 仅包交互控件，底端列表留 `28` 逻辑像素） | `WindowInsets.safeDrawing` / `navigationBarsPadding()`（背景全出血，交互控件避让） | 桥接宿主安全区 Insets，保证背景延伸至状态栏/导航条下方而操作区严格避让 |
| **多模态事件归一** | 触控 / 鼠标 / 触控板 / 键盘 / 焦点 / 遥控统一语义 | `onClick` / `onHover` / `bindContextMenu` / `focusable` | Pointer Events + `:hover` + `onContextMenu`（右键）+ `tabIndex`/`:focus-visible` + `Ctrl+Wheel` 缩放 | `MouseRegion` + `GestureDetector(onSecondaryTap)` + `Focus` / `Shortcuts` / `Listener(PointerSignalEvent)` | `pointerInput` + `hoverable` + `onContextClick` + `focusable` / `onKeyEvent` | 统一点击/长按/右键/悬停/滚轮/焦点分发器，PC 端强制补齐右键菜单与悬停反馈 |

---

## 二、跨框架一致性校验清单（设计输出必含六要素）

当本 Skill 指导 React、KMP、KuiklyUI、ArkTS 或 Flutter 设计任意页面或组件时，**绝不可只给模糊形容词（“做个毛玻璃”“现代简洁”）**，输出的设计方案必须完整包含以下 6 项语言无关的精确契约：

1. **理念定位（One Harmonious Universe）**：明确信息主次、直觉操作路径与该设备上的差异化策略。
2. **Token 绑定清单**：直接引用 `tokens/harmonyos-7.tokens.json` 中的精确语义色（含 Light & Dark 双态）、15 级排版 Token、圆角档位（`4/8/16/20/32vp`）与多设备安全边距。
3. **沉浸光感决策与降级方案**：
   - 明确哪些悬浮边界组件启用材质、对应哪一档厚度（`ULTRA_THIN` / `THIN` / `REGULAR` / `THICK` / `ULTRA_THICK`）；
   - 明确配套延展层（顶栏 `+32vp` 渐变模糊、底栏 `+16vp` 渐变色蒙层、半模态内卡 `<60%`、分段按钮选中 `<20%` 内缩 `4vp`）；
   - 明确 `colorInvert` 语义色绑定及 `EXQUISITE / GENTLE / SMOOTH` 请求档位和实际档位。按 [沉浸光感的降级契约](./immersive-light.md#32-三档算力等级的真实视觉分水岭materiallevel) 将实际档位应用到材质面和延展层，并核验材质嵌套与视频覆盖。
4. **组件解剖与尺寸红线**：给出精确高度、宽度上限（浮层 `≤400vp` / 按钮组与分段 `≤448vp` / 半模态 `480vp`）、热区底线（手机 `≥48vp` / PC `≥5mm` / 座舱 `≥15.4mm` / 电视 `≥4cm`）与全部交互态（常规/悬停/按压/选中/获焦/禁用）。
5. **响应式与多端演化路径**：说明在 `sm (<600)` → `md (600–840)` → `lg (840–1440)` → `xl (≥1440)`（及折叠悬停/横竖屏/深浅色）下，导航、分栏、网格列数与弹窗形态如何自动演化。
6. **动效与多模态交互契约**：给出弹簧/贝塞尔参数、时长上限（短 `≤150ms` / 中 `≤250ms` / 长 `≤350ms` 且满足全屏转场下限 `≥200–300ms`）、`touch down` 即时响应、一镜到底衔接关系与键鼠/焦点/无障碍大字体兜底。

---

## 三、五大技术栈常见“走样陷阱”与纠偏指南

| 技术栈 | 常见失真陷阱（导致“不像鸿蒙”） | 鸿蒙美学纠偏原则 |
|---|---|---|
| **React / Web** | ① 把 Tailwind 默认重阴影 + 1px 灰边框套到所有卡片上；② **平庸毛玻璃/死灰平板/塑料白边陷阱**：仅用 `backdrop-filter: blur(22px)` + 低饱和灰白底，或把 `ULTRA_THIN/THIN` 叠 `>0.25` 线性白雾、`THICK` 叠 `≥0.84` 死白蒙层导致暗图闷灰失去环境彩、或画 `2–3px` 厚重不透明白框；③ **单点反色、刺眼霓虹与假粒子陷阱**：长底栏只采单中心点或用非线性 RGB 均值拍板、把双边流光做成溢出边界的刺眼赛博霓虹或旋转 `conic-gradient`、滑块粒子用与拖动速度无关的固定点阵；④ **仿苹果陷阱**：做成 0 模糊强鱼眼液态泡；⑤ 忽视 `28vp` 导航条避让与 `tabular-nums` | 卡片用雪域灰 `#F1F3F5` + 纯白 `16vp` 圆角轻隔离；`EXQUISITE` 严格对齐 `tokens/immersive-light.spec.json` 单一真源（薄档 `0.16–0.24` 透彩、`THICK` `0.78` 丝光雾 + `saturate 2.3` + `brightness 1.34` 让环境色柔透）、`≤1px` 发丝级方向双瓣高光环、共享指针坐标邻边点光、SVG 等弧长贴边克制双边流光（亮/暗底分别校准防过曝）+ 速度耦合粒子生命周期、合成坐标线性化多点最差对比 `colorInvert`（比对深/浅墨最差对比度 + 回滞 + 兜底蒙层）、真多段渐进模糊顶栏（仅限内容列宽）+ 独立圆形/胶囊动作钮、轻盈 `26px` 投影与三档降级 |
| **Flutter** | ① 沿用 Material 3 水波纹（`InkWell` Ripple）、FAB 强投影和方形 Checkbox；② 用普通圆角代替连续曲率超椭圆；③ 仅叠一层普通 `BackdropFilter` 未用 `FragmentShader` 还原 `BlurVibrancy` / 方向微光边与点光源；④ 列表用 Android 发光边缘而非弹簧过界 | 替换水波纹为 `interactive_pressed`（10%）或 3D 点光源 `lightEffect`；Checkbox 改圆形；容器用 `ContinuousRectangleBorder`；高算力用 `FragmentShader` 复刻 `GEFrostedGlass` 提亮去灰与窄边微浮雕（切忌仿苹果强鱼眼），`BindSheet` 中算力自动降 `SMOOTH`；滚动用 `BouncingScrollPhysics` |
| **KMP (Compose)** | ① 默认 Material 3 动态粉紫覆盖宇宙蓝+雪域灰纯净感；② Android 传统 `80dp` 实色底栏未演进为 `56vp` 悬浮光感胶囊；③ 仅做普通背景模糊缺 `RuntimeShader` 提亮与点光源邻边受光；④ 忽略平板/桌面悬停与右键归一 | 锁定鸿蒙语义 `ColorScheme`（宇宙蓝 `#0A59F7` / Dark `#317AF7` + 雪域灰 `#F1F3F5` + Dark 防眩 `#E5FFFFFF`）；底部采用 `56dp` 悬浮胶囊 + 轻盈 `+16dp` 渐变蒙层；AGSL/SkSL `RuntimeShader` 还原 `bgKBS` 提亮润色、方向微光边与点光源邻边照亮；Desktop 补齐小圆角、外描边、右键菜单与焦点阴影 |
| **KuiklyUI** | ① 一套固定宽度硬撑折叠屏与平板；② 高端机与低端机硬开同强度模糊引发发热，或未区分 `EXQUISITE / GENTLE / SMOOTH`（把平庸模糊当精美档）；③ 忽视 `vp/fp` 与宿主字体放大联动 | 接入窗口实时尺寸按 `600/840/1440` 切分栏与列数（按钮/浮层锁 `448/400vp` 上限）；按算力分级切换 `EXQUISITE`（含提亮润色/微浮雕/点光）/ `GENTLE`（`BindSheet` 降 `SMOOTH`）/ `SMOOTH`；接入宿主安全区 Insets 避让导航条与挖孔 |
| **ArkTS (ArkUI)** | ① 在 `Navigation` 内容区或非 `BarPosition.End` 区域设 `systemMaterial` 静默不生效；② 叠加 `backgroundColor(Color.White)` / `backgroundBlurStyle` 遮盖材质，或在 `pointLight` 受光节点设静态 `borderWidth/borderColor` 覆盖边缘点光；③ 开启 `colorInvert` 却硬编码 `#000000` | 严守官方生效范围（顶栏 `BarStyle.STACK`、底栏 `barOverlap=true + BarPosition.End`、全页弹窗及 `Slider/Toggle/Select`）；宿主背景置 `Color.Transparent`，调色用带透明度 `materialColor`（注意 `alpha>0` 自动关边浮雕），前景绑定 `$r('sys.color.*')`，关闭默认材质用 `uiMaterial.Material.empty`，多组件点光与双边流光用 `hdsEffect.HdsEffectBuilder` |
