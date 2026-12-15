import customtkinter as ctk
import io
import os
import sys
import textwrap
from PIL import Image, ImageTk

current_dir = os.path.dirname(os.path.abspath(__file__))
root_dir = os.path.dirname(current_dir)

from backend.gui_backend import funcitons as fn
from backend.models import Customer
from database.databaseManagers.category_DatabaseManager import categoryDatabaseManager
from database.databaseManagers.product_DatabaseManager import productDatabaseManager
from database.databaseManagers.customer_DatabaseManager import customerDatabaseManager

if root_dir not in sys.path:
    sys.path.insert(0, root_dir)

class CustomerHomeScreen(ctk.CTkFrame):
    selected_index = 0
    cached_user_id = None
    cached_home_data = []

    def __init__(self, parent, controller, **kwargs):
        super().__init__(parent, fg_color="#334155", **kwargs)
        self.controller = controller
        self.pack_propagate(False)
        
        self.top_bar = ctk.CTkFrame(self, fg_color="#828383", width=1280, height=40, corner_radius=0)
        self.top_bar.place(x=0, y=0)
        self.top_bar.lift()

       
        db_category = categoryDatabaseManager() 
        category_list = db_category.get_all_categories_as_objects()
        category_names = ["General"] + [cat.name for cat in category_list]

        self.combobox_category = ctk.CTkComboBox(self.top_bar, values=category_names, width=180, 
                                                state="readonly", command=self.update_index)
        self.combobox_category.place(x=240, y=4)
        self.combobox_category.set(category_names[self.selected_index])

        self.search_var = ctk.StringVar()
        self.search_entry = ctk.CTkEntry(self.top_bar, textvariable=self.search_var, 
                                         placeholder_text="Search...", width=300, height=32)
        self.search_entry.place(x=440, y=4)

        self.search_btn = ctk.CTkButton(self.top_bar, text="🔍", width=40, height=32, fg_color="#334155",
                                       command=self.search_and_go)
        self.search_btn.place(x=750, y=4)

        self.cart_btn = ctk.CTkButton(self, text="🛒 Cart", fg_color="#d35400",font=("Segoe UI", 16,"bold"), hover_color="#d97706",
                                     bg_color="#828383",width=100, height=32, command=self.go_to_cart)
        self.cart_btn.place(x=1160, y=4)

       
        self.history_btn = ctk.CTkButton(self, text="📦 Purchase History", font=("Segoe UI", 16), width=120, height=30, corner_radius=20,
                                        bg_color="#828383",fg_color="#6366f1", command=self.open_sale_history)
        self.history_btn.place(x=960, y=5)

       
        self.info_btn = ctk.CTkButton(self, text="⚙️ Settings",font=("Segoe UI", 16), width=110, height=30, corner_radius=20,
                                     bg_color="#334155", fg_color="#64748b", command=self.open_customer_update)
        self.info_btn.place(x=1150, y=590)

        self.logout_btn = ctk.CTkButton(self, text="Logout",font=("Segoe UI", 16,"bold"), width=110, height=32, fg_color="#ef4444",
                                       hover_color="#dc2626",
                                       command=lambda: controller.show_frame("LoginScreen"))
        self.logout_btn.place(x=1150, y=640)

       
        self.main_content = ctk.CTkFrame(self, fg_color="#f0f0f0", width=960, height=680, corner_radius=0)
        self.main_content.place(x=160, y=40)
        self.main_content.pack_propagate(False)

        self.load_and_draw_content()

    
    def search_and_go(self):
        keyword = self.search_var.get()
        
        target_frame = self.controller.show_frame("CustomerCategoryScreen")
        
        
        if keyword:
            target_frame.search_var.set(keyword)
        else:
            target_frame.search_var.set("")
            
        target_frame.perform_search()

   
    def load_and_draw_content(self, force_refresh=False):
        for widget in self.main_content.winfo_children():
            widget.destroy()

       
        if force_refresh or str(CustomerHomeScreen.cached_user_id) != str(Customer.active_user_id):
            print(f"\n[SYSTEM] DB Refresh... (User: {Customer.active_user_id})")
            CustomerHomeScreen.cached_user_id = Customer.active_user_id
            CustomerHomeScreen.cached_home_data = [] 
            
            categories = fn.get_top_three_categories(CustomerHomeScreen.cached_user_id)
            db_product = productDatabaseManager()
            
            for cat_name in categories:
                product_id_list = fn.get_top_selling_products_by_categories(cat_name)
                product_objs = []
                if product_id_list:
                    for p_id in product_id_list:
                        product = db_product.get_product_by_id(p_id)
                        if product: product_objs.append(product)
                
                CustomerHomeScreen.cached_home_data.append((cat_name, product_objs))
                
       
        for cat_name, product_objs in CustomerHomeScreen.cached_home_data:
            self.create_category_section(self.main_content, cat_name, product_objs)

    def create_category_section(self, parent, category_name, product_objs):
        section_frame = ctk.CTkFrame(parent, fg_color="#f0f0f0", height=226, corner_radius=0)
        section_frame.pack(fill="x", pady=0)
        section_frame.pack_propagate(False) 
        
        ctk.CTkLabel(section_frame, text=category_name, font=("Arial", 16, "bold"), 
                     text_color="#333").pack(anchor="w", padx=10, pady=(5, 0))

       
        scrollable_row = ctk.CTkScrollableFrame(section_frame, fg_color="white", 
                                                orientation="horizontal", height=160)
        scrollable_row.pack(fill="both", expand=True, padx=10, pady=5)
        
        if not product_objs:
            ctk.CTkLabel(scrollable_row, text="No popular products yet.", text_color="gray").pack(padx=20, pady=40)
        else:
            for product in product_objs: 
                self.create_item_card(scrollable_row, product.name, product)

    def create_item_card(self, parent, name, product):
        card = ctk.CTkFrame(parent, width=250, height=140, fg_color="#ffffff", 
                            border_color="#dddddd", border_width=1, corner_radius=4)
        card.pack(side="left", padx=10, pady=5)
        card.pack_propagate(False)

      
        try:
            image_stream = io.BytesIO(product.image)
            pil_img = Image.open(image_stream)
            img_photo = ctk.CTkImage(light_image=pil_img, size=(90, 90))
            img_label = ctk.CTkLabel(card, image=img_photo, text="", width=90, height=90)
        except:
            img_label = ctk.CTkLabel(card, text="No Image", width=90, height=90, font=("Arial", 10))
        
        img_label.pack(side="left", padx=10, pady=10)
        
        info_frame = ctk.CTkFrame(card, fg_color="transparent")
        info_frame.pack(side="left", fill="both", expand=True, padx=5, pady=10)

       
        name_label = ctk.CTkLabel(info_frame, text=name, font=("Arial", 12, "bold"), 
                                  text_color="black", wraplength=130, justify="left")
        name_label.pack(anchor="nw")

       
        words = product.description.split()
        short_desc = " ".join(words[:5]) + "..."
        cat_label = ctk.CTkLabel(info_frame, text=short_desc, font=("Arial", 10), 
                                 text_color="gray", wraplength=130, justify="left")
        cat_label.pack(anchor="nw")

        rating_label = ctk.CTkLabel(info_frame, text=f"{product.rating} ⭐", 
                                    font=("Arial", 10, "bold"), text_color="#d3df00")
        rating_label.pack(anchor="sw", side="top", pady=(5,0))
        
        price_label = ctk.CTkLabel(info_frame, text=f"{product.price} ₺", 
                                   font=("Arial", 14, "bold"), text_color="#e67e22")
        price_label.pack(anchor="sw", side="bottom")

        elements = [card, img_label, info_frame, name_label, cat_label, rating_label, price_label]
        for el in elements:
            el.configure(cursor="hand2") 
            el.bind("<Button-1>", lambda e, p=product: self.go_to_product(p))

    def go_to_product(self, product):
        target_frame = self.controller.show_frame("CustomerProductScreen")
        target_frame.load_product_details(product, source_page="CustomerHomeScreen")
    
    def update_index(self, value):
        all_vals = self.combobox_category.cget("values")
        CustomerHomeScreen.selected_index = all_vals.index(value)
        self.focus()

    def open_customer_update(self):
        target_frame = self.controller.show_frame("CustomerRegisterScreen")
        db_customer = customerDatabaseManager()
        active_user = db_customer.get_customer_by_id(Customer.active_user_id)
        
        user_data_dict = {
            "first_name": active_user.first_name,
            "last_name": active_user.last_name,
            "email": active_user.email,
            "password": active_user.password,
            "gender": active_user.gender,
            "age": active_user.age,
            "address": active_user.address,
            "phone": active_user.phone
        }
        target_frame.set_mode(1, user_data_dict, source_page="CustomerHomeScreen")

    def refresh_content(self):
        self.load_and_draw_content(force_refresh=False)
        
    def go_to_cart(self):
        cart_frame = self.controller.show_frame("CustomerCartScreen")
        cart_frame.load_cart_data(source_page="CustomerHomeScreen")

    def open_sale_history(self):
        history_frame = self.controller.show_frame("CustomerSaleHistoryScreen")
        history_frame.load_history_data()