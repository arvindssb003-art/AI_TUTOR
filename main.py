import json
from pathlib import Path


from ai.groq import (
    classify_question,
    generate_lesson,
    generate_manim_code
)


from media.voice import (
    generate_all_voice,
    get_audio_durations
)


from media.manim import (
    save_manim_code,
    render_manim
)


from media.merge import (
    merge_audio_segments,
    merge_video_audio
)


# ============================================================
# PATHS
# ============================================================

BASE_DIR = Path(
    __file__
).resolve().parent


OUTPUT_DIR = (
    BASE_DIR /
    "output"
)


# ============================================================
# CLEAN ONLY OUR GENERATED FILES
# ============================================================

def clean_output():

    OUTPUT_DIR.mkdir(
        parents=True,
        exist_ok=True
    )


    print()

    print(
        "Cleaning previous generated files..."
    )


    # --------------------------------------------------------
    # IMPORTANT
    #
    # Do NOT delete:
    #
    # output/manim_media
    # output/__pycache__
    #
    # Windows may keep these files locked.
    #
    # Only delete files created by our application.
    # --------------------------------------------------------

    files_to_clean = [

        "scene.py",

        "lesson.json",

        "voice.mp3",

        "animation.mp4"

    ]


    for filename in files_to_clean:

        file_path = (

            OUTPUT_DIR /
            filename

        )


        if not file_path.exists():

            continue


        try:

            file_path.unlink()


            print(

                f"Deleted: {filename}"

            )


        except PermissionError:

            raise RuntimeError(

                f"Cannot delete {filename}. "

                f"It is probably open in another program. "

                f"Please close the file and try again."

            )


    print()

    print(

        "Previous temporary files cleaned."

    )


# ============================================================
# GENERATE VIDEO
# ============================================================

def generate_video(question):

    print()

    print(
        "=" * 60
    )

    print(

        "STARTING VIDEO GENERATION"

    )

    print(
        "=" * 60
    )

    print()


    # --------------------------------------------------------
    # STEP 1
    #
    # Remove previous request's temporary files
    # --------------------------------------------------------

    clean_output()


    # --------------------------------------------------------
    # STEP 2
    #
    # Generate lesson
    # --------------------------------------------------------

    print()

    print(

        "Generating lesson..."

    )


    lesson = generate_lesson(

        question

    )


    segments = lesson.get(

        "segments",

        []

    )


    if not segments:

        raise ValueError(

            "No lesson segments were generated."

        )


    print()

    print(

        f"Created {len(segments)} "
        f"lesson segments."

    )


    # --------------------------------------------------------
    # STEP 3
    #
    # Generate voice
    # --------------------------------------------------------

    print()

    print(

        "Generating voice..."

    )


    generate_all_voice(

        segments

    )


    # --------------------------------------------------------
    # STEP 4
    #
    # Get exact audio durations
    # --------------------------------------------------------

    print()

    print(

        "Measuring voice timing..."

    )


    durations = get_audio_durations(

        len(segments)

    )


    if len(durations) != len(segments):

        raise ValueError(

            "Number of audio durations does not "
            "match number of lesson segments."

        )


    for i, duration in enumerate(

        durations

    ):

        segments[i][

            "duration"

        ] = duration


        print(

            f"Segment {i + 1}: "
            f"{duration:.2f} seconds"

        )


    # --------------------------------------------------------
    # STEP 5
    #
    # Save lesson JSON
    # --------------------------------------------------------

    lesson_file = (

        OUTPUT_DIR /
        "lesson.json"

    )


    with open(

        lesson_file,

        "w",

        encoding="utf-8"

    ) as file:

        json.dump(

            lesson,

            file,

            indent=2,

            ensure_ascii=False

        )


    print()

    print(

        "Lesson saved."

    )


    # --------------------------------------------------------
    # STEP 6
    #
    # Generate Manim code
    # --------------------------------------------------------

    print()

    print(

        "Generating synchronized Manim animation..."

    )


    manim_code = generate_manim_code(

        question,

        lesson

    )


    # --------------------------------------------------------
    # STEP 7
    #
    # Save scene.py
    # --------------------------------------------------------

    save_manim_code(

        manim_code

    )


    # --------------------------------------------------------
    # STEP 8
    #
    # Render Manim
    # --------------------------------------------------------

    print()

    print(

        "Rendering animation..."

    )


    render_manim()


    # --------------------------------------------------------
    # STEP 9
    #
    # Merge audio segments
    # --------------------------------------------------------

    print()

    print(

        "Joining voice segments..."

    )


    merge_audio_segments(

        len(segments)

    )


    # --------------------------------------------------------
    # STEP 10
    #
    # Merge animation + audio
    # --------------------------------------------------------

    print()

    print(

        "Creating final video..."

    )


    merge_video_audio()


    # --------------------------------------------------------
    # STEP 11
    #
    # Check final video
    # --------------------------------------------------------

    final_video = (

        OUTPUT_DIR /
        "final_video.mp4"

    )


    if not final_video.exists():

        raise FileNotFoundError(

            "Final video was not created."

        )


    print()

    print(
        "=" * 60
    )

    print(

        "VIDEO READY"

    )

    print(
        "=" * 60
    )

    print()

    print(

        f"Final video: {final_video}"

    )

    print()


    # --------------------------------------------------------
    # IMPORTANT
    #
    # Do NOT clean here.
    #
    # The user still needs the final video.
    #
    # When the next question comes,
    # clean_output() runs again.
    # --------------------------------------------------------

    return final_video


