---
title: "UI Design Kit简介"
object_id: "ui-design-introduction"
catalog: "harmonyos-guides"
category_path: ["HarmonyOS 7 技术规范", "沉浸光感与UI Design Kit"]
source_url: "https://developer.huawei.com/consumer/cn/doc/harmonyos-guides/ui-design-introduction"
source_format: "api-html-to-md"
version: "V256"
synced_at: "2026-12-09T10:04:39Z"
---

# UI Design Kit简介

# UI Design Kit简介

UI Design Kit（UI设计套件）是华为提供的符合HarmonyOS Design System规范的UI界面开发套件集合。通过提供多样式的扩展组件、丰富的光影效果，支撑开发者高效构建高端精致的界面（参见[HarmonyOS设计理念](https://developer.huawei.com/consumer/cn/doc/design-guides/design-concepts-0000001795698445)），确保应用在HarmonyOS全场景设备上达成一致的视觉体验与设计品质，遵循[HarmonyOS设计规范](https://developer.huawei.com/consumer/cn/doc/design-guides/general_overview-0000001929599380)。

| **扩展组件** | **光影效果** | **多设备适配** |
| --- | --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ac/v3/c9Lc1LRUQ-u_2sYxmCofIw/zh-cn_image_0000002801147406.png?HW-CC-KV=V1&HW-CC-Date=20261209T100444Z&HW-CC-Expire=31536000000&HW-CC-Sign=84D1E3C14309BD016512D77B4D8C599B7E5C25F95F9DDB7E7412687D1EF21A16) 多样化的组件样式 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b6/v3/Wp0kM_2jQuCDeMUN6Ssn-g/zh-cn_image_0000002829707265.png?HW-CC-KV=V1&HW-CC-Date=20261209T100444Z&HW-CC-Expire=31536000000&HW-CC-Sign=7B6352BC5539E24274F704E891FDAD481FB1AB164E3835D61368E6DBDFBE2DF7) 丰富UI界面光影 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fe/v3/qJzb9OTOSdeiz70OrELPcg/zh-cn_image_0000002829747205.png?HW-CC-KV=V1&HW-CC-Date=20261209T100444Z&HW-CC-Expire=31536000000&HW-CC-Sign=071FB422393687BCFBB5C099279E447D96557D6DA5D008A89B30C6A9FD378E6B) 全场景一致体验 |

#### 功能全景

#### 

### 增强型UI组件

