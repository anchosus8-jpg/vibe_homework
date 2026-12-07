"""Пакет обработки заказов."""

from .legacy_refactor import (
    Order,
    OrderItem,
    calculate_order_total,
    process_order,
)

__all__ = ["Order", "OrderItem", "calculate_order_total", "process_order"]
