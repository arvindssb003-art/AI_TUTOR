import subprocess
import shutil

from pathlib import Path


SCENE_FILE = Path(
    "output/scene.py"
)

ANIMATION_FILE = Path(
    "output/animation.mp4"
)

MEDIA_DIR = Path(
    "output/manim_media"
)


# ============================================================
# FIX COMMON AI-GENERATED MANIM PROBLEMS
# ============================================================

def fix_common_colors(code):

    replacements = {

        # Unsupported / unreliable colors
        "BROWN": "YELLOW",
        "GREY": "WHITE",
        "GRAY": "WHITE",
        "PURPLE": "BLUE",
        "ORANGE": "YELLOW",
        "PINK": "RED",
        "TEAL": "GREEN",
        "GOLD": "YELLOW"

    }


    for old, new in replacements.items():

        code = code.replace(
            old,
            new
        )


    return code


# ============================================================
# SAVE GENERATED MANIM CODE
# ============================================================

def save_manim_code(code):

    # Fix common AI-generated color mistakes
    code = fix_common_colors(
        code
    )


    SCENE_FILE.write_text(

        code,

        encoding="utf-8"

    )


    print(
        "Manim code saved to:"
    )

    print(
        SCENE_FILE
    )


# ============================================================
# VALIDATE GENERATED MANIM CODE
# ============================================================

def validate_manim_code():

    if not SCENE_FILE.exists():

        raise FileNotFoundError(

            "output/scene.py was not created."

        )


    code = SCENE_FILE.read_text(

        encoding="utf-8"

    )


    # --------------------------------------------------------
    # Check required Manim import
    # --------------------------------------------------------

    if "from manim import *" not in code:

        raise ValueError(

            "Generated Manim code is missing:"
            "\nfrom manim import *"

        )


    # --------------------------------------------------------
    # Check main Scene class
    # --------------------------------------------------------

    if "class VideoScene(Scene)" not in code:

        raise ValueError(

            "Generated Manim code is missing:"
            "\nclass VideoScene(Scene):"

        )


    # --------------------------------------------------------
    # Forbidden external assets
    # --------------------------------------------------------

    forbidden_assets = [

        "ImageMobject",

        "SVGMobject",

        "Image.open",

        "cv2.imread",

        "plt.imread",

        ".png",

        ".jpg",

        ".jpeg",

        ".gif",

        ".svg"

    ]


    found_assets = []


    for item in forbidden_assets:

        if item in code:

            found_assets.append(
                item
            )


    if found_assets:

        raise ValueError(

            "Generated Manim code contains "
            "forbidden external assets: "

            + ", ".join(
                found_assets
            )

        )


    # --------------------------------------------------------
    # Forbidden NumPy usage
    # --------------------------------------------------------

    forbidden_numpy = [

        "import numpy",

        "import np",

        "np.array",

        "numpy.array"

    ]


    found_numpy = []


    for item in forbidden_numpy:

        if item in code:

            found_numpy.append(
                item
            )


    if found_numpy:

        raise ValueError(

            "Generated Manim code contains "
            "forbidden NumPy usage: "

            + ", ".join(
                found_numpy
            )

        )


    # --------------------------------------------------------
    # Unsupported colors
    # --------------------------------------------------------

    forbidden_colors = [

        "BROWN",

        "GREY",

        "GRAY",

        "PURPLE",

        "ORANGE",

        "PINK",

        "TEAL",

        "GOLD"

    ]


    found_colors = []


    for color in forbidden_colors:

        if color in code:

            found_colors.append(
                color
            )


    if found_colors:

        raise ValueError(

            "Generated Manim code contains "
            "unsupported colors: "

            + ", ".join(
                found_colors
            )

        )


    print(
        "Manim code validation passed."
    )


# ============================================================
# RENDER MANIM
# ============================================================

def render_manim():

    print()
    print(
        "Validating Manim code..."
    )


    # --------------------------------------------------------
    # Validate before rendering
    # --------------------------------------------------------

    validate_manim_code()


    # --------------------------------------------------------
    # Remove previous Manim media
    # --------------------------------------------------------

    if MEDIA_DIR.exists():

        shutil.rmtree(

            MEDIA_DIR

        )


    MEDIA_DIR.mkdir(

        exist_ok=True

    )


    # --------------------------------------------------------
    # Manim command
    # --------------------------------------------------------

    command = [

        "manim",

        "-ql",

        str(

            SCENE_FILE

        ),

        "VideoScene",

        "--media_dir",

        str(

            MEDIA_DIR

        )

    ]


    print()
    print(
        "Rendering Manim animation..."
    )


    # --------------------------------------------------------
    # Run Manim
    # --------------------------------------------------------

    result = subprocess.run(

        command,

        capture_output=True,

        text=True

    )


    # --------------------------------------------------------
    # Handle Manim error
    # --------------------------------------------------------

    if result.returncode != 0:

        print()

        print(
            "=" * 60
        )

        print(
            "MANIM RENDERING ERROR"
        )

        print(
            "=" * 60
        )

        print()

        print(
            result.stdout
        )

        print(
            result.stderr
        )

        print()

        print(
            "=" * 60
        )


        raise RuntimeError(

            "Manim rendering failed."

        )


    # --------------------------------------------------------
    # Find rendered video
    # --------------------------------------------------------

    videos = list(

        MEDIA_DIR.rglob(

            "VideoScene.mp4"

        )

    )


    if not videos:

        raise FileNotFoundError(

            "Manim finished without creating "
            "VideoScene.mp4."

        )


    rendered_video = videos[0]


    # --------------------------------------------------------
    # Copy final animation
    # --------------------------------------------------------

    shutil.copy2(

        rendered_video,

        ANIMATION_FILE

    )


    print()

    print(
        "Manim animation created successfully."
    )

    print()

    print(
        f"Animation file:"
    )

    print(
        ANIMATION_FILE
    )