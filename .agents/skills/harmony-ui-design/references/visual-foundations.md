# HarmonyOS 7 视觉基础规范（Visual Foundations）

> **原始官方依据**：
> - [`color.md`](../../../../docs/design-guides/01-general-foundations/visual-style/color.md) · [`dark-mode.md`](../../../../docs/design-guides/04-system-features-and-capabilities/system-features/dark-mode.md)
> - [`font.md`](../../../../docs/design-guides/01-general-foundations/visual-style/font.md) · [`typography.md`](../../../../docs/design-guides/01-general-foundations/visual-style/typography.md)
> - [`corner-radius-parameter.md`](../../../../docs/design-guides/01-general-foundations/visual-style/corner-radius-parameter.md) · [`interval-parameter.md`](../../../../docs/design-guides/01-general-foundations/visual-style/interval-parameter.md)
> - [`application-icon.md`](../../../../docs/design-guides/01-general-foundations/visual-style/application-icon.md) · [`system-icons.md`](../../../../docs/design-guides/01-general-foundations/visual-style/system-icons.md)
> - 机读 Token 文件：[`tokens/harmonyos-7.tokens.json`](../../../../tokens/harmonyos-7.tokens.json)

---

## 一、色彩系统（Color System）

### 1.1 世界观色调：宇宙蓝 + 雪域灰
- **宇宙蓝（Brand）**：Light `#0A59F7` / Dark `#317AF7`（穿戴 Dark `#1F71FF`），象征深邃苍穹与宇宙初开的纯净宁静，作为系统高亮色与交互焦点色。
- **雪域灰（Canvas Neutral）**：Light `#F1F3F5`（淡蓝色相冷灰，自然界无绝对黑也无绝对白），配合纯白卡片 `#FFFFFF` 烘托界面的洁净层次；Dark 模式基础页面画布统一收束为纯黑 `#000000`（`background_primary` / `background_secondary` 页面底色），并通过逐级明度抬升（`#191A1C` → `#202224` → `#2E3033`）替代投影表达 Z 轴层级。

### 1.2 三层 Token 架构（全 UI 库强制遵守）
1. **基础 Token（Foundation）**：`primary`、`on_primary`、`brand`、`container`、`background`。单个原色叠加 12 档透明度系数即可推导出完整阶梯，实现最小化色彩管理。
2. **语义 Token（Semantic）**：按用途锁定不可混用——文本（`font_*`）、图标（`icon_*`）、背景（`background_*`）、组件容器（`comp_*`）、交互事件（`interactive_*`）。**浅色与深色模式共用同一 Token 名称，仅切换底层色值**。
3. **控件私有 Token（Component）**：控件内部元素专属引用，严禁跨控件借用。

### 1.3 官方全量语义色表（ARGB 转换为 Hex / RGBA 通用基准）

