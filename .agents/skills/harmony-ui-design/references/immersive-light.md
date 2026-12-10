# HarmonyOS 7 沉浸光感（Immersive Light / 炫彩透光）完整设计、光学与跨端规范

> **多源官方与源码依据（双源校准）**：
> 1. **华为官方设计语言**：[`immersivelight.md`](../../../../docs/design-guides/01-general-foundations/visual-style/immersivelight.md)（`immersivelight-0000002612101053`）+ `docs/design-guides/02-components/` 22 个控件耦合规范；
> 2. **华为官方 API 与 HDS 视效规范**（29 篇全量归档于 `docs/immersive-light-specs/`）：[`arkts-apis-uimaterial.md`](../../../../docs/immersive-light-specs/arkts-apis-uimaterial.md)（API 26 `uiMaterial`）、[`ui-design-hdsmaterial.md`](../../../../docs/immersive-light-specs/ui-design-hdsmaterial.md)（`hdsMaterial`）、[`ui-design-hdseffect.md`](../../../../docs/immersive-light-specs/ui-design-hdseffect.md)（`hdsEffect` 点光源/双边流光/按压阴影）、[`ts-universal-attributes-filter-effect.md`](../../../../docs/immersive-light-specs/ts-universal-attributes-filter-effect.md)（`materialFilter` 绘制序）、[`js-apis-uieffect.md`](../../../../docs/immersive-light-specs/js-apis-uieffect.md) 与 5 篇 `ui-design-visual-effect-*` 指南；
> 3. **OpenHarmony 2025–2026 图形引擎实证参数**：`openharmony/graphic_graphics_effect`（`ge_frosted_glass_effect.cpp`、`ge_point_light_shader.cpp`、`ge_sdf_edge_light_shader.cpp`、`ge_contour_diagonal_flow_light_shader.cpp`）与 `openharmony/arkui_ace_engine`（`ui_material.cpp`、`ui_material_filter_creator.cpp`）；
> 4. **机读光学规范**：[`tokens/immersive-light.spec.json`](../../../../tokens/immersive-light.spec.json)。

---

## 一、美学本质与边界：为什么既不是“平庸毛玻璃”，也不是“苹果液态玻璃”

**HarmonyOS 7 沉浸光感（系统设置名为「炫彩透光」）站在两条错误路径的正中央**：

1. **区别于传统平庸毛玻璃（Generic 2021 Glassmorphism）**：
   - 传统毛玻璃 = 单一 `blur(20px)` + 均质灰白半透明底色 + 死板均匀 `1px` 白边。在深色照片上叠加半透明白底会直接混成**脏灰泥块**，毫无通透发光质感与光场交互。
   - **HarmonyOS 7 沉浸光感** = **双尺度模糊 + 非线性三次曲线提亮与高饱和晕染（`BlurVibrancy` / `bgKBS`，饱和度最高 `2.3×`）+ SDF 窄边微浮雕折射 + 随底色变色的方向性双瓣高光 + 3D 多组件点光源互动**。
2. **区别于 Apple Liquid Glass（iOS 26 / macOS 26 液态玻璃）**：

| 核心维度 | HarmonyOS 7 沉浸光感（Immersive Light） | Apple Liquid Glass（严禁错抄） |
|---|---|---|
| **物理隐喻** | **「光穿过柔雾水晶介质 + 多组件 3D 光场共生」**——主角是**光（提亮、晕染、点光源、流光、粒子）** | **「高透明液态光学透镜 / 水滴」**——主角是**厚玻璃透镜畸变与液滴融合** |
| **中心通透与模糊** | **五档全部保留柔和模糊 + 亮度底座抬升与高饱和润色**；即使 `ULTRA_THIN` 均衡档也是 `bgBlur = 10 vp`（强档 `5 vp`），`THICK / ULTRA_THICK` 将亮度底座抬至 `80%–88%` 并用 `2.3×` 饱和度温柔吸收环境色——**可读性与洁净光感优先** | 常规浮层中心近乎 `0` 模糊全透明，直接透出锐利背景并靠强烈光学弯曲区分边界 |
| **边缘光学特征** | **克制的 SDF 窄边微浮雕折射（`embossNeg` 内折阴影 + `embossPos` 外折环境光）+ 随底色提亮的双瓣方向高光（`DiagonalFanMask`）**，丝缎般轻盈内敛 | 大范围厚透镜鱼眼弯曲、明显棱镜色散与厚重白光液泡边 |
| **标志性交互** | **3D 指尖点光源（`pointLight` / `lightEffect`）**：手指按压/移动不仅让当前控件内部泛光，还会**照亮相邻控件朝向光源的边框（`BORDER` / `DEFAULT_FEATHERING_BORDER`）**；弹窗叠加**双边周长流光（`DUAL_EDGE_FLOW_LIGHT`）**；滑块叠加**发光粒子** | 强调水滴粘连分裂（Metaball）、液滴放大透镜弹跳与陀螺仪倾角镜面反光 |
| **克制与边界** | **严格稀缺资源**：除弹窗与 `Slider/Toggle/Select` 外，仅在顶部标题栏与底部悬浮页签生效；`BindSheet` 在中算力自动降级 `SMOOTH` | 全系统大面积通透液态玻璃覆盖 |

