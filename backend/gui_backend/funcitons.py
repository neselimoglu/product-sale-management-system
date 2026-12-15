import os
import sys
import re

current_dir = os.path.dirname(os.path.abspath(__file__))
backend_dir = os.path.dirname(current_dir)
root_dir = os.path.dirname(backend_dir)
if root_dir not in sys.path:
    sys.path.insert(0, root_dir)
    
from backend.models import Customer, Store, Admin

from database.databaseManagers.admin_DatabaseManager import adminDatabaseManager

import database.database_functions as dbf 

from database.databaseManagers.category_DatabaseManager import categoryDatabaseManager
from database.databaseManagers.customer_DatabaseManager import customerDatabaseManager
from database.databaseManagers.store_DatabaseManager import storeDatabaseManager
from database.databaseManagers.product_DatabaseManager import productDatabaseManager
##Sign in for customers
def validate_registration_customer(first_name, last_name, email, password, gender, age, address, phone):
    message = []
    
    email_pattern = r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$"
    phone_pattern = r"^\+\d{10,15}$"    
    if first_name == "":
        message.append("first_name")
    if last_name == "": 
        message.append("last_name")
    
    if email == "" or not re.match(email_pattern, email):
        message.append("email")

    if password == "" or len(password) < 8:
        message.append("password")

    if gender == "":
        message.append("gender")

    if age == "":
        message.append("age")

    if address == "":
        message.append("address")

    if phone == "" or not re.match(phone_pattern, phone):
        message.append("phone")
        print("phone" , phone)
    
    return message

##Sign in for stores
def validate_registration_store(store_name, email, password, address, phone):
    message = []
    
    email_pattern = r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$"
    phone_pattern = r"^\+\d{10,15}$"    
    
    if store_name == "":
        message.append("store_name")
        
    if email == "" or not re.match(email_pattern, email):
        message.append("email")
        
    if password == "" or len(password) < 8:
        message.append("password")
        
    if address == "":
        message.append("address")
        
    if phone == "" or not re.match(phone_pattern, phone):
        message.append("phone")
        
    return message

##Login for store and customer
def login_validate_registration(email, password):
    
    if not email or not password:
        return False, None

    customer_manager = customerDatabaseManager() 
    customer = customer_manager.get_customer_by_email(email)
    
    if customer is not None and customer.password == password:
        Customer.active_user_id = customer.id
        return True, "CustomerHomeScreen"
   
    store_manager = storeDatabaseManager()
    store = store_manager.get_store_by_email(email=email)
    
    if store is not None and store.password == password:
        Store.active_user_id = store.id
        return True, "StoreHomeScreen" 

    admin_manager = adminDatabaseManager()
    admin = admin_manager.get_admin_by_email(email=email)
    
    if admin is not None and admin.password == password:
        Admin.active_user_id = admin.id
        return True, "AdminHomeScreen"
    
    return False, None
    
##Get top three for customer home screen
def get_top_three_categories(customer_id):
    data_dict = dbf.get_customer_category_stats(customer_id)
    
    sorted_items = sorted(data_dict.items(), key=lambda x: (-x[1], x[0]))
    result = [key for key, value in sorted_items[:3]]
    
    if len(result) < 3:
        db_category = categoryDatabaseManager()
        all_cats = db_category.get_all_categories_as_objects()
        
        db_backup_list = []
        for cat in all_cats:
            c_name = getattr(cat, 'category_name', getattr(cat, 'name', str(cat.id)))
            db_backup_list.append(c_name)
            
        needed = 3 - len(result)
        available_backups = [item for item in db_backup_list if item not in result]
        
        result.extend(available_backups[:needed])
            
    return result[:3]

def get_top_selling_products_by_categories(category_name):
    limit = 10
    cat_manager = categoryDatabaseManager()
    db_product = productDatabaseManager()
    
    
    all_categories = cat_manager.get_all_categories_as_objects()
    target_id = None
    for cat in all_categories:
        if cat.name == category_name:
            target_id = cat.id
            break
            
    data_dict = dbf.get_sales_stats_by_categories(None) 
    
    if not data_dict:
        all_p = db_product.get_products_by_category_id(target_id if target_id else 0)
        return [p.id for p in all_p[:limit]]

    filtered_data = {}

    for product_id, total_sold in data_dict.items():
        product = db_product.get_product_by_id(product_id)
        
        if product:
            product_cat_list = [str(c) for c in product.category_id]
            
            if target_id is not None and str(target_id) in product_cat_list:
                filtered_data[product_id] = total_sold
            elif category_name == "General":
                filtered_data[product_id] = total_sold

    sorted_items = sorted(filtered_data.items(), key=lambda x: (-x[1], x[0]))
    return [product_id for product_id, total_sold in sorted_items[:limit]]