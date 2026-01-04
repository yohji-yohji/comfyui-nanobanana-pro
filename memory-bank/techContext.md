# Tech Context: Gemini 3 Pro Node

## 技术栈
-   **Python 3.x**: 核心逻辑。
-   **PyTorch**: 处理 ComfyUI 的图像张量。
-   **Pillow (PIL)**: 图像格式转换。
-   **Requests**: 处理 HTTP API 请求。
-   **Base64**: 编码和解码图像数据。

## API 规范
-   **Endpoint**: `https://api.yoboxapp.com/gemini/v1beta/models/gemini-3-pro-image-preview:generateContent?key={API_KEY}`
-   **Method**: `POST`
-   **Payload**:
    ```json
    {
      "contents": [
        {
          "role": "user",
          "parts": [
            { "text": "..." },
            { "inlineData": { "mimeType": "image/png", "data": "..." } }
          ]
        }
      ],
      "generationConfig": {
        "responseModalities": ["TEXT", "IMAGE"],
        "imageConfig": {
          "aspectRatio": "16:9",
          "imageSize": "2K"
        }
      }
    }
    ```

## 约束条件
-   必须在 ComfyUI 环境下运行。
-   需要外网连接以访问 `api.yoboxapp.com`。
-   最多支持 14 张图片。
