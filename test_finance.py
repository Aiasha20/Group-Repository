import unittest
from finance import Finance

class TestFinance(unittest.TestCase):

    def test_profit(self):
        f = Finance()
        f.add_revenue(1000)
        f.add_expense(500)
        self.assertEqual(f.profit(), 500)

if __name__ == "__main__":
    unittest.main()
