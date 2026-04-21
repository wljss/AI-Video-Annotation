# %%
import os
import json
from openai import OpenAI

api_key = os.getenv('ARK_API_KEY')
client = OpenAI(
    base_url="https://ark.cn-beijing.volces.com/api/v3",
    api_key=api_key,
)

response = client.responses.create(
    model="doubao-seed-2-0-lite-260215",  
    input=[
        {
            "role": "user",
            "content": [
                #视频输入
                {
                    "type": "input_video",
                    "video_url": "https://shiyantest.tos-cn-beijing.volces.com/zuli.mp4"  
                },
                #要求识别轨迹 + 生成 Manim 标注 JSON
                {
                    "type": "input_text",
                    "text": """
这是一个"阻力对物体运动的影响"物理实验视频。
请识别视频中的运动小车、不同粗糙表面区域，生成 Manim 标注所需的结构化数据，格式为 JSON，要求如下：

1.  根节点仅包含 `annotations` 数组，每个元素为一个独立标注单位，包含以下 4 个字段：
    - `type`：标注类型（仅从以下枚举选择：`formula`/`arrow`/`trajectory_point`/`text_label`）
    - `time_range`：标注存在的时间区间，格式为 `[开始时间(秒), 结束时间(秒)]`
    - `position`：标注位置（坐标以视频左下角为原点，归一化到 0-1 区间）：
      - 若 `type` 为 `arrow`，格式为 `{"start": [x1,y1], "end": [x2,y2]}`
      - 若 `type` 为 `formula`/`text_label`/`trajectory_point`，格式为 `[x,y]`（标注中心坐标）
    - `content`：标注具体内容：
      - `formula`：LaTeX 公式字符串（如 `$f = \\mu N$`）
      - `arrow`：箭头标签文本（如 `阻力 $f$`）
      - `trajectory_point`：该点对应的时间戳（秒，字符串格式）
      - `text_label`：纯文本说明（如 `毛巾表面`）

2.  需覆盖的核心标注场景（不要仅限于文本标签，其他部分如公式箭头等也很重要！）：
    - 不同表面的文本标签（毛巾/棉布/木板）
    - 小车滑行时的阻力箭头
    - 相关物理公式（如 `$f = \\mu N$`、牛顿第一定律表述）
    - 小车运动轨迹的关键采样点

仅输出 JSON，不要其他文字。

---

**JSON 输出示例（供参考）：**
```json
{
  "annotations": [
    {
      "type": "text_label",
      "time_range": [0, 5],
      "position": [0.2, 0.8],
      "content": "毛巾表面"
    },
    {
      "type": "arrow",
      "time_range": [1.2, 4.5],
      "position": {"start": [0.35, 0.52], "end": [0.2, 0.52]},
      "content": "阻力 $f$"
    },
    {
      "type": "formula",
      "time_range": [2, 8],
      "position": [0.75, 0.3],
      "content": "$f = \\mu N$"
    },
    {
      "type": "trajectory_point",
      "time_range": [1.5, 1.5],
      "position": [0.28, 0.5],
      "content": "1.5"
    }
  ]
}
```
                            """
                },
            ],
        }
    ]
)



# %%
print(response.output_text)

# %%
#解析并保存结果
try:
    # 提取模型返回的文本
    result_text = response.output_text
    # 尝试解析为 JSON
    annotation_data = json.loads(result_text)
    
    # 保存到文件
    with open("manim_annotations.json", "w", encoding="utf-8") as f:
        json.dump(annotation_data, f, indent=2, ensure_ascii=False)
    
    print("标注数据已生成并保存到 manim_annotations.json")
    print("数据预览：", json.dumps(annotation_data, indent=2, ensure_ascii=False))
except json.JSONDecodeError:
    print("模型返回结果不是 valid JSON，原始输出：")
    print(result_text)
except Exception as e:
    print("发生错误：", e)


