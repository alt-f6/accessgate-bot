from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

def start_kb() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="Проверить доступ", callback_data="go_access")]
    ])

def access_kb() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="Получить задачу", callback_data="get_test_task")]
    ])