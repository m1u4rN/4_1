from money import Money
from strategy import RegularStrategy, PrivilegedStrategy


def seed_defaults(hotel):
    """
    Упражнение 3: объект hotel (экземпляр Hotel) передаётся
    в функцию как аргумент.
    Здесь добавляем несколько стандартных типов номеров.
    """
    hotel.add_room_type("Одноместный стандарт", Money(2500, "RUB"), RegularStrategy())
    hotel.add_room_type("Двухместный стандарт", Money(3500, "RUB"), RegularStrategy())
    hotel.add_room_type("Люкс", Money(5000, "RUB"), PrivilegedStrategy(10))
