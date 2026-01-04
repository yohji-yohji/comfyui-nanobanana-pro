# System Patterns: Gemini 3 Pro Node Architecture

## 节点结构 (ComfyUI Custom Node)
节点将遵循 ComfyUI 的标准类定义：
-   `INPUT_TYPES`: 定义 UI 控件和输入连接。
-   `RETURN_TYPES`: 输出 `IMAGE` 和 `STRING`。
-   `FUNCTION`: 核心执行函数。
-   `CATEGORY`: 归类在 `NanoBananaPro` 下。

## 关键技术流程
1.  **输入处理**:
    -   将 ComfyUI 的图像张量 (Tensor) 转换为 PIL Image，再转换为 Base64 编码，以符合 Gemini API 的要求。
    -   处理可选的 14 个图像插槽（或动态输入，如果可能）。
2.  **API 通信**:
    -   使用 `requests` 发送 POST 请求。
    -   构建符合 Gemini v1beta 规范的 JSON Payload。
    -   处理 `aspectRatio` 和 `imageSize` 参数。
3.  **输出处理**:
    -   解析 API 返回的 Base64 图像或文本。
    -   将生成的图像转换回 ComfyUI 可识别的张量格式。

## 错误处理
-   捕获网络超时或 API Key 无效。
-   如果 API 返回非 200 状态码，在 ComfyUI 控制台打印详细错误。

## Mermaid Workflow
```mermaid
graph TD
    UI[ComfyUI Node UI] --> Input[Parse Inputs: Prompt, Key, Images]
    Input --> Base64[Convert Images to Base64]
    Base64 --> API[Post Request to Gemini API]
    API --> Resp[Parse JSON Response]
    Resp --> ImgProc[Convert Base64 to Tensor]
    Resp --> TxtProc[Extract Text Content]
    ImgProc --> Output[Return IMAGE & STRING]
    TxtProc --> Output
```
