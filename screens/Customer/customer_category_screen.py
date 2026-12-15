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
from screens.Customer.customer_home_screen import CustomerHomeScreen
from database.databaseManagers.customer_DatabaseManager import customerDatabaseManager

if root_dir not in sys.path:
    sys.path.insert(0, root_dir)

class CustomerCategoryScreen(ctk.CTkFrame):
    def __init__(self, parent, controller, **kwargs):
        super().__init__(parent, fg_color="#334155", **kwargs)
        self.controller = controller

        self.top_bar = ctk.CTkFrame(self, fg_color="#828383", width=1280, height=40, corner_radius=0)
        self.top_bar.place(x=0, y=0)
        self.top_bar.lift()

        self.cart_btn = ctk.CTkButton(self, text="🛒 Cart", fg_color="#d35400",font=("Segoe UI", 16,"bold"), hover_color="#d97706",
                                     bg_color="#828383",width=100, height=32, command=self.go_to_cart)
        self.cart_btn.place(x=1160, y=4)
        
        self.back_btn = ctk.CTkButton(self, 
                               text="\uE72B",
                               font=("Segoe MDL2 Assets", 15),
                               width=30, height=30,
                               fg_color="transparent",
                               text_color="#FFFFFF",
                               hover_color="#CBD5E1",
                               bg_color="#828383",
                               corner_radius=18,
                               command=lambda: self.controller.show_frame("CustomerHomeScreen"))
        self.back_btn.place(x=5, y=5)

        
        db_category = categoryDatabaseManager() 
        category_list = db_category.get_all_categories_as_objects()
        category_names = ["General"] + [cat.name for cat in category_list]
        
        
        self.combobox_category = ctk.CTkComboBox(self.top_bar, values=category_names, 
                                                width=180, height=32, state="readonly",
                                                command=self.refresh_page)
        self.combobox_category.place(x=240, y=4)
        self.combobox_category.set(category_names[CustomerHomeScreen.selected_index])
        
        
        self.search_var = ctk.StringVar()
        self.search_entry = ctk.CTkEntry(self.top_bar, textvariable=self.search_var, 
                                         placeholder_text="Search...",
                                         width=300, height=32, font=("Arial", 14))
        self.search_entry.place(x=440, y=4)

        
        self.search_btn = ctk.CTkButton(self.top_bar, text="🔍", width=40, height=32, fg_color="#334155",
                                       command=self.perform_search)
        self.search_btn.place(x=750, y=4)

       
        self.info_btn = ctk.CTkButton(self, text="⚙️ Settings",font=("Segoe UI", 16), width=110, height=30, corner_radius=20,
                                     bg_color="#334155", fg_color="#64748b", command=self.open_customer_update)
        self.info_btn.place(x=1150, y=590)

        self.logout_btn = ctk.CTkButton(self, text="Logout",font=("Segoe UI", 16,"bold"), width=110, height=32, fg_color="#ef4444",
                                       hover_color="#dc2626",
                                       command=lambda: controller.show_frame("LoginScreen"))
        self.logout_btn.place(x=1150, y=640)

       
        self.main_scroll = ctk.CTkScrollableFrame(self, fg_color="#f0f0f0", width=940, height=670, corner_radius=0)
        self.main_scroll.place(x=160, y=40)
        
        for i in range(4):
            self.main_scroll.grid_columnconfigure(i, weight=1)

        self.setup_product_grid()

    
    def perform_search(self):
        keyword = self.search_var.get()
        self.setup_product_grid(search_keyword=keyword)

    def refresh_page(self, choice=None):
        
        self.search_var.set("") 
        self.setup_product_grid()
        self.focus()

    def setup_product_grid(self, search_keyword=""):
        
        for widget in self.main_scroll.winfo_children():
            widget.destroy()

        selected_cat_name = self.combobox_category.get()
        db_category = categoryDatabaseManager()
        
        
        all_cats = db_category.get_all_categories_as_objects()
        cat_id = 0
        cat_display_name = "All Products"
        
        for c in all_cats:
            if c.name == selected_cat_name:
                cat_id = c.id
                cat_display_name = c.name
                break

        
        title = cat_display_name
        if search_keyword:
            title += f" - Results for '{search_keyword}'"

        title_label = ctk.CTkLabel(self.main_scroll, text=title, font=("Arial", 20, "bold"), text_color="#333")
        title_label.grid(row=0, column=0, columnspan=4, sticky="w", padx=20, pady=15)

        
        db_product = productDatabaseManager()
        product_list = db_product.get_products_by_category_id(cat_id)

        
        if search_keyword:
            keyword = search_keyword.lower()
            filtered_list = []
            for p in product_list:
                name_match = p.name and (keyword in p.name.lower())
                desc_match = p.description and (keyword in p.description.lower())
                if name_match or desc_match:
                    filtered_list.append(p)
            product_list = filtered_list
            
            if not product_list:
                ctk.CTkLabel(self.main_scroll, text="No products found matching your criteria.", 
                            font=("Arial", 14)).grid(row=1, column=0, columnspan=4, pady=50)
                return

        
        for i, product in enumerate(product_list):
            row = (i // 4) + 1  
            col = i % 4         
            self.add_item_card(self.main_scroll, product, row, col)

    def add_item_card(self, parent, product, r, c):
        
        card = ctk.CTkFrame(parent, width=210, height=260, fg_color="#ffffff", 
                            border_color="#dddddd", border_width=1, corner_radius=8)
        card.grid(row=r, column=c, padx=12, pady=12)
        card.pack_propagate(False)

        
        try:
            image_stream = io.BytesIO(product.image)
            pil_img = Image.open(image_stream)
            ctk_img = ctk.CTkImage(light_image=pil_img, dark_image=pil_img, size=(160, 120))
            img_label = ctk.CTkLabel(card, image=ctk_img, text="", width=180, height=120, fg_color="#eeeeee", corner_radius=5)
            img_label.pack(pady=10, padx=10)
        except:
            img_label = ctk.CTkLabel(card, text="No Image", width=180, height=120, fg_color="#eeeeee", corner_radius=5)
            img_label.pack(pady=10, padx=10)

        
        name_label = ctk.CTkLabel(card, text=product.name, font=("Arial", 13, "bold"), 
                                  text_color="black", wraplength=180)
        name_label.pack(pady=2)

        rating_label = ctk.CTkLabel(card, text=f"{product.rating} ⭐", font=("Arial", 11, "bold"), text_color="#d3df00")
        rating_label.pack()

        price_label = ctk.CTkLabel(card, text=f"{product.price} ₺", font=("Arial", 15, "bold"), text_color="#e67e22")
        price_label.pack(pady=5)

        
        elements = [card, img_label, name_label, rating_label, price_label]
        for el in elements:
            el.configure(cursor="hand2")
            el.bind("<Button-1>", lambda e, p=product: self.go_to_product(p))

    def go_to_product(self, product):
        target_frame = self.controller.show_frame("CustomerProductScreen")
        target_frame.load_product_details(product, source_page="CustomerCategoryScreen")
        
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
        target_frame.set_mode(1, user_data_dict, source_page="CustomerCategoryScreen")
    
    def go_to_cart(self):
        cart_frame = self.controller.show_frame("CustomerCartScreen")
        cart_frame.load_cart_data(source_page="CustomerCategoryScreen")
        
    