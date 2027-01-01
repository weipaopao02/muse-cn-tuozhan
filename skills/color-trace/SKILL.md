---
name: color-trace
description: 照片追色：把参考图的色调/影调迁移到用户照片上。用户发原图+参考图想追色、仿电影色调、套滤镜风格时使用。本地脚本追色（LAB Reinhard/直方图匹配）或图片编辑工具追色，可保存预设复用。
---

# Color Trace（追色）

原理借鉴 colortrace-android（github.com/yanghonghui312/colortrace-android，Apache-2.0，安卓离线追色）的经典统计路径；本技能为原创实现，未装安卓代码、未用其模型（自训编码器为非商用定位）。三种原方法中只取可本地复现的两条：LAB Reinhard 统计迁移、影调直方图匹配；AI CNN 追色与分区肤色保护不做，改用图片编辑工具补位。

## 流程

1. 用户发**原图 + 参考图**（约定已立：2026-12-27）。缺一不可，缺了就问。
2. 选路径：
   - **本地脚本（默认，保真不改内容）**：`python3 ~/workspace/custom-skills/color-trace/scripts/colortrace.py match <原图> <参考图> <输出> [--method reinhard|hist] [--strength 0-1]`。reinhard 适合整体色调迁移；hist 适合影调/对比强迁移。默认浓度偏淡，默认 strength 0.5（0.45–0.55）；用户点名浓一点再往上加，人像上限 0.75 防肤色跑偏。
   - **图片编辑工具（风格化强时）**：电影色调、胶片感等语义风格用 media.image_gen 传原图+参考图追色；注意可能改动细节，交付时说明。
3. 输出发回用户，附一句用了哪种方法/强度；不满意调 strength 或换 method 重跑。
4. **预设复用**：用户喜欢某次色调时，`fit <参考图> ~/workspace/custom-skills/color-trace/presets/<名字>.json` 存预设并记录色调描述；以后 `apply <原图> <预设.json> <输出>` 直接套，不必再要参考图。

## 注意

- 脚本纯本地（Pillow+numpy），不联网、不上传照片。
- 追色只迁移色调影调，不改变构图内容；本地脚本路径严格保内容。
- 参考图来源不明时只作风格参考，不分发原图。
