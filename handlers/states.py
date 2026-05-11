from aiogram.fsm.state import State, StatesGroup


class AdminStates(StatesGroup):
    waiting_for_add_data = State()
    waiting_for_delete_id = State()
    waiting_for_edit_id = State()
    waiting_for_edit_data = State()
    playwrite = State()
