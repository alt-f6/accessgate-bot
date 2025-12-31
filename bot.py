import asyncio
from aiogram import Bot, Dispatcher

from app.config import load_config
from app.storage.memory_store import MemoryStore
from app.sheets.client import get_sheet

from app.handlers.start import router as start_router
from app.handlers.access import router as access_router
from app.handlers.submit import router as submit_router
from app.handlers.tasks import router as tasks_router
from app.handlers.admin import router as admin_router

async def main():
    config = load_config()
    bot = Bot(token=config.bot_token)
    dp = Dispatcher()

    store = MemoryStore()

    sh = get_sheet(config.gsheet_id, config.google_credentials_file)
    ws = sh.worksheet("log2")

    dp["config"] = config
    dp["store"] = store
    dp["sheet_ws"] = ws

    dp.include_router(start_router)
    dp.include_router(access_router)
    dp.include_router(submit_router)
    dp.include_router(tasks_router)
    dp.include_router(admin_router)

    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())