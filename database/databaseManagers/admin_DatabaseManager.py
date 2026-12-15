import os
import sqlite3
from backend.models import Admin

class adminDatabaseManager:
    current_dir = os.path.dirname(os.path.abspath(__file__))
    project_root = os.path.dirname(os.path.dirname(current_dir))
    DB_PATH = os.path.join(project_root, 'ecommerce_project.db')

    def _get_connection(self):
        conn = sqlite3.connect(self.DB_PATH)
        conn.row_factory = sqlite3.Row
        return conn
    
    def create_admin(self, name, email, password):
        connection = self._get_connection()
        cursor = connection.cursor()
        try:
            cursor.execute("SELECT id FROM Admins WHERE email = ?", (email,))
            if cursor.fetchone():
                return False
                
            cursor.execute("SELECT id FROM Admins WHERE name = ?", (name,))
            if cursor.fetchone():
                return False

            cursor.execute("INSERT INTO Admins (name, email, password) VALUES (?, ?, ?)", (name, email, password))
            connection.commit()
            return True
        except Exception:
            return False
        finally:
            connection.close()

    def get_all_admins_as_objects(self):
        conn = self._get_connection()
        rows = conn.execute("SELECT * FROM Admins").fetchall()
        admin_objects_list = [Admin(admin_id=r['id'], name=r['name'], email=r['email'], password=r['password']) for r in rows]
        conn.close()
        return admin_objects_list
    
    def get_last_created_admin_id(self):
        conn = self._get_connection()
        result = conn.execute("SELECT MAX(id) FROM Admins").fetchone()
        last_id = result[0] if result[0] is not None else 0
        conn.close()
        return last_id
       
    def get_admin_by_email(self, email):
        conn = self._get_connection()
        data = conn.execute("SELECT * FROM Admins WHERE email = ?", (email,)).fetchone()
        conn.close()
        return Admin(admin_id=data['id'], name=data['name'], email=data['email'], password=data['password']) if data else None
        
    def get_admin_by_id(self, admin_id):
        conn = self._get_connection()
        data = conn.execute("SELECT * FROM Admins WHERE id = ?", (admin_id,)).fetchone()
        conn.close()
        return Admin(admin_id=data['id'], name=data['name'], email=data['email'], password=data['password']) if data else None

    def update_email(self, admin_id, new_email):
        connection = self._get_connection()
        cursor = connection.cursor()
        existing = cursor.execute("SELECT id FROM Admins WHERE email = ? AND id != ?", (new_email, admin_id)).fetchone()
        if existing:
            connection.close()
            return False
        cursor.execute("UPDATE Admins SET email = ? WHERE id = ?", (new_email, admin_id))
        connection.commit()
        connection.close()
        return True

    def update_password(self, admin_id, new_password):
        conn = self._get_connection()
        conn.execute("UPDATE Admins SET password = ? WHERE id = ?", (new_password, admin_id))
        conn.commit()
        conn.close()