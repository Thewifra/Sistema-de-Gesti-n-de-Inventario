"""Reglas de dominio del inventario (prototipo sin persistencia)."""

class InsufficientStock(ValueError):
    """La venta supera las existencias."""


def stock_after_sale(stock: int, quantity: int) -> int:
    """Calcula las existencias tras una venta válida sin modificar datos."""
    if type(stock) is not int or type(quantity) is not int:
        raise TypeError("Las existencias y la cantidad deben ser enteros")
    if stock < 0:
        raise ValueError("Las existencias no pueden ser negativas")
    if quantity <= 0:
        raise ValueError("La cantidad de venta debe ser positiva")
    if quantity > stock:
        raise InsufficientStock("Stock insuficiente")
    return stock - quantity
