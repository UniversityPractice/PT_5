from typing import List

from class_customer import Customer
from class_shop import Shop


class Order:
    def __init__(
            self,
            name_shop: str,
            full_customer_name: str,
            name_book: str | None = None,
            price_order: int | None = None,
    ):
        self._name_shop = name_shop
        self._full_customer_name = full_customer_name
        self._name_book = name_book
        self._price_order = price_order

    def __str__(self):
        return f"Заказ: {self._name_book} | Магазин: {self._name_shop} | Покупатель: {self._full_customer_name} | Цена: {self._price_order}₽"

    def __repr__(self):
        return f"Order({self._name_shop!r}, {self._full_customer_name!r}, {self._name_book!r}, {self._price_order!r})"

    @property
    def name_book(self):
        return self._name_book

    @property
    def price_order(self):
        return self._price_order

    @name_book.setter
    def name_book(self, name_book: str):
        self._name_book = name_book

    @price_order.setter
    def price_order(self, price_order: int):
        self._price_order = price_order

    @staticmethod
    def book_in_shop(
            name_book: str,
            shop: Shop,
    ) -> bool:
        return name_book in shop.all_books_names

    @staticmethod
    def possibility_take_order(
            customer: Customer,
            shop: Shop,
            current_took_books: List[str]
    ) -> bool:
        if len(shop.all_books_names) != 0:
            common_cum = sum(shop.all_books_price[shop.all_books_names.index(book)] for book in current_took_books)
            if customer.bank_account_condition + customer.count_bonus_points >= common_cum:
                return True
            return False
        return False

    def buy_book(
            self,
            user: Customer,
    ):
        user.bank_account_condition = user.bank_account_condition - self.price_order
        return True
