import asyncio
import logging
from apscheduler.schedulers.asyncio import AsyncIOScheduler
from apscheduler.triggers.cron import CronTrigger
from datetime import datetime

from config import load_config
from postingService import PostingService

logger = logging.getLogger(__name__)


class Scheduler:
    def __init__(self, bot):
        self.bot = bot
        self.config = load_config()
        self.posting_service = PostingService()
        self.scheduler = AsyncIOScheduler()

    def setup_schedule(self):
        """Настройка расписания публикаций"""

        # Ежедневные публикации в 09:00
        self.scheduler.add_job(
            self.daily_posting,
            CronTrigger(hour=9, minute=0),
            name="daily_posting"
        )

        # Ежемесячная публикация топ-25 (1 числа каждого месяца в 10:00)
        self.scheduler.add_job(
            self.monthly_top_25_posting,
            CronTrigger(day=1, hour=10, minute=0),
            name="monthly_top_25"
        )

        logger.info("Планировщик настроен")

    async def daily_posting(self):
        """Ежедневный постинг всех типов публикаций"""
        try:
            logger.info("Запуск ежедневного постинга")

            # Книга дня с опросом
            await self.posting_service.post_daily_book_of_the_day(
                self.bot, self.config.channel_id
            )
            await asyncio.sleep(2)

            # Подборка бесплатных книг
            await self.posting_service.post_daily_free_books(
                self.bot, self.config.channel_id
            )
            await asyncio.sleep(2)

            # Бестселлер
            await self.posting_service.post_daily_bestseller(
                self.bot, self.config.channel_id
            )
            await asyncio.sleep(2)

            # Новинка
            await self.posting_service.post_daily_new_book(
                self.bot, self.config.channel_id
            )

            logger.info("Ежедневный постинг завершен")

        except Exception as e:
            logger.error(f"Ошибка в ежедневном посте: {e}")

    async def monthly_top_25_posting(self):
        """Ежемесячная публикация топа 25 книг"""
        try:
            logger.info("Запуск ежемесячного топа 25")
            await self.posting_service.post_monthly_top_25(
                self.bot, self.config.channel_id
            )
            logger.info("Ежемесячный топ 25 завершен")
        except Exception as e:
            logger.error(f"Ошибка в ежемесячном посте: {e}")

    def start(self):
        """Запуск планировщика"""
        self.scheduler.start()
        logger.info("Планировщик запущен")

    def shutdown(self):
        """Остановка планировщика"""
        self.scheduler.shutdown()
        logger.info("Планировщик остановлен")