> **铁律**：在 React / Flutter / KMP / KuiklyUI 中还原 HarmonyOS 7 时，**既严禁用发灰的平面 `backdrop-filter + 1px 灰白边` 冒充 `EXQUISITE`，也严禁做成 0 模糊强鱼眼畸变的 Apple Liquid Glass 仿品！**

---

## 二、鸿蒙沉浸光感光学管线解剖（来自 Rosen `GEFrostedGlass` 与 `uiMaterial` 源码实证）

在 HarmonyOS 底层绘制序 **`materialFilter → backgroundFilter → compositingFilter → foregroundFilter`** 中，高算力 `EXQUISITE` 沉浸材质由 **6 层精确光学原语**合成（`GENTLE` 与 `SMOOTH` 按算力逐层收敛）：

1. **第 1 层 · 双尺度背景模糊 + 非线性发光提亮（`BlurVibrancy` + `bgKBS`）**：
   - 使用 `blurParams = (bgBlur, edgeBlur)` 双缓冲（主面柔雾 + 边缘折射专用缓冲）；
   - 通过三次亮度曲线 **`c' = cubic·c³ + quad·c² + K·c + B`** 与非对称三通道饱和度 **`Sat(S, bgPos, bgNeg)`**（亮度权重 `[0.241, 0.692, 0.067]`）塑形色彩；
   - **去脏灰关键机制**：浅色 `THICK`（Menu/Toast）将底层噪点压缩至 **`K = 0.196`**、把洁净亮度底座抬升至 **`B = 0.80`** 并施以 **`S = 2.3×` 饱和度**；`ULTRA_THICK`（Dialog/BindSheet）压至 **`K = 0.10, B = 0.88, S = 2.3×`**（深色锚定 **`K = 0.10, B = 0.12, S = 2.0×`**）。因此深色照片上的浅色浮层呈现**洁净带环境微彩的丝绒柔光**，绝不发灰发脏！
2. **第 2 层 · SDF 窄边内折阴影（`embossNeg`）**：
   - 在超椭圆/圆角矩形 SDF 边界内侧极窄带沿法线向内微偏移采样，经亮度加权 `CompareBlend` 叠出细腻的晶体厚度暗线。
3. **第 3 层 · SDF 窄边外折环境光（`embossPos`）**：
   - 沿 SDF 外法线向外微偏移采样背景色并经 `ApplyKBS` 提亮，将胶囊外缘色彩柔和吸入玻璃倒角。
   - **重要源码规则**：当设置带不透明度的 `materialColor`（`alpha > 0`）赋色时，系统自动将 `weightsEmboss` 归零，使彩色光感按钮呈现纯净通透的染色晶体质感而非脏边。
4. **第 4 层 · 随底色变色的双瓣方向高光（`DiagonalFanMask ∩ EdgeBandAA`）**：
   - 绝不是全周均匀的 `1px` 白色实线！高光沿对角双瓣（如左上与右下 `(-1, 1)`，或上下 `(0, -1)` 扇区 `75°–120°` 羽化）分布，且颜色由**当前玻璃底色经 `ApplyKBS(hlK, hlB, hlS)` 提亮增饱和生成**——亮处如丝光流转，暗侧自然隐没。
