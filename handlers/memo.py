from aiogram import Router, types
from aiogram.types import CallbackQuery
from keyboards.all_keyboards import main_menu, piercing_type_kb, back_to_piercing_kb

router = Router()

# Общая часть для всех
COMMON_TEXT = """
<b>📌 ОСНОВНЫЕ ПРАВИЛА УХОДА</b>

<b>🧼 Обработка (первые 2 недели):</b>
▸ Вымой руки с мылом.
▸ 3-4 раза в день брызгай <b>Мирамистином</b>, <b>Brine Healer'ом</b> или <b>Октенисептом</b> на прокол.
▸ Через 20 секунд аккуратно убери размягчённые выделения ватной палочкой, смоченной в растворе.

<b>🚫 Запреты (все виды пирсинга):</b>
▸ <b>НЕЛЬЗЯ:</b> спирт, перекись, хлоргексидин, йод, зелёнка, народные средства. Антибактериальные мази — только по моей рекомендации.
▸ Баня, сауна, бассейн — исключить <b>на первый месяц</b>. Душ можно, но аккуратно, чтобы не травмировать.
▸ Первые <b>3 дня</b>: без спорта, энергетиков, алкоголя, кофе (1 чашка в день можно).
▸ Не наноси косметику на область прокола.
▸ Не заклеивай прокол пластырем.
▸ Не снимай украшение самостоятельно — для смены обратись к мастеру.

<b>🩹 Общие рекомендации:</b>
▸ Чаще меняй наволочку.
▸ Не травмируй пирсинг наушниками, волосами, расчёской, полотенцами, украшениями, одеждой (осторожно одеваться/раздеваться).
"""

# Специфичные дополнения
FACE_EXTRA = """
<b>👂🏻 ДОПОЛНИТЕЛЬНО ДЛЯ ПРОКОЛА ЛИЦА / УХА</b>
▸ Не спи на стороне пирсинга.
▸ Следи, чтобы наушники, волосы, расчёска, полотенца и украшения не цепляли прокол.
▸ При одевании/раздевании будь особенно аккуратен.
"""

MOUTH_EXTRA = """
<b>👅 ДОПОЛНИТЕЛЬНО ДЛЯ ПРОКОЛА ПОЛОСТИ РТА</b>
▸ Исключи <b>горячую, острую, пряную, сильно солёную</b> еду.
▸ Не ешь сухарики, чипсы, крекеры — крошки могут травмировать канал.
▸ Курить можно через 20 минут после прокола
"""

NAVEL_EXTRA = """
<b>😉 ДОПОЛНИТЕЛЬНО ДЛЯ ПРОКОЛА ПУПКА</b>
▸ Джинсы с высокой талией — <b>мимо</b>.
▸ Попадание биологических жидкостей на пирсинг <b>недопустимо</b>.
"""

@router.message(lambda message: message.text == "📋 Памятка по уходу")
async def ask_piercing_type(message: types.Message):
    await message.answer(
        "Выберите тип пирсинга, чтобы получить персонализированную памятку:",
        reply_markup=piercing_type_kb
    )

@router.callback_query(lambda c: c.data == "piercing_face")
async def send_face_memo(callback: CallbackQuery):
    await callback.message.answer(
        COMMON_TEXT + "\n" + FACE_EXTRA,
        reply_markup=back_to_piercing_kb
    )
    await callback.answer()

@router.callback_query(lambda c: c.data == "piercing_mouth")
async def send_mouth_memo(callback: CallbackQuery):
    await callback.message.answer(
        COMMON_TEXT + "\n" + MOUTH_EXTRA,
        reply_markup=back_to_piercing_kb
    )
    await callback.answer()

@router.callback_query(lambda c: c.data == "piercing_navel")
async def send_navel_memo(callback: CallbackQuery):
    await callback.message.answer(
        COMMON_TEXT + "\n" + NAVEL_EXTRA,
        reply_markup=back_to_piercing_kb
    )
    await callback.answer()

@router.callback_query(lambda c: c.data == "piercing_all")
async def send_all_memo(callback: CallbackQuery):
    full_text = COMMON_TEXT + "\n" + FACE_EXTRA + "\n" + MOUTH_EXTRA + "\n" + NAVEL_EXTRA
    await callback.message.answer(
        full_text,
        reply_markup=back_to_piercing_kb
    )
    await callback.answer()

@router.callback_query(lambda c: c.data == "back_to_piercing")
async def back_to_piercing_types(callback: CallbackQuery):
    # Редактируем текущее сообщение (с памяткой) и показываем выбор типа
    await callback.message.edit_text(
        "Выберите тип пирсинга, чтобы получить персонализированную памятку:",
        reply_markup=piercing_type_kb
    )
    await callback.answer()

@router.callback_query(lambda c: c.data == "piercing_back")
async def piercing_back(callback: CallbackQuery):
    # Убираем inline-клавиатуру из текущего сообщения
    await callback.message.edit_text(
        "👋 Вы вернулись в главное меню.",
        reply_markup=None
    )
    # Отправляем новое сообщение с главным меню (ReplyKeyboard)
    await callback.message.answer(
        "Выберите действие:",
        reply_markup=main_menu
    )
    await callback.answer()