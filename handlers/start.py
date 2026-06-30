from aiogram import Router, types
from aiogram.filters import CommandStart
from keyboards.all_keyboards import main_menu   # импорт клавиатуры
from scheduler import daily_subscribers
router = Router()

@router.message(CommandStart())
async def cmd_start(message: types.Message):
    await message.answer(
        "👋 Привет! Я бот-помощник по уходу за пирсингом.\n"
        "Выберите действие из меню ниже:",
        reply_markup=main_menu   # обязательно передаём клавиатуру
    )


# --------------------- ЕЖЕДНЕВНЫЕ УВЕДОМЛЕНИЯ ---------------------
@router.message(lambda message: message.text == "🔔 Ежедневные уведомления")
async def manage_daily_notifications(message: types.Message):
    print("🔔 Обработчик ЕЖЕДНЕВНЫХ уведомлений сработал!")
    user_id = message.from_user.id
    current = daily_subscribers.get(user_id, False)
    if current:
        daily_subscribers[user_id] = False
        await message.answer("🔕 Ежедневные уведомления **отключены**.")
    else:
        daily_subscribers[user_id] = True
        await message.answer(
            "🔔 Ежедневные уведомления **включены**.\n"
            "Я буду напоминать вам каждый день в 10:00 и 20:00."
        )
# --------------------- EMERGENCY ---------------------
@router.message(lambda message: message.text == "⚠️ Тревожные признаки")
async def emergency_info(message: types.Message):
    print("🔴 Обработчик тревожных признаков сработал!")
    text = """
⚠️ **ТРЕВОЖНЫЕ ПРИЗНАКИ (Обратитесь к специалисту):**

• СИЛЬНОЕ покраснение, пульсирующая, нарастающая боль.
• Гнойные выделения жёлтого или зелёного цвета.
• Повышение температуры тела, озноб.
• Большой болезненный бугорок на проколе.
• Украшение «вросло» или сильно сместилось.

📌 **Что делать:**
НЕ удаляйте украшение самостоятельно! Обратитесь за помощью к мастеру или к врачу-хирургу.

📍 **Мои контакты и адреса:**
TG: @Fdfsfds
Адреса: 
1️⃣Екатерининская улица, 16/5, Мурино, Всеволожский район, Ленинградская область
2️⃣Невский проспект, 88, Санкт-Петербург
"""
    await message.answer(text)