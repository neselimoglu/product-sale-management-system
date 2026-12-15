import os
import sqlite3
import json
from backend.models import Store
from backend.models import Product

class productDatabaseManager:
    
    current_dir = os.path.dirname(os.path.abspath(__file__))
    project_root = os.path.dirname(os.path.dirname(current_dir))
    DB_PATH = os.path.join(project_root, 'ecommerce_project.db')
    
    def _get_connection(self):
        conn = sqlite3.connect(self.DB_PATH)
        conn.row_factory = sqlite3.Row
        return conn

    def _from_json(self, value):
        try:
            if value:
                if isinstance(value, (list, dict)): return value
                return json.loads(value)
            return []
        except (json.JSONDecodeError, TypeError):
            return []

    def _map_row_to_product(self, row):
        if not row: return None
        p = dict(row)
        return Product(
            category_id=self._from_json(p['category_id']),
            store_id=p['store_id'],
            product_name=p['product_name'],
            product_description=p['product_description'],
            price=p['price'],
            rating=p['rating'],
            image=p['product_image'],
            quantity=p['quantity'],
            rated_users=self._from_json(p.get('rated_users', '[]')),
            coupon_code=p.get('coupon_code', ""),
            discount_rate=p.get('discount_rate', 0.0),
            product_id=p['id']
        )

    # --- ADD AND UPDATE ---

    def add_product(self, category_id, store_id, product_name, product_description, price, rating, image_path, quantity, coupon_code="", discount_rate=0.0):
        connection = self._get_connection()
        cursor = connection.cursor()
        categories_json = json.dumps(category_id)

        product_query = "SELECT id FROM Products WHERE product_name = ? AND store_id = ?"
        cursor.execute(product_query, (product_name, store_id))
        if cursor.fetchone():
            connection.close()
            return False, "Existing"

        image_data = None
        if image_path:
            try:
                with open(image_path, 'rb') as f:
                    image_data = f.read()
            except Exception as e:
                print(f"No pic: {e}")

        if coupon_code is None: coupon_code = ""

        query = """INSERT INTO Products 
                (category_id, store_id, product_name, product_description, price, rating, product_image, quantity, coupon_code, discount_rate) 
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)"""
        
        try:
            cursor.execute(query, (categories_json, store_id, product_name, product_description, price, rating, image_data, quantity, coupon_code, discount_rate))
            connection.commit()
            return True, "Product added"
        except Exception as e:
            return False, f"{e}"
        finally:
            connection.close()

    def update_product_full(self, product_id, store_id, category_id, product_name, product_description, price, image_path, quantity, coupon_code=None, discount_rate=0.0):
        connection = self._get_connection()
        cursor = connection.cursor()
        categories_json = json.dumps(category_id)

        image_data = None
        if image_path:
            if isinstance(image_path, bytes):
                image_data = image_path
            else:
                try:
                    with open(image_path, 'rb') as f:
                        image_data = f.read()
                except Exception as e:
                    print(f" Image error {e}")

        if image_data is not None:
            query = """UPDATE Products SET category_id=?, product_name=?, product_description=?, price=?, product_image=?, quantity=?, coupon_code=?, discount_rate=?
                       WHERE id=? AND store_id=?"""
            params = (categories_json, product_name, product_description, price, image_data, quantity, coupon_code, discount_rate, product_id, store_id)
        else:
            query = """UPDATE Products SET category_id=?, product_name=?, product_description=?, price=?, quantity=?, coupon_code=?, discount_rate=?
                       WHERE id=? AND store_id=?"""
            params = (categories_json, product_name, product_description, price, quantity, coupon_code, discount_rate, product_id, store_id)

        cursor.execute(query, params)
        connection.commit()
        connection.close()
        return True, "Updated"

    # ---(FETCH) METODS ---

    def get_product_by_id(self, product_id):
        try:
            conn = self._get_connection() 
            query = "SELECT * FROM Products WHERE id = ? AND quantity >= 1"
            product_data = conn.execute(query, (product_id,)).fetchone()
            return self._map_row_to_product(product_data)
        finally:
            if 'conn' in locals() and conn: conn.close()

    def get_product_by_id_and_store(self, product_id, store_id):
        try:
            conn = self._get_connection()
            query = "SELECT * FROM Products WHERE id = ? AND store_id = ?"
            product_data = conn.execute(query, (product_id, store_id)).fetchone()
            return self._map_row_to_product(product_data)
        finally:
            if 'conn' in locals() and conn: conn.close()

    def get_all_products_as_objects(self):
        try:
            conn = self._get_connection()
            rows = conn.execute("SELECT * FROM Products WHERE quantity >= 1").fetchall()
            return [self._map_row_to_product(row) for row in rows]
        finally:
            if 'conn' in locals() and conn: conn.close() 

    def get_products_by_category_id(self, category_id):
        try:
            all_p = self.get_all_products_as_objects()
            if category_id == 0 or category_id == "All":
                return all_p
            return [p for p in all_p if category_id in p.category_id or str(category_id) in p.category_id]
        except Exception as e:
            print(f"Error: {e}")
            return []

    # --- Dell ---

    def delete_product(self, product_id):
        try:
            conn = self._get_connection()
            conn.execute("DELETE FROM Products WHERE id = ?", (product_id,))
            conn.commit()
            if hasattr(self, 'customer_manager'):
                self.customer_manager.remove_product_from_all_carts(product_id)
        finally:
            if 'conn' in locals() and conn: conn.close()

    def delete_product_by_ID(self, product_id, store_id):
        try:
            conn = self._get_connection()
            conn.execute("DELETE FROM Products WHERE id = ? AND store_id = ?", (product_id, store_id))
            conn.commit()
        finally:
            if 'conn' in locals() and conn: conn.close()

    def remove_product_from_all_carts(self, product_id):
        try:
            conn = self._get_connection()
            cursor = conn.cursor()
            cursor.execute("SELECT id, cart FROM Customers WHERE cart != '[]'")
            customers = cursor.fetchall()
            for customer_id, cart_json in customers:
                cart_list = self._from_json(cart_json)
                updated_cart = [item for item in cart_list if item.get('productID') != product_id]
                if len(cart_list) != len(updated_cart):
                    if hasattr(self, 'customer_manager'):
                        self.customer_manager.update_customer_cart(customer_id, updated_cart)
        finally:
            if 'conn' in locals() and conn: conn.close()

    def reduce_product_by_productId(self, product_id, store_id):
        try:
            conn = self._get_connection()
            conn.execute("UPDATE Products SET quantity = quantity - 1 WHERE id = ? AND store_id = ?", (product_id, store_id))
            conn.commit()
        finally:
            if 'conn' in locals() and conn: conn.close()

    # --- Updates ---

    def update_price(self, product_id, new_price):
        try:
            conn = self._get_connection()
            conn.execute("UPDATE Products SET price = ? WHERE id = ?", (new_price, product_id))
            conn.commit()
        finally:
            if 'conn' in locals() and conn: conn.close()

    def update_quantity(self, product_id, new_quantity):
        try:
            conn = self._get_connection()
            conn.execute("UPDATE Products SET quantity = ? WHERE id = ?", (new_quantity, product_id))
            conn.commit()
        finally:
            if 'conn' in locals() and conn: conn.close()
        
    def update_product_name(self, product_id, new_name):
        try:
            conn = self._get_connection()
            conn.execute("UPDATE Products SET product_name = ? WHERE id = ?", (new_name, product_id))
            conn.commit()
        finally:
            if 'conn' in locals() and conn: conn.close()

    def update_image(self, product_id, image_path):
        try:
            with open(image_path, 'rb') as f:
                image_data = f.read()
            conn = self._get_connection()
            conn.execute("UPDATE Products SET product_image = ? WHERE id = ?", (image_data, product_id))
            conn.commit()
        finally:
            if 'conn' in locals() and conn: conn.close()

    def update_rating(self, product_id, new_rating, customer_id=None):
        try:
            conn = self._get_connection()
            cursor = conn.cursor()
            cursor.execute("SELECT rated_users FROM Products WHERE id = ?", (product_id,))
            result = cursor.fetchone()
            rated_users_list = self._from_json(result[0]) if result else []
            if customer_id is not None:
                customer_id = int(customer_id)
                rated_users_list = [int(x) for x in rated_users_list]
                if customer_id not in rated_users_list:
                    rated_users_list.append(customer_id)
            new_rated_users_str = json.dumps(rated_users_list)
            cursor.execute("UPDATE Products SET rating = ?, rated_users = ? WHERE id = ?", (new_rating, new_rated_users_str, product_id))
            conn.commit()
        finally:
            if 'conn' in locals() and conn: conn.close()

    # --- Searchs ---
    
    def get_last_created_product_id(self):
        try:
            conn = self._get_connection()
            result = conn.execute("SELECT last_insert_rowid()").fetchone()
            return result[0] if result else None
        finally:
            if 'conn' in locals() and conn: conn.close()

    def get_product_countID(self, product_id, store_id):
        try:
            conn = self._get_connection()
            result = conn.execute("SELECT quantity FROM Products WHERE id = ? AND store_id = ?", (product_id, store_id)).fetchone()
            return result[0] if result else 0
        finally:
            if 'conn' in locals() and conn: conn.close()
    
    def get_product_countName(self, product_name, store_id):
        try:
            conn = self._get_connection()
            result = conn.execute("SELECT quantity FROM Products WHERE product_name = ? AND store_id = ?", (product_name, store_id)).fetchone()
            return result[0] if result else 0
        finally:
            if 'conn' in locals() and conn: conn.close()
    
    def has_user_rated_product(self, product_id, customer_id):
        try:
            conn = self._get_connection()
            result = conn.execute("SELECT rated_users FROM Products WHERE id = ?", (product_id,)).fetchone()
            if result and result[0]:
                rated_list = self._from_json(result[0])
                return int(customer_id) in [int(x) for x in rated_list]
            return False
        finally:
            if 'conn' in locals() and conn: conn.close()