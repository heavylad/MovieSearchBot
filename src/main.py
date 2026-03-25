import asyncio
import os
from aiogram import Bot, Dispatcher
from dotenv import load_dotenv

load_dotenv()


async def main():
    token = os.getenv("BOT_TOKEN")

    bot = Bot(token=token)
    dp = Dispatcher()

    me = await bot.get_me()
    print(f"✅ Бот @{me.username} успешно запущен!")

    await dp.start_polling(bot)


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("Бот выключен")
