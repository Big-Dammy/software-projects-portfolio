"""Inventory / stock management: stock in, sales, profit reporting.

Generic small-shop system: record purchases (quantity, purchase price,
selling price), record sales (online or walk-in), and report sales,
cost of goods sold and profit. Standard library only.
"""
from __future__ import annotations
from dataclasses import dataclass, field
from datetime import date

@dataclass
class Product:
    sku: str
    name: str
    stock: int = 0
    avg_cost: float = 0.0      # weighted-average purchase price
    selling_price: float = 0.0

@dataclass
class Sale:
    sku: str; quantity: int; unit_price: float; unit_cost: float
    channel: str; day: date
    @property
    def revenue(self): return self.quantity * self.unit_price
    @property
    def profit(self): return self.quantity * (self.unit_price - self.unit_cost)

class Inventory:
    def __init__(self):
        self.products: dict[str, Product] = {}
        self.sales: list[Sale] = []
        self.purchases: list[dict] = []

    def add_product(self, sku, name, selling_price):
        if sku in self.products: raise ValueError(f"duplicate SKU {sku}")
        self.products[sku] = Product(sku, name, selling_price=float(selling_price))
        return self.products[sku]

    def stock_in(self, sku, quantity, purchase_price, selling_price=None, day=None):
        """Record stock arriving from a supplier."""
        if quantity <= 0: raise ValueError("quantity must be positive")
        p = self.products[sku]
        total_cost = p.stock * p.avg_cost + quantity * purchase_price
        p.stock += quantity
        p.avg_cost = total_cost / p.stock
        if selling_price is not None: p.selling_price = float(selling_price)
        self.purchases.append({"sku": sku, "quantity": quantity,
            "purchase_price": purchase_price, "day": (day or date.today()).isoformat()})
        return p

    def sell(self, sku, quantity, channel="walk-in", day=None):
        if quantity <= 0: raise ValueError("quantity must be positive")
        p = self.products[sku]
        if quantity > p.stock: raise ValueError("not enough stock")
        p.stock -= quantity
        sale = Sale(sku, quantity, p.selling_price, p.avg_cost, channel, day or date.today())
        self.sales.append(sale)
        return sale

    def low_stock(self, threshold=3):
        return [p for p in self.products.values() if p.stock <= threshold]

    def report(self, start=None, end=None):
        sales = [s for s in self.sales
                 if (start is None or s.day >= start) and (end is None or s.day <= end)]
        revenue = sum(s.revenue for s in sales)
        profit = sum(s.profit for s in sales)
        return {
            "sales_count": len(sales),
            "items_sold": sum(s.quantity for s in sales),
            "revenue": round(revenue, 2),
            "cost_of_goods_sold": round(revenue - profit, 2),
            "profit": round(profit, 2),
            "margin_pct": round(100 * profit / revenue, 1) if revenue else 0.0,
            "stock_units": sum(p.stock for p in self.products.values()),
            "stock_value_at_cost": round(sum(p.stock * p.avg_cost for p in self.products.values()), 2),
            "stock_value_at_selling_price": round(sum(p.stock * p.selling_price for p in self.products.values()), 2),
            "low_stock_skus": [p.sku for p in self.low_stock()],
        }

def demo():
    inv = Inventory()
    inv.add_product("WIG-001", "Lace Front Wig 18in", 85000)
    inv.add_product("ACC-001", "Satin Bonnet", 7500)
    inv.stock_in("WIG-001", 10, 42000)
    inv.stock_in("ACC-001", 30, 3000)
    inv.sell("WIG-001", 2, channel="online")
    inv.sell("ACC-001", 5, channel="walk-in")
    inv.stock_in("WIG-001", 5, 45000)   # second delivery, different cost
    inv.sell("WIG-001", 1, channel="walk-in")
    for k, v in inv.report().items(): print(f"{k}: {v}")

if __name__ == "__main__":
    demo()
