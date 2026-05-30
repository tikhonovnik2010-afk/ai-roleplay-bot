from aiogram import Router

from aiogram.types import Message

from aiogram.filters import CommandStart


router = Router()


@router.message(CommandStart())
async def start_command(message: Message):

    await message.answer(

        "Добро пожаловать в AI RP Bot.\n\n"

        "Команды:\n"
        "/create — создать персонажа\n\n"

        "После создания персонажа "
        "можно сразу начинать RP."
    )

