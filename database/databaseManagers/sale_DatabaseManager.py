import datetime
import os
import sqlite3
import time
import random
from datetime import datetime
from backend.models import Sale

from database.databaseManagers.product_DatabaseManager import productDatabaseManager
from database.databaseManagers.store_DatabaseManager import storeDatabaseManager

class saleDatabaseManager:
    productDB = productDatabaseManager()
    storeDB = storeDatabaseManager()

    current_dir = os.path.dirname(os.path.abspath(__file__))
    project_root = os.path.dirname(os.path.dirname(current_dir))
    DB_PATH = os.path.join(project_root, 'ecommerce_project.db')

    def __init__(self):
        self.productDB = productDatabaseManager()
        self.storeDB = storeDatabaseManager()
        
    ## Adding sales record to database
    def add_sale(self, customer_id, product_id, store_id, sale_price, sold_quantity, order_id=None, sale_date=None):
        connection = sqlite3.connect(self.DB_PATH)
        cursor = connection.cursor()

       
        if sale_date is None:
            sale_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        if order_id is None:
            current_time = int(time.time())
            random_suffix = random.randint(10, 99)
            order_id = f"ORD-{current_time}-{random_suffix}"

        
        query = "INSERT INTO Sales (customer_id, product_id, store_id, sale_price, sold_quantity, order_id, sale_date) VALUES (?, ?, ?, ?, ?, ?, ?)"
        cursor.execute(query, (customer_id, product_id, store_id, sale_price, sold_quantity, order_id, sale_date))
        connection.commit()

       
        remaining_stock = self.productDB.get_product_countID(product_id, store_id)

        if remaining_stock <= 0:
            self.productDB.delete_product_by_ID(product_id, store_id)
        
        connection.close()
        print(f"Success: Sale record created with Order ID: {order_id}")

    ## Making sales and reducing stock
    def complete_sale(self, customer_id, product_id, store_id, price, quantity, order_id=None, date=None):
        self.productDB.reduce_product_by_productId(product_id, store_id)        
        self.add_sale(customer_id, product_id, store_id, price, quantity, order_id, date) 
        
    ## Get all sales as objects
    def get_all_sales_as_objects(self):
        conn = sqlite3.connect(self.DB_PATH)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        
        cursor.execute("SELECT * FROM Sales")
        rows = cursor.fetchall()
        sale_objects_list = []
        
        for row in rows:
            sale_data = dict(row)
            
            new_sale = Sale(
                sale_id=sale_data['id'],
                order_id=sale_data.get('order_id'),
                customer_id=sale_data['customer_id'],
                product_id=sale_data['product_id'],
                store_id=sale_data['store_id'],
                sale_price=sale_data['sale_price'],
                quantity=sale_data['sold_quantity'],
                sale_date=sale_data['sale_date']
            )
            sale_objects_list.append(new_sale)
        
        conn.close() 
        return sale_objects_list

    ## Give as a last sales id for using it in adding new sale as object
    def get_last_created_sale_id(self):
        conn = sqlite3.connect(self.DB_PATH) 
        cursor = conn.cursor()
        
        cursor.execute("SELECT last_insert_rowid()")
        last_id = cursor.fetchone()[0]
        
        conn.close()
        return last_id