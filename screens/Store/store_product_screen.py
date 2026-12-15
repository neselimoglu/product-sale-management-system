import io
import customtkinter as ctk
import tkinter as tk
from tkinter.messagebox import askyesno, showinfo
from PIL import Image, ImageTk
from database.databaseManagers.product_DatabaseManager import productDatabaseManager
from database.databaseManagers.category_DatabaseManager import categoryDatabaseManager

class StoreProductScreen(ctk.CTkFrame):
    def __init__(self, parent, controller, **kwargs):
        super().__init__(parent, fg_color="#334155", **kwargs)
        self.controller = controller
        self.current_product_id = None
        self.current_product_image_raw = None
        self.current_coupon_code = ""
        self.current_discount_rate = 0.0

        self.top_bar = ctk.CTkFrame(self, fg_color="#828383", width=1280, height=40, corner_radius=0)
        self.top_bar.place(x=0, y=0)
        
        self.products_frame = ctk.CTkFrame(self, fg_color="#f0f0f0", width=800, height=680, corner_radius=0)
        self.products_frame.place(x=240, y=40)
        self.products_frame.grid_propagate(False)

        for c in range(20): self.products_frame.columnconfigure(c, minsize=40, weight=1)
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
                               command=lambda: self.controller.show_frame("StoreHomeScreen"))
        self.back_btn.place(x=5, y=5)

        self.update_btn = ctk.CTkButton(self,
                                        text="Update",
                                        font=("Segoe UI", 16, "bold"),
                                        fg_color="#3B82F6", text_color="#F8FAFC", hover_color="#2563EB",
                                        corner_radius=10,
                                        bg_color="#E2E8F0",
                                        cursor="hand2",
                                        width=140, height=40,
                                        command=self.open_product_update)
        self.update_btn.place(x=280, y=640)

        self.delete_btn = ctk.CTkButton(self,
                                        text="Delete",
                                        font=("Segoe UI", 16, "bold"),
                                        fg_color="#E11D48", text_color="#F8FAFC", hover_color="#BE123C",
                                        corner_radius=10,
                                        bg_color="#E2E8F0",
                                        cursor="hand2",
                                        width=140, height=40,
                                        command=self.confirm_delete)
        self.delete_btn.place(x=440, y=640)

        self.graph_btn = ctk.CTkButton(self,
                                        text="📊 Graph",
                                        font=("Segoe UI", 16, "bold"),
                                        fg_color="#3B82F6", text_color="#F8FAFC", hover_color="#2563EB",
                                        corner_radius=10,
                                        bg_color="#E2E8F0",
                                        cursor="hand2",
                                        width=120, height=40,
                                        command=self.go_to_graphs)
        self.graph_btn.place(x=870, y=640)
        
        self.p_img_label = tk.Label(self.products_frame, text="", bg="#d4d3d3", relief="solid", borderwidth=1)
        self.p_img_label.grid(row=1, column=1, rowspan=6, columnspan=6, sticky="nsew")

        label_font = ("Calibri", 16)
        self.name_lbl = ctk.CTkLabel(self.products_frame, text="Product Name", font=("Calibri", 18, "bold"), 
                                    anchor="w", fg_color="#f0f0f0", text_color="black")
        self.name_lbl.grid(row=1, column=8, columnspan=11, sticky="nsew", padx=10)

        self.category_lbl = ctk.CTkLabel(self.products_frame, text="Category", font=label_font, 
                                        anchor="w", fg_color="#f0f0f0", text_color="black")
        self.category_lbl.grid(row=2, column=8, columnspan=11, sticky="nsew", padx=10)

        self.rating_lbl = ctk.CTkLabel(self.products_frame, text="Rating", font=label_font, 
                                      anchor="w", fg_color="#f0f0f0", text_color="black")
        self.rating_lbl.grid(row=3, column=8, columnspan=11, sticky="nsew", padx=10)

        self.price_lbl = ctk.CTkLabel(self.products_frame, text="Price", font=label_font, 
                                     anchor="w", fg_color="#f0f0f0", text_color="black")
        self.price_lbl.grid(row=4, column=8, columnspan=11, sticky="nsew", padx=10)

        self.quantity_lbl = ctk.CTkLabel(self.products_frame, text="Quantity", font=label_font, 
                                        anchor="w", fg_color="#f0f0f0", text_color="black")
        self.quantity_lbl.grid(row=5, column=8, columnspan=11, sticky="nsew", padx=10)

        self.cupon_lbl = ctk.CTkLabel(self.products_frame, text="Coupon", font=label_font, 
                                     anchor="w", fg_color="#f0f0f0", text_color="black")
        self.cupon_lbl.grid(row=6, column=8, columnspan=11, sticky="nsew", padx=10)

        ctk.CTkLabel(self.products_frame, text="Product Description", font=("Arial", 16, "bold"), 
                     anchor="w", text_color="black").grid(row=8, column=1, columnspan=6, sticky="nsew")
        
        self.description_txt = ctk.CTkTextbox(self.products_frame, fg_color="#f0f0f0", font=("Arial", 13), 
                                             text_color="black", corner_radius=0, border_width=0)
        self.description_txt.grid(row=9, column=1, rowspan=6, columnspan=18, sticky="nsew")
        self.description_txt.configure(state="disabled") 

    def load_product_details(self, product_data):
        if not product_data: return
        self.current_product_id = product_data.get('id')
        self.current_product_image_raw = product_data.get('image')
        self.current_coupon_code = product_data.get('coupon_code', '')
        self.current_discount_rate = product_data.get('discount_rate', 0.0)

        self.name_lbl.configure(text=f"Product: {product_data.get('name', 'Unknown')}")
        self.price_lbl.configure(text=f"Price: {product_data.get('price', '0.0')} ₺")
        self.quantity_lbl.configure(text=f"Quantity = {product_data.get('quantity', '0')}")
        self.rating_lbl.configure(text=f"Rating: {product_data.get('rating', '0.0')} ⭐")

        if self.current_coupon_code and str(self.current_coupon_code).strip() not in ["None", ""]:
            self.cupon_lbl.configure(text=f"Coupon: {self.current_coupon_code} (Discount: {self.current_discount_rate})")
        else:
            self.cupon_lbl.configure(text="Coupon: None")

        raw_categories = product_data.get('categories', [])
        db_cat = categoryDatabaseManager()
        
        if isinstance(raw_categories, list):
            cat_names = []
            for c in raw_categories:
                if str(c).isdigit():
                    cat_obj = db_cat.get_category_by_id(int(c))
                    if cat_obj:
                        cat_names.append(getattr(cat_obj, 'category_name', getattr(cat_obj, 'name', str(c))))
                    else:
                        cat_names.append(str(c))
                else:
                    cat_names.append(str(c))
            cat_display = ", ".join(cat_names)
        else:
            cat_display = str(raw_categories)

        self.category_lbl.configure(text=f"Category = {cat_display if cat_display else 'General'}")

        self.description_txt.configure(state="normal")
        self.description_txt.delete("1.0", tk.END)
        self.description_txt.insert(tk.END, product_data.get('description', 'No description available.'))
        self.description_txt.configure(state="disabled")

        if self.current_product_image_raw:
            try:
                if isinstance(self.current_product_image_raw, str):
                    img = Image.open(self.current_product_image_raw).resize((240, 240), Image.Resampling.LANCZOS)
                else:
                    img = Image.open(io.BytesIO(self.current_product_image_raw)).resize((240, 240), Image.Resampling.LANCZOS)
                self.photo_ref = ImageTk.PhotoImage(img)
                self.p_img_label.config(image=self.photo_ref, text="")
            except:
                self.p_img_label.config(image="", text="Image Error")
        else:
            self.p_img_label.config(image="", text="No Image")

    def refresh_product(self):
        if self.current_product_id:
            db_product = productDatabaseManager()
            p = db_product.get_product_by_id(self.current_product_id)
            if p:
                product_data = {
                    "id": p.id,
                    "name": p.name,
                    "price": p.price,
                    "quantity": getattr(p, 'quantity', 0),
                    "rating": getattr(p, 'rating', 0.0),
                    "categories": getattr(p, 'category_id', []),
                    "description": getattr(p, 'description', ''),
                    "image": getattr(p, 'image', None),
                    "coupon_code": getattr(p, 'coupon_code', ''),
                    "discount_rate": getattr(p, 'discount_rate', 0.0)
                }
                self.load_product_details(product_data)

    def confirm_delete(self):
        if askyesno(title="Confirm Deletion", message="Are you sure you want to delete this product?"):
            db_product = productDatabaseManager()
            if self.current_product_id:
                db_product.delete_product(self.current_product_id)
                showinfo(title="Success", message="Product successfully deleted.")
                self.controller.show_frame("StoreHomeScreen").load_table_data("All")

    def open_product_update(self):
        product_data = {
            "id": self.current_product_id, 
            "name": self.name_lbl.cget("text").replace("Product: ", ""),
            "price": self.price_lbl.cget("text").replace("Price: ", "").replace(" ₺", ""),
            "quantity": self.quantity_lbl.cget("text").replace("Quantity = ", ""),
            "description": self.description_txt.get("1.0", tk.END).strip(),
            "categories": self.category_lbl.cget("text").replace("Category = ", "").split(", "),
            "image": self.current_product_image_raw,
            "coupon_code": self.current_coupon_code,
            "discount_rate": self.current_discount_rate
        }
        add_screen = self.controller.show_frame("StoreAddProductScreen")
        add_screen.set_mode("Update", product_data)

    def go_to_graphs(self):
        if self.current_product_id:
            self.controller.show_frame("StoreGraphScreen").set_product(self.current_product_id)