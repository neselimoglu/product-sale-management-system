import os
import sys

current_dir = os.path.dirname(os.path.abspath(__file__))
backend_dir = os.path.dirname(current_dir)
root_dir = os.path.dirname(backend_dir)
if root_dir not in sys.path:
    sys.path.insert(0, root_dir)


##Check entry for products
def validate_new_product(categories_list, product_name, product_description, price, image_path, quantity):
    message = []
    
    if not categories_list or len(categories_list) == 0:
        message.append("category_id")
        
    if not product_name or product_name.strip() == "":
        message.append("product_name")
        
    if not product_description or product_description.strip() == "":
        message.append("product_description")
        
    if price is None or price <= 0:
        message.append("price")
        
    if quantity is None or quantity < 0:
        message.append("quantity")
      
    if not image_path: 
        message.append("image_path")

    return message