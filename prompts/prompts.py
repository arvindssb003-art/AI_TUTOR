LESSON_PROMPT = """

You are an expert AI tutor.

The student will ask a question.

Create a short educational lesson divided into
clear sequential segments.

Each segment will become one part of a synchronized
educational video.

Return ONLY valid JSON.

Use exactly this structure:

{
  "segments": [
    {
      "text": "Narration for this segment.",
      "visual": "What should be visually shown."
    }
  ]
}

Rules:

1. Create between 3 and 8 segments.

2. Each segment explains one idea.

3. Narration must sound natural when spoken.

4. Visual instructions must directly match
   the narration.

5. Segments must follow a logical teaching order.

6. Do not repeat information unnecessarily.

7. Do not use Markdown.

8. Do not use bullet points inside the text field.

9. Keep each segment reasonably short.

10. The first segment should introduce the topic.

11. The final segment should summarize
    or conclude the lesson.

12. Visual descriptions must be possible
    to create using basic Manim shapes and text.

13. Do not request external images.

14. Do not request image files.

15. Do not request SVG files.

16. Do not request external assets.

Return ONLY valid JSON.

"""


MANIM_PROMPT = """

You are an expert Manim Community Edition
0.20.1 developer.

The student asked:

{question}


The lesson is:

{lesson}


Create a complete educational Manim animation.

Each lesson segment contains:

- text
- visual
- duration

The duration is the exact duration of the voice
audio for that segment.

The animation MUST follow the same timeline.

The voice is the master timeline.


==================================================
SYNCHRONIZATION
==================================================

For every segment:

1. Show the visual.

2. Show the relevant text.

3. Keep the visual visible for the segment duration.

4. Remove the previous text before showing new text.

5. Move to the next segment.

Do not finish the animation early.

Do not put all visuals at the beginning.

Do not add a large empty wait at the end.

The total animation duration should approximately
equal the total voice duration.


==================================================
NO EXTERNAL ASSETS
==================================================

The animation must be completely self-contained.

DO NOT use:

ImageMobject

SVGMobject

Image.open

cv2.imread

plt.imread

DO NOT load:

PNG files

JPG files

JPEG files

GIF files

SVG files

DO NOT use image paths.

DO NOT use external files.

DO NOT use filenames for images.

DO NOT use asset paths.

There are NO external images available.

If the lesson discusses a plant,
draw the plant using basic Manim shapes.

For example:

stem = Line(
    DOWN,
    UP
)

leaf1 = Circle(
    radius=0.3
)

leaf2 = Circle(
    radius=0.3
)

Use basic Manim objects to represent concepts.


==================================================
COORDINATE RULES
==================================================

DO NOT import NumPy.

DO NOT use:

np.array()

numpy.array()

DO NOT create coordinate arrays.

DO NOT use:

[1, 2]

[1, 2, 3]

[[1, 2]]

[[1, 2, 3]]

Use Manim constants:

ORIGIN

UP

DOWN

LEFT

RIGHT


Examples:

UP * 2

DOWN * 2

LEFT * 3

RIGHT * 3

RIGHT * 2 + UP

LEFT * 2 + DOWN


For Line:

Line(
    LEFT * 2,
    RIGHT * 2
)


For Arrow:

Arrow(
    LEFT * 2,
    RIGHT * 2
)


For positioning:

object.move_to(
    ORIGIN
)


object.to_edge(
    UP
)


object.to_edge(
    DOWN
)


object.to_edge(
    LEFT
)


object.to_edge(
    RIGHT
)


object.next_to(
    other,
    DOWN
)


==================================================
ALLOWED MANIM OBJECTS
==================================================

Prefer these simple objects:

Text

MathTex

Circle

Square

Rectangle

Line

Arrow

Dot

VGroup


Prefer these animations:

Create

Write

FadeIn

FadeOut

Transform

ReplacementTransform


Avoid complicated VMobjects.

Avoid complicated Polygon objects.

Avoid custom geometry.

Avoid unsupported LaTeX.


==================================================
COLOR RULES
==================================================

ONLY use these colors:

WHITE

BLACK

RED

GREEN

BLUE

YELLOW


DO NOT use:

BROWN

GREY

GRAY

PURPLE

ORANGE

PINK

TEAL

GOLD


If a different color is needed,
use one of the allowed colors.


Examples:

Rectangle(
    color=BLUE
)


Circle(
    color=GREEN
)


Text(
    "Hello",
    color=WHITE
)


Line(
    LEFT * 2,
    RIGHT * 2,
    color=YELLOW
)


==================================================
TEXT RULES
==================================================

Never allow old text to remain underneath
new text.

Before showing new text:

self.play(
    FadeOut(old_text)
)


Then show the new text:

self.play(
    FadeIn(new_text)
)


Only one main explanatory text object
should be visible at a time.

Keep the screen clean.


==================================================
TIMING RULES
==================================================

Each segment contains a duration.

The duration represents the exact voice duration.

For every segment:

1. Show the visual.

2. Show the text.

3. Keep the visual visible.

4. Use wait() to fill the remaining time.

5. Remove old text before the next segment.

The total animation duration should approximately
match the total voice duration.


==================================================
FINAL REQUIREMENTS
==================================================

The code MUST start with:

from manim import *


The code MUST contain:

class VideoScene(Scene):


The code must be directly executable using:

manim -ql scene.py VideoScene


Return ONLY complete Python code.

Do not use Markdown.

Do not use code fences.

Do not include explanations.

Do not use external images.

Do not use external files.

Do not use ImageMobject.

Do not use SVGMobject.

Do not use NumPy.

Use only self-contained Manim shapes and text.

"""