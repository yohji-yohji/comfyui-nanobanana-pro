import torch
import requests
import json
import base64
import numpy as np
from PIL import Image
import io

class Gemini3ProGenerateContent:
    def __init__(self):
        pass

    @classmethod
    def INPUT_TYPES(s):
        aspect_ratios = ["None", "1:1", "2:3", "3:2", "3:4", "4:3", "4:5", "5:4", "9:16", "16:9", "21:9"]
        image_sizes = ["1K", "2K", "4K"]
        
        inputs = {
            "required": {
                "prompt": ("STRING", {"multiline": True, "default": ""}),
                "api_key": ("STRING", {"default": ""}),
                "aspect_ratio": (aspect_ratios, {"default": "16:9"}),
                "image_size": (image_sizes, {"default": "2K"}),
                "timeout": ("INT", {"default": 120, "min": 1, "max": 300, "step": 1}),
            },
            "optional": {}
        }
        
        # 添加 14 个可选图像输入插槽
        for i in range(1, 15):
            inputs["optional"][f"image_{i}"] = ("IMAGE",)
            
        return inputs

    RETURN_TYPES = ("IMAGE", "STRING")
    RETURN_NAMES = ("image", "text")
    FUNCTION = "generate"
    CATEGORY = "NanoBananaPro"

    def tensor_to_base64(self, tensor):
        # ComfyUI 图像张量格式通常是 [B, H, W, C]
        # 我们假设 B=1 (单张图)
        if len(tensor.shape) == 4:
            tensor = tensor[0]
            
        # 转换为 numpy 数组并缩放到 0-255
        img_np = (tensor.cpu().numpy() * 255).astype(np.uint8)
        img_pil = Image.fromarray(img_np)
        
        buffered = io.BytesIO()
        img_pil.save(buffered, format="PNG")
        return base64.b64encode(buffered.getvalue()).decode('utf-8')

    def base64_to_tensor(self, b64_str):
        img_data = base64.b64decode(b64_str)
        img_pil = Image.open(io.BytesIO(img_data)).convert("RGB")
        img_np = np.array(img_pil).astype(np.float32) / 255.0
        # 转换为 ComfyUI 期望的 [B, H, W, C] 格式
        tensor = torch.from_numpy(img_np)[None, ...]
        return tensor

    def generate(self, prompt, api_key, aspect_ratio, image_size, timeout, **kwargs):
        if not api_key:
            return (torch.zeros((1, 64, 64, 3)), "Error: API Key is required.")

        url = f"https://api.yoboxapp.com/gemini/v1beta/models/gemini-3-pro-image-preview:generateContent?key={api_key}"
        
        parts = []
        # 1. 添加文本 Prompt
        if prompt:
            parts.append({"text": prompt})
            
        # 2. 收集并转换所有输入的图像
        for i in range(1, 15):
            img_key = f"image_{i}"
            if img_key in kwargs and kwargs[img_key] is not None:
                b64_img = self.tensor_to_base64(kwargs[img_key])
                parts.append({
                    "inlineData": {
                        "mimeType": "image/png",
                        "data": b64_img
                    }
                })

        # 构建 Payload
        payload = {
            "contents": [
                {
                    "role": "user",
                    "parts": parts
                }
            ],
            "generationConfig": {
                "responseModalities": ["TEXT", "IMAGE"],
                "imageConfig": {
                    "imageSize": image_size
                }
            }
        }
        
        # 只有在非 "None" 时才添加 aspectRatio
        if aspect_ratio != "None":
            payload["generationConfig"]["imageConfig"]["aspectRatio"] = aspect_ratio

        headers = {
            "Content-Type": "application/json"
        }

        try:
            response = requests.post(url, headers=headers, json=payload, timeout=timeout)
            response.raise_for_status()
            res_data = response.json()
            
            # 解析响应
            # 响应结构通常在 candidates[0].content.parts
            # 这里需要根据 API 实际返回结构提取文本和图像
            result_text = ""
            result_image = None
            
            if "candidates" in res_data and len(res_data["candidates"]) > 0:
                parts = res_data["candidates"][0].get("content", {}).get("parts", [])
                for part in parts:
                    if "text" in part:
                        result_text += part["text"]
                    if "inlineData" in part:
                        # 假设返回的是图像
                        b64_img = part["inlineData"].get("data")
                        if b64_img:
                            result_image = self.base64_to_tensor(b64_img)
            
            if result_image is None:
                # 如果没有图像返回，则返回一个空白黑色小图避免节点报错
                result_image = torch.zeros((1, 64, 64, 3))
                if not result_text:
                    result_text = "API response received but no text/image found."
            
            return (result_image, result_text)

        except Exception as e:
            error_msg = f"API Error: {str(e)}"
            return (torch.zeros((1, 64, 64, 3)), error_msg)

# 注册节点映射
NODE_CLASS_MAPPINGS = {
    "Gemini3ProGenerateContent": Gemini3ProGenerateContent
}

# 显示名称
NODE_DISPLAY_NAME_MAPPINGS = {
    "Gemini3ProGenerateContent": "Nano Banana Pro"
}
