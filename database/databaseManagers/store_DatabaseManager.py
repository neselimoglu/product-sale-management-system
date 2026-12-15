import os
import sqlite3
import json

from backend.models import Store


class storeDatabaseManager:
    current_dir = os.path.dirname(os.path.abspath(__file__))
    project_root = os.path.dirname(os.path.dirname(current_dir))
    DB_PATH = os.path.join(project_root, 'ecommerce_project.db')
    def _get_connection(self):
        conn = sqlite3.connect(self.DB_PATH)
        conn.row_factory = sqlite3.Row
        return conn
   
    
    def create_store(self, store_name, email, password, address, phone, logo_path, category_id):
        connection = sqlite3.connect(self.DB_PATH)
        cursor = connection.cursor()

        
        cursor.execute("SELECT * FROM Stores WHERE email = ?", (email,))
        if cursor.fetchone() is not None:
            print("Error: Store email already exists!")
            connection.close()
            return False
            
        
        cursor.execute("SELECT * FROM Stores WHERE store_name = ?", (store_name,))
        if cursor.fetchone() is not None:
            print("Error: Store name already exists!")
            connection.close()
            return False

        
        logo_data = None
        if logo_path:
            current_dir = os.path.dirname(os.path.abspath(__file__))
            
            
            file_name = logo_path.replace("\\", "/").split("/")[-1]
            
            full_path = os.path.join(current_dir, "..", "images", "storeImages", file_name)
            
            try:
                
                with open(full_path, 'rb') as f:
                    logo_data = f.read()
            except Exception as e:
                print(f"Erroe for reading pic {e}")

        
        categories_json = json.dumps(category_id)

       
        query = ("INSERT INTO Stores (store_name, email, password, address, phone, logo, categories) VALUES (?, ?, ?, ?, ?, ?, ?)")

        
        cursor.execute(query, (store_name, email, password, address, phone, logo_data, categories_json))
        connection.commit()
        connection.close()
        
        return True
        
    
    ##Json to String
    def _from_json(self, value):
        try:
            if value:
                return json.loads(value)
            return []
        except (json.JSONDecodeError, TypeError):
            return []

    ##Get all stores as objects
    def get_all_stores_as_objects(self):
        conn = self._get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM Stores")
        rows = cursor.fetchall()
        
        store_objects_list = []
        
        for row in rows:
            store_data = dict(row) 
            
            categories = self._from_json(store_data['categories'])
            
            new_store = Store(
                store_id=store_data['id'],
                store_name=store_data['store_name'],
                email=store_data['email'],
                password=store_data['password'],
                address=store_data['address'],
                phone=store_data['phone'],
                logo=store_data['logo'], 
                categories=categories    
            )
            store_objects_list.append(new_store)
        
        conn.close() 
        return store_objects_list
    
    ##Get last id from store
    def get_last_created_store_id(self):
        conn = self._get_connection()
        cursor = conn.cursor()
        
        cursor.execute("SELECT last_insert_rowid()")
        last_id = cursor.fetchone()[0]
        
        conn.close()
        return last_id
       
    
    ##Get store by email
    def get_store_by_email(self, email):
        conn = self._get_connection()
        query = "SELECT * FROM Stores WHERE email = ?"
        store_data = conn.execute(query, (email,)).fetchone()
        conn.close()
        
        if store_data:
            store_dict = dict(store_data)
            
            try:
                category_id = json.loads(store_dict['categories']) if store_dict['categories'] else []
            except:
                category_id = []
                
            return Store(
                store_id=store_dict['id'],
                store_name=store_dict['store_name'],
                email=store_dict['email'],
                password=store_dict['password'],
                address=store_dict['address'],
                phone=store_dict['phone'],
                logo=store_dict['logo'],
                categories=category_id
            )
        else:
            return None
        
    ##Get store by id
    def get_store_by_id(self, store_id):
        conn = self._get_connection()
        query = "SELECT * FROM Stores WHERE id = ?"
        store_data = conn.execute(query, (store_id,)).fetchone()
        conn.close()
        
        if store_data:
            store_dict = dict(store_data)
            return Store(
                store_id=store_dict['id'],
                store_name=store_dict['store_name'],
                email=store_dict['email'],
                password=store_dict['password'],
                address=store_dict['address'],
                phone=store_dict['phone'],
                logo=store_dict['logo'],
                categories=self._from_json(store_dict['categories'])
            )
        return None
        
    def get_store_by_name(self, store_name):
        conn = self._get_connection()
        query = "SELECT * FROM Stores WHERE store_name = ?"
        store = conn.execute(query, (store_name,)).fetchone()
        conn.close()
        return store if store else None
    
    def get_store_name_by_ID(self, store_id):
        conn = self._get_connection()
        query = "SELECT store_name FROM Stores WHERE id = ?"
        store = conn.execute(query, (store_id,)).fetchone()
        conn.close()
        return store['store_name'] if store else None

    def getID(self, store_name):
        store = self.get_store_by_name(store_name)
        return store['id'] if store else None


    #UPDATE METHODS
    def update_name(self,storeID,newStoreName):
        connection = sqlite3.connect(self.DB_PATH)
        cursor = connection.cursor()
                    
        query = "UPDATE Stores SET store_name = ? WHERE id = ?"
        cursor.execute(query, (newStoreName, storeID))
                    
        connection.commit()
        connection.close()

    def update_email(self, store_id, new_email):
        connection = sqlite3.connect(self.DB_PATH)
        cursor = connection.cursor()
        
        existing_store = cursor.execute("SELECT id FROM Stores WHERE email = ? AND id != ?", (new_email, store_id)).fetchone()
        
        if existing_store:
            print("Error: Stores with this email already exists!")
            connection.close()
            return False
        
        cursor.execute("UPDATE Stores SET email = ? WHERE id = ?", (new_email, store_id))
        connection.commit()
        connection.close()
        return True
    

    def update_password(self, store_id, new_password):
        connection = sqlite3.connect(self.DB_PATH)
        cursor = connection.cursor()

        query = "UPDATE Stores SET password = ? WHERE id = ?"
        cursor.execute(query, (new_password, store_id))

        connection.commit()
        connection.close()

    def update_phone(self, store_id, new_phone):
        connection = sqlite3.connect(self.DB_PATH)
        cursor = connection.cursor()
        
        query = "UPDATE Stores SET phone = ? WHERE id = ?"
        cursor.execute(query, (new_phone, store_id))
        
        connection.commit()
        connection.close()

    def update_address(self, store_id, new_address):
        connection = sqlite3.connect(self.DB_PATH)
        cursor = connection.cursor()
        
        query = "UPDATE Stores SET address = ? WHERE id = ?"
        cursor.execute(query, (new_address, store_id))
        
        connection.commit()
        connection.close()
    
    def update_logo(self, store_id, logo_path):
        connection = sqlite3.connect(self.DB_PATH)
        
        if isinstance(logo_path, bytes):
            logo_data = logo_path
        else:
            
            try:
                with open(logo_path, 'rb') as f:
                    logo_data = f.read()
            except Exception as e:
                print(f"Pic read error: {e}")
                connection.close()
                return False

        connection.execute("UPDATE Stores SET logo = ? WHERE id = ?", (logo_data, store_id))
        connection.commit()
        connection.close()
        return True

    def update_store_categories(self, store_id, category_id):
        connection = sqlite3.connect(self.DB_PATH)
        cat_json = json.dumps(category_id)
        connection.execute("UPDATE Stores SET categories = ? WHERE id = ?", (cat_json, store_id))
        connection.commit()
        connection.close()

    def delete_store(self, store_id):
        connection = sqlite3.connect(self.DB_PATH)
        cursor = connection.cursor()
        
        cursor.execute("UPDATE Products SET quantity = 0 WHERE store_id = ?", (store_id,))
        
        cursor.execute("DELETE FROM Stores WHERE id = ?", (store_id,))
        
        connection.commit()
        connection.close()