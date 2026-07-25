import os
import json

from dotenv import load_dotenv
from groq import Groq

from prompts.prompts import (
    LESSON_PROMPT,
    MANIM_PROMPT
)


load_dotenv()


GROQ_API_KEY = os.getenv(
    "GROQ_API_KEY"
)


if not GROQ_API_KEY:

    raise ValueError(
        "GROQ_API_KEY is missing from .env"
    )


client = Groq(
    api_key=GROQ_API_KEY
)


MODEL = "llama-3.3-70b-versatile"


def classify_question(question):

    response = client.chat.completions.create(

        model=MODEL,

        temperature=0,

        messages=[

            {
                "role": "system",

                "content": """
You are a strict classifier for an AI educational video tutor.

Classify the user's message into exactly ONE category.

EDUCATIONAL:
The user wants to learn something, understand something,
solve a problem, or asks a factual educational question.

Examples:
- Explain photosynthesis
- What is gravity?
- Who is the Prime Minister of India?
- Explain Newton's first law
- Solve 2 + 2
- What is the capital of India?
- Explain the water cycle
- What is artificial intelligence?
- Explain the French Revolution

CASUAL:
Greetings, thanks, goodbye, or normal small talk.

Examples:
- Hi
- Hello
- Hey
- Good morning
- How are you?
- Thanks
- Thank you
- Bye

OUT_OF_SCOPE:
Requests that are not educational or learning related.

Examples:
- Tell me a joke
- Order food
- Book a hotel
- Play music
- Write a shopping list

IMPORTANT:
If the question is a factual question about a person,
place, science, history, geography, politics, or general
knowledge, classify it as EDUCATIONAL.

Return ONLY one of these three words:

EDUCATIONAL
CASUAL
OUT_OF_SCOPE
"""
            },

            {
                "role": "user",

                "content": question
            }

        ]
    )


    result = (

        response
        .choices[0]
        .message
        .content
        .strip()
        .upper()

    )


    if result not in [

        "EDUCATIONAL",

        "CASUAL",

        "OUT_OF_SCOPE"

    ]:

        return "OUT_OF_SCOPE"


    return result


def generate_lesson(question):

    response = client.chat.completions.create(

        model=MODEL,

        temperature=0.2,

        messages=[

            {
                "role": "system",
                "content": LESSON_PROMPT
            },

            {
                "role": "user",
                "content": question
            }

        ]
    )


    result = response.choices[0].message.content


    result = result.replace(
        "```json",
        ""
    )

    result = result.replace(
        "```",
        ""
    )


    result = result.strip()


    try:

        lesson = json.loads(
            result
        )

    except json.JSONDecodeError:

        start = result.find(
            "{"
        )

        end = result.rfind(
            "}"
        )

        if start == -1 or end == -1:

            raise ValueError(
                "Groq did not return valid JSON."
            )

        lesson = json.loads(
            result[
                start:end + 1
            ]
        )


    if "segments" not in lesson:

        raise ValueError(
            "Lesson does not contain segments."
        )


    if not lesson["segments"]:

        raise ValueError(
            "No lesson segments generated."
        )


    return lesson


def generate_manim_code(
    question,
    lesson
):

    lesson_json = json.dumps(
        lesson,
        indent=2,
        ensure_ascii=False
    )


    prompt = MANIM_PROMPT.format(

        question=question,

        lesson=lesson_json

    )


    response = client.chat.completions.create(

        model=MODEL,

        temperature=0.1,

        messages=[

            {
                "role": "system",
                "content": prompt
            },

            {
                "role": "user",

                "content": (
                    "Generate the complete "
                    "Manim Python code."
                )
            }

        ]
    )


    code = response.choices[0].message.content


    code = code.replace(
        "```python",
        ""
    )

    code = code.replace(
        "```",
        ""
    )


    return code.strip()