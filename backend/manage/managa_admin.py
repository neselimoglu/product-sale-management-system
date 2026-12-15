import os
import sys

current_dir = os.path.dirname(os.path.abspath(__file__))
backend_dir = os.path.dirname(current_dir)
root_dir = os.path.dirname(backend_dir)
if root_dir not in sys.path:
    sys.path.insert(0, root_dir)

import database.databaseManagers.admin_DatabaseManager as db_admin
from database.databaseManagers.admin_DatabaseManager import adminDatabaseManager
from backend.models import Admin

def get_all_admins_to_list():
    manager = db_admin.adminDatabaseManager()
    admin_list = manager.get_all_admins_as_objects()
    return admin_list

def create_new_admin(name, email, password):
    manager = db_admin.adminDatabaseManager()
    all_admins = get_all_admins_to_list()
    required_fields = [name, email, password]

    if all(required_fields):
        valid = True
        for admin in all_admins:
            print(admin.password, " ", admin.email)
            if admin.email == email:
                print("same")
                valid = False
                
        if valid:
            success = manager.create_admin(name, email, password)
            if success:
                last_id = manager.get_last_created_admin_id()
                new_admin = Admin(name=name, email=email, password=password, admin_id=last_id)
                return new_admin
            else:
                return False
        else:
            return False
    return None

def update_admin(admin_id, name, email, password):
    db = adminDatabaseManager()
    
    admin = db.get_admin_by_id(admin_id)

    if not admin:
        print("Admin bulunamadı!")
        return None

    if admin.name != name:
        db.update_name(admin_id, name)
        admin.name = name 

    if admin.email != email:
        success = db.update_email(admin_id, email)
        if success:
            admin.email = email
        

    if admin.password != password:
        db.update_password(admin_id, password)
        admin.password = password

    return admin