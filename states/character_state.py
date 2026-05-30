from aiogram.fsm.state import (
    State,
    StatesGroup
)


class CharacterCreation(StatesGroup):

    waiting_name = State()

    waiting_universe = State()

    waiting_mode = State()

    waiting_story = State()
