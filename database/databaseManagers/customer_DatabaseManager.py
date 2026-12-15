import os
import sqlite3
import json
import ast

from backend.models import Customer 

class customerDatabaseManager:
    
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
                return json.loads(value)
            return []
        except (json.JSONDecodeError, TypeError):
            try:
                if value:
                    return ast.literal_eval(value)
            except:
                pass
            return []

    # --- CREATE / DELETE METHODS ---

    def create_customer(self, first_name, last_name, email, password, gender, age, address, phone):
        try:
            connection = self._get_connection()
            cursor = connection.cursor()
            
            # Check if the email exists
            query_email = "SELECT id FROM Customers WHERE email = ?"
            cursor.execute(query_email, (email,))
            if cursor.fetchone() is not None:
                print("Error: Customer with this email already exists!")
                return False 
            
            insert_query = """INSERT INTO Customers 
                              (first_name, last_name, email, password, gender, age, address, phone) 
                              VALUES (?, ?, ?, ?, ?, ?, ?, ?)"""
            
            customer_data = (first_name, last_name, email, password, gender, age, address, phone)
            
            cursor.execute(insert_query, customer_data)
            connection.commit()        
            return True
            
        except Exception as e:
            print(f"Error creating customer: {e}")
            return False
        finally:
            if 'connection' in locals() and connection:
                connection.close()

    def delete_customer_by_firstName(self, first_name):
        try:
            conn = self._get_connection()
            conn.execute('DELETE FROM Customers WHERE first_name = ?', (first_name,))
            conn.commit()
        except Exception as e:
            print(f"Error: {e}")
        finally:
            if 'conn' in locals() and conn:
                conn.close()

    def delete_customer_by_id(self, customer_id):
        try:
            if self.is_customer_exist_by_id(customer_id): 
                conn = self._get_connection()
                conn.execute('DELETE FROM Customers WHERE id = ?', (customer_id,))
                conn.commit()
        except Exception as e:
            print(f"Error: {e}")
        finally:
            if 'conn' in locals() and conn:
                conn.close()

    # --- FETCH / GET METHODS ---

    def get_customer_by_email(self, email):        
        try:
            conn = self._get_connection()
            clean_email = email.strip()
            customer = conn.execute('SELECT * FROM Customers WHERE email = ?', (clean_email,)).fetchone()
            
            if customer:
                c_dict = dict(customer)
                
                raw_cart = self._from_json(c_dict.get('cart'))
                if isinstance(raw_cart, dict):
                    cart_as_dict = raw_cart
                elif isinstance(raw_cart, list):
                    cart_as_dict = {raw_cart[i]: raw_cart[i+1] for i in range(0, len(raw_cart), 2) if i+1 < len(raw_cart)}
                else:
                    cart_as_dict = {}

                return Customer(
                    customer_id=c_dict['id'],
                    first_name=c_dict['first_name'],
                    last_name=c_dict['last_name'],
                    email=c_dict['email'],
                    password=c_dict['password'],
                    gender=c_dict['gender'],
                    age=c_dict['age'],
                    address=c_dict['address'],
                    phone=c_dict['phone'],
                    cart=cart_as_dict,
                    order_history=self._from_json(c_dict.get('order_history'))
                )
            return None
        except Exception as e:
            print(f"Error: {e}")
            return None
        finally:
            if 'conn' in locals() and conn:
                conn.close()
        
    def get_customer_by_id(self, customer_id):
        try:
            conn = self._get_connection()
            customer = conn.execute('SELECT * FROM Customers WHERE id = ?', (customer_id,)).fetchone()
            
            if customer:
                c_dict = dict(customer)
                
                raw_cart = self._from_json(c_dict.get('cart'))
                if isinstance(raw_cart, dict):
                    cart_as_dict = raw_cart
                elif isinstance(raw_cart, list):
                    cart_as_dict = {raw_cart[i]: raw_cart[i+1] for i in range(0, len(raw_cart), 2) if i+1 < len(raw_cart)}
                else:
                    cart_as_dict = {}
                    
                history = self._from_json(c_dict.get('order_history'))
                
                return Customer(
                    customer_id=c_dict['id'],
                    first_name=c_dict['first_name'],
                    last_name=c_dict['last_name'],
                    email=c_dict['email'],
                    password=c_dict['password'],
                    gender=c_dict['gender'],
                    age=c_dict['age'],
                    address=c_dict['address'],
                    phone=c_dict['phone'],
                    cart=cart_as_dict,  
                    order_history=history
                )
            return None
        except Exception as e:
            print(f"Error in get_customer_by_id: {e}")
            return None
        finally:
            if 'conn' in locals() and conn:
                conn.close()

    def get_customer_by_firstName(self, first_name):
        try:
            conn = self._get_connection()
            customer = conn.execute('SELECT * FROM Customers WHERE first_name = ?', (first_name,)).fetchone()
            
            if customer:
                c_dict = dict(customer)
                return Customer(
                    customer_id=c_dict['id'],
                    first_name=c_dict['first_name'],
                    last_name=c_dict['last_name'],
                    email=c_dict['email'],
                    password=c_dict['password'],
                    gender=c_dict['gender'],
                    age=c_dict['age'],
                    address=c_dict['address'],
                    phone=c_dict['phone']
                )
            print("Customer not found.")
            return None
        except Exception as e:
            print(f"Error: {e}")
            return None
        finally:
            if 'conn' in locals() and conn:
                conn.close()

    def get_all_customers_as_objects(self):
        try:
            conn = self._get_connection()
            rows = conn.execute("SELECT * FROM Customers").fetchall()
            
            customer_objects_list = []
            for row in rows:
                c_dict = dict(row)
                history = self._from_json(c_dict['order_history'])
                
                raw_cart = self._from_json(c_dict['cart'])
                if isinstance(raw_cart, dict):
                    cart_as_dict = raw_cart
                elif isinstance(raw_cart, list):
                    cart_as_dict = {raw_cart[i]: raw_cart[i+1] for i in range(0, len(raw_cart), 2) if i+1 < len(raw_cart)}
                else:
                    cart_as_dict = {}
                
                new_customer = Customer(
                    customer_id=c_dict['id'],
                    first_name=c_dict['first_name'],
                    last_name=c_dict['last_name'],
                    email=c_dict['email'],
                    age=c_dict['age'],
                    address=c_dict['address'],
                    gender=c_dict['gender'],
                    password=c_dict['password'],
                    phone=c_dict['phone'],
                    cart=cart_as_dict,
                    order_history=history
                )
                customer_objects_list.append(new_customer)
            return customer_objects_list
        except Exception as e:
            print(f"Error: {e}")
            return []
        finally:
            if 'conn' in locals() and conn:
                conn.close() 

    def get_last_created_customer_id(self):
        try:
            conn = self._get_connection()
            last_id = conn.execute("SELECT last_insert_rowid()").fetchone()[0]
            return last_id
        except Exception as e:
            print(f"Error: {e}")
            return None
        finally:
            if 'conn' in locals() and conn:
                conn.close()

    # --- EXISTENCE CHECKS ---

    def is_customer_exist(self, email):
        try:
            conn = self._get_connection()
            customer = conn.execute('SELECT id FROM Customers WHERE email = ?', (email,)).fetchone()
            return customer is not None
        except Exception:
            return False
        finally:
            if 'conn' in locals() and conn:
                conn.close()
                
    def is_customer_exist_by_id(self, customer_id):
        try:
            conn = self._get_connection()
            customer = conn.execute('SELECT id FROM Customers WHERE id = ?', (customer_id,)).fetchone()
            return customer is not None
        except Exception:
            return False
        finally:
            if 'conn' in locals() and conn:
                conn.close()

    # --- UPDATE METHODS ---

    def _execute_update(self, query, parameters):
        try:
            conn = self._get_connection()
            conn.execute(query, parameters)
            conn.commit()
            return True
        except Exception as e:
            print(f"Update Error: {e}")
            return False
        finally:
            if 'conn' in locals() and conn:
                conn.close()

    def update_first_name(self, customer_id, new_name):
        return self._execute_update("UPDATE Customers SET first_name = ? WHERE id = ?", (new_name, customer_id))

    def update_last_name(self, customer_id, new_name):
        return self._execute_update("UPDATE Customers SET last_name = ? WHERE id = ?", (new_name, customer_id))

    def update_password(self, customer_id, new_password):
        return self._execute_update("UPDATE Customers SET password = ? WHERE id = ?", (new_password, customer_id))

    def update_phone(self, customer_id, new_phone):
        return self._execute_update("UPDATE Customers SET phone = ? WHERE id = ?", (new_phone, customer_id))

    def update_address(self, customer_id, new_address):
        return self._execute_update("UPDATE Customers SET address = ? WHERE id = ?", (new_address, customer_id))

    def update_age(self, customer_id, new_age):
        return self._execute_update("UPDATE Customers SET age = ? WHERE id = ?", (new_age, customer_id))

    def update_gender(self, customer_id, new_gender):
        return self._execute_update("UPDATE Customers SET gender = ? WHERE id = ?", (new_gender, customer_id))

    def update_email(self, customer_id, new_email):
        try:
            conn = self._get_connection()
            existing = conn.execute("SELECT id FROM Customers WHERE email = ? AND id != ?", (new_email, customer_id)).fetchone()
            if existing:
                return False
            
            conn.execute("UPDATE Customers SET email = ? WHERE id = ?", (new_email, customer_id))
            conn.commit()
            return True
        except Exception as e:
            print(f"Error: {e}")
            return False
        finally:
            if 'conn' in locals() and conn:
                conn.close()

    # --- ORDER HISTORY ---

    def get_order_history(self, customer_id):
        try:
            conn = self._get_connection()
            result = conn.execute("SELECT order_history FROM Customers WHERE id = ?", (customer_id,)).fetchone()
            if result and result[0]:
                return json.loads(result[0])
            return []
        except Exception as e:
            print(f"Error: {e}")
            return []
        finally:
            if 'conn' in locals() and conn:
                conn.close()

    def update_order_history(self, customer_id, history_list):
        history_json = json.dumps(history_list)
        return self._execute_update("UPDATE Customers SET order_history = ? WHERE id = ?", (history_json, customer_id))

    def clear_order_history(self, customer_id):
        return self._execute_update("UPDATE Customers SET order_history = '[]' WHERE id = ?", (customer_id,))

    def add_order_history(self, customer_id, product_id):
        try:
            conn = self._get_connection()
            cursor = conn.cursor()
            
            product_row = cursor.execute("SELECT product_name FROM Products WHERE id = ?", (product_id,)).fetchone()
            if not product_row:
                print(f"Error: Product {product_id} not found.")
                return False

            product_name = product_row[0]

            customer_row = cursor.execute("SELECT order_history FROM Customers WHERE id = ?", (customer_id,)).fetchone()
            if not customer_row:
                print(f"Error: Customer {customer_id} not found.")
                return False

            history_list = self._from_json(customer_row[0])

            new_order = {
                "productID": product_id,
                "productName": product_name
            }
            history_list.append(new_order)
            
            history_json = json.dumps(history_list)
            cursor.execute("UPDATE Customers SET order_history = ? WHERE id = ?", (history_json, customer_id))
            conn.commit()
            return True
            
        except Exception as e:
            print(f"Error adding order history: {e}")
            return False
        finally:
            if 'conn' in locals() and conn:
                conn.close()

    # --- SHOPPING CART FUNCTIONS ---
    
    def get_customer_cart_as_dict(self, customer_id):
        try:
            conn = self._get_connection()
            row = conn.execute("SELECT cart FROM Customers WHERE id = ?", (customer_id,)).fetchone()
            
            if not row or not row[0]:
                return {}

            raw_list = json.loads(row[0])
            cart_dict = {raw_list[i]: raw_list[i+1] for i in range(0, len(raw_list), 2)}
            return cart_dict
        except Exception as e:
            print(f"Error getting cart: {e}")
            return {}
        finally:
            if 'conn' in locals() and conn:
                conn.close()
                
    def update_customer_cart(self, customer_id, cart_list):
        cart_json_string = json.dumps(cart_list)
        return self._execute_update("UPDATE Customers SET cart = ? WHERE id = ?", (cart_json_string, customer_id))

    def add_customer_cart(self, customer_id, product_id):
        try:
            conn = self._get_connection()
            row = conn.execute("SELECT cart FROM Customers WHERE id = ?", (customer_id,)).fetchone()
            
            cart_list = self._from_json(row[0]) if row else []

            found = False
            for i in range(0, len(cart_list), 2):
                if cart_list[i] == product_id:
                    cart_list[i+1] += 1  
                    found = True
                    break
            
            if not found:
                cart_list.append(product_id) # ID
                cart_list.append(1)          

            conn.close() 
            self.update_customer_cart(customer_id, cart_list)
        except Exception as e:
            print( f"{e}")

    def remove_item_from_cart(self, customer_id, product_id):
        try:
            conn = self._get_connection()
            result = conn.execute("SELECT cart FROM Customers WHERE id = ?", (customer_id,)).fetchone()
            
            if not result or not result[0]:
                conn.close()
                return

            cart_list = self._from_json(result[0])
            new_cart = []

            for i in range(0, len(cart_list), 2):
                current_id = cart_list[i]
                current_qty = cart_list[i+1]

                if current_id == product_id:
                    current_qty -= 1
                    if current_qty > 0:
                        new_cart.extend([current_id, current_qty])
                else:
                    new_cart.extend([current_id, current_qty])
                
            conn.close() 
            self.update_customer_cart(customer_id, new_cart)
            
        except Exception as e:
            print(f"Remove product error in cart: {e}")

    def clear_customer_cart(self, customer_id):
        self.update_customer_cart(customer_id, [])