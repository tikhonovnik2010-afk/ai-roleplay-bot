from openai import AsyncOpenAI

from config import OPENROUTER_API_KEY


client = AsyncOpenAI(
    api_key=OPENROUTER_API_KEY,
    base_url="https://openrouter.ai/api/v1"
)


MODEL = "openai/gpt-4o-mini"


async def generate_response(messages):

    try:

        response = await client.chat.completions.create(

            model=MODEL,

            messages=messages,

            temperature=0.9,

            max_tokens=500
        )

        return response.choices[0].message.content

    except Exception as e:

        return f"Ошибка AI: {e}"
