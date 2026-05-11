from aiogram import Bot, Dispatcher, types
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.filters import Command

# Простые inline кнопки
inline_keyboard = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(text="👍 Да", callback_data="yes"),
            InlineKeyboardButton(text="👎 Нет", callback_data="no")
        ],
        [
            InlineKeyboardButton(text="❓ Помощь", callback_data="help"),
            InlineKeyboardButton(text="📞 Контакты", callback_data="contacts")
        ],
        [
            InlineKeyboardButton(text="🔗 Ссылка", url="https://example.com")
        ]
    ]
)


@dp.message(Command("poll"))
async def poll_handler(message: types.Message):
    await message.answer(
        "Вам нравится этот бот?",
        reply_markup=inline_keyboard
    )


# Обработка нажатий inline кнопок
@dp.callback_query()
async def handle_callback(callback: types.CallbackQuery):
    if callback.data == "yes":
        await callback.answer("Спасибо! ❤️")  # всплывающее уведомление
        await callback.message.edit_text("Вы ответили: Да 👍")  # меняем сообщение
    elif callback.data == "no":
        await callback.answer("Жаль 😢", show_alert=True)  # с всплывающим окном
        await callback.message.edit_text("Вы ответили: Нет 👎")
    elif callback.data == "help":
        await callback.answer("Я простой бот-опросник", show_alert=False)
    elif callback.data == "contacts":
        await callback.answer("@username - для связи")

    # ВСЕГДА отвечайте на callback, чтобы убрать "часики" на кнопке
    # await callback.answer()  # пустой ответ тоже подойдёт