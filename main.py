from hotel import Hotel
from errors import HotelError

ROOM_TYPES = [
    "Одноместный стандарт",
    "Двухместный стандарт",
    "Полулюкс",
    "Люкс",
    "Апартаменты",
]


def print_menu():
    print("\n=== МЕНЮ ГОСТИНИЦЫ ===")
    print("1. Добавить или изменить цену для типа номера")
    print("2. Показать текущие типы номеров")
    print("3. Показать среднюю стоимость номера")
    print("4. Показать суммарную стоимость всех типов")
    print("5. Изменить все цены на %")
    print("0. Выход")


def read_int(prompt: str) -> int:
    while True:
        s = input(prompt).strip()
        try:
            return int(s)
        except ValueError:
            print("Ошибка: нужно ввести целое число.")


def read_int_in_range(prompt: str, min_v: int, max_v: int) -> int:
    while True:
        v = read_int(prompt)
        if min_v <= v <= max_v:
            return v
        print(f"Ошибка: число должно быть от {min_v} до {max_v}.")


def read_float_in_range(prompt: str, min_v: float, max_v: float) -> float:
    while True:
        s = input(prompt).strip().replace(",", ".")
        try:
            val = float(s)
            if min_v <= val <= max_v:
                return val
            print(f"Ошибка: число должно быть от {min_v:.2f} до {max_v:.2f}.")
        except ValueError:
            print("Ошибка: нужно ввести число (например 2500.00).")


def read_room_type() -> str:
    print("Выберите тип номера:")
    for i, name in enumerate(ROOM_TYPES, start=1):
        print(f"{i}. {name}")
    n = read_int_in_range("Номер: ", 1, len(ROOM_TYPES))
    return ROOM_TYPES[n - 1]


def add_or_update_room_type_flow(system: Hotel):
    room = read_room_type()
    price = read_float_in_range("Введите цену за ночь (руб): ", 100.0, 100000.0)
    print("Тариф: 1) Обычный   2) Льготный")
    t = read_int_in_range("> ", 1, 2)
    is_priv = (t == 2)
    disc = 0.0
    if is_priv:
        disc = read_float_in_range("Скидка, % (0..100): ", 0.0, 100.0)

    system.set_or_add_room_type(
        name=room,
        price=price,
        is_privileged=is_priv,
        discount_percent=disc,
    )
    msg_disc = f", скидка {disc:.0f}%" if is_priv else ""
    print(f"Тариф сохранён: {room} = {price:.2f} руб/ночь{msg_disc}")


def list_room_types_flow(system: Hotel):
    items = system.list_room_types()
    print("Типы номеров:")
    if not items:
        print("(пусто)")
        return
    for rt in items:
        print(f" - {rt.name}: {rt.final_price()}")


def average_flow(system: Hotel):
    avg = system.average_price()
    print(f"Средняя стоимость номера: {avg}")


def sum_all_flow(system: Hotel):
    total = system.total_final_price()
    print(f"Суммарная стоимость всех типов номеров: {total}")


def increase_all_prices_flow(system: Hotel):
    percent = read_float_in_range("Изменить все цены на % (можно отрицательное): ", -90.0, 1000.0)
    system.increase_all_prices(percent)
    print("Цены успешно изменены.")


def main():
    system = Hotel()

    # Упражнение 3: импорт функции, которая принимает объект в качестве аргумента.
    try:
        import room_types
        room_types.seed_defaults(system)
    except Exception:
        # Если файл удалят — программа всё равно заработает, просто без начальных данных.
        pass

    while True:
        print_menu()
        choice = read_int("Выберите пункт меню: ")
        try:
            if choice == 1:
                add_or_update_room_type_flow(system)
            elif choice == 2:
                list_room_types_flow(system)
            elif choice == 3:
                average_flow(system)
            elif choice == 4:
                sum_all_flow(system)
            elif choice == 5:
                increase_all_prices_flow(system)
            elif choice == 0:
                print("Выход...")
                break
            else:
                print("Нет такого пункта меню!")
        except (ValueError, HotelError) as e:
            print("Ошибка:", e)


if __name__ == "__main__":
    main()
