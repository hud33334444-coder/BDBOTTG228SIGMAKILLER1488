import asyncio
from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode

from handlers.admin import admin
from handlers.config import TOKEN
from handlers.user import user


async def startup():
    print("Starting up...")


async def shutdown():
    print("Shutting down...")
    print(90 + 10 + 60 + 90)


async def main():
    bot = Bot(token=TOKEN, default=DefaultBotProperties(parse_mode=ParseMode.HTML))
 
    dp = Dispatcher()
    dp.include_routers(user, admin)

    dp.startup.register(startup)
    dp.shutdown.register(shutdown)

    await dp.start_polling(bot)


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        pass




# старт - проверка на право доступа - добавление в бд и одновременно в гугл таблицу
# - потом можно редачить - удалять.