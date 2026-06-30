import asyncio
from create_bot import bot, dp
from handlers import start, memo, reminder, fallback
from scheduler import setup_scheduler   # импортируем

async def main():
    # Запускаем планировщик
    setup_scheduler()

    dp.include_router(start.router)
    dp.include_router(memo.router)
    dp.include_router(reminder.router)
    dp.include_router(fallback.router)

    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())