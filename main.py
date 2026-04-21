from http.client import HTTPException

from class_customer import Customer
from class_order import Order
from class_shop import Shop

if __name__ == '__main__':

    print("hello world")

    shop_1 = Shop(
        name_shop="shop_1",
        all_books_names=["book_1", "book_2"],
        all_books_price=[10, 20],
        all_books_count=[1, 2],
        all_books_genres=["genre1", "genre2"],
    )

    shop_2 = Shop(
        name_shop="shop_2",
        all_books_names=["book_3", "book_4"],
        all_books_price=[30, 40],
        all_books_count=[3, 4],
        all_books_genres=["genre3", "genre4"],
    )

    shop_3 = Shop(
        name_shop="shop_3",
        all_books_names=["book_5", "book_6"],
        all_books_price=[50, 60],
        all_books_count=[5, 6],
        all_books_genres=["genre5", "genre6"],
    )

    shop_4 = Shop(
        name_shop="shop_4",
        all_books_names=["book_7", "book_8"],
        all_books_price=[70, 80],
        all_books_count=[7, 8],
        all_books_genres=["genre7", "genre8"],
    )

    shop_5 = Shop(
        name_shop="shop_5",
        all_books_names=["book_9", "book_10"],
        all_books_price=[90, 100],
        all_books_count=[9, 10],
        all_books_genres=["genre9", "genre10"],
    )

    list_shops = [shop_1, shop_2, shop_3, shop_4, shop_5]

    user = Customer(
        first_name=input("Введите имя пользователя: "),
        last_name=input("Введите фамилию пользователя: "),
        patronymic=input("Введите фамилию пользователя: "),
        bank_account_condition=int(input("Введите кол-во денег на карте: "))
    )

    list_users = [user]

    name_shop = input("Введите название магазина, в котором вы хотите взять книгу: ")
    for shop in list_shops:
        if shop.name_shop == name_shop:
            current_shop = shop
            break
    else:
        raise HTTPException("Такого магазина не существует")

    full_customer_name = input("Введите ФИО покупателя: ")
    if full_customer_name in list(
            user.first_name + " " + user.last_name + " " + user.patronymic for user in list_users):
        pass
    else:
        raise HTTPException("Такой пользователь еще не зарегистрирован")

    order = Order(
        name_shop=name_shop,
        full_customer_name=full_customer_name,
    )

    name_book = input("Введите название книги: ")
    if name_book in current_shop.all_books_names:
        price_order = current_shop.all_books_price[current_shop.all_books_names.index(name_book)]
    else:
        raise HTTPException("Такой книги в этом магазине нет")

    order.name_book = name_book
    order.price_order = price_order

    current_shop.book_was_bought(name_book=name_book)
    order.buy_book(user=user)
    print(current_shop.__dict__)

