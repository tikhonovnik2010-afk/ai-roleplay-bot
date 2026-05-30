from aiogram.types import (

    ReplyKeyboardMarkup,
    KeyboardButton
)


def mode_keyboard():

    return ReplyKeyboardMarkup(

        keyboard=[

            [
                KeyboardButton(
                    text="Обычный"
                )
            ],

            [
                KeyboardButton(
                    text="Флирт"
                )
            ],

            [
                KeyboardButton(
                    text="Агрессивный"
                )
            ],

            [
                KeyboardButton(
                    text="Канон"
                )
            ]
        ],

        resize_keyboard=True
    )
