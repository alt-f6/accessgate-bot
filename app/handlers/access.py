from aiogram import Router, F
from aiogram.types import CallbackQuery
from aiogram.fsm.context import FSMContext
from app.texts import ACCESS_INTRO, TEST_TASK
from app.keyboards import access_kb
from app.states import Gate
from app.sheets.log import upsert_user_row

router = Router()

@router.callback_query(F.data == "go_access")
async def go_access(cb: CallbackQuery, state: FSMContext, store, sheet_ws):
    user_id = cb.from_user.id
    username = cb.from_user.username or ""

    user = store.get(user_id)
    user.reached_filter = True

    from app.sheets.log import upsert_user_row
    upsert_user_row(sheet_ws, username=username, user_id=user_id, data={
        "reached_filter": user.reached_filter,
        "attempted_test": user.attempted_test,
        "passed": user.passed,
    })

    await cb.message.answer(ACCESS_INTRO, reply_markup=access_kb())
    await cb.answer()

@router.callback_query(F.data == "get_test_task")
async def get_test_task(cb: CallbackQuery, state: FSMContext):
    await cb.message.answer(TEST_TASK)
    await state.set_state(Gate.waiting_test_submission)
    await cb.answer()