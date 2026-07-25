from manim import *

class VideoScene(Scene):
    def construct(self):
        # Segment 1
        equation = MathTex("78+12-35+12")
        equation.to_edge(UP)
        text = Text("To solve this equation, we need to follow the order of operations, which means we add and subtract from left to right.", color=WHITE)
        text.to_edge(DOWN)
        self.play(Write(equation), FadeIn(text))
        self.wait(7.56)
        self.play(FadeOut(text))

        # Segment 2
        new_equation = MathTex("90-35+12")
        new_equation.to_edge(UP)
        text = Text("First, we add 78 and 12, which gives us 90.", color=WHITE)
        text.to_edge(DOWN)
        self.play(ReplacementTransform(equation, new_equation), FadeIn(text))
        self.wait(4.56)
        self.play(FadeOut(text))

        # Segment 3
        new_equation = MathTex("55+12")
        new_equation.to_edge(UP)
        text = Text("Next, we subtract 35 from 90, resulting in 55.", color=WHITE)
        text.to_edge(DOWN)
        self.play(ReplacementTransform(new_equation, new_equation), FadeIn(text))
        self.wait(5.304)
        self.play(FadeOut(text))

        # Segment 4
        new_equation = MathTex("67")
        new_equation.to_edge(UP)
        text = Text("Finally, we add 12 to 55, giving us the final answer.", color=WHITE)
        text.to_edge(DOWN)
        self.play(ReplacementTransform(new_equation, new_equation), FadeIn(text))
        self.wait(5.064)
        self.play(FadeOut(text))

        # Segment 5
        final_equation = MathTex("78+12-35+12=67")
        final_equation.to_edge(UP)
        text = Text("By performing these steps, we find that 78+12-35+12 equals 67.", color=WHITE)
        text.to_edge(DOWN)
        self.play(Write(final_equation), FadeIn(text))
        self.wait(7.536)