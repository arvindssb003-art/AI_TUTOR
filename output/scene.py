from manim import *

class VideoScene(Scene):
    def construct(self):
        # Segment 1
        text1 = Text("To solve the multiplication problem 999 times 1045, we first need to understand the basics of multiplication.", color=WHITE)
        visual1 = VGroup(
            MathTex("2 \\times 3 = 6"),
            Line(LEFT * 2, RIGHT * 2, color=YELLOW)
        )
        visual1.to_edge(UP)
        self.play(Create(visual1), Write(text1))
        self.wait(8.856)
        self.play(FadeOut(text1))

        # Segment 2
        text2 = Text("We can break down 999 into 1000 minus 1 to make the calculation easier.", color=WHITE)
        visual2 = VGroup(
            MathTex("999 = 1000 - 1"),
            Line(LEFT * 2, RIGHT * 2, color=YELLOW)
        )
        visual2.to_edge(UP)
        self.play(ReplacementTransform(visual1, visual2), Write(text2))
        self.wait(6.576)
        self.play(FadeOut(text2))

        # Segment 3
        text3 = Text("Now, let's calculate 1000 times 1045, which equals 1,045,000.", color=WHITE)
        visual3 = VGroup(
            MathTex("1000 \\times 1045 = 1,045,000"),
            Line(LEFT * 2, RIGHT * 2, color=YELLOW)
        )
        visual3.to_edge(UP)
        self.play(ReplacementTransform(visual2, visual3), Write(text3))
        self.wait(7.32)
        self.play(FadeOut(text3))

        # Segment 4
        text4 = Text("Next, we calculate 1 times 1045, which equals 1045.", color=WHITE)
        visual4 = VGroup(
            MathTex("1 \\times 1045 = 1045"),
            Line(LEFT * 2, RIGHT * 2, color=YELLOW)
        )
        visual4.to_edge(UP)
        self.play(ReplacementTransform(visual3, visual4), Write(text4))
        self.wait(5.928)
        self.play(FadeOut(text4))

        # Segment 5
        text5 = Text("Now, we subtract 1045 from 1,045,000 to get our final answer.", color=WHITE)
        visual5 = VGroup(
            MathTex("1,045,000 - 1045 = 1,044,955"),
            Line(LEFT * 2, RIGHT * 2, color=YELLOW)
        )
        visual5.to_edge(UP)
        self.play(ReplacementTransform(visual4, visual5), Write(text5))
        self.wait(6.408)
        self.play(FadeOut(text5))

        # Segment 6
        text6 = Text("Therefore, 999 times 1045 equals 1,044,955.", color=WHITE)
        visual6 = VGroup(
            MathTex("999 \\times 1045 = 1,044,955"),
            Line(LEFT * 2, RIGHT * 2, color=YELLOW)
        )
        visual6.to_edge(UP)
        self.play(ReplacementTransform(visual5, visual6), Write(text6))
        self.wait(8.544)