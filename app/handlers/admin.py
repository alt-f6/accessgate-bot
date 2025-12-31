from aiogram import Router, F
from aiogram.types import Message
from app.texts import PASS_TEXT, FAIL_TEXT

router = Router()

def _is_admin(message: Message, admin_ids: set[int]) -> bool:
    return message.from_user and message.from_user.id in admin_ids

@router.message(F.text.startswith("/pass"))
async def admin_pass(message: Message, config, store, sheet_ws):
    if not _is_admin(message, config.admin_ids):
        return
    
    parts = (message.text or "").split()
    if len(parts) != 2:
        await message.answer("Формат: /pass <user_id>")
        return
    
    user_id = int(parts[1])
    user = store.get(user_id)
    user.passed = True

    try:
        await message.bot.send_message(user_id, PASS_TEXT)
    except Exception:
        pass

    username = ""
    upsert_payload = {
        "reached_filter": user.reached_filter,
        "attempted_test": user.attempted_test,
        "passed": user.passed,
    }
    from app.sheets.log import upsert_user_row
    upsert_user_row(sheet_ws, username=username, user_id=user_id, data=upsert_payload)

    await message.answer("PASS Поставлен")

@router.message(F.text.startswith("/fail"))
async def admin_fail(message: Message, config, store, sheet_ws):
    if not _is_admin(message, config.admin_ids):
        return
    
    parts = (message.text or "").split()
    if len(parts) != 2:
        await message.answer("Формат: /fail <user_id>")
        return
    
    user_id = int(parts[1])
    user = store.get(user_id)
    user.passed = False

    try:
        await message.bot.send_message(user_id, FAIL_TEXT)
    except Exception:
        pass

    username = ""
    upsert_payload = {
        "reached_filter": user.reached_filter,
        "attempted_test": user.attempted_test,
        "passed": user.passed,
    }
    from app.sheets.log import upsert_user_row
    upsert_user_row(sheet_ws, username=username, user_id=user_id, data=upsert_payload)

    await message.answer("FAIL Поставлен")

@router.message(F.text == "/review")
async def admin_review(message: Message, config, store):
    if not _is_admin(message, config.admin_ids):
        return
    
    data = []
    for uid, ug in store.users.items():
        if ug.last_submission_text:
            data.append(f"{uid}: {ug.last_submission_text[:200]}")

    if not data:
        await message.answer("Нет новых сдач")
        return
    
    await message.answer("\n\n".join(data))