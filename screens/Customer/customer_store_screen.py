import io
import customtkinter as ctk
import tkinter as tk
from PIL import Image, ImageTk

# Veritabanı yöneticileri
from database import database_functions as dbf
from database.databaseManagers.store_DatabaseManager import storeDatabaseManager
from database.databaseManagers.category_DatabaseManager import categoryDatabaseManager
from database.databaseManagers.product_DatabaseManager import productDatabaseManager

class CustomerStoreScreen(ctk.CTkFrame):
    def __init__(self, parent, controller, **kwargs):
        super().__init__(parent, fg_color="#334155", **kwargs)
        self.controller = controller
        self.configure(width=1280, height=720)
        
        self.current_store_id = None 
        self.previous_product = None 
        self.previous_product_source = "CustomerHomeScreen" 

        self.top_bar = ctk.CTkFrame(self, fg_color="#828383", width=1280, height=40, corner_radius=0)
        self.top_bar.place(x=0, y=0)
        self.top_bar.lift()

        self.back_btn = ctk.CTkButton(self, 
                               text="\uE72B",
                               font=("Segoe MDL2 Assets", 15),
                               width=30, height=30,
                               fg_color="transparent",
                               text_color="#FFFFFF",
                               hover_color="#CBD5E1",
                               bg_color="#828383",
                               corner_radius=18,
                               command=self.back_to_prev_product)
        self.back_btn.place(x=5, y=5)

        self.main_container = ctk.CTkFrame(self, fg_color="white", width=960, height=680)
        self.main_container.place(x=160, y=40)
        self.main_container.pack_propagate(False)

        self.store_header = ctk.CTkFrame(self.main_container, fg_color="transparent", height=220)
        self.store_header.pack(fill="x", padx=20, pady=20)

        self.store_image_label = ctk.CTkLabel(self.store_header, text="LOGO", fg_color="#eeeeee", 
                                             width=180, height=180, corner_radius=10)
        self.store_image_label.pack(side="left", padx=(0, 20))

        self.info_container = ctk.CTkFrame(self.store_header, fg_color="transparent")
        self.info_container.pack(side="left", fill="both", expand=True)

        self.store_name_label = ctk.CTkLabel(self.info_container, text="Store Name", 
                                            font=("Arial", 26, "bold"), text_color="black", anchor="w")
        self.store_name_label.pack(fill="x", pady=(10, 5))

        self.store_email_label = ctk.CTkLabel(self.info_container, text="Email", font=("Arial", 14), 
                                             text_color="gray", anchor="w")
        self.store_email_label.pack(fill="x")

        self.store_phone_label = ctk.CTkLabel(self.info_container, text="Phone", font=("Arial", 14), 
                                             text_color="gray", anchor="w")
        self.store_phone_label.pack(fill="x")

        self.store_address_label = ctk.CTkLabel(self.info_container, text="Address", font=("Arial", 13), 
                                               text_color="#333", anchor="nw", justify="left", wraplength=600)
        self.store_address_label.pack(fill="both", expand=True, pady=10)

        self.category_bar = ctk.CTkFrame(self.main_container, fg_color="#f1f5f9", height=50, corner_radius=0)
        self.category_bar.pack(fill="x", padx=10)

        self.product_scroll = ctk.CTkScrollableFrame(self.main_container, fg_color="transparent", 
                                                     orientation="horizontal", height=280)
        self.product_scroll.pack(fill="x", padx=10, pady=10)

    def set_store(self, store_id, previous_product=None, previous_product_source="CustomerHomeScreen"):
        self.current_store_id = store_id
        self.previous_product = previous_product 
        self.previous_product_source = previous_product_source
        
        db_manager = storeDatabaseManager()
        store = db_manager.get_store_by_id(store_id)
        
        if not store: return

        self.store_name_label.configure(text=store.name)
        self.store_email_label.configure(text=f"✉ {store.email}")
        self.store_phone_label.configure(text=f"📞 {store.phone}")
        self.store_address_label.configure(text=f"📍 {store.address}")
        
        if store.logo:
            try:
                s_pil = Image.open(io.BytesIO(store.logo)) if not isinstance(store.logo, str) else Image.open(store.logo)
                self.s_img_photo_ref = ctk.CTkImage(light_image=s_pil, size=(180, 180))
                self.store_image_label.configure(image=self.s_img_photo_ref, text="")
            except:
                self.store_image_label.configure(image=None, text="Logo Error")
        else:
            self.store_image_label.configure(image=None, text="No Logo")

        self.load_categories(store.categories)
        self.load_filtered_products("All")

    def load_categories(self, category_ids):
        for widget in self.category_bar.winfo_children():
            widget.destroy()

        btn_all = ctk.CTkButton(self.category_bar, text="All Products", width=100, height=32, 
                               fg_color="#334155", hover_color="#475569",
                               command=lambda: self.load_filtered_products("All"))
        btn_all.pack(side="left", padx=10, pady=8)

        if not category_ids: return

        cat_db = categoryDatabaseManager()
        categories = cat_db.get_categories_by_ids_list(category_ids)

        for cat in categories:
            c_name = getattr(cat, "category_name", getattr(cat, "name", "Category"))
            c_id = getattr(cat, "category_id", getattr(cat, "id", None))
            
            btn = ctk.CTkButton(self.category_bar, text=c_name, width=100, height=32,
                               fg_color="white", text_color="#334155", border_width=1, 
                               border_color="#334155", hover_color="#f1f5f9",
                               command=lambda cid=c_id: self.load_filtered_products(cid))
            btn.pack(side="left", padx=5, pady=8)

    def load_filtered_products(self, category_filter):
        for widget in self.product_scroll.winfo_children():
            widget.destroy()

        if not self.current_store_id: return
        
        products = dbf.get_store_products(self.current_store_id, category_filter)

        if not products:
            ctk.CTkLabel(self.product_scroll, text="No products found in this category.", 
                        font=("Arial", 14), text_color="gray").pack(pady=100, padx=300)
        else:
            for p_data in products:
                self.create_item_card(self.product_scroll, p_data["product_name"], p_data)

    def create_item_card(self, parent, name, product_data):
        card = ctk.CTkFrame(parent, width=200, height=250, fg_color="#ffffff", 
                            border_color="#dddddd", border_width=1, corner_radius=8)
        card.pack(side="left", padx=10, pady=5)
        card.pack_propagate(False)

        image_data = product_data.get("product_image")
        try:
            if image_data:
                p_pil = Image.open(io.BytesIO(image_data)).resize((140, 140), Image.Resampling.LANCZOS)
                card.photo_ref = ImageTk.PhotoImage(p_pil) 
                img_label = tk.Label(card, image=card.photo_ref, text="")
            else:
                img_label = tk.Label(card, text="No Image")
        except Exception as e:
            img_label = tk.kLabel(card, text="Error")
        
        img_label.pack(pady=10)

        ctk.CTkLabel(card, text=name, font=("Arial", 12, "bold"), text_color="black", 
                     wraplength=180).pack(padx=5)
        
        price = product_data.get("price", 0)
        ctk.CTkLabel(card, text=f"{price} ₺", font=("Arial", 14, "bold"), 
                     text_color="#e67e22").pack(side="bottom", pady=10)

        p_id = product_data.get("id")
        card.bind("<Button-1>", lambda e: self.go_to_product(p_id))
        img_label.bind("<Button-1>", lambda e: self.go_to_product(p_id))

    def go_to_product(self, product_id):
        db_p = productDatabaseManager()
        product_obj = db_p.get_product_by_id(product_id)
        if product_obj:
            product_screen = self.controller.show_frame("CustomerProductScreen")
            product_screen.load_product_details(
                product_obj, 
                source_page="CustomerStoreScreen",
                store_history=self.previous_product,
                store_source=self.previous_product_source
            )

    def back_to_prev_product(self):
        if self.previous_product:
            target = self.controller.show_frame("CustomerProductScreen")
            target.load_product_details(self.previous_product, source_page=self.previous_product_source)
        else:
            self.controller.show_frame("CustomerHomeScreen")