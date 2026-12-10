---
title: "应用加载自定义Symbol"
object_id: "ui-design-custom-symbol-res-register"
catalog: "harmonyos-guides"
category_path: ["HarmonyOS 7 技术规范", "沉浸光感与UI Design Kit"]
source_url: "https://developer.huawei.com/consumer/cn/doc/harmonyos-guides/ui-design-custom-symbol-res-register"
source_format: "api-html-to-md"
version: "V62"
synced_at: "2026-12-09T10:04:39Z"
---

# 应用加载自定义Symbol

# 应用加载自定义Symbol

#### 场景介绍

从5.1.1 (19)版本开始，新增支持资源注册。

适用于需要快速定制应用内Symbol图标，不想强依赖于系统版本中预制的系统Symbol图标资源。注册流程详见[symbolRegister (symbol注册)](https://developer.huawei.com/consumer/cn/doc/harmonyos-references/ui-design-symbolregister)。

#### 约束条件

资源注册支持Phone、Tablet、PC/2in1设备。

#### 开发步骤

1.

将Symbol图标资源（TTF文件，设计规范参见[图标设计文档](https://developer.huawei.com/consumer/cn/doc/design-guides/system-icons-0000001929854962#section26702397263)）与动效参数资源（JSON文件）放入entry/src/main/resources/rawfile目录下，可在此目录下新建子目录。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2d/v3/BDJwYmNWTX-RFEcNCJoZ5Q/zh-cn_image_0000002829747231.png?HW-CC-KV=V1&HW-CC-Date=20261209T100448Z&HW-CC-Expire=31536000000&HW-CC-Sign=09641F69F2233B63EFFE99BBC2528E6A7143CDC366033A3E05DBB5AFEA188597)

2.

多语言场景，在entry/src/main/resources目录中对应语言目录下的string.json文件中配置对应的Symbol图标Unicode值。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/52/v3/N6a2X8LZSGKm3D_bQxBKfw/zh-cn_image_0000002801307382.png?HW-CC-KV=V1&HW-CC-Date=20261209T100448Z&HW-CC-Expire=31536000000&HW-CC-Sign=98E880037DE373750B79BEB4FABA50097DC217371EE8C665DF06ED3688EA825A)

```
{
  "string": [
    {
      "name": "symbol_custom_phone_fill_1",
      "value": "0x100016"
    }
  ]
}
```

3.

导入相关模块。

```
import { symbolRegister } from '@kit.UIDesignKit'
import { BusinessError } from '@kit.BasicServicesKit'
```

4.

在通过SymbolGlyph/SymbolSpan组件展示自定义Symbol图标前，需要注册加载图标资源与动效参数资源。在需要展示自定义Symbol图标的页面通过SymbolGlyph/SymbolSpan组件展示该图标。

```
@Entry
@Component
struct Index {
  aboutToAppear(): void {
    try {
      let result = symbolRegister.registerSymbol($rawfile("symbol/symbol_register.ttf"), $rawfile("symbol/symbol_register.json"));
    } catch (error) {
      let err = error as BusinessError;
      console.error("errCode: " + err.code)
      console.error("error: " + err.message);
    }
  }
  build() {
    Column(){
      SymbolGlyph($r('app.string.symbol_custom_phone_fill_1'))
    }
    .width('100%')
    .height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/52/v3/-M7W5MMXS9qqcnVuX3dy2A/zh-cn_image_0000002801147434.png?HW-CC-KV=V1&HW-CC-Date=20261209T100448Z&HW-CC-Expire=31536000000&HW-CC-Sign=8D8D589C2F41E8D2A0F2E1C2EA02FD480F521BA5998C6BE8FBCC833D53393E57)
