from moviepy import (
    VideoFileClip,
    AudioFileClip,
    concatenate_audioclips
)


ANIMATION_FILE = (
    "output/animation.mp4"
)


FINAL_AUDIO = (
    "output/complete_voice.mp3"
)


FINAL_VIDEO = (
    "output/final_video.mp4"
)


def merge_audio_segments(
    number_of_segments
):

    clips = []


    for i in range(
        number_of_segments
    ):

        filename = (

            f"output/"
            f"segment_{i + 1}.mp3"

        )


        audio = AudioFileClip(

            filename

        )


        clips.append(

            audio

        )


    complete_audio = concatenate_audioclips(

        clips

    )


    complete_audio.write_audiofile(

        FINAL_AUDIO

    )


    complete_audio.close()


    for clip in clips:

        clip.close()


def merge_video_audio():

    video = VideoFileClip(

        ANIMATION_FILE

    )


    audio = AudioFileClip(

        FINAL_AUDIO

    )


    video_duration = (

        video.duration

    )


    audio_duration = (

        audio.duration

    )


    print(

        f"Video duration: "
        f"{video_duration:.2f}s"

    )


    print(

        f"Audio duration: "
        f"{audio_duration:.2f}s"

    )


    # If animation is slightly shorter,
    # extend the final frame.

    if video_duration < audio_duration:

        video = video.with_duration(

            audio_duration

        )


    # If animation is longer,
    # trim it to audio.

    elif video_duration > audio_duration:

        video = video.subclipped(

            0,

            audio_duration

        )


    final_video = video.with_audio(

        audio

    )


    final_video.write_videofile(

        FINAL_VIDEO,

        codec="libx264",

        audio_codec="aac",

        fps=30

    )


    video.close()

    audio.close()

    final_video.close()