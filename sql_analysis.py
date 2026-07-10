"""
Project 3: SQL Data Analysis
DecodeLabs Data Analytics Internship
Author: Shafi
Database: orders.db (built from Share_Dataset_for_Data_Analytics.xlsx, 1200 rows)

Loads the order data into SQLite and runs each query from queries.sql,
printing the result set for every step. Keeping this in Python just makes
it easy to re-run and check results while writing the queries.
"""

import sqlite3
import pandas as pd

DB_PATH = "orders.db"
SOURCE_XLSX = "orders_data.xlsx"


def build_database():
    """(Re)build the SQLite database from the source Excel file."""
    df = pd.read_excel(SOURCE_XLSX)
    conn = sqlite3.connect(DB_PATH)
    df.to_sql("orders", conn, if_exists="replace", index=False)
    conn.close()


def run_query(conn, title, query):
    print(f"\n--- {title} ---")
    result = pd.read_sql_query(query, conn)
    print(result.to_string(index=False))
    return result


def main():
    build_database()
    conn = sqlite3.connect(DB_PATH)

    run_query(conn, "1. Basic SELECT (first 10 rows)", """
        SELECT OrderID, Date, Product, Quantity, UnitPrice, TotalPrice
        FROM orders
        LIMIT 10
    """)

    run_query(conn, "2. WHERE - Delivered orders only", """
        SELECT OrderID, Product, OrderStatus, TotalPrice
        FROM orders
        WHERE OrderStatus = 'Delivered'
        LIMIT 10
    """)

    run_query(conn, "3. WHERE - TotalPrice >= 1000", """
        SELECT OrderID, Product, Quantity, UnitPrice, TotalPrice
        FROM orders
        WHERE TotalPrice >= 1000
        LIMIT 10
    """)

    run_query(conn, "4. WHERE - CouponCode LIKE 'SAVE%'", """
        SELECT OrderID, CouponCode, TotalPrice
        FROM orders
        WHERE CouponCode LIKE 'SAVE%'
        LIMIT 10
    """)

    run_query(conn, "6. ORDER BY - Top 10 highest-value orders", """
        SELECT OrderID, Product, Quantity, UnitPrice, TotalPrice
        FROM orders
        ORDER BY TotalPrice DESC
        LIMIT 10
    """)

    run_query(conn, "7. GROUP BY + COUNT - Orders per product", """
        SELECT Product, COUNT(*) AS order_count
        FROM orders
        GROUP BY Product
        ORDER BY order_count DESC
    """)

    run_query(conn, "8. GROUP BY + SUM + AVG - Revenue per product", """
        SELECT
            Product,
            COUNT(*) AS order_count,
            SUM(TotalPrice) AS total_revenue,
            ROUND(AVG(TotalPrice), 2) AS avg_order_value
        FROM orders
        GROUP BY Product
        ORDER BY total_revenue DESC
    """)

    run_query(conn, "10. HAVING - Referral sources over $200,000 revenue", """
        SELECT
            ReferralSource,
            COUNT(*) AS order_count,
            SUM(TotalPrice) AS total_revenue
        FROM orders
        GROUP BY ReferralSource
        HAVING SUM(TotalPrice) > 200000
        ORDER BY total_revenue DESC
    """)

    run_query(conn, "11. HAVING - Payment methods with avg order value > 1000", """
        SELECT
            PaymentMethod,
            COUNT(*) AS order_count,
            ROUND(AVG(TotalPrice), 2) AS avg_order_value
        FROM orders
        GROUP BY PaymentMethod
        HAVING AVG(TotalPrice) > 1000
        ORDER BY avg_order_value DESC
    """)

    run_query(conn, "12. Monthly revenue trend", """
        SELECT
            strftime('%Y-%m', Date) AS order_month,
            COUNT(*) AS order_count,
            SUM(TotalPrice) AS monthly_revenue
        FROM orders
        GROUP BY order_month
        ORDER BY order_month
    """)

    run_query(conn, "13. NULL handling - CouponCode", """
        SELECT
            COUNT(*) AS total_rows,
            COUNT(CouponCode) AS rows_with_coupon,
            COUNT(*) - COUNT(CouponCode) AS rows_without_coupon
        FROM orders
    """)

    conn.close()


if __name__ == "__main__":
    main()
