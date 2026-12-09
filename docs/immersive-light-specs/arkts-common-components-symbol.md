---
title: "图标小符号 (SymbolGlyph/SymbolSpan)"
object_id: "arkts-common-components-symbol"
catalog: "harmonyos-guides"
category_path: ["HarmonyOS 7 技术规范", "沉浸光感与UI Design Kit"]
source_url: "https://developer.huawei.com/consumer/cn/doc/harmonyos-guides/arkts-common-components-symbol"
source_format: "api-html-to-md"
version: "V257"
synced_at: "2026-12-09T08:29:23Z"
---

# 图标小符号 (SymbolGlyph/SymbolSpan)

# 图标小符号 (SymbolGlyph/SymbolSpan)

SymbolGlyph是图标小符号组件，便于使用精美的图标，如渲染多色图标和使用动效图标。SymbolSpan作为Text组件的子组件，可在文本中穿插显示图标小符号。具体用法请参考[SymbolGlyph](https://developer.huawei.com/consumer/cn/doc/harmonyos-references/ts-basic-components-symbolglyph)和[SymbolSpan](https://developer.huawei.com/consumer/cn/doc/harmonyos-references/ts-basic-components-symbolspan)组件的API文档。

#### 创建图标

SymbolGlyph通过$r引用Resource资源来创建，目前仅支持系统预置的Symbol资源名。

相关资源可参考[系统图标](https://developer.huawei.com/consumer/cn/doc/design-guides/system-icons-0000001929854962)。

```
SymbolGlyph($r('sys.symbol.ohos_folder_badge_plus'))
  .fontSize(96)
  .renderingStrategy(SymbolRenderingStrategy.SINGLE)
  .fontColor([Color.Black, Color.Green, Color.White])
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1c/v3/465w2ZZJSGmT7kY6n8-UOQ/zh-cn_image_0000002829706625.png?HW-CC-KV=V1&HW-CC-Date=20261209T083001Z&HW-CC-Expire=31536000000&HW-CC-Sign=C0B181AD237D921B7E64E614D6AF191B30AE617F39B1C4E7AAB334915D841977)

#### 添加到文本中

[SymbolSpan](https://developer.huawei.com/consumer/cn/doc/harmonyos-references/ts-basic-components-symbolspan)可作为[Text](https://developer.huawei.com/consumer/cn/doc/harmonyos-references/ts-basic-components-text)的子组件用于显示图标小符号。可以在一个Text组件内添加多个SymbolSpan，从而展示一串连续的图标。

-

创建SymbolSpan。

SymbolSpan组件需嵌入在Text组件中才能显示，单独使用不会呈现任何内容。

```
Text() {
  SymbolSpan($r('sys.symbol.ohos_trash'))
    .fontWeight(FontWeight.Normal)
    .fontSize(96)
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e6/v3/_XK4GFM1Ra-ayDCameK9bQ/zh-cn_image_0000002829746569.png?HW-CC-KV=V1&HW-CC-Date=20261209T083001Z&HW-CC-Expire=31536000000&HW-CC-Sign=30C1EFBE21CEB6219883B8F021AD404938E962DA9F12F1824608771348F4D4F2)

-

通过[fontSize](https://developer.huawei.com/consumer/cn/doc/harmonyos-references/ts-basic-components-symbolspan#fontsize)属性设置SymbolSpan的大小。

```
Row() {
  Column() {
    Text('48')
    Text() {
      SymbolSpan($r('sys.symbol.ohos_folder_badge_plus'))
        .fontSize(48)
        .renderingStrategy(SymbolRenderingStrategy.SINGLE)
        .fontColor([Color.Black, Color.Green, Color.White])
    }
  }

  Column() {
    Text('72')
    Text() {
      SymbolSpan($r('sys.symbol.ohos_folder_badge_plus'))
        .fontSize(72)
        .renderingStrategy(SymbolRenderingStrategy.SINGLE)
        .fontColor([Color.Black, Color.Green, Color.White])
    }
  }

  Column() {
    Text('96')
    Text() {
      SymbolSpan($r('sys.symbol.ohos_folder_badge_plus'))
        .fontSize(96)
        .renderingStrategy(SymbolRenderingStrategy.SINGLE)
        .fontColor([Color.Black, Color.Green, Color.White])
    }
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8f/v3/99CV334nSf2y3AISflylJA/zh-cn_image_0000002801306714.png?HW-CC-KV=V1&HW-CC-Date=20261209T083001Z&HW-CC-Expire=31536000000&HW-CC-Sign=2F16AE0E7E1DD7EEB72801397CB91323C664E711FD4DCC3DEA7B953540CF9E50)

-

通过[fontWeight](https://developer.huawei.com/consumer/cn/doc/harmonyos-references/ts-basic-components-symbolspan#fontweight)属性设置SymbolSpan组件的粗细。

```
Row() {
  Column() {
    Text('Light')
    Text() {
      SymbolSpan($r('sys.symbol.ohos_trash'))
        .fontWeight(FontWeight.Lighter)
        .fontSize(96)
    }
  }

  Column() {
    Text('Normal')
    Text() {
      SymbolSpan($r('sys.symbol.ohos_trash'))
        .fontWeight(FontWeight.Normal)
        .fontSize(96)
    }
  }

  Column() {
    Text('Bold')
    Text() {
      SymbolSpan($r('sys.symbol.ohos_trash'))
        .fontWeight(FontWeight.Bold)
        .fontSize(96)
    }
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/de/v3/9BkE84x6QQuaT-dq7Dn90g/zh-cn_image_0000002801146772.png?HW-CC-KV=V1&HW-CC-Date=20261209T083001Z&HW-CC-Expire=31536000000&HW-CC-Sign=D21BF46F4D93E9166049378DEABC7E806898F18C129C871C50CA0BF1C51E00ED)

-

通过[fontColor](https://developer.huawei.com/consumer/cn/doc/harmonyos-references/ts-basic-components-symbolspan#fontcolor)属性设置SymbolSpan的颜色。

```
Row() {
  Column() {
    Text('Black')
    Text() {
      SymbolSpan($r('sys.symbol.ohos_folder_badge_plus'))
        .fontSize(96)
        .fontColor([Color.Black])
    }
  }

  Column() {
    Text('Green')
    Text() {
      SymbolSpan($r('sys.symbol.ohos_folder_badge_plus'))
        .fontSize(96)
        .fontColor([Color.Green])
    }
  }

  Column() {
    Text('Pink')
    Text() {
      SymbolSpan($r('sys.symbol.ohos_folder_badge_plus'))
        .fontSize(96)
        .fontColor([Color.Pink])
    }
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/16/v3/_KGVT7fuQCifOPsoI4uTNA/zh-cn_image_0000002829706627.png?HW-CC-KV=V1&HW-CC-Date=20261209T083001Z&HW-CC-Expire=31536000000&HW-CC-Sign=9A211383268B804DAE682F3F95DCAF924304B7373D1764A1881F796A21AE0D76)

-

通过[renderingStrategy](https://developer.huawei.com/consumer/cn/doc/harmonyos-references/ts-basic-components-symbolspan#renderingstrategy)属性设置SymbolSpan的渲染策略。

```
Row() {
  Column() {
    // 请将$r('app.string.single_color')替换为实际资源文件，在本示例中该资源文件的value值为"单色"
    Text($r('app.string.single_color'));
    Text() {
      SymbolSpan($r('sys.symbol.ohos_folder_badge_plus'))
        .fontSize(96)
        .renderingStrategy(SymbolRenderingStrategy.SINGLE)
        .fontColor([Color.Black, Color.Green, Color.White])
    }
  }

  Column() {
    // 请将$r('app.string.multi_color')替换为实际资源文件，在本示例中该资源文件的value值为"多色"
    Text($r('app.string.multi_color'));
    Text() {
      SymbolSpan($r('sys.symbol.ohos_folder_badge_plus'))
        .fontSize(96)
        .renderingStrategy(SymbolRenderingStrategy.MULTIPLE_COLOR)
        .fontColor([Color.Black, Color.Green, Color.White])
    }
  }

  Column() {
    // 请将$r('app.string.hierarchical')替换为实际资源文件，在本示例中该资源文件的value值为"分层"
    Text($r('app.string.hierarchical'));
    Text() {
      SymbolSpan($r('sys.symbol.ohos_folder_badge_plus'))
        .fontSize(96)
        .renderingStrategy(SymbolRenderingStrategy.MULTIPLE_OPACITY)
        .fontColor([Color.Black, Color.Green, Color.White])
    }
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8/v3/mbp8XF1ZSw-ZSmF_4T7KKg/zh-cn_image_0000002829746571.png?HW-CC-KV=V1&HW-CC-Date=20261209T083001Z&HW-CC-Expire=31536000000&HW-CC-Sign=DABE305E4F18EE360EBF341BE3F26A83A699AA314B851A9F58CED467A5F3C1B0)

-

通过[effectStrategy](https://developer.huawei.com/consumer/cn/doc/harmonyos-references/ts-basic-components-symbolspan#effectstrategy)属性设置SymbolSpan的动效策略。

```
Row() {
  Column() {
    // 请将$r('app.string.no_action')替换为实际资源文件，在本示例中该资源文件的value值为"无动效"
    Text($r('app.string.no_action'));
    Text() {
      SymbolSpan($r('sys.symbol.ohos_wifi'))
        .fontSize(96)
        .effectStrategy(SymbolEffectStrategy.NONE)
    }
  }

  Column() {
    // 请将$r('app.string.overall_scaling_animation_effect')替换为实际资源文件，在本示例中该资源文件的value值为"整体缩放动效"
    Text($r('app.string.overall_scaling_animation_effect'));
    Text() {
      SymbolSpan($r('sys.symbol.ohos_wifi'))
        .fontSize(96)
        .effectStrategy(SymbolEffectStrategy.SCALE)
    }
  }

  Column() {
    // 请将$r('app.string.hierarchical_animation')替换为实际资源文件，在本示例中该资源文件的value值为"层级动效"
    Text($r('app.string.hierarchical_animation'));
    Text() {
      SymbolSpan($r('sys.symbol.ohos_wifi'))
        .fontSize(96)
        .effectStrategy(SymbolEffectStrategy.HIERARCHICAL)
    }
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b/v3/2KtXCTk-RPWI0ijsHiYuUA/zh-cn_image_0000002801306716.gif?HW-CC-KV=V1&HW-CC-Date=20261209T083001Z&HW-CC-Expire=31536000000&HW-CC-Sign=3DAD73C53F10DFAF4B52DC02D639F6B09BFC766EF6754FB46C01302EB5DAE5EF)

-

SymbolSpan不支持通用事件。

#### 自定义图标动效

相较于effectStrategy属性在启动时即触发动效，可以通过以下两种方式来控制动效的播放状态，以及选择更多样化的动效策略。

关于effectStrategy属性与symbolEffect属性的多种动态属性使用及生效原则，详情请参阅[SymbolGlyph.symbolEffect](https://developer.huawei.com/consumer/cn/doc/harmonyos-references/ts-basic-components-symbolglyph#symboleffect12-1)属性的说明。

-

通过设置symbolEffect属性，可以同时配置SymbolGlyph的动效策略和播放状态。

```
@State isActive: boolean = true;
```

```
Column() {
  // 请将$r('app.string.variable_color_animation')替换为实际资源文件，在本示例中该资源文件的value值为"可变颜色动效"
  Text($r('app.string.variable_color_animation'));
  SymbolGlyph($r('sys.symbol.ohos_wifi'))
    .fontSize(96)
    .symbolEffect(new HierarchicalSymbolEffect(EffectFillStyle.ITERATIVE), this.isActive)
  // 请将$r('app.string.off')替换为实际资源文件，在本示例中该资源文件的value值为"关闭"
  // 请将$r('app.string.on')替换为实际资源文件，在本示例中该资源文件的value值为"播放"
  Button(this.isActive ? $r('app.string.off') : $r('app.string.on')).onClick(() => {
    this.isActive = !this.isActive;
  })
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2b/v3/7A1O2yqxQMKLmUQXtBv_Ug/zh-cn_image_0000002801146774.gif?HW-CC-KV=V1&HW-CC-Date=20261209T083001Z&HW-CC-Expire=31536000000&HW-CC-Sign=F04EB67F6BF84AC30F9AB93791132FDE6172208B127D914336B8187C17419FFC)

-

通过设置symbolEffect属性，可以同时指定SymbolGlyph的动画效果策略及其播放触发条件。

```
@State triggerValueReplace: number = 0;
```

```
Column() {
  // 请将$r('app.string.bounce_animation')替换为实际资源文件，在本示例中该资源文件的value值为"弹跳动效"
  Text($r('app.string.bounce_animation'));
  SymbolGlyph($r('sys.symbol.ellipsis_message_1'))
    .fontSize(96)
    .fontColor([Color.Gray])
    .symbolEffect(new BounceSymbolEffect(EffectScope.WHOLE, EffectDirection.UP),
                  this.triggerValueReplace)
  Button('trigger').onClick(() => {
    this.triggerValueReplace = this.triggerValueReplace + 1;
  })
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0b/v3/DA3-2jQ4T3GJThYNmYMmoQ/zh-cn_image_0000002829706629.gif?HW-CC-KV=V1&HW-CC-Date=20261209T083001Z&HW-CC-Expire=31536000000&HW-CC-Sign=FE324BE72DDF676FADB2DB468609AB474136E62749C66F24E173AA18D85A6EF5)

-

从API version 20开始，支持通过设置symbolEffect属性为[ReplaceSymbolEffect](https://developer.huawei.com/consumer/cn/doc/harmonyos-references/ts-basic-components-symbolglyph#replacesymboleffect12)，设置[ReplaceEffectType](https://developer.huawei.com/consumer/cn/doc/harmonyos-references/ts-basic-components-symbolglyph#replaceeffecttype20枚举说明)为ReplaceEffectType.SLASH_OVERLAY，可以指定SymbolGlyph的禁用动画效果及其播放触发条件。

```
@State triggerValueReplace: number = 0;
replaceFlag: boolean = true;
@State renderMode: number = 1;
```

```
Column() {
  // 请将$r('app.string.disable_animation')替换为实际资源文件，在本示例中该资源文件的value值为"禁用动效"
  Text($r('app.string.disable_animation'));
  SymbolGlyph(this.replaceFlag ? $r('sys.symbol.eye_slash') : $r('sys.symbol.eye'))
    .fontSize(96)
    .renderingStrategy(this.renderMode)
    .symbolEffect(new ReplaceSymbolEffect(EffectScope.LAYER, ReplaceEffectType.SLASH_OVERLAY),
                  this.triggerValueReplace)
  Button('trigger').onClick(() => {
    this.replaceFlag = !this.replaceFlag;
    this.triggerValueReplace = this.triggerValueReplace + 1;
  })
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/72/v3/c3KfW3AETdC3j22DQZy0zg/zh-cn_image_0000002829746573.gif?HW-CC-KV=V1&HW-CC-Date=20261209T083001Z&HW-CC-Expire=31536000000&HW-CC-Sign=F85E75753F8D942BCB14B84557A53205C1A0144CA18317E5BB9CA86D4BAA3E7A)

-

从API version 20开始，支持通过设置symbolEffect属性为[ReplaceSymbolEffect](https://developer.huawei.com/consumer/cn/doc/harmonyos-references/ts-basic-components-symbolglyph#replacesymboleffect12)，设置[ReplaceEffectType](https://developer.huawei.com/consumer/cn/doc/harmonyos-references/ts-basic-components-symbolglyph#replaceeffecttype20枚举说明)为ReplaceEffectType.CROSS_FADE，可以指定SymbolGlyph的快速替换动画效果及其播放触发条件。

```
@State triggerValueReplace: number = 0;
replaceFlag: boolean = true;
```

```
Column() {
  // 请将$r('app.string.quick_replacement_animation')替换为实际资源文件，在本示例中该资源文件的value值为"快速替换动效"
  Text($r('app.string.quick_replacement_animation'));
  SymbolGlyph(this.replaceFlag ? $r('sys.symbol.checkmark_circle') : $r('sys.symbol.repeat_1'))
    .fontSize(96)
    .symbolEffect(new ReplaceSymbolEffect(EffectScope.WHOLE, ReplaceEffectType.CROSS_FADE),
                  this.triggerValueReplace)
  Button('trigger').onClick(() => {
    this.replaceFlag = !this.replaceFlag;
    this.triggerValueReplace = this.triggerValueReplace + 1;
  })
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ce/v3/jG2ZWA6bTGeKxRObTfCloA/zh-cn_image_0000002801306718.gif?HW-CC-KV=V1&HW-CC-Date=20261209T083001Z&HW-CC-Expire=31536000000&HW-CC-Sign=1B13C7CC16B9D53340FF30BA769E299360B8575E08F26136D6484083B58914B1)

#### 设置阴影和渐变色

-

从API version 20开始，支持通过[symbolShadow](https://developer.huawei.com/consumer/cn/doc/harmonyos-references/ts-basic-components-symbolglyph#symbolshadow20)接口为SymbolGlyph组件设置阴影效果。

```
@State isActive: boolean = true;

options: ShadowOptions = {
  radius: 10.0,
  color: Color.Blue,
  offsetX: 10,
  offsetY: 10,
};
```

```
Column() {
  // 请将$r('app.string.shadow_ability')替换为实际资源文件，在本示例中该资源文件的value值为"阴影能力"
  Text($r('app.string.shadow_ability'));
  SymbolGlyph($r('sys.symbol.ohos_wifi'))
    .fontSize(96)
    .symbolEffect(new HierarchicalSymbolEffect(EffectFillStyle.ITERATIVE), !this.isActive)
    .symbolShadow(this.options)
  // 请将$r('app.string.off')替换为实际资源文件，在本示例中该资源文件的value值为"关闭"
  // 请将$r('app.string.on')替换为实际资源文件，在本示例中该资源文件的value值为"播放"
  Button(!this.isActive ? $r('app.string.off') : $r('app.string.on')).onClick(() => {
    this.isActive = !this.isActive;
  })
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5/v3/76AXdeUjT6y6Q_29KZZJ1w/zh-cn_image_0000002801146776.gif?HW-CC-KV=V1&HW-CC-Date=20261209T083001Z&HW-CC-Expire=31536000000&HW-CC-Sign=8B316743002410795720CFE462DACA34E4558E9258C3AB21DCC560FBABE6D3AD)

-

从API version 20开始，支持通过[shaderStyle](https://developer.huawei.com/consumer/cn/doc/harmonyos-references/ts-basic-components-symbolglyph#shaderstyle20)接口为SymbolGlyph组件设置渐变色效果。

```
radialGradientOptions: RadialGradientOptions = {
  center: ['50%', '50%'],
  radius: '20%',
  colors: [[Color.Red, 0.0], [Color.Blue, 0.3], [Color.Green, 0.5]],
  repeating: true,
};
```

```
Column() {
  // 请将$r('app.string.radial_gradient')替换为实际资源文件，在本示例中该资源文件的value值为"径向渐变"
  Text($r('app.string.radial_gradient'))
    .fontSize(18)
    .fontColor(0xCCCCCC)
    .textAlign(TextAlign.Center)
  SymbolGlyph($r('sys.symbol.ohos_folder_badge_plus'))
    .fontSize(96)
    .shaderStyle([new RadialGradientStyle(this.radialGradientOptions)])
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/14/v3/P2pOtNloSOudsNQEz_WfIQ/zh-cn_image_0000002829706631.jpg?HW-CC-KV=V1&HW-CC-Date=20261209T083001Z&HW-CC-Expire=31536000000&HW-CC-Sign=B8D3EAA01C152B2C2FD8F66EC7080E96659893EBF977EB8621BF7CB5E5C2E6B7)

#### 添加事件

SymbolGlyph组件可以添加通用事件，例如绑定[onClick](https://developer.huawei.com/consumer/cn/doc/harmonyos-references/ts-universal-events-click#onclick)、[onTouch](https://developer.huawei.com/consumer/cn/doc/harmonyos-references/ts-universal-events-touch#ontouch)等事件来响应操作。

```
@State wifiColor: ResourceColor = Color.Black;
```

```
SymbolGlyph($r('sys.symbol.ohos_wifi'))
  .fontSize(96)
  .fontColor([this.wifiColor])
  .onClick(() => {
    this.wifiColor = Color.Gray;
  })
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/49/v3/R9acFmhyS0OUfc5DKMALEQ/zh-cn_image_0000002829746575.gif?HW-CC-KV=V1&HW-CC-Date=20261209T083001Z&HW-CC-Expire=31536000000&HW-CC-Sign=F4327922E9BBC5A4929D1803298E948EF377735069674BFAB94EF7EE4371634E)

#### 场景示例

该示例通过symbolEffect、fontSize、fontColor属性展示了播放列表的效果。

```
// resourceGetString封装工具，从资源中获取字符串
import resourceGetString from '../../common/resource';

@Entry
@Component
struct SymbolMusicDemo {
  @State triggerValueReplace: number = 0;
  @State symbolSources: Resource[] =
    [$r('sys.symbol.repeat'), $r('sys.symbol.repeat_1'), $r('sys.symbol.arrow_left_arrow_right')];
  @State symbolSourcesIndex: number = 0;
  @State symbolText: string[] = [
    // 请将$r('app.string.play_in_order')替换为实际资源文件，在本示例中该资源文件的value值为"顺序播放"
    resourceGetString.resourceToString($r('app.string.play_in_order')),
    // 请将$r('app.string.play_in_single_repeat')替换为实际资源文件，在本示例中该资源文件的value值为"单曲循环"
    resourceGetString.resourceToString($r('app.string.play_in_single_repeat')),
    // 请将$r('app.string.shuffle_play')替换为实际资源文件，在本示例中该资源文件的value值为"随机播放"
    resourceGetString.resourceToString($r('app.string.shuffle_play')),
  ];
  @State symbolTextIndex: number = 0;
  @State fontColorValue: ResourceColor = Color.Grey;
  @State fontColorValue1: ResourceColor = '#E8E8E8';

  build() {
    Column({ space: 10 }) {
      Row() {
        Text() {
          // 请将$r('app.string.current_playlist')替换为实际资源文件，在本示例中该资源文件的value值为"当前播放列表"
          Span(resourceGetString.resourceToString($r('app.string.current_playlist')))
            .fontSize(20)
            .fontWeight(FontWeight.Bolder)
          Span('（101）')
        }
      }

      Row() {
        Row({ space: 5 }) {
          SymbolGlyph(this.symbolSources[this.symbolSourcesIndex])
            .symbolEffect(new ReplaceSymbolEffect(EffectScope.WHOLE), this.triggerValueReplace)
            .fontSize(20)
            .fontColor([this.fontColorValue])
          Text(this.symbolText[this.symbolTextIndex])
            .fontColor(this.fontColorValue)
        }
        .onClick(() => {
          this.symbolTextIndex++;
          this.symbolSourcesIndex++;
          this.triggerValueReplace++;
          if (this.symbolSourcesIndex > (this.symbolSources.length - 1)) {
            this.symbolSourcesIndex = 0;
            this.triggerValueReplace = 0;
          }
          if (this.symbolTextIndex > (this.symbolText.length - 1)) {
            this.symbolTextIndex = 0;
          }
        })
        .width('75%')

        Row({ space: 5 }) {
          Text() {
            SymbolSpan($r('sys.symbol.arrow_down_circle_badge_vip_circle_filled'))
              .fontColor([this.fontColorValue])
              .fontSize(20)
          }

          Text() {
            SymbolSpan($r('sys.symbol.heart_badge_plus'))
              .fontColor([this.fontColorValue])
              .fontSize(20)
          }

          Text() {
            SymbolSpan($r('sys.symbol.ohos_trash'))
              .fontColor([this.fontColorValue])
              .fontSize(20)
          }
        }
        .width('25%')
      }

      Divider().color(this.fontColorValue1).width('98%')
      Row() {
        Row() {
          // 请将$r('app.string.song')替换为实际资源文件，在本示例中该资源文件的value值为"歌曲一"
          Text($r('app.string.song'))
        }.width('82%')

        Row({ space: 5 }) {
          SymbolGlyph($r('sys.symbol.play_arrow_triangle_2_circlepath'))
            .fontColor([this.fontColorValue])
            .fontSize(20)
          SymbolGlyph($r('sys.symbol.trash'))
            .fontColor([this.fontColorValue])
            .fontSize(20)
        }
      }

      Divider().color(this.fontColorValue1).width('98%')
      Row() {
        Row() {
          // 请将$r('app.string.song_again')替换为实际资源文件，在本示例中该资源文件的value值为"歌曲二"
          Text($r('app.string.song_again'))
        }.width('82%')

        Row({ space: 5 }) {
          SymbolGlyph($r('sys.symbol.play_arrow_triangle_2_circlepath'))
            .fontColor([this.fontColorValue])
            .fontSize(20)
          SymbolGlyph($r('sys.symbol.trash'))
            .fontColor([this.fontColorValue])
            .fontSize(20)
        }
      }

      Divider().color(this.fontColorValue1).width('98%')
      Row() {
        Row() {
          // 请将$r('app.string.again_song')替换为实际资源文件，在本示例中该资源文件的value值为"歌曲三"
          Text($r('app.string.again_song'))
        }.width('82%')

        Row({ space: 5 }) {
          SymbolGlyph($r('sys.symbol.play_arrow_triangle_2_circlepath'))
            .fontColor([this.fontColorValue])
            .fontSize(20)
          SymbolGlyph($r('sys.symbol.trash'))
            .fontColor([this.fontColorValue])
            .fontSize(20)
        }
      }

      Divider().color(this.fontColorValue1).width('98%')
      Row() {
        Row() {
          // 请将$r('app.string.song_repeat')替换为实际资源文件，在本示例中该资源文件的value值为"歌曲四"
          Text($r('app.string.song_repeat'))
        }.width('82%')

        Row({ space: 5 }) {
          SymbolGlyph($r('sys.symbol.play_arrow_triangle_2_circlepath'))
            .fontColor([this.fontColorValue])
            .fontSize(20)
          SymbolGlyph($r('sys.symbol.trash'))
            .fontColor([this.fontColorValue])
            .fontSize(20)
        }
      }

      Divider().color(this.fontColorValue1).width('98%')
      Row() {
        Row() {
          // 请将$r('app.string.repeat_song')替换为实际资源文件，在本示例中该资源文件的value值为"歌曲五"
          Text($r('app.string.repeat_song'))
        }.width('82%')

        Row({ space: 5 }) {
          SymbolGlyph($r('sys.symbol.play_arrow_triangle_2_circlepath'))
            .fontColor([this.fontColorValue])
            .fontSize(20)
          SymbolGlyph($r('sys.symbol.trash'))
            .fontColor([this.fontColorValue])
            .fontSize(20)
        }
      }

      Divider().color(this.fontColorValue1).width('98%')
      Row() {
        Row() {
          // 请将$r('app.string.song_play')替换为实际资源文件，在本示例中该资源文件的value值为"歌曲六"
          Text($r('app.string.song_play'))
        }.width('82%')

        Row({ space: 5 }) {
          SymbolGlyph($r('sys.symbol.play_arrow_triangle_2_circlepath'))
            .fontColor([this.fontColorValue])
            .fontSize(20)
          SymbolGlyph($r('sys.symbol.trash'))
            .fontColor([this.fontColorValue])
            .fontSize(20)
        }
      }

      Divider().color(this.fontColorValue1).width('98%')
      Row() {
        Row() {
          // 请将$r('app.string.play_song')替换为实际资源文件，在本示例中该资源文件的value值为"歌曲七"
          Text($r('app.string.play_song'))
        }.width('82%')

        Row({ space: 5 }) {
          SymbolGlyph($r('sys.symbol.play_arrow_triangle_2_circlepath'))
            .fontColor([this.fontColorValue])
            .fontSize(20)
          SymbolGlyph($r('sys.symbol.trash'))
            .fontColor([this.fontColorValue])
            .fontSize(20)
        }
      }

      Divider().width(5).color(this.fontColorValue1).width('98%')
      Column() {
        // 请将$r('app.string.off')替换为实际资源文件，在本示例中该资源文件的value值为"关闭"
        Text($r('app.string.off'))
      }
      .alignItems(HorizontalAlign.Center)
      .width('98%')
    }
    .alignItems(HorizontalAlign.Start)
    .width('100%')
    .height(400)
    .padding({
      left: 10,
      top: 10
    })
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/89/v3/c0TX-yx_RXSfscgUj1jPPQ/zh-cn_image_0000002801306720.gif?HW-CC-KV=V1&HW-CC-Date=20261209T083001Z&HW-CC-Expire=31536000000&HW-CC-Sign=925E320EA6EF89906876428B20E8EB81CC1109CC1EA2B45AD56E71C80B5BEF4D)