5. **第 5 层 · 空间轻盈投影（`applyShadow`）与自动反色（`colorInvert`）**：
   - 官方实测标准投影参数（`ui_material.cpp`）：**模糊半径 `26 vp`、Y 偏移 `+8 vp`、色值 `rgba(5, 5, 5, 0.08)`（`0x14050505`）**——极轻盈的悬浮空气感，严禁重黑阴影；
   - `colorInvert` 仅在 `ULTRA_THIN / THIN` + 中高算力生效，开启时材质底层强制切入浅色提亮基底以保证动态前景反色稳定，前景文字/图标必须绑定语义色 Token。
6. **第 6 层 · 鸿蒙独有「多组件 3D 光场交互」（`lightEffect` + `hdsEffect`）**：
   - **指尖 3D 点光源（`pointLight` / `lightEffect`）**：基于 G2 连续超椭圆凸起高度场 `h = sqrt(2r|d| - d²)` 与 Blinn-Phong（`shininess = 8.0`）二次衰减计算，单组件支持最多 **12 个并发光源**；按压/滑动时在当前控件内形成大面积柔和光晕，并同步点亮相邻控件面向触点的边框（`BORDER` / `CONTENT` / `BORDER_CONTENT` / `DEFAULT_FEATHERING_BORDER`）。受光控件**不可额外设静态 `borderWidth/borderColor`**，否则覆盖点光源边效；不建议用于高速滚动容器内。
   - **双边边缘流光（`DUAL_EDGE_FLOW_LIGHT`）**：以容器上边中点为 `0.0`、逆时针按周长归一化比值驱动双光带沿轮廓流转（如双色 `#1AD0F1` / `#FFA4E5`、`4000ms` 循环，智慧屏 TV 不生效），常用于弹窗、菜单与 AI 交互聚焦。
   - **按压光影（`PressShadowType`）**：`BLEND_GRADIENT`（椭圆径向白渐变：中心 85% 透明白 → 边缘不透明白）与 `BLEND_WHITE`（15% 透明白叠层）。
   - **交互微形变（`interactive`）与发光粒子（`Slider`）**：按压向触点方向轻盈弹性舒展回弹；滑块拖拽释放光点粒子。

---

## 三、源码校准后的三维自适应矩阵（5 厚度 × 3 强度 × 3 算力）

### 3.1 五档材质厚度实测基准（均衡档 Balanced · `Transparency4` 为默认，括号为强/弱档模糊）

| 厚度档位 | 典型组件 | Rosen `bgBlur`（强 / **均衡** / 弱）与均衡 `edgeBlur` | Rosen 浅色 `bgKBS` 摘要（`K / B / S`） | Rosen 深色 `bgKBS` 摘要（`K / B / S`） | Web 无着色器均衡档近似 |
|---|---|---|---|---|---|
| **`ULTRA_THIN`** | 顶部独立胶囊/圆形操作按钮、顶栏耦合搜索、子页签、Select 触发器（支持 `colorInvert`） | `5 / 10 / 20 vp`，均衡边缘 `20 vp` | 强 `1.44 / 0.07 / 1.2`<br>均 `0.91 / 0.50 / 1.5` | 强 `0.84 / 0.08 / 1.2`<br>均 `0.38 / 0.13 / 1.5` | `blur 10px` + `saturate 1.65` + Light 亮提 `1.14` / 超薄柔雾 `rgba(255,255,255,0.16)`。Dark `rgba(28,34,44,0.32)`。边缘缓冲 `20 px`，`≤1px` 方向高光边 |
| **`THIN`** | 底部 `56vp` 悬浮页签胶囊、底部独立悬浮搜索、悬浮分段按钮、悬浮主按钮（支持 `colorInvert`） | `12 / 12 / 24 vp`，均衡边缘 `1 vp` | 均 `0.91 / 0.50 / 1.5` | 均 `0.38 / 0.13 / 1.5` | `blur 12px` + `saturate 1.65` + Light 亮提 `1.18` / 轻雾 `rgba(255,255,255,0.24)`。Dark `rgba(28,33,42,0.40)`。边缘缓冲 `6 px`，`≤1px` 方向双瓣高光发丝边与极轻内折暗线 |
| **`REGULAR`** | 符合材质使用条件的局部悬浮信息容器，使用稳定语义前景色 | `12 / 20 / 40 vp`，均衡边缘 `1 vp` | 均 `0.30 / 0.71 / 1.5` | 均 `0.38 / 0.13 / 1.5` | `blur 20px` + `saturate 1.5` + Light 亮提 `1.20` / `rgba(255,255,255,0.62)`。Dark `rgba(34,37,43,0.62)` |
| **`THICK`** | 全页非驻留小浮层（Menu、Select 下拉菜单、Toast、SnackBar、Popup、Tips、索引条浮泡、文本选择菜单） | `12 / 25 / 50 vp`，均衡边缘 `1 vp` | 均 `0.196 / 0.80 / 2.3` | 均 `0.31 / 0.18 / 1.6` | `blur 25px` + `saturate 2.3` + Light 亮提 `1.34` / 透彩丝光雾 `rgba(255,255,255,0.78)`。Dark `rgba(34,38,46,0.78)`。`≤1px` 发丝边保留暗底环境彩 |
| **`ULTRA_THICK`** | 大面积高信息密度浮层（Dialog、PickerDialog、ActionSheet、BindSheet） | `12 / 25 / 50 vp`，均衡边缘 `1 vp` | 均 `0.10 / 0.88 / 2.3` | 均 `0.10 / 0.12 / 2.0` | `blur 25px` + `saturate 2.3` + Light 亮提 `1.34` / `rgba(255,255,255,0.88)`。Dark `rgba(31,32,36,0.86)`。洁净阅读底板与柔彩微透 |

