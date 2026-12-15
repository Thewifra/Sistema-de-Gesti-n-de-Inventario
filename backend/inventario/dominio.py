"""Datos de un movimiento y estrategias para calcular su saldo."""

from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import ClassVar

from inventario import InsufficientStock, stock_after_sale


class ErrorInventario(ValueError):
    """La solicitud incumple una regla del inventario."""


class SaldoInsuficiente(ErrorInventario):
    """La salida solicitada supera las existencias disponibles."""


@dataclass(frozen=True)
class SolicitudMovimiento:
    producto: str
    tipo: str
    cantidad: int
    referencia: str
    responsable: str

    def __post_init__(self) -> None:
        for campo in ("producto", "tipo", "referencia", "responsable"):
            valor = getattr(self, campo)
            if not isinstance(valor, str) or not valor.strip() or valor != valor.strip():
                raise ErrorInventario(f"Revise el campo {campo}.")
        if type(self.cantidad) is not int or self.cantidad <= 0:
            raise ErrorInventario("La cantidad debe ser un entero positivo.")


@dataclass(frozen=True)
class Movimiento:
    solicitud: SolicitudMovimiento
    saldo_anterior: int
    saldo_resultante: int
    fecha: str


class ReglaMovimiento(ABC):
    tipo: ClassVar[str]

    @abstractmethod
    def calcular(self, saldo: int, cantidad: int) -> int:
        """Calcula el saldo para una cantidad positiva o rechaza el movimiento."""


class Entrada(ReglaMovimiento):
    tipo = "entrada"

    def calcular(self, saldo: int, cantidad: int) -> int:
        return saldo + cantidad


class Salida(ReglaMovimiento):
    tipo = "salida"

    def calcular(self, saldo: int, cantidad: int) -> int:
        try:
            return stock_after_sale(saldo, cantidad)
        except InsufficientStock as error:
            raise SaldoInsuficiente(
                f"Disponible: {saldo}. Cantidad solicitada: {cantidad}."
            ) from error
        except (TypeError, ValueError) as error:
            raise ErrorInventario(str(error)) from error
