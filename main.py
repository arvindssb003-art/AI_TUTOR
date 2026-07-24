import json

from ai.groq import (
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


def is_greeting(question):

    greetings = [

        "hi",
        "hello",
        "hey",
        "hi there",
        "hello there",
        "hey there",
        "good morning",
        "good afternoon",
        "good evening"

    ]

    return question.lower().strip() in greetings


def is_thanks(question):

    thanks = [

        "thanks",
        "thank you",
        "thankyou",
        "thanks a lot",
        "thank you so much"

    ]

    return question.lower().strip() in thanks


def generate_video(question):

    print()

    print(
        "Generating lesson..."
    )


    # ==================================================
    # STEP 1
    # Generate lesson
    # ==================================================

    lesson = generate_lesson(

        question

    )


    print(

        f"Created "
        f"{len(lesson['segments'])} "
        f"lesson segments."

    )


    # ==================================================
    # STEP 2
    # Generate voice
    # ==================================================

    print()

    print(

        "Generating voice..."

    )


    generate_all_voice(

        lesson["segments"]

    )


    # ==================================================
    # STEP 3
    # Get exact voice duration
    # ==================================================

    print()

    print(

        "Measuring voice timing..."

    )


    durations = get_audio_durations(

        len(

            lesson["segments"]

        )

    )


    for i, duration in enumerate(

        durations

    ):

        lesson["segments"][i][
            "duration"
        ] = duration


        print(

            f"Segment {i + 1}: "
            f"{duration:.2f} seconds"

        )


    # ==================================================
    # STEP 4
    # Save lesson
    # ==================================================

    with open(

        "output/lesson.json",

        "w",

        encoding="utf-8"

    ) as file:

        json.dump(

            lesson,

            file,

            indent=2,

            ensure_ascii=False

        )


    # ==================================================
    # STEP 5
    # Generate Manim code
    # ==================================================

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


    # ==================================================
    # STEP 6
    # Render Manim
    # ==================================================

    print()

    print(

        "Rendering animation..."

    )


    render_manim()


    # ==================================================
    # STEP 7
    # Merge audio
    # ==================================================

    print()

    print(

        "Joining voice segments..."

    )


    merge_audio_segments(

        len(

            lesson["segments"]

        )

    )


    # ==================================================
    # STEP 8
    # Create final video
    # ==================================================

    print()

    print(

        "Creating final video..."

    )


    merge_video_audio()


    print()

    print(

        "=========================================="

    )

    print(

        "          VIDEO READY"

    )

    print(

        "=========================================="

    )

    print()

    print(

        "output/final_video.mp4"

    )

    print()


def main():

    print()

    print(

        "=================================================="

    )

    print(

        "                 AI VIDEO TUTOR"

    )

    print(

        "=================================================="

    )

    print()

    print(

        "Ask a question to generate an educational video."

    )

    print()

    print(

        "You can keep asking questions."

    )

    print()

    print(

        "Type 'exit' or 'quit' to stop."

    )

    print()


    while True:

        try:

            question = input(

                "You: "

            ).strip()


            # ==========================================
            # Empty input
            # ==========================================

            if not question:

                print()

                print(

                    "AI: Please ask me a question."

                )

                print()

                continue


            # ==========================================
            # Exit
            # ==========================================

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


            # ==========================================
            # Greeting
            # ==========================================

            if is_greeting(

                question

            ):

                print()

                print(

                    "AI: Hello! 👋"

                )

                print(

                    "AI: Ask me any educational "
                    "question and I'll create "
                    "an explanatory video for you."

                )

                print()

                continue


            # ==========================================
            # Thanks
            # ==========================================

            if is_thanks(

                question

            ):

                print()

                print(

                    "AI: You're welcome! 😊"

                )

                print()

                continue


            # ==========================================
            # Generate educational video
            # ==========================================

            try:

                generate_video(

                    question

                )


            except Exception as error:

                print()

                print(

                    "AI: I couldn't generate "
                    "the video for that question."

                )

                print()

                print(

                    "Error:"

                )

                print(

                    str(error)

                )

                print()

                print(

                    "You can ask another question."

                )

                print()


            # ==========================================
            # Continue chatbot
            # ==========================================

            print()

            print(

                "-" * 50

            )

            print(

                "Ask another question."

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


if __name__ == "__main__":

    main()