from money import Money
from errors import HotelError
from strategy import BaseDiscountStrategy, RegularStrategy, PrivilegedStrategy


class BaseComponent:
    """
    Базовый компонент для демонстрации ромбовидного наследования.
    У него есть одно поле ready, которое инициализируется в конструкторе.
    """
    def __init__(self):
        self.ready = True


class LoggerMixin(BaseComponent):
    """
    Первый "рукав" ромба — добавляет логирование.
    Важно, что он тоже вызывает super().__init__(),
    чтобы конструктор BaseComponent отработал один раз по MRO.
    """
    def __init__(self):
        super().__init__()
        self._logs: list[str] = []

    def log(self, msg: str) -> None:
        self._logs.append(msg)

    def get_logs(self) -> list[str]:
        return list(self._logs)


class ValidatorMixin(BaseComponent):
    """
    Второй "рукав" ромба — отвечает за проверки.
    Тоже вызывает super().__init__().
    """
    def __init__(self):
        super().__init__()

    def _ensure_money(self, value) -> None:
        if not isinstance(value, Money):
            raise HotelError("Цена должна быть экземпляром Money")


class RoomType:
    """
    Тип номера в гостинице: название, базовая цена, стратегия скидки.
    """
    def __init__(self, name: str, base_price: Money, strategy: BaseDiscountStrategy):
        self.name = name.strip()
        self.base_price = base_price
        self.strategy = strategy

    def final_price(self) -> Money:
        """
        Итоговая цена за ночь с учётом стратегии скидки.
        """
        return self.strategy.apply(self.base_price)

    def __repr__(self) -> str:
        return f"RoomType({self.name!r}, {self.final_price()})"


class Hotel(LoggerMixin, ValidatorMixin):
    """
    Гостиница как пример ромбовидного наследования:
    BaseComponent
       /       \\
   LoggerMixin  ValidatorMixin
         \\    /
          Hotel
    """
    def __init__(self):
        # super() пройдётся по MRO и корректно вызовет сначала BaseComponent.__init__,
        # затем конструкторы миксинов.
        super().__init__()
        self._room_types: list[RoomType] = []

    def add_room_type(self, name: str, price: Money, strategy: BaseDiscountStrategy | None = None) -> None:
        """
        Прямое добавление типа номера с уже готовым объектом Money.
        """
        self._ensure_money(price)
        if not name or not name.strip():
            raise HotelError("Пустое название типа номера")
        strategy = strategy or RegularStrategy()
        rt = RoomType(name.strip(), price, strategy)
        self._room_types.append(rt)
        self.log(f"Добавлен тип номера: {rt}")

    def set_or_add_room_type(
        self,
        name: str,
        price: float,
        is_privileged: bool,
        discount_percent: float | None = None,
        currency: str = "RUB",
    ) -> None:
        """
        Метод в стиле задания: принимает "сырые" данные (float, флаги) и сам
        создаёт нужные объекты Money/Strategy.

        Здесь видно упражнение 3 — объекты (Money, стратегии, RoomType)
        передаются как аргументы функций/методов.
        """
        new_price = Money(price, currency)
        strategy: BaseDiscountStrategy
        if is_privileged:
            strategy = PrivilegedStrategy(discount_percent or 0.0)
        else:
            strategy = RegularStrategy()

        name_norm = name.strip()
        found = None
        for rt in self._room_types:
            if rt.name.lower() == name_norm.lower():
                found = rt
                break

        if found is not None:
            found.base_price = new_price
            found.strategy = strategy
            self.log(f"Обновлён тип номера: {found}")
        else:
            self.add_room_type(name=name_norm, price=new_price, strategy=strategy)

    def list_room_types(self) -> list[RoomType]:
        return list(self._room_types)

    def average_price(self) -> Money:
        if not self._room_types:
            raise HotelError("Нет ни одного типа номера")
        first = self._room_types[0].final_price()
        currency = first.currency
        total = Money(0, currency)
        for rt in self._room_types:
            fp = rt.final_price()
            if fp.currency != currency:
                raise HotelError("Разные валюты цен номеров")
            total = total + fp  # здесь работает перегруженный оператор __add__
        return Money(total.amount / len(self._room_types), currency)

    def total_final_price(self) -> Money:
        if not self._room_types:
            raise HotelError("Нет ни одного типа номера")
        first = self._room_types[0].final_price()
        currency = first.currency
        total = Money(0, currency)
        for rt in self._room_types:
            fp = rt.final_price()
            if fp.currency != currency:
                raise HotelError("Разные валюты цен номеров")
            total = total + fp
        return total

    def increase_all_prices(self, percent: float) -> None:
        factor = 1 + float(percent) / 100.0
        if factor < 0:
            raise ValueError("Итоговый коэффициент не может быть отрицательным")
        for rt in self._room_types:
            # здесь используется перегруженный оператор __mul__
            rt.base_price = rt.base_price * factor
        self.log(f"Массовое изменение цен: {percent:.2f}%")
