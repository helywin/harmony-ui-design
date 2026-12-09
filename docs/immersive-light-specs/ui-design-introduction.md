---
title: "UI Design Kit简介"
object_id: "ui-design-introduction"
catalog: "harmonyos-guides"
category_path: ["HarmonyOS 7 技术规范", "沉浸光感与UI Design Kit"]
source_url: "https://developer.huawei.com/consumer/cn/doc/harmonyos-guides/ui-design-introduction"
source_format: "api-html-to-md"
version: "V256"
synced_at: "2026-12-09T08:29:23Z"
---

# UI Design Kit简介

# UI Design Kit简介

UI Design Kit（UI设计套件）是华为提供的符合HarmonyOS Design System规范的UI界面开发套件集合。通过提供多样式的扩展组件、丰富的光影效果，支撑开发者高效构建高端精致的界面（参见[HarmonyOS设计理念](https://developer.huawei.com/consumer/cn/doc/design-guides/design-concepts-0000001795698445)），确保应用在HarmonyOS全场景设备上达成一致的视觉体验与设计品质，遵循[HarmonyOS设计规范](https://developer.huawei.com/consumer/cn/doc/design-guides/general_overview-0000001929599380)。

| **扩展组件** | **光影效果** | **多设备适配** |
| --- | --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ac/v3/c9Lc1LRUQ-u_2sYxmCofIw/zh-cn_image_0000002801147406.png?HW-CC-KV=V1&HW-CC-Date=20261209T083000Z&HW-CC-Expire=31536000000&HW-CC-Sign=B05FA7715D29D2F6A1C4314C207385455097B09B2E303DC3FE2743E4647A1C13) 多样化的组件样式 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b6/v3/Wp0kM_2jQuCDeMUN6Ssn-g/zh-cn_image_0000002829707265.png?HW-CC-KV=V1&HW-CC-Date=20261209T083000Z&HW-CC-Expire=31536000000&HW-CC-Sign=29D5A01D74A9DF0FB9162D68F90B8468BBD9A154D3197342025A7390E692B97E) 丰富UI界面光影 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fe/v3/qJzb9OTOSdeiz70OrELPcg/zh-cn_image_0000002829747205.png?HW-CC-KV=V1&HW-CC-Date=20261209T083000Z&HW-CC-Expire=31536000000&HW-CC-Sign=06E4E605B2824F5CC26C0D16E6AF0B50503FBF214023B257B2973EDBCECBF39B) 全场景一致体验 |

#### 功能全景

#### 

### 增强型UI组件

