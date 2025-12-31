from aiogram import Router
from aiogram.types import Message
from aiogram.fsm.context import FSMContext
from app.states import Gate
from app.sheets.log import upsert_user_row

router = Router()

@router.message(Gate.waiting_test_submission)
async def submit_test(message: Message, state: FSMContext, store, sheet_ws):
    text = (message.text or "").strip()
    if not text:
        return
    
    user_id = message.from_user.id
    username = message.from_user.username or ""

    user = store.get(user_id)
    user.attempted_test = True
    user.last_submission_text = text

    upsert_user_row(sheet_ws, username=username, user_id=user_id, data={
        "reached_filter": user.reached_filter,
        "attempted_test": user.attempted_test,
        "passed": user.passed,
    })

    await state.clear()
    await message.answer("Принято.")