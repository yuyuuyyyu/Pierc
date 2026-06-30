from apscheduler.schedulers.asyncio import AsyncIOScheduler
from apscheduler.triggers.cron import CronTrigger
from create_bot import bot

# Словарь для хранения подписок на ежедневные уведомления
# Ключ: user_id, значение: True/False
daily_subscribers = {}

scheduler = AsyncIOScheduler()

async def send_daily_reminder():
    """Отправляет ежедневное напоминание всем подписанным пользователям."""
    for user_id, subscribed in daily_subscribers.items():
        if subscribed:
            try:
                await bot.send_message(
                    user_id,
                    "🔔 **Ежедневное напоминание!**\n"
                    "Не забудьте обработать пирсинг сегодня.\n"
                    "Промойте Мирамистином и уберите выделения."
                )
            except Exception as e:
                print(f"Не удалось отправить уведомление пользователю {user_id}: {e}")

def setup_scheduler():
    """Настраивает и запускает планировщик."""
    # Запускаем ежедневно в 10:00 и 20:00
    scheduler.add_job(
        send_daily_reminder,
        CronTrigger(hour=10, minute=0),
        id="daily_10"
    )
    scheduler.add_job(
        send_daily_reminder,
        CronTrigger(hour=20, minute=0),
        id="daily_20"
    )
    scheduler.start()
    print("Планировщик запущен. Ежедневные уведомления запланированы на 10:00 и 20:00.")