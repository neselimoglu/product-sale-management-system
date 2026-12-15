import customtkinter as ctk
import tkinter as tk
from tkinter import ttk, messagebox

from database.databaseManagers.store_DatabaseManager import storeDatabaseManager
from database.databaseManagers.category_DatabaseManager import categoryDatabaseManager
from database.databaseManagers.admin_DatabaseManager import adminDatabaseManager
from backend.models import Store

class AdminScreen(ctk.CTkFrame):
    def __init__(self, parent, controller, **kwargs):
        super().__init__(parent, **kwargs)
        self.controller = controller
        self.current_view = "stores"

        self.top_frame = ctk.CTkFrame(self, fg_color="#828383", width=1280, height=40, corner_radius=0)
        self.top_frame.pack(side="top", fill="x")
        
        self.left_frame = ctk.CTkFrame(self, fg_color="#334155", width=240, height=720, corner_radius=0)
        self.left_frame.pack(side="left", fill="y")
        
        self.main_frame = ctk.CTkFrame(self, fg_color="#FFFFFF", width=1040, height=680, corner_radius=0)
        self.main_frame.place(x=240, y=40)

        self.back_btn = ctk.CTkButton(self, 
                               text="\uE72B",
                               font=("Segoe MDL2 Assets", 15),
                               width=30, height=30,
                               fg_color="transparent",
                               text_color="#FFFFFF",
                               hover_color="#CBD5E1",
                               bg_color="#828383",
                               corner_radius=18,
                               command=lambda: controller.show_frame("LoginScreen"))
        self.back_btn.place(x=5, y=5)

        self.add_btn = ctk.CTkButton(self.top_frame, text="Add", font=("Segoe UI Black", 10),
                                    width=60, height=30, command=self.handle_add_action)

        self.delete_btn = ctk.CTkButton(self.top_frame, text="Delete", font=("Segoe UI Black", 10),
                                       width=60, height=30, command=self.handle_delete_action)
        self.delete_btn.place(x=140, y=5)

        self.graph_btn = ctk.CTkButton(self.top_frame, text="Graph 📊", font=("Segoe UI Black", 10),
                                      width=70, height=30, command=self.open_store_graph)

        self.btn_stores = ctk.CTkButton(self.left_frame, text="Stores", font=("Segoe UI", 14, "bold"), 
                                       fg_color="#a09f9f", text_color="black", width=200, height=45,
                                       command=self.show_stores_view)
        self.btn_stores.place(x=20, y=50)

        self.btn_categories = ctk.CTkButton(self.left_frame, text="Categories", font=("Segoe UI", 14, "bold"), 
                                           fg_color="#a09f9f", text_color="black", width=200, height=45,
                                           command=self.show_categories_view)
        self.btn_categories.place(x=20, y=110)

        self.btn_admins = ctk.CTkButton(self.left_frame, text="Admins", font=("Segoe UI", 14, "bold"), 
                                       fg_color="#a09f9f", text_color="black", width=200, height=45,
                                       command=self.show_admins_view)
        self.btn_admins.place(x=20, y=170)

        self.store_frame = tk.Frame(self.main_frame, bg="#FFFFFF")
        self.category_frame = tk.Frame(self.main_frame, bg="#FFFFFF")
        self.admin_frame = tk.Frame(self.main_frame, bg="#FFFFFF")

        self.style = ttk.Style()
        self.style.theme_use("clam")
        self.style.configure("Treeview", 
                         font=("Calibri", 14), 
                         rowheight=30,
                         background="white",
                         fieldbackground="white")
        self.style.configure("Treeview.Heading", 
                         font=("Calibri", 16, "bold"))

        self.create_store_table()
        self.create_category_table()
        self.create_admin_table()

        self.show_stores_view()

    def show_stores_view(self):
        self.current_view = "stores"
        self.category_frame.pack_forget()
        self.admin_frame.pack_forget()
        self.store_frame.pack(fill="both", expand=True)
        self.load_store_data()
        self.add_btn.place_forget()
        self.graph_btn.place(x=210, y=5) 
        self.btn_stores.configure(fg_color="#d3d3d3")
        self.btn_categories.configure(fg_color="#a09f9f")
        self.btn_admins.configure(fg_color="#a09f9f")

    def show_categories_view(self):
        self.current_view = "categories"
        self.store_frame.pack_forget()
        self.admin_frame.pack_forget()
        self.category_frame.pack(fill="both", expand=True)
        self.load_category_data()
        self.add_btn.place(x=70, y=5)
        self.graph_btn.place_forget()
        self.btn_categories.configure(fg_color="#d3d3d3")
        self.btn_stores.configure(fg_color="#a09f9f")
        self.btn_admins.configure(fg_color="#a09f9f")

    def show_admins_view(self):
        self.current_view = "admins"
        self.store_frame.pack_forget()
        self.category_frame.pack_forget()
        self.admin_frame.pack(fill="both", expand=True)
        self.load_admin_data()
        self.add_btn.place(x=70, y=5)
        self.graph_btn.place_forget()
        self.btn_admins.configure(fg_color="#d3d3d3")
        self.btn_stores.configure(fg_color="#a09f9f")
        self.btn_categories.configure(fg_color="#a09f9f")

    def handle_add_action(self):
        if self.current_view == "categories":
            self.add_new_category()
        elif self.current_view == "admins":
            self.add_new_admin()

    def add_new_category(self):
        cat_window = ctk.CTkToplevel(self)
        cat_window.title("Add New Category")
        cat_window.geometry("350x250")
        cat_window.grab_set()

        ctk.CTkLabel(cat_window, text="Category Name:").pack(pady=(20, 5))
        name_entry = ctk.CTkEntry(cat_window, width=200)
        name_entry.pack()

        ctk.CTkLabel(cat_window, text="Description:").pack(pady=(10, 5))
        desc_entry = ctk.CTkEntry(cat_window, width=200)
        desc_entry.pack()

        def save():
            name = name_entry.get().strip()
            desc = desc_entry.get().strip()
            if not name:
                messagebox.showwarning("Warning", "Category name cannot be empty!")
                return
                
            db_manager = categoryDatabaseManager()
            if db_manager.create_category(name, desc):
                self.load_category_data()
                cat_window.destroy()
                messagebox.showinfo("Success", "Category added successfully.")
            else:
                messagebox.showerror("Error", f"Category '{name}' already exists!")
        
        ctk.CTkButton(cat_window, text="Save", fg_color="#0ef30e", text_color="black", command=save).pack(pady=20)

    def add_new_admin(self):
        admin_window = ctk.CTkToplevel(self)
        admin_window.title("Add New Admin")
        admin_window.geometry("350x250")
        admin_window.grab_set()

        ctk.CTkLabel(admin_window, text="Email:").pack(pady=(20, 5))
        email_entry = ctk.CTkEntry(admin_window, width=200)
        email_entry.pack()

        ctk.CTkLabel(admin_window, text="Password:").pack(pady=(10, 5))
        pass_entry = ctk.CTkEntry(admin_window, width=200, show="*")
        pass_entry.pack()

        def save():
            email = email_entry.get().strip()
            password = pass_entry.get().strip()
            if not email or not password:
                messagebox.showwarning("Warning", "Email and password cannot be empty!")
                return

            db_manager = adminDatabaseManager()
            last_id = db_manager.get_last_created_admin_id()
            auto_name = f"Admin_{last_id + 1}"
            
            if db_manager.create_admin(auto_name, email, password):
                self.load_admin_data()
                admin_window.destroy()
                messagebox.showinfo("Success", "Admin added successfully.")
            else:
                messagebox.showerror("Error", "This email is already in use!")
        
        ctk.CTkButton(admin_window, text="Save Admin", fg_color="#0ef30e", text_color="black", command=save).pack(pady=20)

    def load_store_data(self):
        for item in self.store_tree.get_children():
            self.store_tree.delete(item)
        db_manager = storeDatabaseManager()
        stores = db_manager.get_all_stores_as_objects()
        conn = db_manager._get_connection()
        cursor = conn.cursor()
        for store in stores:
            cursor.execute("SELECT SUM(sale_price * sold_quantity), SUM(sold_quantity) FROM Sales WHERE store_id = ?", (store.id,))
            result = cursor.fetchone()
            total_money = result[0] if result and result[0] else 0.0
            total_qty = result[1] if result and result[1] else 0
            self.store_tree.insert("", "end", values=(store.id, store.name, f"{total_money:.2f} ₺", total_qty))
        conn.close()

    def load_category_data(self):
        for item in self.category_tree.get_children():
            self.category_tree.delete(item)
        db_manager = categoryDatabaseManager()
        categories = db_manager.get_all_categories_as_objects()
        conn = db_manager._get_connection()
        cursor = conn.cursor()
        for cat in categories:
            cursor.execute("SELECT SUM(s.sold_quantity) FROM Sales s JOIN Products p ON s.product_id = p.id WHERE p.category_id = ?", (str(cat.id),))
            res = cursor.fetchone()
            total_qty = res[0] if res and res[0] else 0
            self.category_tree.insert("", "end", values=(cat.id, cat.name, total_qty, cat.description))
        conn.close()

    def load_admin_data(self):
        for item in self.admin_tree.get_children():
            self.admin_tree.delete(item)
        db_manager = adminDatabaseManager()
        admins = db_manager.get_all_admins_as_objects()
        for admin in admins:
            self.admin_tree.insert("", "end", values=(admin.id, admin.name, admin.email))

    def create_store_table(self):
        columns = ("id", "name", "total_sales", "total_qty")
        self.store_tree = ttk.Treeview(self.store_frame, columns=columns, show="headings")
        for col, text in zip(columns, ["ID", "Store Name", "Total Income (₺)", "Total Items Sold"]):
            self.store_tree.heading(col, text=text)
            if col == "id":
                self.store_tree.column(col, width=70, minwidth=40, stretch=False, anchor="center")
            else:
                self.store_tree.column(col, width=315, minwidth=100, stretch=True, anchor="w")
        self.store_tree.pack(side="left", fill="both", expand=True)
        scrollbar = ttk.Scrollbar(self.store_frame, orient="vertical", command=self.store_tree.yview)
        self.store_tree.configure(yscrollcommand=scrollbar.set)
        scrollbar.pack(side="right", fill="y")
        

    def create_category_table(self):
        columns = ("id", "name", "total_qty", "desc")
        self.category_tree = ttk.Treeview(self.category_frame, columns=columns, show="headings")
        for col, text in zip(columns, ["ID", "Category Name", "Total Items Sold", "Description"]):
            self.category_tree.heading(col, text=text)
            if col == "id":
                self.category_tree.column(col, width=70, minwidth=40, stretch=False, anchor="center")
            elif col == "name":
                self.category_tree.column(col, width=250, minwidth=100, stretch=True, anchor="w")
            elif col == "total_qty":
                self.category_tree.column(col, width=70, minwidth=100, stretch=True, anchor="w")
            elif col == "desc":
                self.category_tree.column(col, width=620, minwidth=100, stretch=True, anchor="w")
        self.category_tree.pack(side="left", fill="both", expand=True)
        scrollbar = ttk.Scrollbar(self.category_frame, orient="vertical", command=self.category_tree.yview)
        self.category_tree.configure(yscrollcommand=scrollbar.set)
        scrollbar.pack(side="right", fill="y")

    def create_admin_table(self):
        columns = ("id", "name", "email")
        self.admin_tree = ttk.Treeview(self.admin_frame, columns=columns, show="headings")
        for col, text in zip(columns, ["ID", "Admin Name", "Email"]):
            self.admin_tree.heading(col, text=text)
            if col == "id":
                self.admin_tree.column(col, width=70, minwidth=40, stretch=False, anchor="center")
            elif col == "name":
                self.admin_tree.column(col, width=475, minwidth=100, stretch=True, anchor="w")
            elif col == "email":
                self.admin_tree.column(col, width=475, minwidth=100, stretch=True, anchor="w")
        self.admin_tree.pack(side="left", fill="both", expand=True)
        scrollbar = ttk.Scrollbar(self.admin_frame, orient="vertical", command=self.admin_tree.yview)
        self.admin_tree.configure(yscrollcommand=scrollbar.set)
        scrollbar.pack(side="right", fill="y")

    def handle_delete_action(self):
        if self.current_view == "stores": self.delete_selected_store()
        elif self.current_view == "categories": self.delete_selected_category()
        elif self.current_view == "admins": self.delete_selected_admin()

    def delete_selected_store(self):
        selected = self.store_tree.selection()
        if not selected: return
        db_manager = storeDatabaseManager()
        for item in selected:
            db_manager.delete_store(self.store_tree.item(item, 'values')[0])
            self.store_tree.delete(item)

    def delete_selected_category(self):
        selected = self.category_tree.selection()
        if not selected: return
        db_manager = categoryDatabaseManager()
        for item in selected:
            db_manager.delete_category_byId(self.category_tree.item(item, 'values')[0])
            self.category_tree.delete(item)

    def delete_selected_admin(self):
        selected = self.admin_tree.selection()
        if not selected: return
        db_manager = adminDatabaseManager()
        for item in selected:
            admin_id = str(self.admin_tree.item(item, 'values')[0])
            if admin_id == "1":
                messagebox.showerror("Error", "Admin with ID 1 cannot be deleted!")
                continue
            conn = db_manager._get_connection()
            conn.execute("DELETE FROM Admins WHERE id = ?", (admin_id,))
            conn.commit()
            conn.close()
            self.admin_tree.delete(item)

    def open_store_graph(self):
        selected_items = self.store_tree.selection()
        if not selected_items:
            messagebox.showwarning("Warning", "Please select a store to view its graph.")
            return
        store_id = self.store_tree.item(selected_items[0], 'values')[0]
        original_id = Store.active_user_id 
        Store.active_user_id = int(store_id)
        graph_screen = self.controller.show_frame("StoreInfoGraphScreen")
        if hasattr(graph_screen, 'set_context'):
            graph_screen.set_context(previous_page="AdminHomeScreen", original_user_id=original_id)