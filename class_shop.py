from typing import List


class Shop:
    def __init__(
            self,
            name_shop: str,
            all_books_names: List[str],
            all_books_price: List[int],
            all_books_count: List[int],
            all_books_genres: List[str],
    ):
        self.name_shop = name_shop
        self.all_books_names = all_books_names
        self.all_books_price = all_books_price
        self.all_books_count = all_books_count
        self.all_books_genres = all_books_genres

    def __str__(self):
        total_books = sum(self.all_books_count)
        return f"Магазин '{self.name_shop}' | Всего книг: {total_books} | Ассортимент: {len(self.all_books_names)} наименований"

    def __repr__(self):
        return f"Shop({self.name_shop!r}, {self.all_books_names!r}, {self.all_books_price!r}, {self.all_books_count!r}, {self.all_books_genres!r})"

    @staticmethod
    def get_price_book(
            name_book: str,
            shop: Shop
    ):
        return shop.all_books_price[shop.all_books_names.index(name_book)]

    def book_was_bought(
            self,
            name_book: str
    ):
        book_index = self.all_books_names.index(name_book)

        try:

            self.all_books_names.pop(book_index)
            self.all_books_price.pop(book_index)
            self.all_books_count.pop(book_index)
            self.all_books_genres.pop(book_index)
            return True

        except Exception as e:
            print(e)
            return False