| 组件分类 | 组件描述 |
| --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b4/v3/Om-RaWGJSiWm47k8FR8L5Q/zh-cn_image_0000002801307356.png?HW-CC-KV=V1&HW-CC-Date=20261209T100444Z&HW-CC-Expire=31536000000&HW-CC-Sign=852B60730C72B83491AFF052871D87F8F94CBF6981D270A0610984C799934F94) **[组件导航（HdsNavigation/HdsNavDestination）](https://developer.huawei.com/consumer/cn/doc/harmonyos-guides/ui-design-navigation-dynamic-blur)** | 提供HdsNavigation组件作为路由导航的根视图容器，HdsNavDestination作为子页面的根容器，实现灵活跳转操作；扩展标题栏交互，支持动态模糊与菜单气泡。 |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9d/v3/6jpn8A-sTn6_BgJITat6Ag/zh-cn_image_0000002801147408.png?HW-CC-KV=V1&HW-CC-Date=20261209T100444Z&HW-CC-Expire=31536000000&HW-CC-Sign=3508CD9568CAB9AFF869DE623F0EB9C671B54977E502AF6E4A7E9B8F69048F99) **[侧边栏（HdsSideBar）](https://developer.huawei.com/consumer/cn/doc/harmonyos-guides/ui-design-sidebar-overlay-mode)与[侧边栏菜单（HdsSideMenu）](https://developer.huawei.com/consumer/cn/doc/harmonyos-guides/ui-design-side-menu)** | 侧边栏：提供可显隐的侧边栏容器，支持自定义内容区。 侧边栏菜单：配套菜单组件支持一、二级菜单样式及新消息红点提醒。 |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f7/v3/ypPilkHRRtejsv4dYTWDKg/zh-cn_image_0000002829707267.png?HW-CC-KV=V1&HW-CC-Date=20261209T100444Z&HW-CC-Expire=31536000000&HW-CC-Sign=177D74F16033A55C96B18E8D524BE36BEE886CE6CAD7B056C61AE2A74A193CEF) **[底部页签（HdsTabs）](https://developer.huawei.com/consumer/cn/doc/harmonyos-guides/ui-design-hds-tabs-split-line)** | 支持视图切换，提供分割线动态显隐、背景模糊、图标出血及半屏居中布局等增强样式。 |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a8/v3/oFlcsXzjRpSY--jtPUT5PA/zh-cn_image_0000002829747207.png?HW-CC-KV=V1&HW-CC-Date=20261209T100444Z&HW-CC-Expire=31536000000&HW-CC-Sign=D14F1EF1A20FC66B8D79A72F0E6F50930035C5D32FF0A839E4E21EFF16A101E7) **[即时操作（HdsSnackBar）](https://developer.huawei.com/consumer/cn/doc/harmonyos-guides/ui-design-snackbar-resident-notification)与[核心操作栏（HdsActionBar）](https://developer.huawei.com/consumer/cn/doc/harmonyos-guides/ui-design-actionbar-main-buttons)** | 即时操作：提供非模态通知组件，支持图文展示与快速操作按钮，用于轻量化交互反馈。 核心操作栏：组合多个按钮，支持主按钮展开/收起的联动动效。 |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9b/v3/H00tnyOeQ1ygep9-Hipp1Q/zh-cn_image_0000002801307358.png?HW-CC-KV=V1&HW-CC-Date=20261209T100444Z&HW-CC-Expire=31536000000&HW-CC-Sign=39790A9C0EBDE8FDF0222E44850C2C77082415BF5C027BC6AE2496619DF56EBE) **[列表（HdsListItem）](https://developer.huawei.com/consumer/cn/doc/harmonyos-guides/ui-design-set-hds-slide-horizon-listitem)** | 封装高端卡片样式，内置横滑删除动效，适配多设备系统风格。 |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6e/v3/Jvcf9dMvSuOIpEzXksgq-w/zh-cn_image_0000002801147410.png?HW-CC-KV=V1&HW-CC-Date=20261209T100444Z&HW-CC-Expire=31536000000&HW-CC-Sign=32422C99C65A55604FB949D88CE2D4681274B5F0494C43A4574401EAC05BF680) **[应用内多窗（MultiWindowEntryInAPP）](https://developer.huawei.com/consumer/cn/doc/harmonyos-guides/ui-design-multiwindowentryinapp)** | 单应用多窗口入口，支持自定义图标、背板颜色与大小，实现多窗并行。 |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/aa/v3/QDFKX3zZSAilFSuVnPJHiA/zh-cn_image_0000002829707269.png?HW-CC-KV=V1&HW-CC-Date=20261209T100444Z&HW-CC-Expire=31536000000&HW-CC-Sign=FE54BEE49981E8DB69A0C6491C09157DC248CB9DBB142DABDD505087B97105B7) **[颜色选择器（HdsColorPicker）](https://developer.huawei.com/consumer/cn/doc/harmonyos-guides/ui-design-color-picker-favorites)** | 提供颜色选择与收藏管理功能的组件，支持网格、光谱和滑块三种颜色选择模式。 |

#### 

### HDS沉浸视效

| 光效功能 | 功能描述 |
| --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f6/v3/_JfbN6YaRZiiyvXv4BKN6A/zh-cn_image_0000002829747209.png?HW-CC-KV=V1&HW-CC-Date=20261209T100444Z&HW-CC-Expire=31536000000&HW-CC-Sign=2D9C3861C263EE090E62FF1654C48F133D12AE560E7452F020A1EAF3B115DABE) **[物理光感系统](https://developer.huawei.com/consumer/cn/doc/harmonyos-guides/ui-design-visual-effect-point-light)** | 提供点光源、边缘流光及背景流光。特有“自带背景双边流光”接口，完美适配胶囊组件与屏幕边缘发光场景。 |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c5/v3/gTh7K-sZT8Oo0vO3jJ8bow/zh-cn_image_0000002801307360.png?HW-CC-KV=V1&HW-CC-Date=20261209T100444Z&HW-CC-Expire=31536000000&HW-CC-Sign=1F4CA4D6AF78AB63AAC05CAAA21A3C9835D1A9462015A08F825D8B787EC45BB7) **[按压交互阴影](https://developer.huawei.com/consumer/cn/doc/harmonyos-guides/ui-design-visual-effect-background-color)** | 提供按压阴影接口，自动计算组件在按压交互时的背景色变化效果，增强触控真实感。 |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fe/v3/c04fStmITV2MOydNd4O01Q/zh-cn_image_0000002801147412.png?HW-CC-KV=V1&HW-CC-Date=20261209T100444Z&HW-CC-Expire=31536000000&HW-CC-Sign=6C917C5514330EBB48CCA4181A6C9DEDD723DF0ADB1583EFA9F04A590ACE6A93) **[沉浸光感材质](https://developer.huawei.com/consumer/cn/doc/harmonyos-guides/ui-design-hds-component-material)** | 提供HDS标题栏组件和底部页签组件的沉浸光感材质能力。提升组件层次感和空间感，带来更具沉浸式的视觉和交互反馈。 |

#### 

### 资源与图标能力

| 能力分类 | 能力说明 |
| --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/79/v3/wNBeK9ipSym4IBCR7kHHFg/zh-cn_image_0000002829707271.png?HW-CC-KV=V1&HW-CC-Date=20261209T100444Z&HW-CC-Expire=31536000000&HW-CC-Sign=FF508F2B69F34FBA76A069EF0FAD8BFFF28A17AFCAA3A8C77BCB586C67DF8891) **[应用图标处理](https://developer.huawei.com/consumer/cn/doc/harmonyos-guides/ui-design-layered-process)** | 支持单层或分层图标的合成、剪切、缩放及描边，提供高效的批量处理能力。 |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d3/v3/V37uHOJ6To6uMW6KUjmTwg/zh-cn_image_0000002829747211.png?HW-CC-KV=V1&HW-CC-Date=20261209T100444Z&HW-CC-Expire=31536000000&HW-CC-Sign=D9D493ADF5D285A4EBBE6D29EC1511707691F5BEB1E438E1F9BA39D1654206AD) **[自定义 Symbol](https://developer.huawei.com/consumer/cn/doc/harmonyos-guides/ui-design-custom-symbol-res-register)** | 支持注册应用侧图标与动效资源，配合 ArkUI 组件展示，保持系统级视觉一致性。 |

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
