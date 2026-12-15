import os
import sys

current_dir = os.path.dirname(os.path.abspath(__file__))
backend_dir = os.path.dirname(current_dir)
root_dir = os.path.dirname(backend_dir)
if root_dir not in sys.path:
    sys.path.insert(0, root_dir)

import database.databaseManagers.sale_DatabaseManager as db_sale
from backend.models import Sale

def get_all_sales_to_list():
    manager = db_sale.saleDatabaseManager()
    sale_list = manager.get_all_sales_as_objects()
    return sale_list

## Create new sale if every information is valid
def create_new_sale(customer_id, product_id, store_id, sale_price, quantity, order_id=None, sale_date=None):
    manager = db_sale.saleDatabaseManager()
    required_fields = [customer_id, product_id, store_id, sale_price, quantity]

    if all(required_fields):
        manager.add_sale(customer_id, product_id, store_id, sale_price, quantity, order_id, sale_date)
        last_id = manager.get_last_created_sale_id()
        
        new_sale = Sale(
            customer_id=customer_id,
            product_id=product_id,
            store_id=store_id,
            sale_price=sale_price,
            quantity=quantity,
            sale_date=sale_date,
            sale_id=last_id,
            order_id=order_id 
        )
        return new_sale
    else:
        print("Error: Missing required fields for sale")
        
    return None