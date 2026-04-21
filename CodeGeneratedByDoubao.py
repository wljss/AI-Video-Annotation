# manim -pql CodeGeneratedByDoubao.py FrictionExperimentScene
# manim -qm -v WARNING CodeGeneratedByDoubao.py FrictionExperimentScene --format mov
from manim import *

# 强制开启透明背景
config.transparent = True
config.background_color = None  # 确保无背景色

config.frame_width = 16
config.frame_height = 9

class FrictionExperimentScene(Scene):
    def construct(self):
        # 相机拉远适配大视野
        #self.camera.frame.scale(3)

        # 严格按照要求定义坐标映射函数
        def norm_to_manim(pos):
            return np.array([(pos[0]-0.5)*16, (pos[1]-0.5)*9, 0])
        
        # 创建所有标注元素
        # 毛巾表面相关
        text_towel = Text("毛巾表面", font_size=16).move_to(norm_to_manim([0.5, 0.25]))
        arrow_towel_geom = Arrow(
            start=norm_to_manim([0.3, 0.45]),
            end=norm_to_manim([0.15, 0.45]),
            buff=0
        )
        arrow_towel_label = Tex(r"阻力 $f$", font_size=14 ,tex_template=TexTemplateLibrary.ctex).next_to(arrow_towel_geom, UP, buff=0.15)
        arrow_towel = VGroup(arrow_towel_geom, arrow_towel_label)
        tp_towel_dot = Dot(color=YELLOW, radius=0.08).move_to(norm_to_manim([0.22, 0.43]))
        tp_towel_label = Tex(r"19.0", font_size=12).next_to(tp_towel_dot, DOWN, buff=0.1)
        tp_towel = VGroup(tp_towel_dot, tp_towel_label)
        
        # 棉布表面相关
        text_cotton = Text("棉布表面", font_size=16).move_to(norm_to_manim([0.5, 0.55]))
        arrow_cotton_geom = Arrow(
            start=norm_to_manim([0.5, 0.45]),
            end=norm_to_manim([0.35, 0.45]),
            buff=0
        )
        arrow_cotton_label = Tex(r"阻力 $f$", font_size=14 ,tex_template=TexTemplateLibrary.ctex).next_to(arrow_cotton_geom, UP, buff=0.15)
        arrow_cotton = VGroup(arrow_cotton_geom, arrow_cotton_label)
        tp_cotton_dot = Dot(color=YELLOW, radius=0.08).move_to(norm_to_manim([0.43, 0.43]))
        tp_cotton_label = Tex(r"33.0", font_size=12).next_to(tp_cotton_dot, DOWN, buff=0.1)
        tp_cotton = VGroup(tp_cotton_dot, tp_cotton_label)
        
        # 木板表面相关
        text_wood = Text("木板表面", font_size=16).move_to(norm_to_manim([0.5, 0.75]))
        arrow_wood_geom = Arrow(
            start=norm_to_manim([0.75, 0.45]),
            end=norm_to_manim([0.6, 0.45]),
            buff=0
        )
        arrow_wood_label = Tex(r"阻力 $f$", font_size=14 ,tex_template=TexTemplateLibrary.ctex).next_to(arrow_wood_geom, UP, buff=0.15)
        arrow_wood = VGroup(arrow_wood_geom, arrow_wood_label)
        tp_wood_dot = Dot(color=YELLOW, radius=0.08).move_to(norm_to_manim([0.7, 0.43]))
        tp_wood_label = Tex(r"44.0", font_size=12).next_to(tp_wood_dot, DOWN, buff=0.1)
        tp_wood = VGroup(tp_wood_dot, tp_wood_label)
        
        # 摩擦力公式
        formula_friction = MathTex(r"f = \mu N", font_size=14).move_to(norm_to_manim([0.2, 0.85]))
        
        # 生成事件列表 (时间, 动作, 元素) - 轨迹点扩展0.5秒显示时间避免不可见
        events = [
            (13, 'add', text_towel),
            (18, 'add', arrow_towel),
            (19, 'add', tp_towel),
            (19.5, 'remove', tp_towel),
            (26, 'remove', arrow_towel),
            (27, 'remove', text_towel),
            (28, 'add', text_cotton),
            (32, 'add', arrow_cotton),
            (33, 'add', tp_cotton),
            (33.5, 'remove', tp_cotton),
            (37, 'remove', arrow_cotton),
            (38, 'remove', text_cotton),
            (38, 'add', text_wood),
            (43, 'add', arrow_wood),
            (44, 'add', tp_wood),
            (44.5, 'remove', tp_wood),
            (50, 'remove', arrow_wood),
            (51, 'remove', text_wood),
            (60, 'add', formula_friction),
            (68, 'remove', formula_friction),
        ]
        
        # 按时间排序，相同时间先执行remove再执行add避免闪烁
        sorted_events = sorted(events, key=lambda x: (x[0], 0 if x[1] == 'remove' else 1))
        
        # 按事件控制动画
        current_time = 0.0
        for time, action, elem in sorted_events:
            wait_duration = time - current_time
            if wait_duration > 1e-6:  # 处理浮点数精度问题
                self.wait(wait_duration)
            current_time = time
            if action == 'add':
                self.add(elem)
            elif action == 'remove':
                self.remove(elem)