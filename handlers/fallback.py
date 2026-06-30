from aiogram import Router, types

router = Router()

BUTTON_TEXTS = [
    "📋 Памятка по уходу",
    "⏰ Напомнить обработать",
    "🔔 Ежедневные уведомления",
    "❓ Частые вопросы",
    "🆘 Срочная помощь",
    "⚠️ Тревожные признаки",
]

@router.message()
async def handle_other_messages(message: types.Message):
    if message.text and not message.text.startswith('/') and message.text not in BUTTON_TEXTS:
        await message.answer(
            "🙅‍♀️ Я понимаю только команды и кнопки меню.\n"
            "Пожалуйста, используйте кнопки под строкой ввода."
        )