import os
import sys

current_dir = os.path.dirname(os.path.abspath(__file__))
backend_dir = os.path.dirname(current_dir)
root_dir = os.path.dirname(backend_dir)
if root_dir not in sys.path:
    sys.path.insert(0, root_dir)

import database.databaseManagers.category_DatabaseManager as db_category
from backend.models import Category

##Databese to python list
def get_all_categories_to_list():
    manager = db_category.categoryDatabaseManager()
    category_list = manager.get_all_categories_as_objects()
    return category_list

## Create new category if every information is valid
def create_new_category(category_name, description):
    manager = db_category.categoryDatabaseManager()
    all_categories = get_all_categories_to_list()
    required_fields = [category_name, description]

    if all(required_fields):
        valid = True
        for cat in all_categories:
            if cat.name == category_name:
                valid = False
                break
        
        if valid:
            manager.create_category(category_name, description)
            last_id = manager.get_last_created_category_id()
      
            new_category = Category(
                category_name=category_name,
                description=description,
                category_id=last_id
            )
            return new_category
        else:
            print("Same category name exists")
    
    return None