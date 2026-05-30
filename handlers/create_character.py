from aiogram import Router
from aiogram.types import Message
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext

from states.character_state import CharacterCreation

from keyboards.reply import mode_keyboard

from ai.character_generator import generate_character

from database.database import save_character


router = Router()


@router.message(Command("create"))
async def create_character_start(

    message: Message,
    state: FSMContext

):

    await message.answer(
        "Введите имя персонажа:"
    )

    await state.set_state(
        CharacterCreation.waiting_name
    )


@router.message(CharacterCreation.waiting_name)
async def get_name(

    message: Message,
    state: FSMContext

):

    await state.update_data(
        name=message.text
    )

    await message.answer(
        "Из какой вселенной персонаж?"
    )

    await state.set_state(
        CharacterCreation.waiting_universe
    )


@router.message(CharacterCreation.waiting_universe)
async def get_universe(

    message: Message,
    state: FSMContext

):

    await state.update_data(
        universe=message.text
    )

    await message.answer(
        "Выберите режим общения:",
        reply_markup=mode_keyboard()
    )

    await state.set_state(
        CharacterCreation.waiting_mode
    )


@router.message(CharacterCreation.waiting_mode)
async def get_mode(

    message: Message,
    state: FSMContext

):

    await state.update_data(
        mode=message.text
    )

    await message.answer(
        "Опишите стартовую сцену:"
    )

    await state.set_state(
        CharacterCreation.waiting_story
    )


@router.message(CharacterCreation.waiting_story)
async def get_story(

    message: Message,
    state: FSMContext

):

    await state.update_data(
        story=message.text
    )

    data = await state.get_data()

    await message.answer(
        "Создаю персонажа..."
    )

    character = await generate_character(

        data["name"],
        data["universe"],
        data["mode"]
    )

    await save_character(

        user_id=message.from_user.id,

        name=data["name"],
        universe=data["universe"],
        mode=data["mode"],

        personality=character["personality"],
        description=character["description"],
        speech_style=character["speech_style"],

        behavior=character["behavior"],

        fears=character["fears"],
        goals=character["goals"],

        likes=character["likes"],
        dislikes=character["dislikes"],

        emotional_profile=character["emotional_profile"],

        story=data["story"]
    )

    await message.answer(

        f"Персонаж создан!\n\n"

        f"Имя: {data['name']}\n"
        f"Вселенная: {data['universe']}\n"
        f"Режим: {data['mode']}\n\n"

        f"Описание:\n"
        f"{character['description']}"
    )

    await state.clear()