| Token | 场景语义 | Light（常规） | Dark（常规） | 穿戴 Dark 差异 |
|---|---|---|---|---|
| `brand` | 品牌/主题高亮色 | `#0A59F7` | `#317AF7` | `#1F71FF` |
| `warning` | 一级警示/危险 | `#E84026` | `#D94838` | `#E84026` |
| `alert` | 二级警示/提醒 | `#ED6F21` | `#DB6B42` | `#ED6F21` |
| `confirm` | 确认/成功 | `#64BB5C` | `#5BA854` | `#64BB5C` |
| `font_primary` / `icon_primary` | 一级文本/图标（90%） | `rgba(0,0,0,0.90)` | `rgba(255,255,255,0.90)` | `#FFFFFF`（100%） |
| `font_secondary` / `icon_secondary` | 二级文本/图标（60%） | `rgba(0,0,0,0.60)` | `rgba(255,255,255,0.60)` | `rgba(255,255,255,0.66)` |
| `font_tertiary` / `icon_tertiary` | 三级文本/图标（40%） | `rgba(0,0,0,0.40)` | `rgba(255,255,255,0.40)` | 同常规 |
| `font_fourth` / `icon_fourth` | 四级/禁用文本图标（20%） | `rgba(0,0,0,0.20)` | `rgba(255,255,255,0.20)` | 同常规 |
| `font_emphasize` / `icon_emphasize` | 高亮文本/图标 | `#0A59F7` | `#317AF7` | `#5EA1FF` |
| `icon_sub_emphasize` | 高亮辅助图标（40%） | `rgba(10,89,247,0.40)` | `rgba(49,122,247,0.40)` | `rgba(94,161,255,0.40)` |
| `font_on_primary` / `icon_on_primary` | 反色一级（仅用于高亮色/图片上） | `#FFFFFF` | `#FFFFFF` | `#FFFFFF` |
| `font_on_secondary` / `icon_on_secondary` | 反色二级（60%） | `rgba(255,255,255,0.60)` | `rgba(255,255,255,0.60)` | `rgba(255,255,255,0.66)` |
| `font_on_tertiary` / `font_on_fourth` | 反色三级/四级 | `rgba(255,255,255,0.40)` / `0.20` | 同左 | 同左 |
| `background_primary` | 一级页面实色背景 | `#FFFFFF` | `#000000`（浅灰参考表记 `#E5E5E5` 前景对映；页面实底为纯黑） | `#000000` |
| `background_secondary` | 二级页面/分组底色 | `#F1F3F5` | `#191A1C`（通用页面暗底亦收敛为 `#000000`） | `#000000` |
| `background_tertiary` | 三级实色抬升背景 | `#E5E5EA` | `#202224` | — |
| `background_fourth` | 四级实色抬升背景 | `#D1D1D6` | `#2E3033` | — |
| `comp_background_primary` | 白色/卡片组件底色 | `#FFFFFF` | `#202224` | — |
| `comp_background_primary_contrary` | 常亮组件底色 | `#FFFFFF` | `#E5E5E5` | — |
| `comp_background_gray` | 灰底组件背景 | `#F1F3F5` | `#E5E5EA` | — |
| `comp_background_secondary` | 控件二级半透明底（10%） | `rgba(0,0,0,0.10)` | `rgba(255,255,255,0.10)` | — |
| `comp_background_tertiary` | 控件三级半透明底（5%） | `rgba(0,0,0,0.05)` | `rgba(255,255,255,0.05)` | — |
| `comp_background_emphasize` | 控件高亮底色 | `#0A59F7` | `#317AF7` | `#1F71FF` |
| `comp_emphasize_secondary` / `tertiary` | 20% / 10% 高亮底色 | `rgba(10,89,247,0.20)` / `0.10` | `rgba(49,122,247,0.20)` / `0.10` | `rgba(31,113,255,0.20)` / `0.10` |
| `comp_background_neutral` | 中性高亮底色 | `#000000` | `#FFFFFF` | — |
| `comp_divider` | 分割线（20%） | `rgba(0,0,0,0.20)` | `rgba(255,255,255,0.20)` | 同常规 |
| `interactive_hover` | 悬停叠层（5%） | `rgba(0,0,0,0.05)` | `rgba(255,255,255,0.05)` | — |
| `interactive_pressed` / `interactive_click` | 按压/点击叠层（10%） | `rgba(0,0,0,0.10)` | `rgba(255,255,255,0.10)` | — |
| `interactive_focus` / `interactive_active` | 获焦/激活色 | `#0A59F7` | `#317AF7` | — |
| `interactive_select` | 选中叠层（20%） | `rgba(10,89,247,0.20)` | `rgba(49,122,247,0.20)` | — |

> **关键禁忌**：
> - `onPrimary` 系列严禁直接用于常规页面底色之上，仅限用于高亮强调容器、深色遮罩或图片/媒体表面。
> - 页面级背景（`background_*`）严禁使用半透明色，避免多窗口重叠透出底层混乱色块。

### 1.4 对比度与深色模式人因红线（来自华为人因实验 + WCAG）
- **常规主要文本（正文、一级列表）**：
  - 浅色模式推荐 **≥ 4.5:1**（最低 3:1）
  - 深色模式推荐 **≥ 5:1**（最低 3:1）
