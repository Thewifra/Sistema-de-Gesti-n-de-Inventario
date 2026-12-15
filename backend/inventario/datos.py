"""Persistencia SQLite. Cada repositorio utiliza una conexión propia."""

import sqlite3
from contextlib import closing, contextmanager
from datetime import datetime, timezone
from pathlib import Path
from typing import Iterator

from .dominio import ErrorInventario, Movimiento, SolicitudMovimiento


MAX_ENTERO_SQLITE = 2**63 - 1

ESQUEMA = """
CREATE TABLE IF NOT EXISTS productos (
    codigo TEXT PRIMARY KEY NOT NULL,
    saldo INTEGER NOT NULL CHECK (typeof(saldo) = 'integer' AND saldo >= 0)
);
CREATE TABLE IF NOT EXISTS movimientos (
    id INTEGER PRIMARY KEY,
    producto TEXT NOT NULL REFERENCES productos(codigo),
    tipo TEXT NOT NULL,
    cantidad INTEGER NOT NULL CHECK (typeof(cantidad) = 'integer' AND cantidad > 0),
    referencia TEXT NOT NULL,
    responsable TEXT NOT NULL,
    saldo_anterior INTEGER NOT NULL CHECK (saldo_anterior >= 0),
    saldo_resultante INTEGER NOT NULL CHECK (saldo_resultante >= 0),
    fecha TEXT NOT NULL,
    UNIQUE (producto, referencia)
);
"""


def movimiento_de_fila(fila: sqlite3.Row) -> Movimiento:
    solicitud = SolicitudMovimiento(
        producto=fila["producto"], tipo=fila["tipo"], cantidad=fila["cantidad"],
        referencia=fila["referencia"], responsable=fila["responsable"],
    )
    return Movimiento(
        solicitud, fila["saldo_anterior"], fila["saldo_resultante"], fila["fecha"]
    )


class RepositorioSQLite:
    def __init__(self, conexion: sqlite3.Connection):
        self._conexion = conexion

    @contextmanager
    def transaccion(self) -> Iterator[None]:
        """Delega la confirmación a caja si ya existe una transacción."""
        if self._conexion.in_transaction:
            with self._punto_de_guardado():
                yield
        else:
            # Adquiere el turno de escritura antes de consultar el saldo.
            with self._conexion:
                self._conexion.execute("BEGIN IMMEDIATE")
                yield

    @contextmanager
    def _punto_de_guardado(self) -> Iterator[None]:
        conexion = self._conexion
        conexion.execute("SAVEPOINT movimiento_inventario")
        try:
            yield
        except BaseException:
            # Una reversión total de SQLite ya eliminó el punto de guardado.
            if conexion.in_transaction:
                conexion.execute("ROLLBACK TO SAVEPOINT movimiento_inventario")
                conexion.execute("RELEASE SAVEPOINT movimiento_inventario")
            raise
        conexion.execute("RELEASE SAVEPOINT movimiento_inventario")

    def agregar_producto(self, codigo: str, saldo: int) -> None:
        if not isinstance(codigo, str) or not codigo.strip() or codigo != codigo.strip():
            raise ErrorInventario("Revise el código de producto.")
        if type(saldo) is not int or not 0 <= saldo <= MAX_ENTERO_SQLITE:
            raise ErrorInventario("El saldo inicial está fuera del rango admitido.")
        self._conexion.execute("INSERT INTO productos VALUES (?, ?)", (codigo, saldo))

    def saldo(self, producto: str) -> int:
        fila = self._conexion.execute(
            "SELECT saldo FROM productos WHERE codigo = ?", (producto,)
        ).fetchone()
        if fila is None:
            raise ErrorInventario(f"Producto desconocido: {producto}.")
        return fila["saldo"]

    def buscar(self, producto: str, referencia: str) -> Movimiento | None:
        fila = self._conexion.execute(
            "SELECT * FROM movimientos WHERE producto = ? AND referencia = ?",
            (producto, referencia),
        ).fetchone()
        return movimiento_de_fila(fila) if fila is not None else None

    def historial(self, producto: str) -> list[Movimiento]:
        filas = self._conexion.execute(
            "SELECT * FROM movimientos WHERE producto = ? ORDER BY id", (producto,)
        )
        return [movimiento_de_fila(fila) for fila in filas]

    def guardar(self, solicitud: SolicitudMovimiento, anterior: int, nuevo: int) -> Movimiento:
        if not self._conexion.in_transaction:
            raise RuntimeError("El guardado requiere una transacción abierta.")
        saldo_valido = type(nuevo) is int and 0 <= nuevo <= MAX_ENTERO_SQLITE
        if not saldo_valido or solicitud.cantidad > MAX_ENTERO_SQLITE:
            raise ErrorInventario("El movimiento excede el rango admitido.")
        fecha = datetime.now(timezone.utc).isoformat(timespec="microseconds")
        self._conexion.execute(
            "UPDATE productos SET saldo = ? WHERE codigo = ?", (nuevo, solicitud.producto)
        )
        self._conexion.execute(
            """
            INSERT INTO movimientos
                (producto, tipo, cantidad, referencia, responsable, saldo_anterior, saldo_resultante, fecha)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (solicitud.producto, solicitud.tipo, solicitud.cantidad, solicitud.referencia,
             solicitud.responsable, anterior, nuevo, fecha),
        )
        return Movimiento(solicitud, anterior, nuevo, fecha)


@contextmanager
def abrir_repositorio(ruta: str | Path) -> Iterator[RepositorioSQLite]:
    with closing(sqlite3.connect(ruta, isolation_level=None, timeout=5.0)) as conexion:
        conexion.row_factory = sqlite3.Row
        conexion.execute("PRAGMA foreign_keys = ON")
        conexion.executescript(ESQUEMA)
        yield RepositorioSQLite(conexion)
