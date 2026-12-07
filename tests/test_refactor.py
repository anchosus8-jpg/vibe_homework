from decimal import Decimal

import pytest

from src.legacy_refactor import Order, OrderItem, calculate_order_total, process_order


def test_calculate_order_total() -> None:
    order = Order(
        customer="Иван",
        items=(
            OrderItem(name="Книга", quantity=2, unit_price=Decimal("300.00")),
            OrderItem(name="Кружка", quantity=1, unit_price=Decimal("150.00")),
        ),
        discount_percent=Decimal("10"),
    )

    assert calculate_order_total(order) == Decimal("675.00")


def test_process_order_returns_completed_status() -> None:
    order = Order(
        customer="Анна",
        items=(OrderItem(name="Товар", quantity=1, unit_price=Decimal("100.00")),),
    )

    assert process_order(order) == "completed"


@pytest.mark.parametrize("discount", [Decimal("-1"), Decimal("101")])
def test_rejects_invalid_discount(discount: Decimal) -> None:
    order = Order(
        customer="Анна",
        items=(OrderItem(name="Товар", quantity=1, unit_price=Decimal("100.00")),),
        discount_percent=discount,
    )

    with pytest.raises(ValueError, match="Скидка"):
        process_order(order)
