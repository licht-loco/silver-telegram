from aiogram import Router, F
from aiogram.types import Message, CallbackQuery
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup

from bookManager import BookManager
from bookFilters import BookFilters
from templates import PublicationTemplates


class BookStates(StatesGroup):
    waiting_for_genre = State()
    waiting_for_author = State()


router = Router()
book_manager = BookManager()


@router.message(Command("start"))
async def cmd_start(message: Message):
    welcome_text = """
📚 Добро пожаловать в BookBot!

Доступные команды:
/books - Все книги
/published - Книги для публикации
/filter_genre - Фильтр по жанру
/filter_author - Фильтр по автору
/top_rated - Лучшие книги
    """.strip()

    await message.answer(welcome_text)


@router.message(Command("books"))
async def cmd_books(message: Message):
    books = book_manager.get_all_books()
    if not books:
        await message.answer("📚 В библиотеке пока нет книг")
        return

    text = PublicationTemplates.create_books_list(books)
    await message.answer(text)


@router.message(Command("published"))
async def cmd_published(message: Message):
    all_books = book_manager.get_all_books()
    books_for_publication = [
        book for book in all_books
        if BookFilters.check_publication_conditions(book)
    ]

    if not books_for_publication:
        await message.answer("📭 Нет книг готовых для публикации")
        return

    for book in books_for_publication:
        book_card = PublicationTemplates.create_book_card(book)
        await message.answer(book_card)


@router.message(Command("filter_genre"))
async def cmd_filter_genre(message: Message, state: FSMContext):
    await message.answer("📖 Введите жанр для поиска:")
    await state.set_state(BookStates.waiting_for_genre)


@router.message(BookStates.waiting_for_genre)
async def process_genre_filter(message: Message, state: FSMContext):
    genre = message.text.strip()
    books = book_manager.get_all_books()

    filtered_books = list(filter(BookFilters.filter_by_genre(genre), books))

    if filtered_books:
        text = PublicationTemplates.create_books_list(filtered_books)
        await message.answer(text)
    else:
        await message.answer(f"📚 Книги в жанре '{genre}' не найдены")

    await state.clear()


@router.message(Command("filter_author"))
async def cmd_filter_author(message: Message, state: FSMContext):
    await message.answer("✍️ Введите автора для поиска:")
    await state.set_state(BookStates.waiting_for_author)


@router.message(BookStates.waiting_for_author)
async def process_author_filter(message: Message, state: FSMContext):
    author = message.text.strip()
    books = book_manager.get_all_books()

    filtered_books = list(filter(BookFilters.filter_by_author(author), books))

    if filtered_books:
        text = PublicationTemplates.create_books_list(filtered_books)
        await message.answer(text)
    else:
        await message.answer(f"✍️ Книги автора '{author}' не найдены")

    await state.clear()


@router.message(Command("top_rated"))
async def cmd_top_rated(message: Message):
    books = book_manager.get_all_books()
    high_rated_books = list(filter(BookFilters.filter_high_rated(4.5), books))

    if not high_rated_books:
        await message.answer("⭐ Пока нет высоко оцененных книг")
        return

    high_rated_books.sort(key=lambda x: x.get('rating', 0), reverse=True)

    text = "⭐ <b>Лучшие книги:</b>\n\n"
    for i, book in enumerate(high_rated_books, 1):
        text += f"{i}. {PublicationTemplates.create_short_book_info(book)} - ⭐ {book.get('rating')}\n"

    await message.answer(text)