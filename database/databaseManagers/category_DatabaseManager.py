import os
import sqlite3
from backend.models import Category

class categoryDatabaseManager:
    current_dir = os.path.dirname(os.path.abspath(__file__))
    project_root = os.path.dirname(os.path.dirname(current_dir))
    DB_PATH = os.path.join(project_root, 'ecommerce_project.db')
    
    def _get_connection(self):
        conn = sqlite3.connect(self.DB_PATH)
        conn.row_factory = sqlite3.Row
        return conn
    
    def create_category(self, name, description):
        connection = self._get_connection()
        cursor = connection.cursor()
        try:
            cursor.execute("SELECT id FROM Categories WHERE category_name = ?", (name,))
            if cursor.fetchone():
                return False

            cursor.execute("INSERT INTO Categories (category_name, category_description) VALUES (?, ?)", (name, description))
            connection.commit()
            return True
        except Exception:
            return False
        finally:
            connection.close()
        
    def delete_category_byId(self, category_id):
        try:
            connection = self._get_connection()
            connection.execute("DELETE FROM Categories WHERE id = ?", (category_id,))
            connection.commit()
            return True
        except Exception:
            return False
        finally:
            connection.close()

    def get_all_categories_as_objects(self):
        conn = self._get_connection()
        rows = conn.execute("SELECT * FROM Categories").fetchall()
        category_objects_list = [Category(category_id=r['id'], category_name=r['category_name'], description=r['category_description']) for r in rows]
        conn.close()
        return category_objects_list

    def get_last_created_category_id(self):
        conn = self._get_connection()
        result = conn.execute("SELECT MAX(id) FROM Categories").fetchone()
        last_id = result[0] if result[0] is not None else 0
        conn.close()
        return last_id
    
    def get_category_by_id(self, category_id):
        conn = self._get_connection()
        data = conn.execute("SELECT * FROM Categories WHERE id = ?", (category_id,)).fetchone()
        conn.close()
        return Category(category_id=data['id'], category_name=data['category_name'], description=data['category_description']) if data else None

    def get_category_id_by_name(self, category_name):
        conn = self._get_connection()
        result = conn.execute("SELECT id FROM Categories WHERE category_name = ?", (category_name,)).fetchone()
        conn.close()
        return result['id'] if result else None

    def get_categories_by_ids_list(self, ids_list):
        if not ids_list: return []
        conn = self._get_connection()
        placeholders = ', '.join('?' for _ in ids_list)
        rows = conn.execute(f"SELECT * FROM Categories WHERE id IN ({placeholders})", tuple(ids_list)).fetchall()
        conn.close()
        return [Category(category_id=r['id'], category_name=r['category_name'], description=r['category_description']) for r in rows]

    def get_category_ids_by_names_list(self, names_list):
            if not names_list: return []
            conn = self._get_connection()
            placeholders = ', '.join('?' for _ in names_list)
            rows = conn.execute(f"SELECT id FROM Categories WHERE category_name IN ({placeholders})", tuple(names_list)).fetchall()
            conn.close()
            return [r['id'] for r in rows]