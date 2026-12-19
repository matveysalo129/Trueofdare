
import asyncio

from aiogram import Bot, Dispatcher

from config import BOT_TOKEN
from inline import router as inline_router


async def main():

    if not BOT_TOKEN or BOT_TOKEN == "ВСТАВЬ_СЮДА_ТОКЕН_БОТА":
        raise RuntimeError("Не указан токен бота в config.py")

    bot = Bot(token=BOT_TOKEN)
    dp = Dispatcher()

    dp.include_router(inline_router)

    print("Бот запущен!")

    try:
        await dp.start_polling(bot)
    finally:
        await bot.session.close()


if __name__ == "__main__":
    asyncio.run(main())
