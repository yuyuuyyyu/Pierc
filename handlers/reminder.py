import asyncio
from aiogram import Router, types
from aiogram.types import CallbackQuery
from keyboards.all_keyboards import reminder_time_kb, cancel_reminder_kb




router = Router()

# Словарь для отслеживания ввода своего времени
user_states = {}

# Словарь активных задач (для отмены)
active_tasks = {}  # user_id -> asyncio.Task

# --------------------- НАПОМИНАНИЯ ---------------------

@router.message(lambda message: message.text == "⏰ Напомнить обработать")
async def ask_reminder_time(message: types.Message):
    await message.answer(
        "⏰ Выберите интервал для напоминания:",
        reply_markup=reminder_time_kb
    )

@router.callback_query(lambda c: c.data.startswith("remind_"))
async def handle_reminder_callback(callback: CallbackQuery):
    data = callback.data
    minutes = None

    if data == "remind_30":
        minutes = 30
    elif data == "remind_60":
        minutes = 60
    elif data == "remind_90":
        minutes = 90
    elif data == "remind_120":
        minutes = 120
    elif data == "remind_custom":
        user_states[callback.from_user.id] = "waiting_for_time"
        await callback.message.edit_text(
            "✏️ Напишите число — количество минут (например, 45):"
        )
        await callback.answer()
        return

    user_states[callback.from_user.id] = None
    await callback.message.edit_text(
        f"✅ Напомню через {minutes} минут(ы).\n"
        "Я пришлю уведомление, когда пора будет обработать пирсинг.",
        reply_markup=cancel_reminder_kb   # добавляем кнопку отмены
    )
    await callback.answer()

    # Создаём задачу и сохраняем
    task = asyncio.create_task(send_reminder_after_delay(callback.from_user.id, minutes))
    active_tasks[callback.from_user.id] = task

@router.message()
async def handle_custom_time(message: types.Message):
    user_id = message.from_user.id
    if user_states.get(user_id) != "waiting_for_time":
        return

    try:
        minutes = int(message.text)
        if minutes <= 0:
            await message.answer("❌ Введите положительное число.")
            return

        user_states[user_id] = None
        await message.answer(
            f"✅ Напомню через {minutes} минут(ы).",
            reply_markup=cancel_reminder_kb
        )
        task = asyncio.create_task(send_reminder_after_delay(user_id, minutes))
        active_tasks[user_id] = task

    except ValueError:
        await message.answer("❌ Пожалуйста, введите число.")

async def send_reminder_after_delay(user_id: int, delay_minutes: int):
    await asyncio.sleep(delay_minutes * 60)
    from create_bot import bot
    await bot.send_message(
        user_id,
        "🔔 **Напоминание!**\n"
        "Пора обработать пирсинг!\n"
        "Не забудьте промыть Мирамистином и убрать выделения."
    )
    # Удаляем задачу из словаря после выполнения
    if user_id in active_tasks:
        del active_tasks[user_id]

# --------------------- ОТМЕНА НАПОМИНАНИЯ ---------------------

@router.callback_query(lambda c: c.data == "cancel_reminder")
async def cancel_reminder(callback: CallbackQuery):
    user_id = callback.from_user.id
    task = active_tasks.get(user_id)

    if task and not task.done():
        task.cancel()
        del active_tasks[user_id]
        await callback.message.edit_text(
            "❌ Напоминание отменено.\n"
            "Если передумаете, просто установите новое."
        )
        await callback.answer()
    else:
        await callback.message.edit_text(
            "⚠️ У вас нет активных напоминаний."
        )
        await callback.answer()

