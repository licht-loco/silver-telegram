from typing import Dict, Callable


class BookFilters:
    @staticmethod
    def check_publication_conditions(book: Dict) -> bool:
        conditions = [
            book.get("is_published", False),
            book.get("title"),
            book.get("author"),
            book.get("year"),
            book.get("pages", 0) > 0,
            book.get("rating", 0) >= 4.0
        ]
        return all(conditions)

    @staticmethod
    def filter_by_genre(genre: str) -> Callable[[Dict], bool]:
        return lambda book: book.get("genre", "").lower() == genre.lower()

    @staticmethod
    def filter_by_author(author: str) -> Callable[[Dict], bool]:
        return lambda book: author.lower() in book.get("author", "").lower()

    @staticmethod
    def filter_high_rated(min_rating: float = 4.5) -> Callable[[Dict], bool]:
        return lambda book: book.get("rating", 0) >= min_rating