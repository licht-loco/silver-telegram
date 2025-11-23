from typing import Dict


class PublicationTemplates:
    """Шаблонизатор для публикаций"""

    @staticmethod
    def create_book_card(book: Dict) -> str:
        """Создает карточку книги для публикации"""
        title = book.get("title", "Без названия")
        author = book.get("author", "Неизвестный автор")
        genre = book.get("genre", "Не указан")
        year = book.get("year", "Неизвестно")
        pages = book.get("pages", "Не указано")
        rating = book.get("rating", "Нет оценок")

        template = f"""
📚 <b>{title}</b>

✍️ Автор: {author}
🎭 Жанр: {genre}
📅 Год: {year}
📖 Страниц: {pages}
⭐ Рейтинг: {rating}/5

#{genre.replace(' ', '_')} #{author.replace(' ', '_')}
        """.strip()

        return template

    @staticmethod
    def create_book_of_day_template(book: Dict) -> str:
        """Шаблон для книги дня"""
        title = book.get("title", "Без названия")
        author = book.get("author", "Неизвестный автор")
        genre = book.get("genre", "Не указан")
        year = book.get("year", "Неизвестно")
        rating = book.get("rating", "Нет оценок")

        template = f"""
🏆 <b>КНИГА ДНЯ</b>

📚 {title}
✍️ {author}

🎭 Жанр: {genre}
📅 Год: {year}
⭐ Рейтинг: {rating}/5

💬 <i>Читали ли вы эту книгу? Голосуйте в опросе ниже!</i>

#КнигаДня #{genre.replace(' ', '_')}
        """.strip()

        return template

    @staticmethod
    def create_bestseller_template(book: Dict) -> str:
        """Шаблон для бестселлера"""
        title = book.get("title", "Без названия")
        author = book.get("author", "Неизвестный автор")

        template = f"""
📈 <b>БЕСТСЕЛЛЕР ДНЯ</b>

📚 {title}
✍️ {author}

🔥 Эта книга покорила сердца тысяч читателей!

#Бестселлер #Популярное
        """.strip()

        return template

    @staticmethod
    def create_new_book_template(book: Dict) -> str:
        """Шаблон для новинки"""
        title = book.get("title", "Без названия")
        author = book.get("author", "Неизвестный автор")
        year = book.get("year", "Неизвестно")

        template = f"""
🆕 <b>НОВИНКА</b>

📚 {title}
✍️ {author}
📅 {year}

🎉 Свежая книга, которая только вышла и уже набирает популярность!

#Новинка #НовыеКниги
        """.strip()

        return template

    @staticmethod
    def create_short_book_info(book: Dict) -> str:
        """Создает краткую информацию о книге"""
        return f"\"{book.get('title')}\" - {book.get('author')} ({book.get('year')})"

    @staticmethod
    def create_books_list(books: list) -> str:
        """Создает список книг"""
        if not books:
            return "📚 Список книг пуст"

        result = ["📚 <b>Список книг:</b>\n"]
        for i, book in enumerate(books, 1):
            result.append(f"{i}. {PublicationTemplates.create_short_book_info(book)}")

        return "\n".join(result)