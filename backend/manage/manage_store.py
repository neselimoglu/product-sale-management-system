import os
import sys

current_dir = os.path.dirname(os.path.abspath(__file__))
backend_dir = os.path.dirname(current_dir)
root_dir = os.path.dirname(backend_dir)
if root_dir not in sys.path:
    sys.path.insert(0, root_dir)

import database.databaseManagers.store_DatabaseManager as db_store
from backend.models import Store

##Databese to python list
def get_all_stores_to_list():
    manager = db_store.storeDatabaseManager()
    customer_list = manager.get_all_stores_as_objects()
    return customer_list

##Create new customer if every information is valid
def create_new_store(store_name, email, password, address, phone, logo_path, categories_list):
    manager = db_store.storeDatabaseManager()
    all_stores = manager.get_all_stores_as_objects()
    required_fields = [store_name, email, password, address, phone, logo_path, categories_list]

    if all(required_fields):
        valid = True
        for store in all_stores:
            if store.email == email:
                store = False
                break
        if valid:
            manager.create_store(store_name, email, password, address, phone, logo_path, categories_list)
            last_id = manager.get_last_created_store_id()
            new_store = Store( store_name, email, password, address, phone, logo=None, categories=None, store_id=last_id)
            return new_store
        else:
            print("Same email")
    return None

def update_store(store_id, store_name, email, password, address, phone, logo_path, categories_list):
    manager = db_store.storeDatabaseManager()
    
    
    store = manager.get_store_by_id(store_id)

    
    if store.name != store_name:
        manager.update_name(store_id, store_name)
        store.name = store_name

    if store.email != email:
        
        if manager.update_email(store_id, email):
            store.email = email

    if store.password != password:
        manager.update_password(store_id, password)
        store.password = password

    if store.address != address:
        manager.update_address(store_id, address)
        store.address = address

    if store.phone != phone:
        manager.update_phone(store_id, phone)
        store.phone = phone
        
    if logo_path:
        manager.update_logo(store_id, logo_path)

    if store.categories != categories_list:
        manager.update_store_categories(store_id, categories_list)
        store.categories = categories_list

    return store