> 参数读取 [光学 Token](../../../../tokens/immersive-light.spec.json)。复现 Rosen 管线时使用 `rosen_grounded_params` 的完整数值，其中 `B` 是亮度曲线常量项。用基础滤镜近似时从 `cross_engine_balanced_reference` 读取 Web 滤镜半径、亮提、饱和度及 `luminous_veil_*` 蒙层参数。浅色 `THICK` 的 `B = 0.80` 与 Web 蒙层 alpha `0.78` 分属各自管线。用亮、暗和彩色底图验收薄档透彩、厚档洁净和深色五档的透光阶梯。

### 3.2 三档算力等级的真实视觉分水岭（`MaterialLevel`）

| 算力等级 | 真实管线差异（不可混为一谈！） | 典型视觉辨识特征 |
|---|---|---|
| **`EXQUISITE`（高算力·精美）** | 完整 6 层：双尺度模糊 + 非线性 `BlurVibrancy` + **SDF 窄边微浮雕折射（`embossNeg`/`embossPos`）** + **随底色变色的双瓣方向高光** + **3D 指尖点光源与邻边照亮** + 边缘流光/弹性形变 + `colorInvert` + `26vp` 轻盈投影 | 通透发光、边缘有细腻立体玻璃倒角与流动微光、触摸泛光并点亮邻边；**仅靠静态 `backdrop-filter: blur()` 达不到此档！** |
| **`GENTLE`（中算力·轻柔）** | 单路模糊 + `bgKBS` 提亮润色 + 仅强档保留轻柔顶/底微光边（**关闭 SDF 边折射浮雕**）+ `colorInvert` + `26vp` 投影；**官方源码特例：`BindSheet` 在 `GENTLE` 设备自动降级为 `SMOOTH`** | 柔和洁净的高饱和磨砂玻璃，无明显 3D 倒角折射；常规纯 CSS `backdrop-filter` 默认处于此档水平 |
| **`SMOOTH`（低算力·流畅）** | 关闭实时背景滤镜与自动反色，退化为高质感**实色/微半透明背板**（有 `materialColor` 则直接作背景色）+ **克制 `1px` 细描边** + **`26vp / offsetY 8vp` 轻盈投影** | 零 GPU 采样抖动、高对比锐利、绝对流畅省电 |

按渲染能力、组件特例和减少透明度设置解析**实际档位**，将它同时传给材质面、顶栏延展、边缘着色及反色处理。`SMOOTH` 使用静态渐变或背板，停止这些层的实时模糊、采样及关联光效。展示当前档位的标签随实际输出更新。校准面板可同时展示请求档位与最终档位，便于核对回退。

---

## 四、顶/底悬浮区结构与常见走样纠偏（基于真实跨端评测教训）

