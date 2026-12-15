import os
import sys

current_dir = os.path.dirname(os.path.abspath(__file__))
backend_dir = os.path.dirname(current_dir)
root_dir = os.path.dirname(backend_dir)
if root_dir not in sys.path:
    sys.path.insert(0, root_dir)

import database.databaseManagers.product_DatabaseManager as db_product
from database.databaseManagers.product_DatabaseManager import productDatabaseManager


##Databese to python list
def get_all_prodcuts_to_list():
    manager = db_product.productDatabaseManager()
    product_list = manager.get_all_product_as_objects()
    return product_list

##Create new product
def add_new_product(category_id, store_id, product_name, product_description, price, rating, image_path, quantity, coupon_code, discount_rate):
    manager = productDatabaseManager()
    
    all_products = manager.get_all_products_as_objects()
    for p in all_products:
        if p.name == product_name and p.store_id == store_id:
            return False, "Bu isimde bir ürün zaten mevcut."

    success, message = manager.add_product(
        category_id=category_id,
        store_id=store_id,
        product_name=product_name,
        product_description=product_description,
        price=price,
        rating=rating,
        image_path=image_path,
        quantity=quantity,
        coupon_code=coupon_code,
        discount_rate=discount_rate
    )
    
    return success, message 


def update_product(product_id, product_name, price, rating, image_path, quantity):
    manager = db_product.productDatabaseManager()
    
    product = manager.get_product_by_id(product_id)

    if product.product_name != product_name:
        manager.update_product_name(product_id, product_name)
        product.product_name = product_name

    if product.price != price:
        manager.update_price(product_id, price)
        product.price = price

    if product.rating != rating:
        manager.update_rating(product_id, rating)
        product.rating = rating

    if image_path:
        manager.update_image(product_id, image_path)
       
    if product.quantity != quantity:
        manager.update_quantity(product_id, quantity)
        product.quantity = quantity

    return product