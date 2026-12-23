"""טוען נתוני דמו: מוצרים ולקוחות מהקבצים, ויוצר הזמנות מפוזרות על פני כמה חודשים.

הרצה:  python seed_demo.py
(מומלץ להריץ על מסד ריק; הרצה חוזרת תיכשל על לקוחות כפולים - וזה בסדר, מדובר בכלל מערכת.)
"""
from datetime import datetime, timedelta

from database.connection import transaction
from database.database_setup import create_tables
from models.order import OrderStatus
from services.import_export_service import ImportExportService
from services.order_service import OrderManager
from utils.logger import setup_logging

# (אינדקס לקוח, [(אינדקס מוצר, כמות)], לפני כמה ימים, סטטוס סופי)
DEMO_ORDERS = [
    (0, [(0, 1), (1, 2)], 170, OrderStatus.DELIVERED),
    (1, [(2, 1), (3, 3)], 140, OrderStatus.DELIVERED),
    (2, [(4, 2)], 110, OrderStatus.DELIVERED),
    (0, [(5, 1), (6, 1)], 85, OrderStatus.DELIVERED),
    (3, [(7, 1), (8, 1)], 60, OrderStatus.SHIPPED),
    (1, [(1, 5), (3, 4)], 35, OrderStatus.CONFIRMED),
    (2, [(0, 1), (4, 1), (2, 1)], 20, OrderStatus.CONFIRMED),
    (3, [(6, 2)], 8, OrderStatus.PENDING),
    (0, [(5, 2)], 3, OrderStatus.CANCELLED),
]


def main() -> None:
    setup_logging()
    create_tables()
    io = ImportExportService()
    print("Products:", io.import_products_csv("sample_products.csv"))
    print("Customers:", io.import_customers_json("sample_customers.json"))

    manager = OrderManager()
    now = datetime.now()
    for customer_index, lines, days_ago, final_status in DEMO_ORDERS:
        order = manager.create_order(
            customer_id=customer_index + 1,
            items=[{"product_id": p + 1, "quantity": q} for p, q in lines])
        # קידום הסטטוס דרך כללי המעבר הרגילים
        path = [OrderStatus.CONFIRMED, OrderStatus.SHIPPED, OrderStatus.DELIVERED]
        if final_status is OrderStatus.CANCELLED:
            manager.cancel_order(order["id"])
        else:
            for step in path:
                if final_status is OrderStatus.PENDING:
                    break
                manager.update_status(order["id"], step)
                if step is final_status:
                    break
        # הזזת תאריך ההזמנה אחורה, כדי שדוח "מכירות לפי חודש" יהיה מעניין
        backdated = (now - timedelta(days=days_ago)).isoformat(timespec="seconds")
        with transaction() as conn:
            conn.execute("UPDATE orders SET created_at = ? WHERE id = ?", (backdated, order["id"]))
    print(f"Created {len(DEMO_ORDERS)} demo orders")


if __name__ == "__main__":
    main()
