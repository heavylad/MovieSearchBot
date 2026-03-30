import asyncio
import os
from dataclasses import dataclass
from aiogram import Bot, Dispatcher
from dotenv import load_dotenv


@dataclass
class Config:
    token: str


class TelegramBot:
    def __init__(self, config: Config):
        self.bot = Bot(token=config.token)
        self.dp = Dispatcher()

    async def _on_startup(self):
        me = await self.bot.get_me()
        print(f"✅ Бот @{me.username} успешно запущен!")

    async def start(self):
        await self._on_startup()
        try:
            await self.bot.delete_webhook(drop_pending_updates=True)
            await self.dp.start_polling(self.bot)
        finally:
            await self.bot.session.close()


async def main():
    load_dotenv()

    config = Config(token=os.getenv("BOT_TOKEN"))

    if not config.token:
        print("Ошибка: Токен не найден в .env")
        return

    app = TelegramBot(config)
    await app.start()


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("Бот выключен")
