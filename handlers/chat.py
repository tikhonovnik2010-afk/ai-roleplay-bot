from aiogram import Router
from aiogram.types import Message

from database.database import (

    get_character,

    save_message,

    get_last_messages,

    get_memories,

    update_affection
)

from ai.prompt_builder import build_prompt

from ai.llm import generate_response


router = Router()


@router.message()
async def rp_chat(message: Message):

    character = await get_character(
        message.from_user.id
    )

    if not character:

        return

    user_text = message.text

    # =========================
    # MEMORY
    # =========================

    memories = await get_memories(
        message.from_user.id
    )

    memories_text = "\n".join(memories)

    # =========================
    # EMOTION
    # =========================

    emotion = character[16]

    # =========================
    # BUILD PROMPT
    # =========================

    system_prompt = build_prompt(

        character,
        memories_text,
        emotion,
        user_text
    )

    # =========================
    # LAST CHAT HISTORY
    # =========================

    history = await get_last_messages(
        message.from_user.id
    )

    messages = [

        {
            "role": "system",
            "content": system_prompt
        }
    ]

    for role, content in history:

        messages.append({
            "role": role,
            "content": content
        })

    messages.append({
        "role": "user",
        "content": user_text
    })

    # =========================
    # AI RESPONSE
    # =========================

    response = await generate_response(
        messages
    )

    # =========================
    # SAVE CHAT
    # =========================

    await save_message(

        message.from_user.id,
        "user",
        user_text
    )

    await save_message(

        message.from_user.id,
        "assistant",
        response
    )

    # =========================
    # SIMPLE RELATIONSHIP LOGIC
    # =========================

    positive_words = [

        "люблю",
        "спасибо",
        "милая",
        "класс",
        "хорошо"
    ]

    if any(
        word in user_text.lower()
        for word in positive_words
    ):

        await update_affection(
            message.from_user.id,
            1
        )

    # =========================
    # SEND RESPONSE
    # =========================

    await message.answer(response)
