from aiogram import Router, F
from aiogram.types import Message

router = Router()

@router.message(F.text == "/tasks")
async def tasks(message: Message, store):
    user_id = message.from_user.id
    user = store.get(user_id)

    if not user.passed:
        return

    await message.answer(
        "ЗАДАЧА #1\n\n"
        "Нужно:\n"
        "– написать 3 варианта текста для поста\n"
        "– тема: [конкретно]\n"
        "– формат: Telegram\n\n"
        "Оплата: 100₽\n"
        "Срок: сегодня\n"
        "Отправка: одним сообщением\n\n"
        "Отправь результат одним сообщением."
    )
