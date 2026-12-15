import io
import customtkinter as ctk
import tkinter as tk
from tkinter import ttk, filedialog
from PIL import Image, ImageTk

from database.databaseManagers.store_DatabaseManager import storeDatabaseManager
from database.databaseManagers.category_DatabaseManager import categoryDatabaseManager
from database.databaseManagers.product_DatabaseManager import productDatabaseManager
from backend.models import Store
from backend.gui_backend import store_functions as fs
from backend.manage import manage_product as mp

class StoreAddProductScreen(ctk.CTkFrame):
    def __init__(self, parent, controller, **kwargs):
        super().__init__(parent, fg_color="#334155", **kwargs)
        self.controller = controller
        self.mode = "Add"
        self.selected_image_path = None
        self.current_update_id = None  # Hata almamak için burada tanımladık
        
        self.top_bar = ctk.CTkFrame(self, fg_color="#828383", width=1280, height=40, corner_radius=0)
        self.top_bar.place(x=0, y=0)
        
        self.products_frame = ctk.CTkFrame(self, fg_color="#E2E8F0", width=960, height=680, corner_radius=0)
        self.products_frame.place(x=160, y=40)
        self.products_frame.grid_propagate(False)
        
        for c in range(24): self.products_frame.columnconfigure(c, minsize=40, weight=1)
        for r in range(17): self.products_frame.rowconfigure(r, minsize=40, weight=1)

        self.back_btn = ctk.CTkButton(self, 
                               text="\uE72B",
                               font=("Segoe MDL2 Assets", 15),
                               width=30, height=30,
                               fg_color="transparent",
                               text_color="#FFFFFF",
                               hover_color="#CBD5E1",
                               bg_color="#828383",
                               corner_radius=18,
                               command=self.handle_back)
        self.back_btn.place(x=5, y=5)

        self.btn_action = ctk.CTkButton(self.products_frame, 
                                        text="Add",
                                        font=("Segoe UI", 16, "bold"),
                                        fg_color="#10B981",
                                        text_color="#F8FAFC",
                                        hover_color="#059669",
                                        corner_radius=10,
                                        bg_color="#E2E8F0",
                                        cursor="hand2",
                                        width=160, height=50,
                                       command=self.handle_submit)
        self.btn_action.grid(row=15, column=7, columnspan=6)

        self.setup_form()

    def validate_float(self, p):
        """Fiyat ve İndirim için: Sadece sayı ve nokta izni verir."""
        if p == "" or p == ".": return True
        try:
            float(p)
            return True
        except ValueError:
            return False

    def validate_int(self, p):
        """Miktar için: Sadece tam sayı izni verir."""
        return p == "" or p.isdigit()

    def setup_form(self):
        # Doğrulama komutlarını kaydet
        v_float = (self.register(self.validate_float), '%P')
        v_int = (self.register(self.validate_int), '%P')

        ctk.CTkLabel(self.products_frame, text="Image:", font=("Calibri", 18), fg_color="#E2E8F0", text_color="#1E293B", anchor="w").grid(row=1, column=2, columnspan=4)
        self.btn_image = tk.Button(self.products_frame, bg="#AFAFAF", text="+", font=("Arial", 72, "bold"),
                                   command=self.add_image, bd=0, relief="flat")
        self.btn_image.grid(row=2, column=1, rowspan=6, columnspan=6, sticky="nsew")
        
        self.error_label_image = ctk.CTkLabel(self.products_frame, text_color="red", text=" ", font=("Arial", 30))
        self.error_label_image.grid(row=1, column=1)
        
        ctk.CTkLabel(self.products_frame, text="Name:", font=("Calibri", 18), fg_color="#E2E8F0", text_color="#1E293B", anchor="w").grid(row=1, column=9, columnspan=3)
        self.entry_name = ctk.CTkEntry(self.products_frame, fg_color="white", text_color="black", border_color="#babdbe", height=30, width=440)
        self.entry_name.grid(row=1, column=12, columnspan=11)
        self.error_label_name = ctk.CTkLabel(self.products_frame, text_color="red", text=" ", font=("Arial", 30))
        self.error_label_name.grid(row=1, column=8)
        
        ctk.CTkLabel(self.products_frame, text="Categories:", font=("Calibri", 18), fg_color="#E2E8F0", text_color="#1E293B", anchor="w").grid(row=2, column=9, columnspan=3)
        self.listbox_frame = tk.Frame(self.products_frame, bg="white", bd=1, relief="solid")
        self.listbox_frame.grid(row=2, column=12, columnspan=10, rowspan=3, sticky="nsew") 
        self.cat_scrollbar = ttk.Scrollbar(self.listbox_frame, orient="vertical")
        self.cat_scrollbar.pack(side="right", fill="y")
        self.category_listbox = tk.Listbox(self.listbox_frame, selectmode=tk.MULTIPLE, yscrollcommand=self.cat_scrollbar.set, font=("Arial", 10), bd=0, highlightthickness=0)
        self.category_listbox.pack(side="left", fill="both", expand=True)
        self.cat_scrollbar.config(command=self.category_listbox.yview)
        self.load_categories()
        self.category_listbox.bind("<<ListboxSelect>>", self.enforce_minimum_selection)

        self.error_label_category = ctk.CTkLabel(self.products_frame, text_color="red", text=" ", font=("Arial", 30))
        self.error_label_category.grid(row=2, column=8)
        
        ctk.CTkLabel(self.products_frame, text="Price:", font=("Calibri", 18), fg_color="#E2E8F0", text_color="#1E293B", anchor="w").grid(row=5, column=9, columnspan=3)
        self.entry_price = ctk.CTkEntry(self.products_frame, fg_color="white", text_color="black", border_color="#babdbe", height=30, width=200, 
                                        validate="key", validatecommand=v_float)
        self.entry_price.grid(row=5, column=12, columnspan=5)
        self.error_label_price = ctk.CTkLabel(self.products_frame, text_color="red", text=" ", font=("Arial", 30))
        self.error_label_price.grid(row=5, column=8)
        
        ctk.CTkLabel(self.products_frame, text="Quantity:", font=("Calibri", 18), fg_color="#E2E8F0", text_color="#1E293B", anchor="w").grid(row=6, column=9, columnspan=3)
        self.entry_quantity = ctk.CTkEntry(self.products_frame, fg_color="white", text_color="black", border_color="#babdbe", height=30, width=200,
                                           validate="key", validatecommand=v_int)
        self.entry_quantity.grid(row=6, column=12, columnspan=5)
        self.error_label_quantity = ctk.CTkLabel(self.products_frame, text_color="red", text=" ", font=("Arial", 30))
        self.error_label_quantity.grid(row=6, column=8)

        ctk.CTkLabel(self.products_frame, text="Description:", font=("Calibri", 18), fg_color="#E2E8F0", text_color="#1E293B", anchor="w").grid(row=9, column=1, columnspan=4)
        self.text_description = ctk.CTkTextbox(self.products_frame, fg_color="white", text_color="black", border_width=1, border_color="#babdbe")
        self.text_description.grid(row=10, column=1, rowspan=4, columnspan=22, sticky="nsew")
        self.error_label_description = ctk.CTkLabel(self.products_frame, text_color="red", text=" ", font=("Arial", 30))
        self.error_label_description.grid(row=9, column=0)

        ctk.CTkLabel(self.products_frame, text="Cupon:", font=("Calibri", 18), fg_color="#E2E8F0", text_color="#1E293B", anchor="w").grid(row=7, column=9, columnspan=3)
        self.entry_cupon = ctk.CTkEntry(self.products_frame, fg_color="white", text_color="black", height=30, width=160)
        self.entry_cupon.grid(row=7, column=12, columnspan=4)
        
        ctk.CTkLabel(self.products_frame, text="Discount:", font=("Calibri", 18), fg_color="#E2E8F0", text_color="#1E293B", anchor="w").grid(row=7, column=16, columnspan=3)
        self.entry_discount = ctk.CTkEntry(self.products_frame, fg_color="white", text_color="black", height=30, width=160,
                                           validate="key", validatecommand=v_float)
        self.entry_discount.grid(row=7, column=19, columnspan=2)

    def load_categories(self):
        db_category = categoryDatabaseManager()
        db_store = storeDatabaseManager()
        store_id = getattr(Store, 'active_user_id', 1)
        current_store = db_store.get_store_by_id(store_id)
        store_category_names = []
        if current_store and current_store.categories:
            for cat_val in current_store.categories:
                cat_obj = db_category.get_category_by_id(int(cat_val)) if str(cat_val).isdigit() else None
                store_category_names.append(getattr(cat_obj, 'name', str(cat_val)) if cat_obj else str(cat_val))
        for cat in store_category_names: self.category_listbox.insert(tk.END, cat)
        if store_category_names: self.category_listbox.selection_set(0); self.last_selected_categories = (0,)

    def add_image(self):
        file_path = filedialog.askopenfilename(filetypes=[("Image Files", "*.jpg *.jpeg *.png *.bmp")])
        if file_path:
            self.selected_image_path = file_path 
            img = Image.open(file_path).resize((240, 240), Image.Resampling.LANCZOS)
            self.photo = ImageTk.PhotoImage(img)
            self.btn_image.config(image=self.photo, text="")

    def fill_form(self, data):
        self.entry_name.delete(0, tk.END); self.entry_name.insert(0, str(data.get('name', '')))
        self.entry_price.delete(0, tk.END); self.entry_price.insert(0, str(data.get('price', '')))
        self.entry_quantity.delete(0, tk.END); self.entry_quantity.insert(0, str(data.get('quantity', '')))
        self.text_description.delete("1.0", tk.END); self.text_description.insert("1.0", str(data.get('description', '')))
        self.entry_cupon.delete(0, tk.END); self.entry_cupon.insert(0, str(data.get('coupon_code', '')))
        self.entry_discount.delete(0, tk.END); self.entry_discount.insert(0, str(data.get('discount_rate', '')))
        self.current_update_id = data.get('id')
        
        self.category_listbox.selection_clear(0, tk.END)
        product_categories = data.get('categories', [])
        if isinstance(product_categories, str):
            product_categories = [product_categories]
            
        all_items = self.category_listbox.get(0, tk.END)
        for index, item_name in enumerate(all_items):
            if item_name in product_categories:
                self.category_listbox.selection_set(index)
        
        self.last_selected_categories = self.category_listbox.curselection()
        
        raw_image = data.get('image')
        if raw_image:
            try:
                img_data = raw_image if isinstance(raw_image, str) else io.BytesIO(raw_image)
                img = Image.open(img_data).resize((240, 240), Image.Resampling.LANCZOS)
                self.photo = ImageTk.PhotoImage(img)
                self.btn_image.config(image=self.photo, text="")
                self.selected_image_path = raw_image 
            except: self.btn_image.config(image="", text="+")

    def handle_submit(self):
        for lbl in [self.error_label_image, self.error_label_name, self.error_label_category, 
                    self.error_label_price, self.error_label_quantity, self.error_label_description]: lbl.configure(text=" ")

        name, price_raw, quantity_raw = self.entry_name.get(), self.entry_price.get(), self.entry_quantity.get()
        categories_list = [self.category_listbox.get(i) for i in self.category_listbox.curselection()]
        description, coupon, discount_raw = self.text_description.get("1.0", "end-1c"), self.entry_cupon.get().strip(), self.entry_discount.get().strip()

        try:
            price = float(price_raw) if price_raw else -1
            quantity = int(quantity_raw) if quantity_raw else -1
            discount = float(discount_raw) if discount_raw else 0.0
        except: price, quantity, discount = -1, -1, 0.0

        errors = fs.validate_new_product(categories_list, name, description, price, self.selected_image_path, quantity)
        if errors:
            for k in errors:
                if k == "product_name": self.error_label_name.configure(text="*")
                if k == "category_id": self.error_label_category.configure(text="*")
                if k == "price": self.error_label_price.configure(text="*")
                if k == "quantity": self.error_label_quantity.configure(text="*")
                if k == "product_description": self.error_label_description.configure(text="*")
                if k == "image_path": self.error_label_image.configure(text="*")
            return 

        if self.mode.lower() == "add":
            mp.add_new_product(categoryDatabaseManager().get_category_ids_by_names_list(categories_list), Store.active_user_id, name, description, price, 0, self.selected_image_path, quantity, coupon, discount)
        else:
            productDatabaseManager().update_product_full(self.current_update_id, Store.active_user_id, categories_list, name, description, price, self.selected_image_path, quantity, coupon, discount)
        self.handle_back()

    def handle_back(self):
        if self.mode == "Update":
            target = self.controller.show_frame("StoreProductScreen")
            target.current_product_id = self.current_update_id
            target.refresh_product()
        else:
            self.controller.show_frame("StoreHomeScreen").load_table_data("All")

    def set_mode(self, mode, user_data=None):
        mode = mode.capitalize() 
        self.mode = mode
        self.btn_action.configure(text=mode, fg_color="#3B82F6" if mode=="Update" else "#10B981")
        if mode == "Update": self.fill_form(user_data)
        else: self.clear_form()

    def clear_form(self):
        self.entry_name.delete(0, tk.END); self.entry_price.delete(0, tk.END); self.entry_quantity.delete(0, tk.END)
        self.text_description.delete("1.0", tk.END); self.entry_cupon.delete(0, tk.END); self.entry_discount.delete(0, tk.END)
        self.btn_image.config(image="", text="+"); self.selected_image_path = None

    def enforce_minimum_selection(self, event):
        if not self.category_listbox.curselection():
            for i in getattr(self, 'last_selected_categories', (0,)): self.category_listbox.selection_set(i)
        else: self.last_selected_categories = self.category_listbox.curselection()