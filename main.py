import asyncio
import logging
from aiogram import Bot, Dispatcher

from config import load_config
from mainHandlers import router
from scheduler import Scheduler

# Настройка логирования
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


async def main():
    """Main класс, запуск бота"""
    # Загрузка конфигурации
    config = load_config()

    # Инициализация бота и диспетчера
    bot = Bot(token=config.token)
    dp = Dispatcher()

    # Регистрация роутеров
    dp.include_router(router)

    # Инициализация и запуск планировщика
    scheduler = Scheduler(bot)
    scheduler.setup_schedule()
    scheduler.start()

    logger.info("Бот запускается...")

    try:
        # Запуск поллинга
        await dp.start_polling(bot)
    except Exception as e:
        logger.error(f"Ошибка при запуске бота: {e}")
    finally:
        scheduler.shutdown()
        await bot.session.close()


if __name__ == "__main__":
    asyncio.run(main())