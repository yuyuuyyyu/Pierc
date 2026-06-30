from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardMarkup, InlineKeyboardButton

# Главное меню (Reply-кнопки)
main_menu = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="📋 Памятка по уходу")],
        [KeyboardButton(text="⏰ Напомнить обработать")],
        [KeyboardButton(text="🔔 Ежедневные уведомления")],
        #[KeyboardButton(text="❓ Частые вопросы")],
        #[KeyboardButton(text="🆘 Срочная помощь")],
        [KeyboardButton(text="⚠️ Тревожные признаки")],
    ],
    resize_keyboard=True,          # кнопки будут компактными
)

# Inline-клавиатура для выбора типа пирсинга (для памятки)
piercing_type_kb = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(text="👂 Прокол лица/уха", callback_data="piercing_face"),
            InlineKeyboardButton(text="👅 Прокол полости рта", callback_data="piercing_mouth"),
        ],
        [
            InlineKeyboardButton(text="😉 Прокол пупка", callback_data="piercing_navel"),
            InlineKeyboardButton(text="📋 Все правила", callback_data="piercing_all"),
        ],
        [
        InlineKeyboardButton(text="🔙 Назад", callback_data="piercing_back"),   # новая кнопка
        ],
    ]
)

# Inline-клавиатура для выбора интервала напоминания
reminder_time_kb = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(text="⏱ 30 минут", callback_data="remind_30"),
            InlineKeyboardButton(text="⏱ 60 минут", callback_data="remind_60"),
        ],
        [
            InlineKeyboardButton(text="⏱ 90 минут", callback_data="remind_90"),
            InlineKeyboardButton(text="⏱ 120 минут", callback_data="remind_120"),
        ],
        [
            InlineKeyboardButton(text="✏️ Своё время", callback_data="remind_custom"),
        ],
    ]
)

# Inline-клавиатура для отмены напоминания
cancel_reminder_kb = InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text="❌ Отменить напоминание", callback_data="cancel_reminder")]
    ]
)

# Кнопка "Назад" для возврата к выбору типа пирсинга
back_to_piercing_kb = InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text="🔙 Назад", callback_data="back_to_piercing")]
    ]
)