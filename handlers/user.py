
from aiogram import Router
from aiogram.types import Message
from aiogram.filters import CommandStart, Command
from aiogram.fsm.context import FSMContext
import gspread
from database.db import add_users, get_all_users, delete_user, get_user_by_id, update_user
from handlers.states import AdminStates

user = Router()

ADMIN_ID = 8283172304
ADMIN_ID2 = 1102241880
ADMIN_IDS = [ADMIN_ID, ADMIN_ID2]


@user.message(CommandStart())
async def hello(message: Message):
    await message.answer('/admin', parse_mode=None)  # ← добавить


@user.message(Command('admin'))
async def admin(message: Message):
    if message.from_user.id in ADMIN_IDS:
        await message.answer('You are admin, /add , /edit , /del , /all <- your admin pannel',
                             parse_mode=None)  # ← добавить
    else:
        await message.answer('You not have admin', parse_mode=None)  # ← добавить


@user.message(Command('add'))
async def add(message: Message, state: FSMContext):
    await message.answer('Введите данные в формате:\nФИО, возраст, город, номер, примечания',
                         parse_mode=None)  # ← добавить
    await state.set_state(AdminStates.waiting_for_add_data)


@user.message(AdminStates.waiting_for_add_data)
async def waiting_for_add_data(message: Message, state: FSMContext):
    try:
        data = message.text.split(',')
        name = data[0].strip()  # стрип удаляет лишние пробелы
        age = int(data[1].strip())
        city = data[2].strip()
        number = data[3].strip()
        note = data[4].strip()
        key_file_path = r'C:\Users\Admin\PycharmProjects\BDBOTTG228SIGMAKILLER1488\handlers\commanding-iris-495818-u3-65aab9845288.json'
        gc = gspread.service_account(filename=key_file_path)
        sh = gc.open_by_url(
            'https://docs.google.com/spreadsheets/d/1s-Y1aDTgEbkf7AWauPJjKTiokc4Ee--ihj1xqNCI4_Q/edit?gid=0#gid=0')
        ws = sh.sheet1
        ws.update(values=[[name, age, city, number, note]], range_name= 'A2:E2')
        user_id = add_users(name, age, city, number, note)
        await message.answer(f'✅ Добавлен пользователь {user_id}')
        await state.clear()
    except ValueError as v:
        print(v)






@user.message(Command('edit'))
async def edit(message: Message, state: FSMContext):
    await message.answer('Введите ID пользователя для редактирования:', parse_mode=None)  # ← добавить
    await state.set_state(AdminStates.waiting_for_edit_id)


@user.message(AdminStates.waiting_for_edit_id)
async def waiting_for_edit_id(message: Message, state: FSMContext):
    try:
        user_id = int(message.text.strip())
        user_data = get_user_by_id(user_id)

        if not user_data:
            await message.answer('❌', parse_mode=None)  # ← добавить
            await state.clear()
            return

        await state.update_data(user_id=user_id)

        await message.answer(
            f' Редактируем ID: {user_id}\n\n'
            f'Текущие данные:\n'
            f'ФИО: {user_data.name}\n'
            f'Возраст: {user_data.age}\n'
            f'Город: {user_data.city}\n'
            f'Номер: {user_data.number}\n'
            f'Примечания: {user_data.note}\n\n'
            f'Введите новые данные в формате:\n'
            f'ФИО, возраст, город, номер, примечания\n',
            parse_mode=None  # ← добавить
        )
        await state.set_state(AdminStates.waiting_for_edit_data)

    except ValueError:
        await message.answer('❌ Ошибка: ID должен быть числом', parse_mode=None)  # ← добавить
        await state.clear()


@user.message(AdminStates.waiting_for_edit_data)
async def waiting_for_edit_data(message: Message, state: FSMContext):
    try:
        data = await state.get_data()
        user_id = data.get('user_id')

        if not user_id:
            await message.answer('пробуй опять /edit', parse_mode=None)  # ← добавить
            await state.clear()
            return

        new_data = [x.strip() for x in message.text.split(',')]

        name = new_data[0] if len(new_data) >= 1 else None
        age = int(new_data[1]) if len(new_data) >= 2 and new_data[1] else None
        city = new_data[2] if len(new_data) >= 3 else None
        number = new_data[3] if len(new_data) >= 4 else None
        note = new_data[4] if len(new_data) >= 5 else None

        if update_user(user_id, name, age, city, number, note):
            await message.answer(f'Пользователь с ID {user_id} успешно обновлен', parse_mode=None)  # ← добавить
        else:
            await message.answer('Ошибка при обновлении пользователя', parse_mode=None)  # ← добавить
        await state.clear()

    except Exception as e:
        await message.answer(f'Ошибка: {e}', parse_mode=None)  # ← добавить
        await state.clear()


@user.message(Command('del'))
async def remove(message: Message, state: FSMContext):
    await message.answer('Введите ID пользователя для удаления:', parse_mode=None)  # ← добавить
    await state.set_state(AdminStates.waiting_for_delete_id)


@user.message(AdminStates.waiting_for_delete_id)
async def waiting_for_delete_id(message: Message, state: FSMContext):
    try:
        user_id = int(message.text.strip())
        if delete_user(user_id):
            await message.answer(f'Пользователь с ID {user_id} удален', parse_mode=None)  # ← добавить
        else:
            await message.answer(f'Пользователь с ID {user_id} не найден', parse_mode=None)  # ← добавить
        await state.clear()
    except ValueError:
        await message.answer('Ошибка: ID должен быть числом', parse_mode=None)  # ← добавить


@user.message(Command('all'))
async def all(message: Message):
    users = get_all_users()

    if not users:
        await message.answer('Список пользователей пуст', parse_mode=None)  # ← добавить
        return

    response = "СПИСОК ПОЛЬЗОВАТЕЛЕЙ:\n\n"
    for u in users:
        response += f"ID: {u.id}\n"
        response += f"ФИО: {u.name}\n"
        response += f"Возраст: {u.age}\n"
        response += f"Город: {u.city}\n"
        response += f"Номер: {u.number}\n"
        response += f"Примечания: {u.note}\n"
        response += "--------------------\n\n"

    await message.answer(response, parse_mode=None)  # ← добавить