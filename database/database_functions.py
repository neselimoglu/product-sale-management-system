import sqlite3
import os
import json

current_dir = os.path.dirname(os.path.abspath(__file__))
project_root = os.path.dirname(current_dir)
DB_PATH = os.path.join(project_root, 'ecommerce_project.db')

from backend.models import Store

from database.databaseManagers.store_DatabaseManager import storeDatabaseManager

##Get categorys for customer
def get_customer_category_stats(customer_id):
    try:
        with sqlite3.connect(DB_PATH) as connection:
            cursor = connection.cursor()

            query = """
            SELECT C.category_name, COUNT(S.id)
            FROM Sales S
            JOIN Products P ON S.product_id = P.id
            JOIN Categories C ON P.category_id = C.id
            WHERE S.customer_id = ?
            GROUP BY C.category_name
            """
            
            cursor.execute(query, (customer_id,))
            rows = cursor.fetchall()

            return dict(rows)

    except sqlite3.Error as e:
        print(f"Database error: {e}")
        return {}
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        return {}

##Get sales quantity and product id via category name
def get_sales_stats_by_categories(category_names):
    if not category_names:
        return {}

    if isinstance(category_names, str):
        category_names = [category_names]

    placeholders = ', '.join(['?'] * len(category_names))
    query = f"""
        SELECT 
            s.product_id, 
            SUM(s.sold_quantity) as total_sold
        FROM Sales s
        JOIN Products p ON s.product_id = p.id
        JOIN Categories c ON p.category_id = c.id
        WHERE c.category_name IN ({placeholders})
        GROUP BY s.product_id
    """
    
    try:
        
        with sqlite3.connect(DB_PATH) as conn:
            conn.row_factory = sqlite3.Row 
            cursor = conn.cursor()
            cursor.execute(query, category_names)
            rows = cursor.fetchall()
            
           
            return {row['product_id']: row['total_sold'] for row in rows}
    except Exception as e:
        print(f"Hata oluştu: {e}")
        return {}


## Get store by product id   
def get_store_by_product_id(product_id):
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
        
    query = """
        SELECT Stores.* FROM Stores 
        JOIN Products ON Stores.id = Products.store_id 
        WHERE Products.id = ?
    """
        
    store_data = conn.execute(query, (product_id,)).fetchone()
    conn.close()
        
    if store_data:
        store_dict = dict(store_data)
        
        categories_list = []
        if store_dict['categories']:
            try:
                categories_list = json.loads(store_dict['categories'])
            except (json.JSONDecodeError, TypeError):
                categories_list = []

        return Store(
            store_id=store_dict['id'],
            store_name=store_dict['store_name'],
            email=store_dict['email'],
            password=store_dict['password'],
            address=store_dict['address'],
            phone=store_dict['phone'],
            logo=store_dict['logo'],
            categories=categories_list
        )
        
    return None

def get_store_products(store_id, category_filter):
    if not store_id:
        return []

    db_manager = storeDatabaseManager()
    conn = db_manager._get_connection()
    cursor = conn.cursor()

    try:
        if category_filter == "All":
            cursor.execute("SELECT * FROM Products WHERE store_id = ?", (store_id,))
        else:
            cursor.execute("SELECT * FROM Products WHERE store_id = ? AND category_id = ?", 
                           (store_id, str(category_filter)))
            
        products = cursor.fetchall()
        return [dict(row) for row in products]
        
    finally:
        conn.close()