# ============================================================
# MAIN CHATBOT
# ============================================================

def main():

    print()

    print(
        "=" * 60
    )

    print(

        "              AI VIDEO TUTOR"

    )

    print(
        "=" * 60
    )

    print()


    print(

        "Ask an educational question."

    )


    print(

        "I will generate an explanatory video."

    )


    print()


    print(

        "Type 'exit' or 'quit' to stop."

    )


    print()


    while True:

        try:

            # ------------------------------------------------
            # GET USER QUESTION
            # ------------------------------------------------

            question = input(

                "You: "

            ).strip()


            # ------------------------------------------------
            # EMPTY QUESTION
            # ------------------------------------------------

            if not question:

                print()

                print(

                    "AI: Please ask me a question."

                )

                print()

                continue


            # ------------------------------------------------
            # EXIT
            # ------------------------------------------------

            if question.lower() in [

                "exit",

                "quit",

                "q"

            ]:

                print()

                print(

                    "AI: Goodbye!"

                )

                print()

                break


            # ------------------------------------------------
            # CLASSIFY QUESTION
            # ------------------------------------------------

            print()

            print(

                "AI: Understanding your question..."

            )


            category = classify_question(

                question

            )


            # ------------------------------------------------
            # CASUAL CONVERSATION
            # ------------------------------------------------

            if category == "CASUAL":

                print()

                print(

                    "AI: Hello! 👋"

                )

                print(

                    "AI: I'm your AI Video Tutor."

                )

                print(

                    "AI: Ask me an educational "
                    "question and I'll create "
                    "an explanatory video."

                )

                print()

                continue


            # ------------------------------------------------
            # OUT OF SCOPE
            # ------------------------------------------------

            if category == "OUT_OF_SCOPE":

                print()

                print(

                    "AI: I am designed to help "
                    "with educational questions."

                )

                print()

                print(

                    "AI: Please ask me something "
                    "you would like to learn."

                )

                print()

                continue


            # ------------------------------------------------
            # EDUCATIONAL QUESTION
            # ------------------------------------------------

            if category == "EDUCATIONAL":

                try:

                    final_video = generate_video(

                        question

                    )


                    print()

                    print(

                        "AI: Your video is ready!"

                    )

                    print()

                    print(

                        f"Video location: "
                        f"{final_video}"

                    )

                    print()

                    print(

                        "Ask another question "
                        "to generate a new video."

                    )

                    print()


                except Exception as error:

                    print()

                    print(
                        "=" * 60
                    )

                    print(

                        "VIDEO GENERATION FAILED"

                    )

                    print(
                        "=" * 60
                    )

                    print()

                    print(

                        str(error)

                    )

                    print()


                    # ------------------------------------------------
                    # Clean only our temporary files after failure
                    # ------------------------------------------------

                    try:

                        clean_output()

                    except Exception as cleanup_error:

                        print()

                        print(

                            "Cleanup warning:"

                        )

                        print(

                            cleanup_error

                        )


                    print()

                    print(

                        "You can ask another question."

                    )

                    print()

                    continue


            # ------------------------------------------------
            # UNKNOWN CATEGORY
            # ------------------------------------------------

            else:

                print()

                print(

                    "AI: I couldn't understand "
                    "that request."

                )

                print()


        # ----------------------------------------------------
        # CTRL + C
        # ----------------------------------------------------

        except KeyboardInterrupt:

            print()

            print()

            print(

                "AI Video Tutor stopped."

            )

            print()

            break


        # ----------------------------------------------------
        # EOF
        # ----------------------------------------------------

        except EOFError:

            print()

            print(

                "AI Video Tutor stopped."

            )

            print()

            break


# ============================================================
# START APPLICATION
# ============================================================

if __name__ == "__main__":

    main()