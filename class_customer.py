import random


class Customer:
    def __init__(
            self,
            first_name: str,
            last_name: str,
            patronymic: str,
            bank_account_condition: int,
    ):
        self._first_name = first_name
        self._last_name = last_name
        self._patronymic = patronymic
        self._bank_account_condition = bank_account_condition
        self._count_bonus_points = random.randint(a=1, b=1000)

    def __repr__(self):
        return f"Customer({self._first_name!r}, {self._last_name!r}, {self._patronymic!r}, {self._bank_account_condition!r})"

    def __str__(self):
        return f"Пользователь: {self._last_name} {self._first_name} {self._patronymic} | Счет: {self._bank_account_condition} | Бонусов: {self.count_bonus_points}"

    @property
    def bank_account_condition(self):
        return self._bank_account_condition

    @bank_account_condition.setter
    def bank_account_condition(self, value):
        self._bank_account_condition = value

    def all_points(self):
        return self._bank_account_condition + self._count_bonus_points

    @property
    def last_name(self):
        return self._last_name

    @property
    def first_name(self):
        return self._first_name

    @property
    def patronymic(self):
        return self._patronymic

    @property
    def count_bonus_points(self):
        return self._count_bonus_points