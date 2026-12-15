"""Coordinación de los movimientos. La configuración proporciona las estrategias."""

from collections.abc import Iterable

from .datos import RepositorioSQLite
from .dominio import ErrorInventario, Movimiento, ReglaMovimiento, SolicitudMovimiento


class ServicioInventario:
    def __init__(self, datos: RepositorioSQLite, reglas: Iterable[ReglaMovimiento]):
        self.datos = datos
        self._reglas: dict[str, ReglaMovimiento] = {}
        for regla in reglas:
            if regla.tipo in self._reglas:
                raise ValueError(f"Tipo de movimiento duplicado: {regla.tipo}.")
            self._reglas[regla.tipo] = regla

    def registrar(self, solicitud: SolicitudMovimiento) -> Movimiento:
        with self.datos.transaccion():
            previo = self.datos.buscar(solicitud.producto, solicitud.referencia)
            if previo is not None:
                if previo.solicitud != solicitud:
                    raise ErrorInventario("La referencia ya se usó con otros datos.")
                return previo

            regla = self._reglas.get(solicitud.tipo)
            if regla is None:
                raise ErrorInventario(f"Tipo de movimiento desconocido: {solicitud.tipo}.")
            saldo = self.datos.saldo(solicitud.producto)
            nuevo = regla.calcular(saldo, solicitud.cantidad)
            return self.datos.guardar(solicitud, saldo, nuevo)
