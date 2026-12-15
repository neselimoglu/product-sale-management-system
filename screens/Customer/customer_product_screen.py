import io
import json
import customtkinter as ctk
import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk

from database.databaseManagers.product_DatabaseManager import productDatabaseManager
from database.databaseManagers.customer_DatabaseManager import customerDatabaseManager
from database.databaseManagers.category_DatabaseManager import categoryDatabaseManager
from database import database_functions as dbf
from backend.models import Customer

class CustomerProductScreen(ctk.CTkFrame):
    def __init__(self, parent, controller, **kwargs):
        super().__init__(parent, fg_color="#334155", **kwargs)
        self.controller = controller
        self.current_product_obj = None
        self.current_product_id = None
        self.previous_page = "CustomerHomeScreen"
        
        self.store_history = None
        self.store_source = "CustomerHomeScreen"

        self.top_bar = ctk.CTkFrame(self, fg_color="#828383", width=1280, height=40, corner_radius=0)
        self.top_bar.place(x=0, y=0)
        self.top_bar.lift()

        self.main_scroll = ctk.CTkScrollableFrame(self, fg_color="white", width=800, height=680, corner_radius=0)
        self.main_scroll.place(x=240, y=40)

        for c in range(20):
            self.main_scroll.grid_columnconfigure(c, minsize=40, weight=1)

        self.cart_btn = ctk.CTkButton(self.top_bar, text="🛒 Cart", fg_color="#e67e22", hover_color="#d35400",
                                     font=("Arial", 16, "bold"), width=100, height=32, command=self.go_to_cart)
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
                               command=self.go_back)
        self.back_btn.place(x=5, y=5)

        self.p_img_label = tk.Label(self.main_scroll, text="Image Loading...", bg="#eeeeee", relief="flat")
        self.p_img_label.grid(row=1, column=1, rowspan=6, columnspan=6, sticky="nsew", padx=10, pady=10)

        self.name_lbl = ctk.CTkLabel(self.main_scroll, text="Product Name", font=("Calibri", 24, "bold"), fg_color="white", 
                                     anchor="w", justify="left", wraplength=400, text_color="black")
        self.name_lbl.grid(row=1, column=8, columnspan=10, sticky="nsew")

        self.category_lbl = ctk.CTkLabel(self.main_scroll, text="Category", font=("Calibri", 18), fg_color="white", text_color="gray", anchor="w")
        self.category_lbl.grid(row=2, column=8, columnspan=8, sticky="nsew")

        self.rating_lbl = ctk.CTkLabel(self.main_scroll, text="rating", font=("Calibri", 18), fg_color="white", anchor="w", text_color="#cebc1e")
        self.rating_lbl.grid(row=3, column=8, columnspan=4, sticky="nsew")

        self.price_lbl = ctk.CTkLabel(self.main_scroll, text="0.00 ₺", font=("Calibri", 22, "bold"), fg_color="white", text_color="#2ecc71", anchor="w")
        self.price_lbl.grid(row=4, column=8, columnspan=4, sticky="nsew")

        self.add_cart_btn = ctk.CTkButton(self.main_scroll, text="Add to Cart", font=("Calibri", 18, "bold"), 
                                          fg_color="#e67e22", hover_color="#d35400", height=40, command=self.add_to_cart)
        self.add_cart_btn.grid(row=6, column=10, columnspan=4)

        ctk.CTkLabel(self.main_scroll, text="Product Description", font=("Calibri", 18, "bold"), anchor="w", text_color="black").grid(row=8, column=1, columnspan=4, sticky="nsew", pady=(20,0))

        self.description_lbl = ctk.CTkLabel(self.main_scroll, text="", fg_color="white", corner_radius=5, text_color="black",
                                            font=("Calibri", 14), anchor="nw", justify="left", wraplength=700, height=150)
        self.description_lbl.grid(row=9, column=1, rowspan=4, columnspan=18, sticky="nsew", padx=5, pady=5)

        self.s_img_label = tk.Label(self.main_scroll, text="Logo", bg="#eeeeee", cursor="hand2", relief="flat")
        self.s_img_label.grid(row=14, column=1, rowspan=3, columnspan=3, sticky="w", pady=20, padx=10)

        self.s_name_lbl = ctk.CTkLabel(self.main_scroll, text="Store Name", font=("Calibri", 18, "bold"), anchor="w", cursor="hand2", text_color="black")
        self.s_name_lbl.grid(row=14, column=4, columnspan=10, sticky="nsew", padx=10, pady=(20,0))

        self.s_phone_lbl = ctk.CTkLabel(self.main_scroll, text="", font=("Calibri", 16), text_color="gray", anchor="w")
        self.s_phone_lbl.grid(row=15, column=4, columnspan=10, sticky="nsew", padx=10, pady=(0, 40))

        self.s_img_label.bind("<Button-1>", lambda e: self.go_to_store())
        self.s_name_lbl.bind("<Button-1>", lambda e: self.go_to_store())

    def load_product_details(self, product, source_page="CustomerHomeScreen", store_history=None, store_source="CustomerHomeScreen"):
        if not product: return
            
        self.current_product_obj = product
        self.current_product_id = product.id
        self.previous_page = source_page
        self.store_history = store_history
        self.store_source = store_source

        self.name_lbl.configure(text=product.name)
        self.rating_lbl.configure(text=f"{product.rating} ⭐")
        self.price_lbl.configure(text=f"{product.price} ₺")
        self.description_lbl.configure(text=product.description)   

        db_category = categoryDatabaseManager()
        cat_ids = product.category_id if isinstance(product.category_id, list) else [product.category_id]
        category_names = [db_category.get_category_by_id(c_id).name for c_id in cat_ids if db_category.get_category_by_id(c_id)]
        self.category_lbl.configure(text=", ".join(category_names) if category_names else "No category")

        if product.image:
            try:
                p_pil = Image.open(io.BytesIO(product.image)).resize((240, 240), Image.Resampling.LANCZOS)
                self.p_img_ref = ImageTk.PhotoImage(p_pil)
                self.p_img_label.config(image=self.p_img_ref, text="")
            except Exception as e:
                self.p_img_label.config(image="", text="Resim Hatası")

        store = dbf.get_store_by_product_id(product.id)
        if store:
            self.current_store_id = store.id
            self.s_name_lbl.configure(text=store.name)
            self.s_phone_lbl.configure(text=f"📞 {store.phone}")
            
            if store.logo:
                try:
                    s_pil = Image.open(io.BytesIO(store.logo)).resize((100, 100), Image.Resampling.LANCZOS)
                    self.s_logo_ref = ImageTk.PhotoImage(s_pil)
                    self.s_img_label.config(image=self.s_logo_ref, text="")
                except Exception as e:
                    print(f"Store no pic {e}")
                    self.s_img_label.config(image="", text="No pic")
            else:
                self.s_img_label.config(image="", text="No pic")
        
        self.main_scroll._parent_canvas.yview_moveto(0)

    def go_to_store(self):
        if hasattr(self, "current_store_id") and self.current_store_id:
            store_frame = self.controller.show_frame("CustomerStoreScreen")
            store_frame.set_store(
                self.current_store_id, 
                previous_product=self.current_product_obj,
                previous_product_source=self.previous_page
            )

    def go_back(self):
        if self.previous_page == "CustomerCartScreen":
            cart_frame = self.controller.show_frame("CustomerCartScreen")
            cart_frame.load_cart_data(source_page="CustomerHomeScreen")
        elif self.previous_page == "CustomerStoreScreen":
            store_frame = self.controller.show_frame("CustomerStoreScreen")
            if hasattr(self, "current_store_id") and self.current_store_id:
                store_frame.set_store(
                    self.current_store_id, 
                    previous_product=self.store_history, 
                    previous_product_source=self.store_source
                )
        else:
            self.controller.show_frame(self.previous_page)

    def add_to_cart(self):
        if Customer.active_user_id != -1 and self.current_product_id:
            db_customer = customerDatabaseManager()
            customer_obj = db_customer.get_customer_by_id(Customer.active_user_id)
            
            current_qty = 0
            if customer_obj and customer_obj.cart:
                raw_cart = customer_obj.cart
                if isinstance(raw_cart, dict):
                    current_qty = raw_cart.get(self.current_product_id, 0)
                elif isinstance(raw_cart, list):
                    for i in range(0, len(raw_cart), 2):
                        if raw_cart[i] == self.current_product_id:
                            current_qty = raw_cart[i+1]
                            break
                elif isinstance(raw_cart, str):
                    try:
                        cart_dict = json.loads(raw_cart)
                        current_qty = cart_dict.get(str(self.current_product_id), cart_dict.get(self.current_product_id, 0))
                    except:
                        pass
                        
            max_stock = getattr(self.current_product_obj, 'quantity', 0)
            
            if current_qty + 1 > max_stock:
                messagebox.showwarning("No Stock", f"Only {max_stock} product exist. You cannot add more.")
                return

            db_customer.add_customer_cart(Customer.active_user_id, self.current_product_id)
            self.add_cart_btn.configure(text="Added! ✅", state="disabled", fg_color="#27ae60")
            self.after(2000, lambda: self.add_cart_btn.configure(text="Add to Cart", state="normal", fg_color="#e67e22"))

    def go_to_cart(self):
        cart_frame = self.controller.show_frame("CustomerCartScreen")
        cart_frame.load_cart_data(source_page="CustomerProductScreen", backup_product=self.current_product_obj, backup_source=self.previous_page)