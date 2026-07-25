import json
import shutil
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
# OUTPUT FOLDER
# ============================================================

OUTPUT_DIR = Path("output")


# ============================================================
# CLEAN OLD OUTPUT FILES
# ============================================================

def clean_output():

    OUTPUT_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    print()
    print("Cleaning previous generated files...")

    for item in OUTPUT_DIR.iterdir():

        try:

            if item.is_dir():

                shutil.rmtree(item)

            else:

                item.unlink()

        except Exception as error:

            print(
                f"Warning: Could not remove "
                f"{item}: {error}"
            )

    print(
        "Previous files removed."
    )


# ============================================================
# GENERATE VIDEO
# ============================================================

def generate_video(question):

    print()
    print("=" * 60)
    print("STARTING VIDEO GENERATION")
    print("=" * 60)
    print()


    # --------------------------------------------------------
    # IMPORTANT:
    # Remove previous question's files
    # --------------------------------------------------------

    clean_output()


    # --------------------------------------------------------
    # STEP 1: GENERATE LESSON
    # --------------------------------------------------------

    print()
    print("Generating lesson...")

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


    print(
        f"Created {len(segments)} lesson segments."
    )


    # --------------------------------------------------------
    # STEP 2: GENERATE VOICE
    # --------------------------------------------------------

    print()
    print("Generating voice...")

    generate_all_voice(
        segments
    )


    # --------------------------------------------------------
    # STEP 3: GET EXACT AUDIO DURATIONS
    # --------------------------------------------------------

    print()
    print("Measuring voice timing...")

    durations = get_audio_durations(
        len(segments)
    )


    if len(durations) != len(segments):

        raise ValueError(
            "Number of audio durations does not "
            "match number of lesson segments."
        )


    for i, duration in enumerate(durations):

        segments[i][
            "duration"
        ] = duration

        print(
            f"Segment {i + 1}: "
            f"{duration:.2f} seconds"
        )


    # --------------------------------------------------------
    # STEP 4: SAVE LESSON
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


    # --------------------------------------------------------
    # STEP 5: GENERATE MANIM CODE
    # --------------------------------------------------------

    print()
    print(
        "Creating synchronized animation..."
    )


    manim_code = generate_manim_code(
        question,
        lesson
    )


    save_manim_code(
        manim_code
    )


    # --------------------------------------------------------
    # STEP 6: RENDER MANIM
    # --------------------------------------------------------

    print()
    print(
        "Rendering animation..."
    )


    render_manim()


    # --------------------------------------------------------
    # STEP 7: MERGE AUDIO SEGMENTS
    # --------------------------------------------------------

    print()
    print(
        "Joining voice segments..."
    )


    merge_audio_segments(
        len(segments)
    )


    # --------------------------------------------------------
    # STEP 8: CREATE FINAL VIDEO
    # --------------------------------------------------------

    print()
    print(
        "Creating final video..."
    )


    merge_video_audio()


    # --------------------------------------------------------
    # CHECK FINAL VIDEO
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
    print("=" * 60)
    print("VIDEO READY")
    print("=" * 60)
    print()

    print(
        f"Final video: {final_video}"
    )

    print()


    # --------------------------------------------------------
    # IMPORTANT:
    #
    # Do NOT clean output here.
    #
    # The final video is still needed by the user.
    #
    # When the next question comes,
    # clean_output() will remove everything.
    # --------------------------------------------------------

    return final_video


# ============================================================
# MAIN CHATBOT
# ============================================================

def main():

    print()
    print("=" * 60)
    print("                 AI VIDEO TUTOR")
    print("=" * 60)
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
            # ASK QUESTION
            # ------------------------------------------------

            question = input(
                "You: "
            ).strip()


            # ------------------------------------------------
            # EMPTY INPUT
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
                    "a video explanation."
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
                        "Your video is ready:"
                    )

                    print(
                        final_video
                    )

                    print()

                    print(
                        "Ask another question "
                        "to generate a new video."
                    )

                    print()


                except Exception as error:

                    print()

                    print("=" * 60)

                    print(
                        "VIDEO GENERATION FAILED"
                    )

                    print("=" * 60)

                    print()

                    print(
                        str(error)
                    )

                    print()

                    # ----------------------------------------
                    # Clean failed generation
                    # ----------------------------------------

                    clean_output()

                    print(
                        "Temporary files cleaned."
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


        except KeyboardInterrupt:

            print()

            print(
                "AI Video Tutor stopped."
            )

            print()

            break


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