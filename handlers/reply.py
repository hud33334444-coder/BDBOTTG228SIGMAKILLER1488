from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, ReplyKeyboardRemove
import asyncio

bot = Bot(token="ВАШ_ТОКЕН")
dp = Dispatcher()

# Создаём клавиатуру
main_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="📝 Показать меню")],
        [KeyboardButton(text="ℹ️ Помощь"), KeyboardButton(text="📞 Контакты")]
    ],
    resize_keyboard=True,  # уменьшить размер кнопок
    input_field_placeholder="Выберите действие..."  # подсказка в поле ввода
)

@dp.message(Command("start"))
async def start(message: types.Message):
    # Отвечаем на сообщение И показываем клавиатуру
    await message.reply(
        "Добро пожаловать! Используйте кнопки ниже:",
        reply_markup=main_keyboard
    )

@dp.message(lambda m: m.text == "📝 Показать меню")
async def show_menu(message: types.Message):
    await message.reply(
        "📋 Главное меню:\n1. Профиль\n2. Настройки\n3. Выйти",
        reply_markup=main_keyboard
    )

@dp.message(lambda m: m.text == "ℹ️ Помощь")
async def help_handler(message: types.Message):
    await message.reply(
        "Бот умеет:\n- Показывать меню\n- Отвечать на команды",
        reply_markup=main_keyboard
    )

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())