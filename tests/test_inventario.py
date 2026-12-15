import unittest

from inventario import stock_after_sale


class StockAfterSaleTests(unittest.TestCase):
    def test_venta_valida(self):
        self.assertEqual(stock_after_sale(10, 3), 7)

    def test_agotar_stock(self):
        self.assertEqual(stock_after_sale(5, 5), 0)

    def test_stock_insuficiente(self):
        with self.assertRaisesRegex(ValueError, "Stock insuficiente"):
            stock_after_sale(2, 3)

    def test_cantidad_no_positiva(self):
        for quantity in (0, -1):
            with self.subTest(quantity=quantity), self.assertRaises(ValueError):
                stock_after_sale(5, quantity)

    def test_stock_negativo(self):
        with self.assertRaises(ValueError):
            stock_after_sale(-1, 1)

    def test_tipos_invalidos(self):
        for stock, quantity in ((5, 1.5), (True, 1), (5, "2")):
            with self.subTest(stock=stock, quantity=quantity), self.assertRaises(TypeError):
                stock_after_sale(stock, quantity)


if __name__ == "__main__":
    unittest.main()
