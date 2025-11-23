from typing import List, Dict
from bookManager import BookManager
from templates import PublicationTemplates


class PostingService:
    def __init__(self):
        self.book_manager = BookManager()
        self.templates = PublicationTemplates()

    async def post_monthly_top_25(self, bot, channel_id: str):
        """Ежемесячная публикация: Топ 25 книг"""
        top_books = self.book_manager.get_top_25_books()

        if not top_books:
            await bot.send_message(channel_id, "📚 Пока нет книг для топа 25")
            return

        message = "🏆 <b>ЕЖЕМЕСЯЧНЫЙ ТОП-25 КНИГ</b>\n\n"

        for i, book in enumerate(top_books, 1):
            message += f"{i}. {self.templates.create_short_book_info(book)} - ⭐ {book.get('rating')}\n"

            # Разбиваем сообщение если слишком длинное
            if i % 10 == 0:
                await bot.send_message(channel_id, message)
                message = ""

        if message.strip():
            await bot.send_message(channel_id, message)

    async def post_daily_book_of_the_day(self, bot, channel_id: str):
        """Ежедневная публикация: Книга дня с опросом"""
        book_of_day = self.book_manager.get_book_of_the_day()

        if not book_of_day:
            await bot.send_message(channel_id, "📖 Книга дня не найдена")
            return

        # Создаем карточку книги
        book_card = self.templates.create_book_of_day_template(book_of_day)

        # Создаем опрос
        question = f"Читали ли вы книгу \"{book_of_day.get('title')}\"?"
        options = ["✅ Да, читал(а)", "📖 Читаю сейчас", "❌ Не читал(а)", "➕ Добавить в список"]

        await bot.send_message(channel_id, book_card)
        await bot.send_poll(
            chat_id=channel_id,
            question=question,
            options=options,
            is_anonymous=False
        )

    async def post_daily_free_books(self, bot, channel_id: str):
        """Ежедневная публикация: Подборка бесплатных книг"""
        free_books = self.book_manager.get_free_books()

        if not free_books:
            await bot.send_message(channel_id, "🎁 Сегодня нет бесплатных книг")
            return

        message = "🎁 <b>БЕСПЛАТНЫЕ КНИГИ ДНЯ</b>\n\n"

        for i, book in enumerate(free_books, 1):
            message += f"{i}. {self.templates.create_short_book_info(book)}\n"

        await bot.send_message(channel_id, message)

    async def post_daily_bestseller(self, bot, channel_id: str):
        """Ежедневная публикация: Бестселлер"""
        bestsellers = self.book_manager.get_bestsellers(limit=1)

        if not bestsellers:
            await bot.send_message(channel_id, "📈 Сегодня нет бестселлеров")
            return

        bestseller = bestsellers[0]
        message = self.templates.create_bestseller_template(bestseller)
        await bot.send_message(channel_id, message)

    async def post_daily_new_book(self, bot, channel_id: str):
        """Ежедневная публикация: Новинка"""
        new_books = self.book_manager.get_new_books(limit=1)

        if not new_books:
            await bot.send_message(channel_id, "🆕 Сегодня нет новинок")
            return

        new_book = new_books[0]
        message = self.templates.create_new_book_template(new_book)
        await bot.send_message(channel_id, message)