- **大字号（≥17fp 或 ≥15fp 粗体）、二级辅助文本、功能图标**：推荐 **≥ 3:1**（一般 1.9:1–3:1；**< 1.9:1 严禁**）。
- **活动态可交互控件背板 vs 页面背景**：对比度 **≥ 2.2:1**。
- **多色语义区分与色盲无障碍**：相邻或表意不同的两种色彩，色彩差异 **ΔEuv ≥ 20**（且经色盲模拟后仍须满足 ΔEuv ≥ 20）。
- **深色模式防眩光与合成后对比度门禁（极易被忽视的规范）**：
  - 文本与暗底对比度**不得超过 17.6:1**（15.7:1–17.6:1 为一般，**>17.6:1 判定不合格**）——这就是为什么鸿蒙深色模式主文字为 `#E5FFFFFF`（90% 白）而非刺眼的纯白 100% 叠纯黑（21:1）；
  - **可交互文字/图标按钮按实际合成像素核验**（浅底正文/标签 `≥ 4.5:1`、图标 `≥ 3:1`）。局部固定背板、品牌按钮和公共状态层都按最终背板成对选择前景语义色。覆盖关键控件在实际深浅主题下的悬停、指针或键盘按压、获焦与选中等可达状态，记录每项字形或图标核心对底色的最低实测对比度。
  - 小图片、图标背板对比度建议 **≤ 15.7:1**；
  - 深色模式下**严禁**出现黑白跳转页面或大面积纯白图片/底板；
  - 层级靠**明度阶梯**表达（越近越亮），而非依赖在纯黑底上不可见的投影；语义色保持色相一致，仅适度提亮/微调饱和度。

---

## 二、鸿蒙黑体与文本排版（HarmonyOS Sans & Typography）

### 2.1 鸿蒙黑体（HarmonyOS Sans）
- **本地归档资产**：[`resources/fonts/harmonyos-sans/`](../../../../resources/fonts/harmonyos-sans/)（包含 `HarmonyOS_Sans.ttf`、`HarmonyOS_Sans_SC.ttf`、`HarmonyOS_Sans_TC.ttf`、`HarmonyOS_Sans_Condensed.ttf`、`HarmonyOS_Sans_Italic.ttf` 及阿拉伯语系变体）。
- **美学与人因特征**：现代屏显秩序与人文笔意平衡——大字面率、均匀灰度、底部简洁收笔、复杂笔画避让；拉丁字母大开口与均衡字宽实现中西文宫格视觉统一。
- **9 档字重 + 可变字体轴（VF）**：`Thin (100)`、`UltraLight (200)`、`Light (300)`、`Regular (400)`、`Medium (500)`、`SemiBold (600)`、`Bold (700)`、`Heavy (800)`、`Black (900)`；另含 `Condensed`（空间受限版面）与 `Italic`（英文人文强调）。
- **OpenType 字体特性**：支持等宽数字 `tnum`（仪表盘、时钟、金额、列表对齐数字强烈推荐开启）、变宽数字 `pnum`、上下标 `sups/subs/sinf`、分数 `frac/numr/dnom`、大写变换 `case`、连字 `liga`、全半宽 `fwid/hwid`、竖排 `vert`。

### 2.2 官方 15 级文本排版阶梯（五大场景类别）

| 场景类别 | Token | 字重 | 手机 / 平板 / 折叠 | PC（更紧凑） | 穿戴（Watch） | 典型用途 |
|---|---|---|---|---|---|---|
| **展示 Display** | `Display_L` | Light (300) | `56 vp` | `54 vp` | `56 vp` | 天气温度、计算器结果等大视觉焦点数值 |
| **展示 Display** | `Display_M` | Light (300) | `48 vp` | `46 vp` | `48 vp` | 中型核心数据展示 |
| **展示 Display** | `Display_S` | Light (300) | `38 vp` | `36 vp` | `38 vp` | 紧凑型核心数据展示 |
| **标题 Title** | `Title_L` | Bold (700) | `30 vp` | `28 vp` | `30 vp` | 一级大标题栏主标题（强调型） |
| **标题 Title** | `Title_M` | Bold (700) | `24 vp` | `22 vp` | `24 vp` | 模块大标题、重点弹窗大标题 |
| **标题 Title** | `Title_S` | Bold (700) | `20 vp` | `18 vp` | `20 vp` | 二级标准标题栏主标题、弹窗标题 |
| **副标题 Subtitle** | `Subtitle_L` | Medium (500) | `18 vp` | `16 vp` | `18 vp` | 板块内容子标题、卡片主标题 |
| **副标题 Subtitle** | `Subtitle_M` | Medium (500) | `16 vp` | `14 vp` | `16 vp` | 列表项主标题、按钮/Tab 强调文案 |
| **副标题 Subtitle** | `Subtitle_S` | Medium (500) | `14 vp` | `12 vp` | `14 vp` | 列表分组子标题、紧凑导航标签 |
| **正文 Body** | `Body_L` | Medium (500) | `16 vp` | `14 vp` | `16 vp` | 强调型正文、列表主文本 |
| **正文 Body** | `Body_M` | Regular (400) | `14 vp` | `14 vp` | `14 vp` | 常规长篇正文、列表辅助说明 |
| **正文 Body** | `Body_S` | Regular (400) | `12 vp` | `14 vp` | `12 vp` | 紧凑辅助文本、时间戳、次要元数据 |
| **说明 Caption** | `Caption_L` | Medium (500) | `12 vp` | `12 vp` | `12 vp` | 角标文字、图片注释、芯片/标签文案 |
| **说明 Caption** | `Caption_M` | Medium (500) | `10 vp` | `9 vp` | `10 vp` | 底部页签（竖屏）小图标下方短标签 |
| **说明 Caption** | `Caption_S` | Medium (500) | — | — | `8 vp` | 仅穿戴极小辅助刻度标注 |

