import io
import customtkinter as ctk
import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
from PIL import Image, ImageTk  

from database.databaseManagers.sale_DatabaseManager import saleDatabaseManager
from database.databaseManagers.product_DatabaseManager import productDatabaseManager
from database.databaseManagers.store_DatabaseManager import storeDatabaseManager
from backend.models import Customer

class CustomerSaleHistoryScreen(ctk.CTkFrame):
    def __init__(self, parent, controller, **kwargs):
        super().__init__(parent, fg_color="#334155", **kwargs)
        self.controller = controller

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
                               command=lambda: self.controller.show_frame("CustomerHomeScreen"))
        self.back_btn.place(x=5, y=5)

        self.title_lbl = ctk.CTkLabel(self, text="ORDER HISTORY", font=("Arial", 24, "bold"), text_color="white")
        self.title_lbl.place(x=520, y=55)

        self.main_container = ctk.CTkFrame(self, fg_color="white", width=960, height=580, corner_radius=10)
        self.main_container.place(x=160, y=110)
        self.main_container.pack_propagate(False)

        self.back_to_orders_btn = ctk.CTkButton(self.main_container, text="⬅ Back to Orders", 
                                               font=("Arial", 12, "bold"), fg_color="#f44336", 
                                               hover_color="#d32f2f", command=self.show_orders_view)

        self.grouped_orders = {}

        self.orders_frame = tk.Frame(self.main_container, bg="white")
        self.create_orders_table()

        self.details_frame = tk.Frame(self.main_container, bg="white")
        self.create_details_table()

        self.bottom_frame = ctk.CTkFrame(self.main_container, fg_color="#f1f5f9", height=150, corner_radius=8)
        
        self.preview_frame = ctk.CTkFrame(self.bottom_frame, fg_color="transparent", width=300) 
        self.preview_frame.pack(side="left", fill="y", padx=20, pady=10)
        self.preview_frame.pack_propagate(False)

        self.preview_img_lbl = tk.Label(self.preview_frame, text="Awaiting Selection", 
                                       bg="#cbd5e1")
        self.preview_img_lbl.pack(side="left", padx=(0, 15))

        self.preview_info_frame = ctk.CTkFrame(self.preview_frame, fg_color="transparent")
        self.preview_info_frame.pack(side="left", fill="both", expand=True)

        self.preview_name_lbl = ctk.CTkLabel(self.preview_info_frame, text="-", font=("Arial", 13, "bold"), 
                                            text_color="black", anchor="w", wraplength=150, justify="left")
        self.preview_name_lbl.pack(anchor="w", pady=(15, 5))
        
        self.preview_store_lbl = ctk.CTkLabel(self.preview_info_frame, text="-", font=("Arial", 11, "italic"), 
                                             text_color="#64748b", anchor="w")
        self.preview_store_lbl.pack(anchor="w")

        ctk.CTkFrame(self.bottom_frame, fg_color="#cbd5e1", width=2).pack(side="left", fill="y", pady=10)

        self.rating_panel = ctk.CTkFrame(self.bottom_frame, fg_color="transparent")
        self.rating_panel.pack(side="left", fill="both", expand=True, padx=20)

        self.rate_lbl = ctk.CTkLabel(self.rating_panel, text="Select a product to rate.", 
                                    font=("Arial", 15), text_color="#1e293b")
        self.rate_lbl.pack(pady=(15, 10))

        self.stars_frame = ctk.CTkFrame(self.rating_panel, fg_color="transparent")
        self.stars_frame.pack()

        self.star_buttons = []
        for i in range(1, 6):
            btn = ctk.CTkButton(self.stars_frame, text=f"{i} ⭐", font=("Arial", 12, "bold"), 
                               width=60, state="disabled", fg_color="#94a3b8",
                               command=lambda score=i: self.submit_rating(score))
            btn.pack(side="left", padx=5)
            self.star_buttons.append(btn)
            
        self.selected_product_id = None
        self.selected_sale_id = None 
        
        self.show_orders_view()

    def create_orders_table(self):
        style = ttk.Style()
        style.theme_use("default")
        style.configure("Treeview", font=("Calibri", 14), background="white", foreground="black", rowheight=35, fieldbackground="white")
        style.configure("Treeview.Heading", 
                         font=("Calibri", 16, "bold"))
        style.map("Treeview", background=[('selected', '#3b82f6')])

        columns = ("order_id", "date", "total_price")
        self.orders_tree = ttk.Treeview(self.orders_frame, columns=columns, show="headings")
        self.orders_tree.heading("order_id", text="Order ID")
        self.orders_tree.heading("date", text="Date")
        self.orders_tree.heading("total_price", text="Total Order Price")
        self.orders_tree.column("order_id", width=300, anchor="center")
        self.orders_tree.column("date", width=300, anchor="center")
        self.orders_tree.column("total_price", width=200, anchor="center")

        scrollbar = ttk.Scrollbar(self.orders_frame, orient="vertical", command=self.orders_tree.yview)
        self.orders_tree.configure(yscroll=scrollbar.set)
        self.orders_tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        self.orders_tree.bind("<Double-1>", self.on_order_double_clicked)

    def create_details_table(self):
        columns = ("product_name", "store_name", "price", "quantity", "product_id", "sale_id")
        self.details_tree = ttk.Treeview(self.details_frame, columns=columns, show="headings")
        self.details_tree.heading("product_name", text="Product Name")
        self.details_tree.heading("store_name", text="Store")
        self.details_tree.heading("price", text="Unit Price")
        self.details_tree.heading("quantity", text="Quantity")
        self.details_tree.column("product_name", width=350, anchor="w")
        self.details_tree.column("store_name", width=200, anchor="center")
        self.details_tree.column("price", width=120, anchor="center")
        self.details_tree.column("quantity", width=100, anchor="center")
        self.details_tree.column("product_id", width=0, stretch=tk.NO)
        self.details_tree.column("sale_id", width=0, stretch=tk.NO)

        scrollbar = ttk.Scrollbar(self.details_frame, orient="vertical", command=self.details_tree.yview)
        self.details_tree.configure(yscroll=scrollbar.set)
        self.details_tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        self.details_tree.bind("<<TreeviewSelect>>", self.on_product_selected)

    def load_history_data(self):
        db_sale = saleDatabaseManager()
        u_id = Customer.active_user_id
        if u_id is None or u_id == -1: return

        all_sales = db_sale.get_all_sales_as_objects()
        my_sales = [s for s in all_sales if s.customer_id == u_id]

        self.grouped_orders.clear()
        for sale in my_sales:
            oid = sale.order_id if sale.order_id else f"Unknown-{sale.id}"
            if oid not in self.grouped_orders:
                self.grouped_orders[oid] = {
                    "date": sale.sale_date if sale.sale_date else "Unknown",
                    "total_price": 0.0,
                    "items": []
                }
            item_total = float(sale.sale_price) * int(sale.quantity)
            self.grouped_orders[oid]["total_price"] += item_total
            self.grouped_orders[oid]["items"].append(sale)
        self.show_orders_view()

    def show_orders_view(self):
        self.details_frame.pack_forget()
        self.bottom_frame.pack_forget()
        self.back_to_orders_btn.pack_forget()
        self.title_lbl.configure(text="ORDER HISTORY")
        self.orders_frame.pack(fill="both", expand=True, padx=20, pady=20)

        for item in self.orders_tree.get_children():
            self.orders_tree.delete(item)

        for oid, data in self.grouped_orders.items():
            price_str = f"{data['total_price']:.2f} ₺"
            self.orders_tree.insert("", "end", values=(oid, data['date'], price_str))

    def on_order_double_clicked(self, event):
        selected = self.orders_tree.selection()
        if not selected: return
        order_id = self.orders_tree.item(selected[0], "values")[0]
        self.show_details_view(order_id)

    def show_details_view(self, order_id):
        self.orders_frame.pack_forget()
        self.title_lbl.configure(text=f"ORDER DETAILS: {order_id}")
        self.back_to_orders_btn.pack(anchor="nw", padx=20, pady=(15, 0))
        self.details_frame.pack(fill="both", expand=True, padx=20, pady=15)
        self.bottom_frame.pack(fill="x", padx=20, pady=(0, 20))
        self.reset_rating_panel()

        for item in self.details_tree.get_children():
            self.details_tree.delete(item)

        db_product = productDatabaseManager()
        db_store = storeDatabaseManager()
        items = self.grouped_orders.get(order_id, {}).get("items", [])

        for sale in items:
            try:
                product = db_product.get_product_by_id(sale.product_id)
                product_name = product.name if product else "Unknown Product"
                store = db_store.get_store_by_id(sale.store_id)
                store_name = store.name if store else "Unknown Store"
            except:
                product_name = "Deleted Product"; store_name = "Deleted Store"

            price_str = f"{sale.sale_price} ₺"
            self.details_tree.insert("", "end", values=(product_name, store_name, price_str, sale.quantity, sale.product_id, sale.id))

    def on_product_selected(self, event):
        selected = self.details_tree.selection()
        if not selected: return
        values = self.details_tree.item(selected[0], "values")
        
        product_name, store_name = values[0], values[1]
        self.selected_product_id = int(values[4])
        self.selected_sale_id = int(values[5])

        display_name = (product_name[:27] + "...") if len(product_name) > 30 else product_name
        self.preview_name_lbl.configure(text=display_name)
        self.preview_store_lbl.configure(text=f"Store: {store_name}")
        
        self.load_product_image_preview(self.selected_product_id)

        u_id = Customer.active_user_id
        db_product = productDatabaseManager()
        has_rated = db_product.has_user_rated_product(self.selected_product_id, int(u_id))

        if has_rated:
            self.rate_lbl.configure(text="You have already rated this product.", text_color="#ef4444")
            for btn in self.star_buttons: btn.configure(state="disabled", fg_color="#94a3b8")
        else:
            self.rate_lbl.configure(text=f"Rate: {display_name}", text_color="#3b82f6")
            for btn in self.star_buttons: btn.configure(state="normal", fg_color="#22c55e")

    def load_product_image_preview(self, product_id):
        try:
            db_product = productDatabaseManager()
            product = db_product.get_product_by_id(product_id)
            if product and product.image:
                p_pil = Image.open(io.BytesIO(product.image)).resize((120, 120), Image.Resampling.LANCZOS)
                self.preview_photo_ref = ImageTk.PhotoImage(p_pil)
                self.preview_img_lbl.config(image=self.preview_photo_ref, text="")
            else:
                self.preview_img_lbl.config(image="", text="No Image")
        except Exception as e:
            print(f"{e}")
            self.preview_img_lbl.config(image="", text="Error")

    def submit_rating(self, score):
        if not self.selected_product_id or not Customer.active_user_id: return
        db_sale = saleDatabaseManager(); db_product = productDatabaseManager()
        active_user = int(Customer.active_user_id)

        try:
            if db_product.has_user_rated_product(self.selected_product_id, active_user):
                messagebox.showwarning("Warning", "You have already rated this product.")
                return

            product = db_product.get_product_by_id(self.selected_product_id)
            curr_rating = float(product.rating) if product and product.rating else 0.0
            all_sales = db_sale.get_all_sales_as_objects()
            total_sales = len([s for s in all_sales if s.product_id == self.selected_product_id]) or 1

            new_rating = round(((curr_rating * total_sales) + score) / (total_sales + 1), 1)
            db_product.update_rating(self.selected_product_id, new_rating, active_user)

            messagebox.showinfo("Success", f"Rating submitted! New rating: {new_rating} ⭐")
            self.rate_lbl.configure(text="Thank you for your rating!", text_color="#22c55e")
            for btn in self.star_buttons: btn.configure(state="disabled", fg_color="#94a3b8")
        except Exception as e:
            messagebox.showerror("Error", f"Rating could not be saved: {e}")

    def reset_rating_panel(self):
        self.rate_lbl.configure(text="Select a product to rate.", text_color="#1e293b")
        self.preview_img_lbl.config(image="", text="Awaiting Selection")
        self.preview_name_lbl.configure(text="-"); self.preview_store_lbl.configure(text="-")
        for btn in self.star_buttons: btn.configure(state="disabled", fg_color="#94a3b8")
        self.selected_product_id = None; self.selected_sale_id = None