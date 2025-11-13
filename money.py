class Money:
    """
    Небольшой класс-обёртка над суммой.
    Здесь демонстрируется упражнение 2: перегрузка операторов + и *.
    """
    def __init__(self, amount, currency: str = "RUB"):
        amount = float(amount)
        if amount < 0:
            raise ValueError("Сумма не может быть отрицательной")
        # Округляем до копеек
        self.amount = round(amount, 2)
        self.currency = currency

    def __str__(self) -> str:
        return f"{self.amount:.2f} {self.currency}"

    def __add__(self, other: "Money") -> "Money":
        """
        Перегрузка оператора сложения: Money + Money.
        """
        if not isinstance(other, Money):
            return NotImplemented
        if self.currency != other.currency:
            raise ValueError("Нельзя складывать деньги в разных валютах")
        return Money(self.amount + other.amount, self.currency)

    def __mul__(self, factor):
        """
        Перегрузка оператора умножения: Money * число.
        """
        if not isinstance(factor, (int, float)):
            return NotImplemented
        return Money(self.amount * factor, self.currency)