### 2.3 排版引擎与细节规则
- **单页收敛**：同一页面文本样式层级建议控制在合理数量内（基础正文组件规范建议不超过 3 类核心样式组合），避免字号/字重/颜色滥用。
- **必须支持系统大字体缩放**：优先使用弹性行高与流式容器，禁止固定像素高度裁切放大文字。
- **标点与混排精修**：
  - 行首标点缩进（左书名号/左引号光学齐边）、行首标点禁则（句号/逗号/右括号不落行首）、行尾标点悬挂、连用标点挤压；
  - 中西文/数字混排保留自动光学间距（或在文案层用规范半角空格）；
  - 段落防止**行尾孤字成行**；中文长文支持两端对齐，英文碎片化 UI（弹窗/标语/导航）**禁止连字符断词**（左对齐保单词完整），密集长文窄栏可按音节边界断词（行末 ≥3 字符、行首 ≥2 字符）；
  - 小语种（泰语、阿拉伯语、印地语等含上下附标语种）必须放宽行高防裁切。

---

## 三、圆角参数体系（Corner Radius）

### 3.1 两条铁律
1. **同层统一**：同一功能层级、同类型控件/容器必须采用完全一致的圆角半径。
2. **层级正相关**：视觉与空间层级越高、体量越大，圆角半径越大（`半模态/弹出框 32vp > 按钮/菜单 20vp > 卡片/内容容器 16vp > 图片/图标 8vp > 标签/角标 4vp`）。
   - **同心嵌套公式（跨端通用推论）**：内层元素圆角 $R_{\text{inner}} = \max(4\text{vp},\; R_{\text{outer}} - \text{padding})$，避免内外弧度打架。

### 3.2 五大常用圆角档位与官方 16 级全量 Token 表

| 常用档位 | 数值 | 官方 Token | 典型场景 |
|---|---|---|---|
| **超小圆角** | `4 vp` | `corner_radius_level2` | 标签、角标、小型状态标识、线形数据条 |
| **小圆角** | `8 vp` | `corner_radius_level4` | 图片、图标背板、小尺寸容器、列表内模块 |
| **系统通用圆角** | `16 vp` | `corner_radius_level8` | 通知卡片、普通内容卡片、中型面板 |
| **大圆角** | `20 vp` | `corner_radius_level10` | 按钮、菜单、选项卡、功能入口、常用交互控件 |
| **超大圆角** | `32 vp` | `corner_radius_level16` | 半模态面板、弹出框、顶层浮层、重点展示容器 |

**全量圆角阶梯**：`corner_radius_none (0)` · `level1 (2)` · `level2 (4)` · `level3 (6)` · `level4 (8)` · `level5 (10)` · `level6 (12)` · `level7 (14)` · `level8 (16)` · `level9 (18)` · `level10 (20)` · `level11 (22)` · `level12 (24)` · `level13 (26)` · `level16 (32)` · `level18 (36)`（全圆胶囊使用 `height / 2` 或 `9999`）。

---

## 四、间隔参数体系（Interval / Spacing）

