
class User:
    active_user_id = -1
    
    def __init__(self, email, password, address=None, phone=None, user_id=None):
        self.id = user_id
        self.email = email
        self.password = password
        self.address = address
        self.phone = phone
    

class Customer(User):

    def __init__(self, first_name, last_name, email, password, gender, age, address, phone, is_admin=False, customer_id=None, cart=None, order_history=None):
        super().__init__(email, password, address, phone, user_id=customer_id)
        
       
        self.first_name = first_name
        self.last_name = last_name
        self.gender = gender
        self.age = age
        self.is_admin = is_admin
        self.cart = cart if cart is not None else []
        self.order_history = order_history if order_history is not None else []
    


class Store(User):

    def __init__(self, store_name, email, password, address, phone, logo=None, categories=None, store_id=None):
        super().__init__(email, password, address, phone, user_id=store_id)
        
        self.name = store_name
        self.logo = logo
        self.categories = categories if categories is not None else []

class Admin(User):
    def __init__(self, name, email, password, admin_id=None):
        
        super().__init__(email=email, password=password, user_id=admin_id)
        
        self.name = name
    
class Category:
    def __init__(self, category_name, description, category_icon=None, category_id=None):
        self.id = category_id
        self.name = category_name
        self.description = description
        self.icon = category_icon  


class Sale:
    
    def __init__(self, customer_id, product_id, store_id, sale_price, quantity, sale_date=None, sale_id=None, order_id=None):
        self.id = sale_id
        self.order_id = order_id  
        self.customer_id = customer_id
        self.product_id = product_id
        self.store_id = store_id
        self.sale_price = sale_price
        self.quantity = quantity
        self.sale_date = sale_date


class Product:
    def __init__(self, category_id, store_id, product_name, product_description, price, rating=0, image=None, quantity=0, rated_users=None, coupon_code=None, discount_rate=0.0, product_id=None):
        self.id = product_id
        self.category_id = category_id
        self.store_id = store_id
        self.name = product_name
        self.description = product_description
        self.price = price
        self.rating = rating
        self.image = image
        self.quantity = quantity
        self.rated_users = rated_users if rated_users is not None else []
        self.coupon_code = coupon_code   
        self.discount_rate = discount_rate
