import customtkinter as ctk
import tkinter as tk
import io
import time
import random
import json
from tkinter import messagebox
from PIL import Image, ImageTk
from backend.models import Customer
from database.databaseManagers.customer_DatabaseManager import customerDatabaseManager
from database.databaseManagers.product_DatabaseManager import productDatabaseManager
from database.databaseManagers.sale_DatabaseManager import saleDatabaseManager

class CustomerCartScreen(ctk.CTkFrame):
    def __init__(self, parent, controller, **kwargs):
        super().__init__(parent, fg_color="#334155", **kwargs)
        self.controller = controller
        self.previous_page = "CustomerHomeScreen"
        
       
        self.top_frame = ctk.CTkFrame(self, fg_color="#828383", width=1280, height=40, corner_radius=0)
        self.top_frame.place(x=0, y=0)
        self.top_frame.lift()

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
        
        self.price_lbl = ctk.CTkLabel(self, text="0.00 TL", text_color="#86ee55", 
                                     font=("Arial", 26, "bold"), fg_color="transparent")
        self.price_lbl.place(x=780, y=82)

        self.buy_btn = ctk.CTkButton(self, text="Buy Now", font=("Arial", 18, "bold"), 
                                    fg_color="#e67e22", hover_color="#d35400", 
                                    width=120, height=45, command=self.buy_cart_items)
        self.buy_btn.place(x=1000, y=78)

       
        ctk.CTkLabel(self, text="Coupon:", font=("Arial", 14, "bold"), 
                     text_color="white", fg_color="transparent").place(x=160, y=85)
        self.cupon_entry = ctk.CTkEntry(self, width=160, height=40, placeholder_text="CODE123")
        self.cupon_entry.place(x=230, y=80)
        
        self.apply_cupon_btn = ctk.CTkButton(self, text="✔️", width=40, height=40, 
                                            fg_color="#e67e22", command=self.check_cupon)
        self.apply_cupon_btn.place(x=400, y=80)
        
        self.scroll_container = ctk.CTkScrollableFrame(self, fg_color="white", width=960, height=540, 
                                                       corner_radius=10)
        self.scroll_container.place(x=160, y=140)

        self.load_cart_data()

    def load_cart_data(self, source_page="CustomerHomeScreen", backup_product=None, backup_source=None):
        self.previous_page = source_page
        self.backup_product = backup_product  
        self.backup_source = backup_source
        
        for widget in self.scroll_container.winfo_children():
            widget.destroy()

        db_customer = customerDatabaseManager()
        db_product = productDatabaseManager()
        
        user_id = Customer.active_user_id
        if user_id is None or user_id == -1:
            return

        customer_obj = db_customer.get_customer_by_id(user_id)
        if not customer_obj:
            return

        raw_cart = customer_obj.cart
        cart_dict = {}

      
        if isinstance(raw_cart, dict):
            cart_dict = raw_cart
        elif isinstance(raw_cart, list):
            for i in range(0, len(raw_cart), 2):
                cart_dict[raw_cart[i]] = raw_cart[i+1]
        elif isinstance(raw_cart, str):
            try:
                cart_dict = json.loads(raw_cart)
            except:
                cart_dict = {}

        if cart_dict:
            for product_id, quantity in cart_dict.items():
                product_data = db_product.get_product_by_id(product_id)
                if product_data:
                    self.create_item_card({
                        'id': product_id,
                        'name': product_data.name,
                        'price': product_data.price,
                        'quantity': quantity,
                        'obj': product_data
                    })
        
        self.update_total_price()

    def create_item_card(self, item):
        card = ctk.CTkFrame(self.scroll_container, width=900, height=100, fg_color="#f9f9f9", 
                            border_color="#ddd", border_width=1, corner_radius=8)
        card.pack_propagate(False)
        card.pack(pady=8, padx=10)
        
        card.product_id = item['id']
        card.original_price = float(item['price'])
        card.price_val = float(item['price'])
        card.coupon_code = getattr(item['obj'], 'coupon_code', '')
        card.discount_rate = getattr(item['obj'], 'discount_rate', 0.0)

        # Görsel
        try:
            image_stream = io.BytesIO(item['obj'].image)
            pil_img = Image.open(image_stream).resize((80, 80), Image.Resampling.LANCZOS)
            img_photo = ctk.CTkImage(light_image=pil_img, size=(80, 80))
            img_lbl = ctk.CTkLabel(card, image=img_photo, text="", cursor="hand2")
            img_lbl.image = img_photo
            img_lbl.pack(side="left", padx=15)
            img_lbl.bind("<Button-1>", lambda e: self.go_to_product(item['obj']))
        except:
            ctk.CTkLabel(card, text="No Image").pack(side="left", padx=15)

        
        ctk.CTkLabel(card, text=item['name'], font=("Arial", 15, "bold"), text_color="black").pack(side="left", padx=10)

       
        action_area = ctk.CTkFrame(card, fg_color="transparent")
        action_area.pack(side="right", padx=20)

        price_lbl = ctk.CTkLabel(action_area, text=f"{(card.price_val * item['quantity']):.2f} TL", 
                                 font=("Arial", 15, "bold"), text_color="#27ae60")
        price_lbl.pack(side="right", padx=15)
        card.price_lbl_ref = price_lbl 

        
        qty_frame = ctk.CTkFrame(action_area, fg_color="transparent")
        qty_frame.pack(side="right")

        def modify_qty(amt):
            current = int(qty_val.cget("text"))
            new_qty = current + amt
            
            
            max_stock = getattr(item['obj'], 'quantity', 0) 
            if amt > 0 and new_qty > max_stock:
                messagebox.showwarning("No Stock", f"Only {max_stock} product exist.")
                return

            if new_qty >= 1:
                qty_val.configure(text=str(new_qty))
                self.update_db_quantity(item['id'], new_qty)
                price_lbl.configure(text=f"{(card.price_val * new_qty):.2f} TL")
                self.update_total_price()
            else:
                if messagebox.askyesno("Remove", "Remove this item?"):
                    self.update_db_quantity(item['id'], 0)
                    card.destroy()
                    self.update_total_price()

        ctk.CTkButton(qty_frame, text="-", width=30, height=30, command=lambda: modify_qty(-1)).pack(side="left")
        qty_val = ctk.CTkLabel(qty_frame, text=str(item['quantity']), font=("Arial", 13, "bold"), text_color="black", width=40)
        qty_val.pack(side="left")
        card.qty_label = qty_val
        ctk.CTkButton(qty_frame, text="+", width=30, height=30, command=lambda: modify_qty(1)).pack(side="left")

    def update_db_quantity(self, p_id, new_qty):
        db = customerDatabaseManager()
        customer = db.get_customer_by_id(Customer.active_user_id)
        
        if customer is None:
            print("[HATA] Kullanıcı DB'den çekilemedi! Veri bozulmuş olabilir.")
            return

        raw_cart = customer.cart
        
        import json
        import ast

        
        if isinstance(raw_cart, list):
            if new_qty > 0:
                found = False
                for i in range(0, len(raw_cart), 2):
                    if raw_cart[i] == p_id:
                        raw_cart[i+1] = new_qty
                        found = True
                        break
                if not found:
                    raw_cart.extend([p_id, new_qty])
            else:
                new_cart = []
                for i in range(0, len(raw_cart), 2):
                    if raw_cart[i] != p_id:
                        new_cart.extend([raw_cart[i], raw_cart[i+1]])
                raw_cart = new_cart
                
            db.update_customer_cart(Customer.active_user_id, raw_cart)
            
       
        else:
            cart_dict = {}
            is_string = isinstance(raw_cart, str)
            
            if isinstance(raw_cart, dict):
                cart_dict = raw_cart
            elif is_string:
                try: 
                    cart_dict = json.loads(raw_cart)
                except json.JSONDecodeError:
                    try:
                        cart_dict = ast.literal_eval(raw_cart)
                        print("[SİSTEM] Bozulmuş sepet formatı otomatik olarak onarıldı.")
                    except:
                        pass
                
           
            if new_qty > 0:
                cart_dict[p_id] = new_qty
            else:
                cart_dict.pop(p_id, None)
                
            if is_string:
                data_to_save = json.dumps(cart_dict)
            else:
                data_to_save = cart_dict
                
            db.update_customer_cart(Customer.active_user_id, data_to_save)

    def check_cupon(self):
        code = self.cupon_entry.get().strip().lower()
        applied = False
        for card in self.scroll_container.winfo_children():
            if hasattr(card, "coupon_code"):
                if card.coupon_code.lower() == code and code != "":
                    discount = card.original_price * (card.discount_rate / 100.0)
                    card.price_val = max(0, card.original_price - discount)
                    card.price_lbl_ref.configure(text_color="#e74c3c")
                    applied = True
                else:
                    card.price_val = card.original_price
                    card.price_lbl_ref.configure(text_color="#27ae60")
                qty = int(card.qty_label.cget("text"))
                card.price_lbl_ref.configure(text=f"{(card.price_val * qty):.2f} TL")
        self.update_total_price()
        
        if applied:
            messagebox.showinfo("Success", f"Coupon '{code}' applied successfully!")
        else:
            messagebox.showerror("Error", "Invalid coupon code or not applicable.")

    def update_total_price(self):
        total = 0.0
        for card in self.scroll_container.winfo_children():
            if hasattr(card, "price_val"):
                total += card.price_val * int(card.qty_label.cget("text"))
        self.price_lbl.configure(text=f"{total:.2f} TL")

    def buy_cart_items(self):
        db_sale = saleDatabaseManager()
        db_customer = customerDatabaseManager()
        db_product = productDatabaseManager()
        
        customer_obj = db_customer.get_customer_by_id(Customer.active_user_id)
        raw_cart = customer_obj.cart
        cart_dict = {}

        
        if isinstance(raw_cart, dict):
            cart_dict = raw_cart
        elif isinstance(raw_cart, list):
            for i in range(0, len(raw_cart), 2):
                cart_dict[raw_cart[i]] = raw_cart[i+1]
        elif isinstance(raw_cart, str):
            try: cart_dict = json.loads(raw_cart)
            except: pass

        if not cart_dict: 
            messagebox.showwarning("Warning", "Your cart is empty!")
            return
        
       
        formatted_date = time.strftime("%Y%m%d-%H%M") 
        order_id = f"ORD-{formatted_date}-{random.randint(10,99)}"

        prices = {c.product_id: c.price_val for c in self.scroll_container.winfo_children() if hasattr(c, "product_id")}

        for p_id, qty in cart_dict.items():
            p_data = db_product.get_product_by_id(p_id)
            if p_data:
                final_p = prices.get(p_id, p_data.price)
                db_sale.add_sale(Customer.active_user_id, p_id, p_data.store_id, final_p, qty, order_id)
                for _ in range(qty): 
                    db_product.reduce_product_by_productId(p_id, p_data.store_id)

        db_customer.clear_customer_cart(Customer.active_user_id)
        self.load_cart_data()
        self.cupon_entry.delete(0, 'end')
        messagebox.showinfo("Success", f"Purchase successful!\nOrder ID: {order_id}")


    def go_to_product(self, product_obj):
        target = self.controller.show_frame("CustomerProductScreen")
        target.load_product_details(product_obj, source_page="CustomerCartScreen")

    def go_back(self):
        target = self.controller.show_frame(self.previous_page)
        if self.previous_page == "CustomerProductScreen":
            target.load_product_details(self.backup_product, source_page=self.backup_source)