# Active Context: Gemini 3 Pro Node Development

## 当前进度
- [x] 初始化项目概念。
- [x] 编写 `projectbrief.md`。
- [x] 编写 `productContext.md`。
- [x] 编写 `systemPatterns.md`。
- [x] 编写 `techContext.md`。

## 当前工作重心
- 设计 ComfyUI 节点的文件结构。
- 准备切换到 `Code` 模式进行编码实现。

## 下一步计划
1. 创建 `__init__.py` 和核心节点文件 `gemini_node.py`。
2. 实现 API 调用逻辑。
3. 处理 ComfyUI 图像张量转换。

## 决策记录
- **关于长宽比**: 将提供枚举值，但也包含 `None` 选项以支持默认。
- **关于多图输入**: ComfyUI 中处理“最多 14 张”通常通过定义 14 个可选输入，或者使用一个列表输入（依赖特定节点）。为了兼容性，我们将定义 14 个可选输入插槽。