1. **顶部悬浮区（Title Bar）**：
   - **绝不是整条压在屏幕顶端的深灰/白灰模糊矩形条！**
   - 正确结构为：**① 背景层**：标题栏下方延伸 `+32 vp` 的**真多段渐进模糊（Progressive Gradient Blur）**——越靠近顶边模糊半径越大、向下平滑衰减至 `0`，无可见硬边界；在**平板/PC 分栏结构**中，该渐进模糊层**仅限内容区列宽内生效，严禁横跨污染浅色侧边栏**！**② 操作控件层**：返回键、多选胶囊、搜索/更多等图标按钮**各自包裹在独立的圆形或胶囊 `ULTRA_THIN` 沉浸光感容器内**，而非裸图标直接浮在灰条上；标题文字随底图明暗通过 `colorInvert` 语义色自适应切换。
   - 若标题栏内嵌搜索框、子页签或分段按钮，整区同步开启沉浸光感保持一体。贴合顶部的搜索随顶栏使用 `ULTRA_THIN`，位于底部悬浮区的独立搜索使用 `THIN`。
2. **底部悬浮区（Bottom Tab）**：
   - `56 vp` 悬浮式光感胶囊（`THIN`，满足 `barOverlap=true`、横向、底部），**允许两侧按场景分离独立圆形光感操作钮**（如搜索、筛选、快捷切换）。
   - 下方 `+16 vp` 渐变色蒙层必须**轻盈克制**，绝不可做成厚重不透明底雾把卡片在进入胶囊下方之前就彻底遮没——必须让下方滚动内容真实穿过玻璃胶囊底部并触发微折射与色彩晕染！
3. **其余 22+ 控件耦合硬指标**：
   - **分段按钮（SegmentButton）**：材质施于整体背板（`THIN`）；选中胶囊块不透明度 **`< 20%`** 且距容器边缘内缩 **`4 vp`**；支持手指拖拽跟手切换（多选胶囊型不支持沉浸光感）。
   - **彩色悬浮按钮**：必须用带透明度的 `materialColor` 赋色（且自动关闭边折射保持纯净色泽），严禁设不透明 `backgroundColor`；启用 `lightEffect` 后替代传统实色按压/悬停态。
   - **下拉按钮（Select）**：触发器 `ULTRA_THIN`（默认开 `interactive` + `lightEffect`）与下拉菜单 `THICK` 独立控制，全页生效。
   - **开关（Toggle Switch）**：全页生效，悬浮光感 + 拖拽切换（`Checkbox` 未适配）。
   - **滑动条（Slider）**：全页生效，默认滑块拖拽触发悬浮光感 + **发光粒子**。
   - **Menu / Toast / SnackBar / Popup / Tips / 索引条浮泡 / 文本选择菜单**：`THICK` 全页生效；Menu 叠加非线性形变 + 边缘流光。
   - **Dialog / PickerDialog / ActionSheet / BindSheet**：`ULTRA_THICK` 全页生效；**BindSheet 三大强约束**：① 内嵌复杂卡片背景不透明度 **`< 60%`**；② 内嵌标题栏同步沉浸光感（滚叠时用均匀模糊）；③ 关闭按钮同步沉浸光感（且 `GENTLE` 算力下整个面板降级 `SMOOTH`）。

---

## 五、沉浸光感八大硬红线（违背即判定不合格）

1. **稀缺资源原则**：严禁铺满全屏画布、严禁铺满长列表普通卡片；非弹窗与非 `Slider/Toggle/Select` 的通用组件**仅允许在顶部悬浮标题栏与底部悬浮导航区**使用。
2. **严禁材质嵌套**：同一视图子树**仅最外层设置一次**；内层卡片改用半透明微层次（`< 60%` / `< 20%`），严禁玻璃叠玻璃。
3. **严禁重复模糊**：严禁在沉浸材质上再叠 `backgroundBlurStyle` / `backgroundEffect`。
4. **严禁不透明底色与冲突边框/阴影**：宿主容器底层必须透明（`Transparent`）；赋色用半透明 `materialColor`；自定义阴影前必须关闭 `applyShadow`；受点光源照亮的节点禁设静态 `borderWidth/borderColor`。
5. **严禁固定悬停在视频 / GIF / 高频动态画面之上**：改用深色渐变蒙层或实色轻浮层。
6. **严控 `colorInvert` 生效条件**：仅 `ULTRA_THIN / THIN` + 中高算力 + 语义系统色 Token（严禁硬编码十六进制）；仅包住必要文字/图标节点。
7. **禁止用扁平发灰毛玻璃冒充 `EXQUISITE`，禁止做成强鱼眼 Apple Liquid Glass**：必须达到提亮去灰、方向微光边与点光源互动三项标志性特征。
8. **材质参数稳定与圆角对齐**：严禁在高频定时器中改 `style/materialColor`；裁剪圆角与可视圆角 100% 一致。

