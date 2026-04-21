import os
import json
from openai import OpenAI

# 1. 读取标注 JSON 文件
json_file = "manim_annotations.json"
try:
    with open(json_file, "r", encoding="utf-8") as f:
        annotation_data = json.load(f)
    print(f"成功读取标注文件: {json_file}")
except FileNotFoundError:
    print(f"错误: 未找到文件 {json_file}")
    exit(1)
except json.JSONDecodeError:
    print(f"错误: {json_file} 不是有效的 JSON")
    exit(1)

# 2. 初始化客户端
client = OpenAI(
    base_url="https://ark.cn-beijing.volces.com/api/v3",
    api_key=os.environ.get("ARK_API_KEY"),
)

# 3. 优化后的提示词：明确给出校准后的小字体范围
prompt = f"""
你是专业的 Manim 代码生成助手。请根据以下 JSON 标注数据生成完整可运行的 Manim 代码。

JSON 标注数据：
{json.dumps(annotation_data, indent=2, ensure_ascii=False)}

代码要求（严格遵守）：
1. 导入必要模块（from manim import *），创建继承自 Scene 的类
2. 坐标映射规则（必须严格执行）：
   - JSON 坐标：左下角 [0,0]，右上角 [1,1]，归一化 0-1 区间
   - Manim 画面：frame_width=16，frame_height=9，中心为原点
   - 映射函数：def norm_to_manim(pos): return np.array([(pos[0]-0.5)*16, (pos[1]-0.5)*9, 0])
3. 字体大小约束（基于 1080p 渲染视频校准，禁止过大）：
   - Text 对象：font_size 固定为 16（短文本）或 14（长文本），最大不超过 18
   - Tex / MathTex 对象：font_size 固定为 14，最大不超过 16
4. 元素生成规则：
   - 严格按照 JSON 中 annotations 的 type、time_range、position、content 生成
   - 使用 self.add()/self.remove() 配合 wait() 控制元素出现/消失时间
5. 禁止生成任何相机缩放代码（如 self.camera.frame.scale()）
6. 只输出完整代码，不要其他文字
"""

# 4. 调用模型
response = client.chat.completions.create(
    model="doubao-seed-2-0-code-preview-260215",
    messages=[{"role": "user", "content": prompt}],
)

# 5. 保存代码
generated_code = response.choices[0].message.content
print("--- 生成的代码 ---")
print(generated_code)

output_file = "CodeGeneratedByDoubao.py"
with open(output_file, "w", encoding="utf-8") as f:
    f.write(generated_code)
print(f"\n--- 已保存至 {output_file} ---")