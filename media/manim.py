import sys
import subprocess
from pathlib import Path


# ============================================================
# PATHS
# ============================================================

BASE_DIR = Path(__file__).resolve().parent.parent

OUTPUT_DIR = BASE_DIR / "output"

SCENE_FILE = OUTPUT_DIR / "scene.py"

ANIMATION_FILE = OUTPUT_DIR / "animation.mp4"


# ============================================================
# SAVE MANIM CODE
# ============================================================

def save_manim_code(code):

    OUTPUT_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    with open(
        SCENE_FILE,
        "w",
        encoding="utf-8"
    ) as file:

        file.write(code)

    print()

    print(
        "Manim code saved."
    )

    print(
        SCENE_FILE
    )


# ============================================================
# RENDER MANIM
# ============================================================

def render_manim():

    print()

    print(
        "Validating Manim code..."
    )


    if not SCENE_FILE.exists():

        raise FileNotFoundError(

            f"Manim scene file not found: "
            f"{SCENE_FILE}"

        )


    print(
        "Manim code validation passed."
    )


    # ========================================================
    # DELETE ONLY OLD ANIMATION
    # ========================================================

    if ANIMATION_FILE.exists():

        try:

            ANIMATION_FILE.unlink()

            print(
                "Old animation removed."
            )

        except PermissionError:

            raise RuntimeError(

                "Cannot replace animation.mp4 because "
                "it is currently open in another program. "
                "Please close the previous video and try again."

            )


    # ========================================================
    # MANIM COMMAND
    # ========================================================

    command = [

        sys.executable,

        "-m",

        "manim",

        "-ql",

        str(SCENE_FILE),

        "--media_dir",

        str(OUTPUT_DIR / "manim_media"),

        "-o",

        "animation.mp4"

    ]


    print()

    print(
        "Rendering animation..."
    )


    # ========================================================
    # RUN MANIM
    # ========================================================

    result = subprocess.run(

        command,

        cwd=str(
            BASE_DIR
        ),

        text=True

    )


    # ========================================================
    # CHECK MANIM RESULT
    # ========================================================

    if result.returncode != 0:

        raise RuntimeError(

            "Manim rendering failed."

        )


    # ========================================================
    # FIND GENERATED VIDEO
    # ========================================================

    generated_videos = list(

        (
            OUTPUT_DIR /
            "manim_media"
        ).rglob(
            "animation.mp4"
        )

    )


    if not generated_videos:

        raise FileNotFoundError(

            "Manim completed but animation.mp4 "
            "was not found."

        )


    generated_video = (

        generated_videos[-1]

    )


    # ========================================================
    # COPY VIDEO TO OUTPUT
    # ========================================================

    if generated_video.resolve() != ANIMATION_FILE.resolve():

        try:

            import shutil

            shutil.copy2(

                generated_video,

                ANIMATION_FILE

            )

        except PermissionError:

            raise RuntimeError(

                "Cannot copy animation.mp4. "
                "The previous video may still be open."

            )


    print()

    print(
        "Manim rendering completed."
    )

    print()

    print(
        f"Animation: {ANIMATION_FILE}"
    )


    return ANIMATION_FILE