---

## 六、五大渲染引擎 `EXQUISITE` 高保真还原配方（杜绝“仅做平庸 CSS 模糊”）

> 不存放业务 Demo 代码，以下定义各引擎达到**真正 `EXQUISITE` 鸿蒙沉浸光感**必须组合的底层渲染原语，并与 `tokens/immersive-light.spec.json` 参数一一对应：

| 光学与交互层 | ArkTS / ArkUI（原生基准） | React / Web（CSS + SVG / WebGL） | Flutter（Impeller / Skia） | KMP（Compose Multiplatform） | KuiklyUI（跨端原生渲染） |
|---|---|---|---|---|---|
| **① 双尺度模糊 + 防脏灰提亮色散（`BlurVibrancy`）** | `uiMaterial.ImmersiveMaterial({ style })` 或 `hdsMaterial`（`ADAPTIVE`） | `backdrop-filter: blur(R) saturate(1.65–2.3) brightness(1.14–1.34)`：薄档保持超薄柔雾（`0.16–0.24`）留住透彩，`THICK` Light 须 `saturate(2.3) + brightness(1.34)` + 透彩丝光雾 `0.78`（严禁 `≥0.84` 死灰平板）让暗图彩光柔和渗出，深色五档逐档拉开透光与 `K/B/S` 阶梯；高阶场景可用 WebGL 完整跑 `bgKBS` 三次曲线 + `Sat` | `FragmentShader` 实现 `GEFrostedGlass` 完整三次 `BlurVibrancy` + `bgKBS` 与非对称 `Sat`；中端降级 `BackdropFilter(ImageFilter.blur + ColorFilter.matrix)` 抬亮增饱和 | Android 13+ AGSL / Desktop+iOS SkSL `RuntimeShader` 跑 `GEFrostedGlass` `bgKBS`；中端用 `RenderEffect` + `ColorMatrix` 亮度/饱和度矩阵 | 桥接端侧 Rosen / Metal / AGSL `FrostedGlass` 着色器；中端走平台模糊 + 亮度和饱和度矩阵 |
| **② SDF 窄边微浮雕折射 + 方向性双瓣高光边** | 原生 `GEFrostedGlass`（`embossNeg` + `embossPos` + `DiagonalFanMask`） | **严禁用均匀 `1px solid` 灰白边，也严禁画 `2–3px` 厚重不透明白框！**① 极轻内阴影叠窄内折暗线；② `mask-composite: exclude` 渲染 **`≤1px` 发丝级对角双瓣/顶底方向渐变高光环**（`mix-blend-mode: screen / plus-lighter` 吸收底色）；③ `ULTRA_THIN/THIN` 可在 `4–5px` 窄边叠克制微折射，严禁全中心鱼眼畸变 | `FragmentShader` 基于 SDF 采样 `sdfNormal` 计算 `embossNeg`、`embossPos` 与 `DiagonalFanMask ∩ EdgeBandAA` 随底色提亮描边；形状用 `ContinuousRectangleBorder` | `RuntimeShader` 沿超椭圆 SDF 计算窄边微浮雕与方向双瓣高光；降级时用 `drawWithContent` 绘制方向性 `Brush.sweepGradient` / `linearGradient` 细亮环 | 端侧着色器计算 SDF 窄边微浮雕与方向双瓣高光；无着色器环境用方向渐变描边 + 轻内阴影等效 |
| **③ 3D 指尖点光源联动邻边 + 克制周长双边流光 + 速度耦合粒子** | `lightEffect: { color }` + `hdsEffect.HdsEffectBuilder().pointLight / shaderEffect(DUAL_EDGE_FLOW_LIGHT)` | **① 同组容器共享指针变量 `--px/--py`** 驱动本钮内部泛光与相邻兄弟钮面向光源侧边受光；**② `DUAL_EDGE_FLOW_LIGHT` 必须按圆角矩形真实周长弧长参数化并克制贴边收敛**（优先 SVG `<rect>` 动画 `stroke-dasharray / stroke-dashoffset` + 内裁切柔晕：`1.5–2.2px` 光核 + `5–8px` 克制晕染，深底外晕透明 `≤0.42`、纯白底做对比微调以保证亮/暗双底全周持续可见，**严禁溢出卡片外的刺眼赛博霓虹光团或旋转 `conic-gradient`**）；**③ 滑块粒子必须速度耦合**（实时 `dx/dt` 与方向驱动发射频次、初速、尾迹长度与反向翻转 + 衰减，严禁快慢/反向拖完全一致的固定点阵） | 容器级共享手势坐标传入 `GEPointLight` `FragmentShader`（多组件边框照亮与 Blinn-Phong 衰减）+ `PathMetric` 等弧长贴边克制双光带 + 速度耦合粒子系统 + `SpringSimulation` | 父容器 `pointerInput` 广播全局触点坐标，子项通过 AGSL/SkSL 点光源着色器受光 + `PathMeasure` 等弧长贴边周长流光 + 速度耦合粒子生命周期 | 容器级触控坐标广播驱动自身泛光与相邻控件侧边受光，配合等弧长贴边克制轮廓流光与速度耦合粒子发射器 |
| **④ 合成坐标最差对比 `colorInvert` + 顶栏真渐进模糊 + `26vp` 轻投影** | `Navigation` `STACK` + `GRADIENT_BLUR (+32vp)` + 原生子树反色 + `applyShadow=true`（`26vp / Y+8vp / 0x14050505`） | **① 合成坐标多点最差对比反色**：跨明暗混合底图的长底栏/胶囊**严禁采单中心点，也严禁按非线性 RGB 加权均值直接拍板**！须在合成后坐标逐项做线性化 sRGB（WCAG）多点采样，**分别计算深/浅语义前景的最差对比度（`min(C_dark)` vs `min(C_light)`）选更安全者**，配施密特回滞防抖（`L>0.62 / L<0.48` 或 `≥0.5` 对比余量），仅当两者皆不达标（正文 `<4.5:1` / 图标 `<3:1`）或跨域不可读时补温和局部兜底蒙层；**② 顶部 3–4 层阶梯渐进模糊**（平板/PC 仅限内容列宽）；**③ 统一 `0 8px 26px rgba(5, 5, 5, 0.08)`** 空气感投影 | 顶部用 `VariableRadiusBlur` 着色器；合成坐标线性化多点最差对比 + 回滞切语义色；统一 `BoxShadow(blurRadius: 26, offset: Offset(0, 8), color: Color(0x14050505))` | 顶部用阶梯渐变模糊 `Modifier`（仅主内容列）；子项线性化多点最差对比 + 回滞切 `ColorScheme`；映射 `26dp / Y+8dp / 0x14050505` | 顶部调用渐进模糊或分层模糊蒙层，子项线性化多点最差对比反色并统一映射 `26vp / +8vp / 8%` 空气感投影 |
| **⑤ 三档降级契约** | 系统按 `getGlobalMaterialLevel()` 自动切换 `EXQUISITE / GENTLE / SMOOTH`（`BindSheet` 中算力降 `SMOOTH`） | `EXQUISITE`：全套提亮润色 + 方向双瓣环边 + 窄边微折射 + 多组件点光源；`GENTLE`：常规提亮 `backdrop-filter`（关微折射与邻边点光）；`SMOOTH`（`@supports not (backdrop-filter)` / `prefers-reduced-transparency` / 低配开关）：实底 + 细描边 + `26px` 投影 | 旗舰机跑全套 `FragmentShader`；中端降级 `BackdropFilter`（`BindSheet` 降 `SMOOTH`）；低端或降帧自动切 `SMOOTH` 实底+描边+投影 | 支持 `RuntimeShader` 跑 `EXQUISITE`；普通 `RenderEffect` 跑 `GENTLE`；Android <12 或省电模式切 `SMOOTH` | 按设备算力档自动切换 `EXQUISITE / GENTLE / SMOOTH` 三套 Token，严禁低端机强开多通道着色器 |

做光学校准时在**同一视口、同一底图裁切与同一容器坐标**切算力档位，随后用另一张底图重测。开关窄边层并对照内折暗线、迎光侧与背光侧、容器中心和轮廓外的像素。用带细纹理的底图检查强、均衡、弱档的模糊与边带变化，再用自然照片检查环境透彩。启用减少透明度或低配回退后，实测材质面和延展层（含伪元素）的实际滤镜状态或着色器采样，并核对界面档位标签。
