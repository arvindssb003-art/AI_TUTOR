import asyncio

import edge_tts

from mutagen.mp3 import MP3


VOICE = "en-US-AriaNeural"


OUTPUT_DIR = "output"


async def create_voice(
    text,
    filename
):

    communicate = edge_tts.Communicate(

        text=text,

        voice=VOICE
    )


    await communicate.save(

        filename
    )


def generate_all_voice(
    segments
):

    for i, segment in enumerate(
        segments
    ):

        filename = (

            f"{OUTPUT_DIR}/"
            f"segment_{i + 1}.mp3"

        )


        print(
            f"Generating voice "
            f"{i + 1}/{len(segments)}..."
        )


        asyncio.run(

            create_voice(

                segment["text"],

                filename

            )

        )


def get_audio_durations(
    number_of_segments
):

    durations = []


    for i in range(
        number_of_segments
    ):

        filename = (

            f"{OUTPUT_DIR}/"
            f"segment_{i + 1}.mp3"

        )


        audio = MP3(
            filename
        )


        durations.append(

            audio.info.length

        )


    return durations