| 组件分类 | 组件描述 |
| --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b4/v3/Om-RaWGJSiWm47k8FR8L5Q/zh-cn_image_0000002801307356.png?HW-CC-KV=V1&HW-CC-Date=20261209T083000Z&HW-CC-Expire=31536000000&HW-CC-Sign=A9A65D0B66FD714CC258FA57AA85FE120D5C07EC4419EA259828FC5BBF521494) **[组件导航（HdsNavigation/HdsNavDestination）](https://developer.huawei.com/consumer/cn/doc/harmonyos-guides/ui-design-navigation-dynamic-blur)** | 提供HdsNavigation组件作为路由导航的根视图容器，HdsNavDestination作为子页面的根容器，实现灵活跳转操作；扩展标题栏交互，支持动态模糊与菜单气泡。 |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9d/v3/6jpn8A-sTn6_BgJITat6Ag/zh-cn_image_0000002801147408.png?HW-CC-KV=V1&HW-CC-Date=20261209T083000Z&HW-CC-Expire=31536000000&HW-CC-Sign=36F8222432A49D0578EFB05DE9F4ECDD994A94DC94605621BF8956904713310C) **[侧边栏（HdsSideBar）](https://developer.huawei.com/consumer/cn/doc/harmonyos-guides/ui-design-sidebar-overlay-mode)与[侧边栏菜单（HdsSideMenu）](https://developer.huawei.com/consumer/cn/doc/harmonyos-guides/ui-design-side-menu)** | 侧边栏：提供可显隐的侧边栏容器，支持自定义内容区。 侧边栏菜单：配套菜单组件支持一、二级菜单样式及新消息红点提醒。 |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f7/v3/ypPilkHRRtejsv4dYTWDKg/zh-cn_image_0000002829707267.png?HW-CC-KV=V1&HW-CC-Date=20261209T083000Z&HW-CC-Expire=31536000000&HW-CC-Sign=EC2A67B02CF9A4A919099FAB05F73053D791A49D0DCA468A4005BE1C320D1815) **[底部页签（HdsTabs）](https://developer.huawei.com/consumer/cn/doc/harmonyos-guides/ui-design-hds-tabs-split-line)** | 支持视图切换，提供分割线动态显隐、背景模糊、图标出血及半屏居中布局等增强样式。 |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a8/v3/oFlcsXzjRpSY--jtPUT5PA/zh-cn_image_0000002829747207.png?HW-CC-KV=V1&HW-CC-Date=20261209T083000Z&HW-CC-Expire=31536000000&HW-CC-Sign=7D5E589C18AA96B9CE05AB731886D9A1A4C874571D0D8CDF2C10B83E47785976) **[即时操作（HdsSnackBar）](https://developer.huawei.com/consumer/cn/doc/harmonyos-guides/ui-design-snackbar-resident-notification)与[核心操作栏（HdsActionBar）](https://developer.huawei.com/consumer/cn/doc/harmonyos-guides/ui-design-actionbar-main-buttons)** | 即时操作：提供非模态通知组件，支持图文展示与快速操作按钮，用于轻量化交互反馈。 核心操作栏：组合多个按钮，支持主按钮展开/收起的联动动效。 |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9b/v3/H00tnyOeQ1ygep9-Hipp1Q/zh-cn_image_0000002801307358.png?HW-CC-KV=V1&HW-CC-Date=20261209T083000Z&HW-CC-Expire=31536000000&HW-CC-Sign=2F292E53CF8648B61B78BF31A11418AC388922BDFBF823C10809B32B6AFAA2CF) **[列表（HdsListItem）](https://developer.huawei.com/consumer/cn/doc/harmonyos-guides/ui-design-set-hds-slide-horizon-listitem)** | 封装高端卡片样式，内置横滑删除动效，适配多设备系统风格。 |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6e/v3/Jvcf9dMvSuOIpEzXksgq-w/zh-cn_image_0000002801147410.png?HW-CC-KV=V1&HW-CC-Date=20261209T083000Z&HW-CC-Expire=31536000000&HW-CC-Sign=89C4BA0AB85DFC22DEF5E60D921AC44E8460849F7BF924288D7BF11BBA0406A1) **[应用内多窗（MultiWindowEntryInAPP）](https://developer.huawei.com/consumer/cn/doc/harmonyos-guides/ui-design-multiwindowentryinapp)** | 单应用多窗口入口，支持自定义图标、背板颜色与大小，实现多窗并行。 |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/aa/v3/QDFKX3zZSAilFSuVnPJHiA/zh-cn_image_0000002829707269.png?HW-CC-KV=V1&HW-CC-Date=20261209T083000Z&HW-CC-Expire=31536000000&HW-CC-Sign=325CA916D4493C3C8172B1A9D6CBC02A0965F6B2F7DC9B9DE1232D8D4E3A2E49) **[颜色选择器（HdsColorPicker）](https://developer.huawei.com/consumer/cn/doc/harmonyos-guides/ui-design-color-picker-favorites)** | 提供颜色选择与收藏管理功能的组件，支持网格、光谱和滑块三种颜色选择模式。 |

#### 

### HDS沉浸视效

| 光效功能 | 功能描述 |
| --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f6/v3/_JfbN6YaRZiiyvXv4BKN6A/zh-cn_image_0000002829747209.png?HW-CC-KV=V1&HW-CC-Date=20261209T083000Z&HW-CC-Expire=31536000000&HW-CC-Sign=AAB90015D054E6C990311EF24335ED9713FAB64EAB628573497D6F65ED8420C4) **[物理光感系统](https://developer.huawei.com/consumer/cn/doc/harmonyos-guides/ui-design-visual-effect-point-light)** | 提供点光源、边缘流光及背景流光。特有“自带背景双边流光”接口，完美适配胶囊组件与屏幕边缘发光场景。 |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c5/v3/gTh7K-sZT8Oo0vO3jJ8bow/zh-cn_image_0000002801307360.png?HW-CC-KV=V1&HW-CC-Date=20261209T083000Z&HW-CC-Expire=31536000000&HW-CC-Sign=0F3E0410D0AD4DB9534BB6DB8CF1DEEA9F47455B6AE92EB3A3CC6006D3FDC2B8) **[按压交互阴影](https://developer.huawei.com/consumer/cn/doc/harmonyos-guides/ui-design-visual-effect-background-color)** | 提供按压阴影接口，自动计算组件在按压交互时的背景色变化效果，增强触控真实感。 |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fe/v3/c04fStmITV2MOydNd4O01Q/zh-cn_image_0000002801147412.png?HW-CC-KV=V1&HW-CC-Date=20261209T083000Z&HW-CC-Expire=31536000000&HW-CC-Sign=64449FD7B445BA8F14C5C5D1051DB2383BC1216D32589922317DF763B029FCA3) **[沉浸光感材质](https://developer.huawei.com/consumer/cn/doc/harmonyos-guides/ui-design-hds-component-material)** | 提供HDS标题栏组件和底部页签组件的沉浸光感材质能力。提升组件层次感和空间感，带来更具沉浸式的视觉和交互反馈。 |

#### 

### 资源与图标能力

| 能力分类 | 能力说明 |
| --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/79/v3/wNBeK9ipSym4IBCR7kHHFg/zh-cn_image_0000002829707271.png?HW-CC-KV=V1&HW-CC-Date=20261209T083000Z&HW-CC-Expire=31536000000&HW-CC-Sign=9423A64DA3B6258BF081FFF9BD373B40C6EDFC649983C65FAE7ED727204E2BB5) **[应用图标处理](https://developer.huawei.com/consumer/cn/doc/harmonyos-guides/ui-design-layered-process)** | 支持单层或分层图标的合成、剪切、缩放及描边，提供高效的批量处理能力。 |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d3/v3/V37uHOJ6To6uMW6KUjmTwg/zh-cn_image_0000002829747211.png?HW-CC-KV=V1&HW-CC-Date=20261209T083000Z&HW-CC-Expire=31536000000&HW-CC-Sign=2553CB7C280C9777914B98E63E13A54BA4007D5FB402030DBD76CA9E56AD27CE) **[自定义 Symbol](https://developer.huawei.com/consumer/cn/doc/harmonyos-guides/ui-design-custom-symbol-res-register)** | 支持注册应用侧图标与动效资源，配合 ArkUI 组件展示，保持系统级视觉一致性。 |

#### 与ArkUI基础能力的关系

UI Design Kit的导航、页签、列表、光效、应用交互等能力是基于ArkUI以下能力维度的扩展。

| 能力维度 | ArkUI基础能力 | UI Design Kit能力 |
| --- | --- | --- |
| 组件导航 | 基础跳转 | **沉浸式体验**：动态模糊标题栏、半模态样式、标题栏自定义区域、文字/图片双类型图标等 |
| 底部页签 | 基础切换 | **视觉增强**：分割线动态显隐、页签栏模糊、图标出血设计、半屏居中对齐 |
| 列表交互 | 普通展示 | **高端动效：** 内置横滑删除、统一样式卡片、多设备适配 |
| 光影视觉 | 基础平面/材质 | **增强视效**：提供点光源、流光、按压阴影等系统级沉浸渲染能力 |
| 应用交互 | 单窗口 | **多窗并行**：提供应用内多窗组件，支持自定义背板、图标与文字样式 |
| Symbol图标 | 依赖系统预置 | **解耦灵活：** 应用内注册自定义Symbol，不需提前预置系统 |

#### 约束与限制

#### 

### 支持的国家和地区

UI Design Kit当前仅支持中国境内（香港特别行政区、澳门特别行政区、中国台湾除外）。

#### 

### 支持的设备

| UI Design Kit提供的能力 | 支持的设备类型 |
| --- | --- |
| [图标处理](https://developer.huawei.com/consumer/cn/doc/harmonyos-guides/ui-design-layered-process) | Phone、Tablet、PC/2in1、TV、Car |
| [组件导航](https://developer.huawei.com/consumer/cn/doc/harmonyos-guides/ui-design-navigation-dynamic-blur) | Phone、Tablet、PC/2in1、TV、Car |
| [侧边栏样式](https://developer.huawei.com/consumer/cn/doc/harmonyos-guides/ui-design-sidebar-overlay-mode) | Phone、Tablet、PC/2in1、TV、Car |
| [侧边栏菜单样式](https://developer.huawei.com/consumer/cn/doc/harmonyos-guides/ui-design-side-menu) | Phone、Tablet、PC/2in1、TV、Car |
| [底部页签](https://developer.huawei.com/consumer/cn/doc/harmonyos-guides/ui-design-hds-tabs-split-line) | Phone、Tablet、PC/2in1、Car |
| [即时操作](https://developer.huawei.com/consumer/cn/doc/harmonyos-guides/ui-design-snackbar-resident-notification) | Phone、Tablet、PC/2in1、TV、Car |
| [核心操作栏](https://developer.huawei.com/consumer/cn/doc/harmonyos-guides/ui-design-actionbar-main-buttons) | Phone、Tablet、PC/2in1、TV、Car |
| [列表](https://developer.huawei.com/consumer/cn/doc/harmonyos-guides/ui-design-set-hds-slide-horizon-listitem) | Phone、Tablet、PC/2in1、Wearable、TV、Car |
| [应用加载自定义Symbol](https://developer.huawei.com/consumer/cn/doc/harmonyos-guides/ui-design-custom-symbol-res-register) | Phone、Tablet、PC/2in1 |
| [HDS视效](https://developer.huawei.com/consumer/cn/doc/harmonyos-guides/ui-design-visual-effect-point-light) | Phone、Tablet、PC/2in1 |
| [应用内多窗](https://developer.huawei.com/consumer/cn/doc/harmonyos-guides/ui-design-multiwindowentryinapp) | Phone、Tablet |
| [沉浸光感材质](https://developer.huawei.com/consumer/cn/doc/harmonyos-guides/ui-design-hds-component-material) | Phone、Tablet |
| [颜色选择器](https://developer.huawei.com/consumer/cn/doc/harmonyos-guides/ui-design-color-picker-favorites) | Phone、Tablet |

#### 

### 能力限制

**HdsNavigation/HdsNavDestination：** 横屏且导航栏为[Stack模式](https://developer.huawei.com/consumer/cn/doc/harmonyos-references/ts-basic-components-navigation#navigationmode9枚举说明)时，不支持合并工具栏到菜单栏。标题栏默认采用层叠布局（位于内容区上层）。

#### 

### 规格限制

- **图标批量处理接口：** 最大并发数为 10，单次最大处理量 500 个。
- **Symbol资源注册接口：** 仅支持注册 1 组图标资源与动效参数资源，最大支持 10 个自定义图标与动效参数资源注册。

#### 模拟器支持情况

本Kit支持模拟器开发，但与真机存在部分能力差异，具体差异如下：

- 通用差异：请参见“[模拟器与真机的差异](https://developer.huawei.com/consumer/cn/doc/harmonyos-guides/ide-emulator-specification#section1227613205203)”。
- 不支持HDS沉浸视效，包括点光源效果、按压阴影、双边边缘流光、背景流光、自带背景的双边流光和沉浸光感材质。
