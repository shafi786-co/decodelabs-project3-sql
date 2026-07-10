# Project 3: SQL Data Analysis

**DecodeLabs Data Analytics Internship — Batch 2026**
Author: Shafi

## Overview

This project answers the same questions explored in Project 2 (EDA), but this time directly in
SQL — filtering, sorting, grouping, and aggregating the 1,200-order e-commerce dataset using
SELECT, WHERE, ORDER BY, GROUP BY, HAVING, and aggregate functions (COUNT, SUM, AVG).

## Dataset

- **Source file:** `orders_data.xlsx` (1,200 rows, 14 columns)
- **Database:** loaded into a local SQLite database (`orders.db`), single table `orders`

## What's covered

| SQL concept | Where it shows up |
|---|---|
| Basic SELECT | Sampling raw rows |
| WHERE — equality | Filtering `OrderStatus = 'Delivered'` |
| WHERE — comparison | Filtering `TotalPrice >= 1000` |
| WHERE — pattern matching | Filtering `CouponCode LIKE 'SAVE%'` |
| WHERE — AND / OR | Payment method + order status combos |
| ORDER BY | Top 10 highest-value orders |
| GROUP BY + COUNT | Orders per product |
| GROUP BY + SUM/AVG | Revenue and average order value per product |
| Multi-column GROUP BY | Product × OrderStatus breakdown |
| HAVING | Referral sources over $200K revenue; payment methods with avg order value > $1,000 |
| NULL-aware aggregation | `COUNT(*)` vs `COUNT(column)` to spot blank CouponCode entries |
| Execution order | Demonstrates the "alias trap" — why an alias from SELECT can't be reused in WHERE |

## Files in this repo

| File | Description |
|---|---|
| `queries.sql` | All 14 queries, commented, in one file |
| `sql_analysis.py` | Python script that builds the SQLite database and runs every query, printing results |
| `SQL_Report.pdf` | Full write-up: problem statement, methodology, each query with its output table, and recommendations |

## Key Findings

- **Laptops have the highest average order value** ($1,110.56) despite mid-pack order volume —
  worth testing as a featured category rather than judging products by total revenue alone.
- **All 5 referral sources clear $200K in revenue** — acquisition isn't over-concentrated in one channel.
- **Credit Card orders have the highest average order value** ($1,127.55) among payment methods.
- **309 of 1,200 orders have no CouponCode** — confirmed with a single `COUNT(*) - COUNT(CouponCode)` query.
- **SQL's logical execution order** (FROM → WHERE → GROUP BY → HAVING → SELECT → ORDER BY) explains
  why aliases defined in SELECT can't be reused in WHERE in the same query.

## How to run

```bash
pip install pandas openpyxl
python sql_analysis.py
```

This builds `orders.db` from the source Excel file and prints the result of every query to the console.
Alternatively, open `orders.db` in any SQLite client and run the statements in `queries.sql` directly.

## Tools used

SQLite (via Python's `sqlite3` module), pandas for result display.
