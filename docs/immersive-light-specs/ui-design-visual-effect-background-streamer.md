---
title: "背景流光"
object_id: "ui-design-visual-effect-background-streamer"
catalog: "harmonyos-guides"
category_path: ["HarmonyOS 7 技术规范", "沉浸光感与UI Design Kit"]
source_url: "https://developer.huawei.com/consumer/cn/doc/harmonyos-guides/ui-design-visual-effect-background-streamer"
source_format: "api-html-to-md"
version: "V230"
synced_at: "2026-12-09T10:04:39Z"
---

# 背景流光

# 背景流光

#### 场景介绍

从6.0.0(20)版本开始，新增支持[背景流光](https://developer.huawei.com/consumer/cn/doc/harmonyos-references/ui-design-hdseffect#effecttype)。

通过背景流光接口可以设置组件的背景流动发光效果，并且可以设置背景色及渐变背景色，常用于全屏幕背景流光等。

#### 开发步骤

1.

导入模块。

```
import { hdsEffect } from '@kit.UIDesignKit';
```

2.

设置背景流光效果。

```
@Entry
@Component
struct UVFlowLight {
  @State controller: hdsEffect.ShaderEffectController = new hdsEffect.ShaderEffectController();

  build() {
    Stack() {
    }
    .visualEffect(new hdsEffect.HdsEffectBuilder()
      .shaderEffect({
        effectType: hdsEffect.EffectType.UV_BACKGROUND_FLOW_LIGHT,
        animation: {
          duration: 10000,
          iterations: -1,
          autoPlay: true,
          onFinish: ()=> {
            console.info('Succeeded in finishing');
          }
        },
        controller: this.controller
      })
      .buildEffect())
    .width('100%')
    .height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3c/v3/cdIY0lCsTYazuDcACklNMw/zh-cn_image_0000002801147436.jpg?HW-CC-KV=V1&HW-CC-Date=20261209T100446Z&HW-CC-Expire=31536000000&HW-CC-Sign=65D266B1DEED96C9D6AB5EDE13749C93193C5E46C4E91F355BB05554FC645A32)
