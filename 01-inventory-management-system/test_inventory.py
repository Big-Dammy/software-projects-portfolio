import unittest
from inventory import Inventory

class TestInventory(unittest.TestCase):
    def setUp(self):
        self.inv = Inventory()
        self.inv.add_product("A", "Widget", 100)
    def test_stock_in_and_sell(self):
        self.inv.stock_in("A", 10, 40)
        self.inv.sell("A", 3)
        self.assertEqual(self.inv.products["A"].stock, 7)
    def test_weighted_average_cost(self):
        self.inv.stock_in("A", 10, 40)
        self.inv.stock_in("A", 10, 60)
        self.assertAlmostEqual(self.inv.products["A"].avg_cost, 50)
    def test_oversell_blocked(self):
        self.inv.stock_in("A", 2, 40)
        with self.assertRaises(ValueError): self.inv.sell("A", 3)
    def test_profit_report(self):
        self.inv.stock_in("A", 10, 40)
        self.inv.sell("A", 4)
        r = self.inv.report()
        self.assertEqual(r["revenue"], 400)
        self.assertEqual(r["profit"], 240)
        self.assertEqual(r["margin_pct"], 60.0)
if __name__ == "__main__": unittest.main()
