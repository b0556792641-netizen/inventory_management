
from models.product import Product
from models.order import Order, OrderStatus
from models.order_item import OrderItem

p = Product('Laptop', 3000, 5); print(p)
o = Order(1); o.add_item(OrderItem(1, 'Laptop', 2, 3000)); o.add_item(OrderItem(1, 'Laptop', 1, 3000))
print(o, len(o))   # total=9000, פריט אחד (הכמויות אוחדו)
print(OrderStatus.PENDING.can_transition_to(OrderStatus.DELIVERED))  # False
try: Product('X', -1, 1)
except Exception as e: print(type(e).__name__, e)

