"""FSD §3, the catalogue: adding books and searching them."""
from dataclasses import dataclass

from library.errors import RuleError


@dataclass
class Book:
    isbn: str
    title: str
    author: str


class Catalogue:
    def __init__(self) -> None:
        self._books: dict[str, Book] = {}

    def add(self, isbn: str, title: str, author: str) -> Book:
        """§3.1: an ISBN is 13 digits and unique."""
        if len(isbn) != 13 or not isbn.isdigit():
            raise RuleError("An ISBN is 13 digits.")
        if isbn in self._books:
            raise RuleError("A book with this ISBN already exists.")
        book = Book(isbn, title.strip(), author.strip())
        self._books[isbn] = book
        return book

    def get(self, isbn: str) -> Book | None:
        return self._books.get(isbn)

    def search(self, text: str) -> list[Book]:
        """§3.2: part of a title or an author, any case."""
        needle = text.casefold()
        return [b for b in self._books.values()
                if needle in b.title.casefold() or needle in b.author.casefold()]
