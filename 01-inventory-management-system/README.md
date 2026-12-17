# Inventory Management System

A small, complete stock/purchase management module for a small shop:
record stock arriving from suppliers, sell online or to walk-in
customers, and report revenue, cost and profit.

## Features
- Products with SKU, stock count, selling price
- **Stock in**: quantity + purchase price (+ optional new selling price);
  cost tracked as a weighted average across deliveries
- **Sales**: channel recorded (online / walk-in), overselling blocked
- **Reports**: sales count, items sold, revenue, cost of goods sold,
  profit, margin %, stock value at cost and at selling price, low-stock list

## Run
```bash
python3 inventory.py          # demo with sample data
python3 -m unittest -v        # tests
```
No third-party dependencies (Python 3.10+ standard library).

## Notes / limitations
In-memory demo core: a production version would persist to a database,
add user accounts, receipts and a web/mobile interface on top of this logic.
