import os
import sys
import json

current_dir = os.path.dirname(os.path.abspath(__file__))
backend_dir = os.path.dirname(current_dir)
root_dir = os.path.dirname(backend_dir)
if root_dir not in sys.path:
    sys.path.insert(0, root_dir)

import database.databaseManagers.customer_DatabaseManager as db_customer
from database.databaseManagers.customer_DatabaseManager import customerDatabaseManager
from backend.models import Customer

##Databese to python list
def get_all_customers_to_list():
    manager = db_customer.customerDatabaseManager()
    customer_list = manager.get_all_customers_as_objects()
    return customer_list

##Create new customer if every information is valid
def create_new_customer(first_name, last_name, email, password, gender, age, address, phone):
    manager = db_customer.customerDatabaseManager()
    all_customers = get_all_customers_to_list()
    required_fields = [first_name, last_name, email, password, gender, age, address, phone]

    if all(required_fields):
        valid = True
        for customer in all_customers:
            if customer.email == email:
                print("same")
                valid = False
        if valid:
            manager.create_customer(first_name, last_name, email, password, gender, age, address, phone)
            last_id = manager.get_last_created_customer_id()
            new_customer = Customer(first_name, last_name, email, password, gender, age, address, phone, customer_id = last_id, cart=None, order_history = None)
            return new_customer
        else:
            return False
    return None

def update_customer(customer_id, first_name, last_name, email, password, gender, age, address, phone):
    db = customerDatabaseManager()
    
    customer = db.get_customer_by_id(customer_id)

    if not customer:
        return None

    if customer.first_name != first_name:
        db.update_first_name(customer_id, first_name)
        customer.first_name = first_name 

    if customer.last_name != last_name:
        db.update_last_name(customer_id, last_name)
        customer.last_name = last_name

    if customer.password != password:
        db.update_password(customer_id, password)
        customer.password = password

    if customer.gender != gender:
        db.update_gender(customer_id, gender)
        customer.gender = gender

    if customer.age != age:
        db.update_age(customer_id, age)
        customer.age = age

    if customer.address != address:
        db.update_address(customer_id, address)
        customer.address = address

    if customer.phone != phone:
        db.update_phone(customer_id, phone)
        customer.phone = phone

    return customer

def add_product_to_customer_cart(customer, product_id):
    db_manager = db_customer.customerDatabaseManager()
    db_manager.add_customer_cart(customer.id, product_id)
    customer.cart = db_manager.get_customer_cart_as_dict(customer.id)
    
    
def decrease_product_from_customer_cart(customer, product_id):
    db_manager = db_customer.customerDatabaseManager()
    
    db_manager.remove_item_from_cart(customer.id, product_id)
    
    customer.cart = db_manager.get_customer_cart_as_dict(customer.id)
    
def delete_product_completely(customer, product_id):
    db_manager = db_customer.customerDatabaseManager()
    
    conn = db_manager._get_connection()
    row = conn.execute("SELECT cart FROM Customers WHERE id = ?", (customer.id,)).fetchone()
    conn.close()
    
    if row and row[0]:
        cart_list = json.loads(row[0])
        new_cart = []
        for i in range(0, len(cart_list), 2):
            if cart_list[i] != product_id:
                new_cart.append(cart_list[i])
                new_cart.append(cart_list[i+1])
        
        db_manager.update_customer_cart(customer.id, new_cart)
        
        customer.cart = db_manager.get_customer_cart_as_dict(customer.id)
        
        
