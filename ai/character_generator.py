import json

from openai import AsyncOpenAI

from config import OPENROUTER_API_KEY


client = AsyncOpenAI(
    api_key=OPENROUTER_API_KEY,
    base_url="https://openrouter.ai/api/v1"
)


async def generate_character(

    name,
    universe,
    mode

):

    prompt = f"""
Создай полноценного ролевого персонажа.

Имя:
{name}

Вселенная:
{universe}

Режим:
{mode}

Верни ТОЛЬКО JSON.

Формат:

{{
  "personality": "",
  "description": "",
  "speech_style": "",
  "behavior": "",
  "fears": "",
  "goals": "",
  "likes": "",
  "dislikes": "",
  "emotional_profile": ""
}}

Без пояснений.
"""

    response = await client.chat.completions.create(

        model="openai/gpt-4o-mini",

        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],

        temperature=1.0,

        max_tokens=800
    )

    text = response.choices[0].message.content

    try:

        return json.loads(text)

    except Exception:

        return {

            "personality": "adaptive",

            "description": text,

            "speech_style": "natural",

            "behavior": "dynamic",

            "fears": "unknown",

            "goals": "unknown",

            "likes": "unknown",

            "dislikes": "unknown",

            "emotional_profile": "stable"
        }
