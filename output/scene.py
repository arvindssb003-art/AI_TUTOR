from manim import *

class VideoScene(Scene):
    def construct(self):
        segment1_text = Text("Let's solve a simple math problem, 3 plus 4.", color=WHITE)
        segment1_equation = MathTex("3+4", color=WHITE)
        self.play(FadeIn(segment1_equation), FadeIn(segment1_text))
        self.wait(3.96)
        self.play(FadeOut(segment1_text))

        segment2_text = Text("To find the answer, we need to add the numbers 3 and 4 together.", color=WHITE)
        segment2_numbers = VGroup(MathTex("3", color=WHITE), MathTex("4", color=WHITE))
        segment2_numbers.arrange(RIGHT)
        self.play(FadeIn(segment2_numbers), FadeIn(segment2_text))
        self.play(segment2_numbers[0].animate.shift(RIGHT * 0.5), segment2_numbers[1].animate.shift(LEFT * 0.5))
        self.wait(4.704 - 1)
        self.play(FadeOut(segment2_text))

        segment3_text = Text("When we add 3 and 4, we get 7.", color=WHITE)
        segment3_equation = MathTex("3+4=7", color=WHITE)
        self.play(FadeIn(segment3_equation), FadeIn(segment3_text))
        self.wait(3.36)
        self.play(FadeOut(segment3_text))

        segment4_text = Text("So, the answer to 3 plus 4 is 7.", color=WHITE)
        segment4_answer = MathTex("7", color=WHITE)
        segment4_answer.set_color(YELLOW)
        self.play(FadeIn(segment4_answer), FadeIn(segment4_text))
        self.wait(3.72)