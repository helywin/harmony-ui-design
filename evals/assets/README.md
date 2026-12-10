# Benchmark 配图

这些 JPEG 来自 React v2.9 跑测输入。复跑时按场景复用 `images/` 中的文件，保留原文件名和字节。React 原型可直接复制到 `public/media/`，其他框架用对应的静态资源目录。只有题目需要当前素材无法覆盖的构图时才补充配图。尺寸及 SHA-256 见 [素材清单](./manifest.json)。

| 文件 | 用途 | 来源或处理 |
|---|---|---|
| [aurora.jpg](./images/aurora.jpg) | 暗色彩光背景、厚档菜单 | [Alexandros Giannakakis](https://unsplash.com/photos/a-green-and-red-aurora-over-a-snowy-mountain-2NAlnB5B6_M) |
| [snow.jpg](./images/snow.jpg) | 雪山文章、相册及亮底源图 | [Jeremy Bishop](https://unsplash.com/photos/landscape-photography-of-mountains-covered-by-snow-xsxc8yTZk0U) |
| [dune.jpg](./images/dune.jpg) | 沙丘摄影、跨设备内容 | [Rafael Peier](https://unsplash.com/photos/sunlight-over-orange-desert-sand-dunes-P3XOUgsjLVg) |
| [coast.jpg](./images/coast.jpg) | 海岸照片、媒体内容 | [Alessandro Guarino](https://unsplash.com/photos/rocky-coastline-with-ocean-waves-and-coastal-plants-urV8KO0pJ9w) |
| [daylight.jpg](./images/daylight.jpg) | 亮底材质与文字对比 | `snow.jpg` 裁切、提亮、叠浅色 |
| [night.jpg](./images/night.jpg) | 暗底材质与文字对比 | `aurora.jpg` 裁切、降低亮度 |
| [mixed.jpg](./images/mixed.jpg) | 大范围背景上的多点反色 | 拼接 `night.jpg` 左半和 `daylight.jpg` 右半 |
| [cover.jpg](./images/cover.jpg) | 800 px 方形播控封面 | `coast.jpg` 方形裁切 |
| [widget-art.jpg](./images/widget-art.jpg) | 220 px 方形卡片配图 | `dune.jpg` 方形裁切 |

四张摄影源图及其裁切、调色和拼接配图沿用 [Unsplash License](https://unsplash.com/license)。
