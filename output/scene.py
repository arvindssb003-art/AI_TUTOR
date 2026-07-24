from manim import *

class VideoScene(Scene):
    def construct(self):
        # Segment 1
        numbers = VGroup(
            MathTex("1"),
            MathTex("2"),
            MathTex("3")
        ).arrange(RIGHT)
        shapes = VGroup(
            Circle(color=BLUE),
            Square(color=RED),
            Rectangle(color=GREEN)
        ).arrange(RIGHT)
        visual = VGroup(numbers, shapes).arrange(DOWN)
        text = Text("Mathematics is the study of numbers, quantities, and shapes, and how they relate to each other. It's a vast and fascinating field that helps us understand the world around us.", color=WHITE)
        text.to_edge(UP)
        self.play(Create(visual), FadeIn(text))
        self.wait(11.496)
        self.play(FadeOut(text))

        # Segment 2
        problem = MathTex("2 + 2 = ?")
        solution = MathTex("2 + 2 = 4")
        visual = VGroup(problem, solution).arrange(DOWN)
        text = Text("At its core, mathematics is about solving problems and finding patterns. It involves using logical reasoning, critical thinking, and analytical skills to understand complex concepts and ideas.", color=WHITE)
        text.to_edge(UP)
        self.play(Create(visual), FadeIn(text))
        self.wait(13.512)
        self.play(FadeOut(text), FadeOut(visual))

        # Segment 3
        branches = VGroup(
            Text("Algebra", color=BLUE),
            Text("Geometry", color=RED),
            Text("Calculus", color=GREEN),
            Text("Statistics", color=YELLOW)
        ).arrange(DOWN)
        visual = branches
        text = Text("Mathematics is divided into various branches, including algebra, geometry, calculus, and statistics. Each branch deals with different aspects of mathematics, from solving equations to understanding data and probability.", color=WHITE)
        text.to_edge(UP)
        self.play(Create(visual), FadeIn(text))
        self.wait(15.648)
        self.play(FadeOut(text), FadeOut(visual))

        # Segment 4
        scientist = Dot(color=BLUE)
        equation = MathTex("y = 2x + 3")
        visual = VGroup(scientist, equation).arrange(DOWN)
        text = Text("Mathematics has numerous real-world applications, from science and engineering to finance and economics. It helps us model real-world phenomena, make predictions, and optimize systems.", color=WHITE)
        text.to_edge(UP)
        self.play(Create(visual), FadeIn(text))
        self.wait(13.248)
        self.play(FadeOut(text), FadeOut(visual))

        # Segment 5
        equation = MathTex("E = mc^2")
        visual = equation
        text = Text("In conclusion, mathematics is a powerful tool that helps us understand the world, solve problems, and make informed decisions. It's a fascinating field that continues to evolve and shape our lives in profound ways.", color=WHITE)
        text.to_edge(UP)
        self.play(Create(visual), FadeIn(text))
        self.wait(13.92)