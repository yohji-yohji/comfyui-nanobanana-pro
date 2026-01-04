# Project Brief: ComfyUI NanoBananaPro Node (Gemini 3 Pro)

这是一个为 ComfyUI 开发的自定义节点插件，旨在集成 Google Gemini 3 Pro 模型的图像生成与分析能力。

## 核心目标
1.  **API 集成**: 封装 `https://api.yoboxapp.com/gemini/v1beta/models/gemini-3-pro-image-preview:generateContent` 接口。
2.  **灵活参数**: 在节点上提供 `aspectRatio`（长宽比）、`imageSize`（图像质量）、`apiKey` 等可调参数。
3.  **多模态输入**: 支持文本 Prompt 和最多 14 张图片的输入，利用 Gemini 的视觉能力。
4.  **无缝衔接**: 输出生成的图像或文本，确保能与 ComfyUI 的其他节点配合使用。

## 关键功能
-   **节点名称**: `Nano Banana Pro` (内部 ID: `Gemini3ProGenerateContent`)
-   **可调参数**:
    -   `prompt` (STRING, multiline)
    -   `api_key` (STRING)
    -   `aspect_ratio`: 支持 1:1, 2:3, 3:2, 3:4, 4:3, 4:5, 5:4, 9:16, 16:9, 21:9 或 "None"。
    -   `image_size`: 1K, 2K, 4K (默认 2K)。
    -   `timeout`: 120s - 300s (默认 120s)。
-   **输入限制**: 支持最多 14 张输入图片。
-   **输出**: 图像 (IMAGE) 和 文本 (STRING)。
