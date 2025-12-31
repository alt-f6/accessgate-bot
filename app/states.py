from aiogram.fsm.state import State, StatesGroup

class Gate(StatesGroup):
    waiting_test_submission = State()