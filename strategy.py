from money import Money


class BaseDiscountStrategy:
    """
    Базовая стратегия: без скидок.
    """
    def apply(self, price: Money) -> Money:
        return price


class RegularStrategy(BaseDiscountStrategy):
    """
    Обычный тариф — ничего не меняет.
    """
    pass


class PrivilegedStrategy(BaseDiscountStrategy):
    """
    Льготный тариф с процентной скидкой.
    """
    def __init__(self, percent: float):
        percent = float(percent)
        if percent < 0 or percent > 100:
            raise ValueError("Скидка должна быть от 0 до 100%")
        self.percent = percent

    def apply(self, price: Money) -> Money:
        k = 1 - self.percent / 100.0
        return Money(price.amount * k, price.currency)
