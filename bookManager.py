import json
import os
from typing import Dict, List, Optional
import random


class BookManager:
    def __init__(self, file_path: str = "testData/books.json"):
        self.file_path = file_path
        self._ensure_file_exists()

    def _ensure_file_exists(self):
        """Создает файл если он не существует"""
        os.makedirs(os.path.dirname(self.file_path), exist_ok=True)
        if not os.path.exists(self.file_path):
            with open(self.file_path, 'w', encoding='utf-8') as f:
                json.dump({"books": []}, f, ensure_ascii=False, indent=2)

    def load_books(self) -> Dict:
        """Загружает книги из JSON файла"""
        with open(self.file_path, 'r', encoding='utf-8') as f:
            return json.load(f)

    def save_books(self, data: Dict):
        """Сохраняет книги в JSON файл"""
        with open(self.file_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

    def get_all_books(self) -> List[Dict]:
        """Возвращает все книги"""
        return self.load_books().get("books", [])

    def get_top_25_books(self) -> List[Dict]:
        """Ежемесячно: Публикация топ 25 - первые 25 строчек в таблице"""
        books = self.get_all_books()
        # Сортируем по рейтингу и количеству голосов
        sorted_books = sorted(books, key=lambda x: (x.get('rating', 0), x.get('votes', 0)), reverse=True)
        return sorted_books[:25]

    def get_book_of_the_day(self) -> Optional[Dict]:
        """Ежедневно: Книга дня (случайная из популярных)"""
        books = self.get_all_books()
        popular_books = [book for book in books if book.get('rating', 0) >= 4.0]
        return random.choice(popular_books) if popular_books else None

    def get_free_books(self, limit: int = 5) -> List[Dict]:
        """Ежедневно: Подборка бесплатных книг"""
        books = self.get_all_books()
        free_books = [book for book in books if book.get('is_free', False)]
        return free_books[:limit]

    def get_bestsellers(self, limit: int = 3) -> List[Dict]:
        """Ежедневно: Бестселлеры"""
        books = self.get_all_books()
        bestsellers = [book for book in books if book.get('is_bestseller', False)]
        # Сортируем по рейтингу
        sorted_bestsellers = sorted(bestsellers, key=lambda x: x.get('rating', 0), reverse=True)
        return sorted_bestsellers[:limit]

    def get_new_books(self, limit: int = 3) -> List[Dict]:
        """Ежедневно: Новинки"""
        books = self.get_all_books()
        new_books = [book for book in books if book.get('is_new', False)]
        # Сортируем по году (новые сначала)
        sorted_new_books = sorted(new_books, key=lambda x: x.get('year', 0), reverse=True)
        return sorted_new_books[:limit]

    def add_vote(self, book_id: int) -> bool:
        """Добавляет голос для книги дня"""
        data = self.load_books()
        books = data.get("books", [])

        for i, book in enumerate(books):
            if book.get("id") == book_id:
                current_votes = book.get("votes", 0)
                books[i]["votes"] = current_votes + 1
                self.save_books(data)
                return True
        return False