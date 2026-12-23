from database.database_setup import create_tables
from services.product_service import ProductService
from services.customer_service import CustomerService
from services.order_service import OrderManager
from models.order import OrderStatus

create_tables()
p, c, o = ProductService(), CustomerService(), OrderManager()
laptop = p.create_product("Laptop", 3000, 5)
dana = c.create_customer("Dana", "dana@example.com")

order = o.create_order(dana["id"], [{"product_id": laptop["id"], "quantity": 2}])
print(order["total_price"], p.get_product(laptop["id"])["quantity"])   # 6000.0  3

o.cancel_order(order["id"])
print(p.get_product(laptop["id"])["quantity"])                         # 5 (המלאי חזר)

try:
    o.create_order(dana["id"], [{"product_id": laptop["id"], "quantity": 999}])
except Exception as e:
    print(type(e).__name__, e)                                         # InsufficientStockError
