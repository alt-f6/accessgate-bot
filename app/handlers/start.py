from aiogram import Router, F
from aiogram.types import Message, CallbackQuery
from app.texts import START_TEXT
from app.keyboards import start_kb

router = Router()

@router.message(F.text == "/start")
async def start(message: Message):
    await message.answer(START_TEXT, reply_markup=start_kb())