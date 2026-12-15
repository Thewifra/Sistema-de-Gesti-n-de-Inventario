import sqlite3
import unittest
from tempfile import TemporaryDirectory
from pathlib import Path
from contextlib import closing

from backend.inventario.datos import abrir_repositorio, RepositorioSQLite
from backend.inventario.dominio import Entrada, Salida, ErrorInventario, SaldoInsuficiente, SolicitudMovimiento
from backend.inventario.servicio import ServicioInventario


class MovimientosTests(unittest.TestCase):
    def setUp(self):
        folder = TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.path = Path(folder.name) / "inventario.sqlite"
        ctx = abrir_repositorio(self.path)
        self.repo = ctx.__enter__()
        self.addCleanup(ctx.__exit__, None, None, None)
        self.repo.agregar_producto("ARZ-01", 10)
        self.service = ServicioInventario(self.repo, [Entrada(), Salida()])

    def solicitud(self, quantity, reference="VTA-01", kind="salida"):
        return SolicitudMovimiento("ARZ-01", kind, quantity, reference, "caja")

    def test_venta_persiste_saldo_e_historial(self):
        movement = self.service.registrar(self.solicitud(3))
        with abrir_repositorio(self.path) as reader:
            self.assertEqual(reader.saldo("ARZ-01"), 7)
            self.assertEqual(reader.historial("ARZ-01"), [movement])

    def test_stock_insuficiente_no_modifica_datos(self):
        with self.assertRaisesRegex(SaldoInsuficiente, "Disponible: 10"):
            self.service.registrar(self.solicitud(11))
        self.assertEqual(self.repo.saldo("ARZ-01"), 10)
        self.assertEqual(self.repo.historial("ARZ-01"), [])

    def test_reintento_no_duplica_movimiento(self):
        request = self.solicitud(3)
        self.assertEqual(self.service.registrar(request), self.service.registrar(request))
        self.assertEqual(self.repo.saldo("ARZ-01"), 7)
        self.assertEqual(len(self.repo.historial("ARZ-01")), 1)

    def test_cancelacion_de_caja_revierte_todo(self):
        with closing(sqlite3.connect(self.path, isolation_level=None)) as connection:
            connection.row_factory = sqlite3.Row
            connection.execute("PRAGMA foreign_keys = ON")
            connection.execute("CREATE TABLE comprobantes (id TEXT PRIMARY KEY)")
            repo = RepositorioSQLite(connection)
            service = ServicioInventario(repo, [Entrada(), Salida()])
            with self.assertRaises(RuntimeError):
                with repo.transaccion():
                    connection.execute("INSERT INTO comprobantes VALUES ('VTA-01')")
                    service.registrar(self.solicitud(3))
                    raise RuntimeError("Venta cancelada")
            self.assertEqual(connection.execute("SELECT COUNT(*) FROM comprobantes").fetchone()[0], 0)
        self.assertEqual(self.repo.saldo("ARZ-01"), 10)
        self.assertEqual(self.repo.historial("ARZ-01"), [])

    def test_estrategia_rechaza_argumentos_invalidos(self):
        for saldo, cantidad in ((10, 0), (10, -1), (10, True), (-1, 1), (10, 1.5)):
            with self.subTest(saldo=saldo, cantidad=cantidad), self.assertRaises(ErrorInventario):
                Salida().calcular(saldo, cantidad)
