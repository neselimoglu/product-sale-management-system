import io
import customtkinter as ctk
import tkinter as tk
from tkinter import ttk
from PIL import Image, ImageTk

from database.databaseManagers.product_DatabaseManager import productDatabaseManager
from database.databaseManagers.category_DatabaseManager import categoryDatabaseManager
from database.databaseManagers.store_DatabaseManager import storeDatabaseManager
from backend.models import Store 

class StoreHomeScreen(ctk.CTkFrame):
    def __init__(self, parent, controller, **kwargs):
        super().__init__(parent, fg_color="#334155", **kwargs)
        self.controller = controller

        self.top_bar = ctk.CTkFrame(self, fg_color="#828383", width=1280, height=40, corner_radius=0)
        self.top_bar.place(x=0, y=0)

        self.info_btn = ctk.CTkButton(self, text="⚙️ Settings",font=("Segoe UI", 16), width=110, height=30, corner_radius=20,
                                     bg_color="#334155", fg_color="#64748b", command=self.open_store_update)
        self.info_btn.place(x=1150, y=590)

        self.logout_btn = ctk.CTkButton(self, text="Logout",font=("Segoe UI", 16,"bold"), width=110, height=32, fg_color="#ef4444",
                                       hover_color="#dc2626",
                                       command=lambda: controller.show_frame("LoginScreen"))
        self.logout_btn.place(x=1150, y=640)

        self.products_frame = ctk.CTkFrame(self, fg_color="white", corner_radius=0, width=960, height=680)
        self.products_frame.place(x=160, y=40, relwidth=0.75 ,relheight=0.95)

        self.categories = ["All"]
        self.category_combo = ctk.CTkComboBox(self, values=self.categories, command=self.filter_products_ctk,
                                             width=200, height=30, corner_radius=0)
        self.category_combo.set("All")
        self.category_combo.place(x=360, y=5)
        
        self.add_btn = ctk.CTkButton(self, text="+ Add", font=("Segoe UI", 16, "bold"),
                                     fg_color="#10B981", hover_color="#059669",
                                    text_color="#F8FAFC",corner_radius=10,bg_color="#828383",cursor="hand2",
                                    width=80, height=30, command=self.open_add_product)
        self.add_btn.place(x=1040, y=5)

        self.graph_btn = ctk.CTkButton(self, text="📊 Graph", fg_color="#3B82F6", hover_color="#2563EB",
                                      text_color="#F8FAFC",corner_radius=10,bg_color="#828383",cursor="hand2", font=("Segoe UI", 16, "bold"),
                                      width=120, height=30, command=self.go_to_graphs)
        self.graph_btn.place(x=1140, y=5)

        self.create_product_table() 

    def create_product_table(self):
        style = ttk.Style()
        style.theme_use("default")
        style.configure("Treeview", 
                         font=("Calibri", 14), 
                         rowheight=60,
                         background="white",
                         fieldbackground="white")
        style.configure("Treeview.Heading", 
                         font=("Calibri", 16, "bold"))
        style.map("Treeview", background=[('selected', '#3b82f6')])

        columns = ("id", "name", "category", "price", "quantity")
        self.tree = ttk.Treeview(self.products_frame, columns=columns, show="tree headings")

        self.tree.heading("#0", text="Image")
        self.tree.column("#0", width=100, anchor="center", stretch=False)

        self.tree.heading("id", text="ID")
        self.tree.column("id", width=60, anchor="center", stretch=False)

        self.tree.heading("name", text="Product Name")
        self.tree.column("name", width=320, anchor="w", stretch=True)

        self.tree.heading("category", text="Category")
        self.tree.column("category", width=180, anchor="w", stretch=False)
        
        self.tree.heading("price", text="Price")
        self.tree.column("price", width=140, anchor="center", stretch=False)
        
        self.tree.heading("quantity", text="Quantity")
        self.tree.column("quantity", width=140, anchor="center", stretch=False)

        scrollbar = ttk.Scrollbar(self.products_frame, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscroll=scrollbar.set)
        
        self.tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        self.product_images = [] 
        self.load_table_data("All")
        self.tree.bind("<Double-1>", self.on_item_selected)

    def load_table_data(self, filter_val):
        for item in self.tree.get_children():
            self.tree.delete(item)
        self.product_images.clear()
        
        db_product = productDatabaseManager()
        db_category = categoryDatabaseManager()
        db_store = storeDatabaseManager()
        
        store_id = Store.active_user_id
        current_store = db_store.get_store_by_id(store_id)
        
        store_category_names = ["All"]
        if current_store and current_store.categories:
            for cat_val in current_store.categories:
                if str(cat_val).isdigit():
                    cat_obj = db_category.get_category_by_id(int(cat_val))
                    if cat_obj:
                        c_name = getattr(cat_obj, 'category_name', getattr(cat_obj, 'name', str(cat_val)))
                        store_category_names.append(c_name)
                else:
                    store_category_names.append(str(cat_val))
                    
        self.category_combo.configure(values=store_category_names)
        
        all_products = db_product.get_all_products_as_objects()
        store_products = [p for p in all_products if p.store_id == store_id]
        
        for p in store_products:
            cat_names = []
            if isinstance(p.category_id, list):
                for c in p.category_id:
                    if str(c).isdigit(): 
                        c_obj = db_category.get_category_by_id(int(c))
                        if c_obj: 
                            name_to_use = getattr(c_obj, 'category_name', getattr(c_obj, 'name', str(c)))
                            cat_names.append(name_to_use)
                    else: 
                        cat_names.append(str(c))
            else:
                cat_names.append("Unknown")

            display_category_name = ", ".join(cat_names) if cat_names else "Unknown"
            
            if filter_val.lower() == "all" or filter_val.lower() in [c.lower() for c in cat_names]:
                photo = None
                try:
                    if p.image: 
                        image_stream = io.BytesIO(p.image)
                        img = Image.open(image_stream).resize((40, 40), Image.Resampling.LANCZOS)
                        photo = ImageTk.PhotoImage(img)
                        self.product_images.append(photo) 
                except Exception as e:
                    print(f"ID {p.id} için resim yüklenemedi: {e}")
                
                price_str = f"{p.price} ₺"
                
                if photo:
                    self.tree.insert("", "end", values=(p.id, p.name, display_category_name, price_str, p.quantity), image=photo)
                else:
                    self.tree.insert("", "end", values=(p.id, p.name, display_category_name, price_str, p.quantity))

    def filter_products_ctk(self, chosen_value):
        self.load_table_data(chosen_value)
    
    def on_item_selected(self, event):
        selected_items = self.tree.selection()
        if not selected_items:
            return
            
        item_id = selected_items[0]
        product_values = self.tree.item(item_id, "values")
        selected_product_id = int(product_values[0])
        
        db_product = productDatabaseManager()
        product_obj = db_product.get_product_by_id(selected_product_id)
        
        if not product_obj:
            return

        db_category = categoryDatabaseManager()
        cat_names = []
        if isinstance(product_obj.category_id, list):
            for c in product_obj.category_id:
                if str(c).isdigit():
                    c_obj = db_category.get_category_by_id(int(c))
                    if c_obj:
                        name_to_use = getattr(c_obj, 'category_name', getattr(c_obj, 'name', str(c)))
                        cat_names.append(name_to_use)
                else:
                    cat_names.append(str(c))
        else:
            cat_names.append("Unknown")

        product_data = {
            'id': product_obj.id,
            'name': product_obj.name,
            'price': product_obj.price,
            'quantity': product_obj.quantity,
            'rating': getattr(product_obj, 'rating', 0.0), 
            'description': product_obj.description,
            'categories': cat_names, 
            'image': product_obj.image,
            'coupon_code': getattr(product_obj, 'coupon_code', ""), 
            'discount_rate': getattr(product_obj, 'discount_rate', 0.0) 
        }

        product_screen = self.controller.show_frame("StoreProductScreen")
        product_screen.load_product_details(product_data)

    def open_add_product(self):
        add_screen = self.controller.show_frame("StoreAddProductScreen")
        add_screen.set_mode("add")

    def open_store_update(self):
        db_store = storeDatabaseManager()
        current_store_id = Store.active_user_id
        
        if current_store_id:
            current_store = db_store.get_store_by_id(current_store_id)
            if current_store:
                store_data = {
                    'name': current_store.name, 
                    'email': current_store.email,
                    'password': current_store.password,
                    'address': current_store.address,
                    'phone': current_store.phone,
                    'categories': current_store.categories,
                    'image': current_store.logo  
                }
                register_frame = self.controller.show_frame("StoreRegisterScreen")
                register_frame.set_mode(1, user_data=store_data, source_page="StoreHomeScreen")

    def go_to_graphs(self):
        graph_screen = self.controller.show_frame("StoreInfoGraphScreen")
        graph_screen.set_context(previous_page="StoreHomeScreen", original_user_id=None)