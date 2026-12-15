import unittest
from decimal import Decimal

from main import Cajero


class CajeroTests(unittest.TestCase):
    def test_deposits_and_withdrawals_update_balance(self):
        cajero = Cajero("100.00")
        self.assertEqual(cajero.depositar("25.50"), Decimal("125.50"))
        self.assertEqual(cajero.retirar("25.50"), Decimal("100.00"))

    def test_rejects_withdrawal_over_available_balance(self):
        cajero = Cajero("20")
        with self.assertRaisesRegex(ValueError, "insuficiente"):
            cajero.retirar("21")
        self.assertEqual(cajero.saldo, Decimal("20"))

    def test_rejects_invalid_or_non_positive_amounts(self):
        cajero = Cajero()
        for cantidad in ("abc", "0", "-2", "Infinity"):
            with self.subTest(cantidad=cantidad), self.assertRaises(ValueError):
                cajero.depositar(cantidad)


if __name__ == "__main__":
    unittest.main()
