"""Модуль расчёта и обработки заказов."""

from dataclasses import dataclass
from decimal import ROUND_HALF_UP, Decimal, InvalidOperation


@dataclass(frozen=True, slots=True)
class OrderItem:
    """Позиция в заказе."""

    name: str
    quantity: int
    unit_price: Decimal


@dataclass(frozen=True, slots=True)
class Order:
    """Заказ клиента."""

    customer: str
    items: tuple[OrderItem, ...]
    discount_percent: Decimal = Decimal("0")


def _money(value: Decimal) -> Decimal:
    """Округляет денежную сумму до копеек."""

    try:
        return value.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
    except InvalidOperation as exc:
        raise ValueError("Некорректная денежная сумма") from exc


def calculate_order_total(order: Order) -> Decimal:
    """Возвращает итоговую сумму заказа после скидки."""

    if not order.customer.strip():
        raise ValueError("Имя клиента не может быть пустым")
    if not order.items:
        raise ValueError("Заказ должен содержать хотя бы одну позицию")
    if not Decimal("0") <= order.discount_percent <= Decimal("100"):
        raise ValueError("Скидка должна быть в диапазоне от 0 до 100 процентов")

    subtotal = Decimal("0")
    for item in order.items:
        if not item.name.strip():
            raise ValueError("Название товара не может быть пустым")
        if item.quantity <= 0:
            raise ValueError("Количество товара должно быть больше нуля")
        if item.unit_price < 0:
            raise ValueError("Цена товара не может быть отрицательной")

        subtotal += item.unit_price * item.quantity

    discount_multiplier = (
        Decimal("1") - order.discount_percent / Decimal("100")
    )
    return _money(subtotal * discount_multiplier)


def process_order(order: Order) -> str:
    """Проверяет и обрабатывает заказ."""

    calculate_order_total(order)
    return "completed"


# Совместимые псевдонимы для примера миграции со старого интерфейса.
def calculate_total(order: Order) -> Decimal:
    return calculate_order_total(order)


def process(order: Order) -> str:
    return process_order(order)