### 4.1 基本法则
- **4vp / 8vp 栅格基数**：所有内边距与间距优先取 4vp / 8vp 倍数（精细文本间可用 2vp、穿戴可用 6vp）。
- **层级区分间距**：越独立的高层级模块间隔越大；同类元素间距统一；严格遵守设备安全边距避免内容贴边。
- **卡片内容留白**。下表的屏幕边距和卡片间隔各有用途。普通内容卡、图文卡、通栏封面和设置行的内边距按[信息分组和实际可用宽度](./philosophy.md#怎样决定卡片内边距)选择。圆角半径与内边距分别确定。

### 4.2 多设备屏幕边缘间隔（Margin）

| 边距方向 | 手机 | 折叠屏 | 平板 | 智慧屏 | 穿戴 | PC | 智能座舱 |
|---|---:|---:|---:|---:|---:|---:|---:|
| **左右边距** | `16 vp` | `24 vp` | `32 vp` | `48 vp` | `26 vp` | `40 vp` | `48 vp` |
| **顶部安全边距** | `36 vp` | `36 vp` | `36 vp` | `27 vp` | `20 vp` | 窗口标题区 | 系统态栏 |
| **底部安全边距** | `28 vp` | `28 vp` | `28 vp` | `27 vp` | `20 vp` | 窗口底边 | 导航热区 |

### 4.3 典型元素与文本间隔
- **泛手机**：卡片间 `12 vp`；有明显边界控件间（上下/左右）`16 vp`；无明显边界控件间（上下/左右）`8 vp`；主次文本上下 `2 vp`、左右 `8 vp`。
- **智慧屏**：有边界控件间 `24 vp`；无边界普通 `12 vp` / 较小 `8 vp`；五级文本段落间隔 `32 / 24 / 16 / 8 / 4 vp`。
- **穿戴**：典型元素间距 `6 / 8 / 12 / 26 vp`；文本间距 `2 / 6 / 12 / 16 vp`。
- **官方全量 Padding Token**：`Padding_level0 (0)` 至 `Padding_level36 (72)` 按 2vp 步进覆盖（跳过 14/15 之间的 level14-15、level24、level31，完整键值见 `tokens/harmonyos-7.tokens.json`）。

---

## 五、HarmonyOS Symbol 与应用图标

### 5.1 HarmonyOS Symbol（系统符号图标）
- **本地归档资产**：[`resources/symbols/HMSymbol.ttf`](../../../../resources/symbols/HMSymbol.ttf) + [`name_map_new.json`](../../../../resources/symbols/name_map_new.json)（534 个语义符号，含 118 对 RTL `mirror_unicode`）+ [`layer_config.json`](../../../../resources/symbols/layer_config.json)（4,834 条分层定义）。
- **字体属性**：具备字号与无极字重变化，与文本混排（`SymbolSpan` 概念）自动对齐基线并随 `fp` 同步缩放；独立图标（`SymbolGlyph` 概念）默认宽高等于 `fontSize`（如 `24vp → 24×24vp`）。
- **几何绘制标准**：标准网格 **`24×24 vp`**，主体在 **`22×22 vp`** 内；标准描边 **`1.5 vp`**（复杂图形 **`1.3 vp`**），圆头端点，断口宽度 **`1.3 vp`**，外圆角 **`3 vp`**、内圆角 **`1.5 vp`**；禁用斜线 45° 左上至右下平直切断（断口 1.3vp）；角标尺寸 **`8 vp`**（状态符号加圆形背板，面性图标免背板）。
- **三种颜色渲染策略**：
  1. `SINGLE`（单色）：仅生效第一色；
  2. `MULTIPLE_OPACITY`（分层透明）：第一层 100%、第二层 50%；
  3. `MULTIPLE_COLOR`（多色）：按图层顺序映射多色（常用于底部页签选中态）。
- **语义对齐与缺失字形兜底铁律**：优先从 `resources/symbols/name_map_new.json` 精确匹配语义符号；**严禁用毫不相干的 Symbol 凑数顶替**（例如用网格图标代替蓝牙、用视频图标代替音量！）。若目标语义字形未收录于本地字体表，必须按 **`24×24 vp` 网格、`1.5 vp` 圆头描边、`3 vp` 外圆角** 的官方 Symbol 几何规范绘制等效单色/双层矢量 SVG 图标兜底。
- **9 种官方符号动效策略**：出现、消失、弹跳（如底部页签选中向下轻弹）、缩放、替换、快速替换（交叉淡化）、脉冲、可变颜色（如 Wi-Fi 信号层级逐层点亮）、禁用（斜线覆写）。

### 5.2 应用图标规范
- **三大原则**：简洁优雅、极速达意、细腻质感（光影体积感 + 透光细腻感）。
- **光照与渐变方向**：严格**自上而下光源（上浅下深）** + 背景板微弱光感勾边；严禁斜向渐变、上深下浅或高反差撞色渐变。
- **交付规格**：`1024×1024 px` **双层（前景 + 不含透明像素的正方形背景）PNG**，不自行裁圆角（由各端系统统一裁切遮罩，前景勿紧贴四角）。电脑 Dock 悬停在光标对角线生成前景动态阴影；智慧屏深色观影场景配合光学聚焦动效。
