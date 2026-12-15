import customtkinter as ctk
import tkinter as tk
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure
import os
import geopandas as gpd

from database.databaseManagers.sale_DatabaseManager import saleDatabaseManager
from database.databaseManagers.customer_DatabaseManager import customerDatabaseManager
from database.databaseManagers.product_DatabaseManager import productDatabaseManager

class StoreGraphScreen(ctk.CTkFrame):
    def __init__(self, parent, controller, **kwargs):
        super().__init__(parent, fg_color="#334155", **kwargs)
        self.controller = controller
        self.current_product_id = None
        self.current_product_obj = None 

        self.top_bar = ctk.CTkFrame(self, fg_color="#828383", width=1280, height=40, corner_radius=0)
        self.top_bar.place(x=0, y=0)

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
        self.back_btn.lift()

        self.main_content = ctk.CTkFrame(self, fg_color="#f0f0f0", width=960, height=680, corner_radius=0)
        self.main_content.place(x=160, y=40)
        self.main_content.pack_propagate(False)

        self.top_controls = ctk.CTkFrame(self.main_content, fg_color="transparent")
        self.top_controls.pack(pady=(20, 5), fill="x")

        ctk.CTkLabel(self.top_controls, text="Select a Graph to View:", 
                     font=("Arial", 16, "bold"), text_color="black").pack()
                 
        self.graph_options = [
            "Select...", 
            "Sales by Age Group", 
            "Sales Distribution by Gender (Pie Chart)",
            "Sales by Country (Bar Chart)",
            "Sales by Country (World Map)",
            "Sales Quantity per Order",
            "Sales Trend by Date",
            "Product Price Change Graph (Time Series)"
        ]
        
        self.combo = ctk.CTkComboBox(self.top_controls, values=self.graph_options, 
                                    width=400, height=35, font=("Arial", 12), state="readonly",
                                    command=lambda x: self.draw_graph())
        self.combo.set("Select...")
        self.combo.pack(pady=10)

        self.graph_frame = tk.Frame(self.main_content, bg="white", highlightbackground="#ccc", highlightthickness=1)
        self.graph_frame.pack(fill="both", expand=True, padx=30, pady=(10, 30))
        
        self.placeholder_label = tk.Label(self.graph_frame, text="Please select a graph to view analysis", 
                                          font=("Arial", 12), bg="white", fg="#7f8c8d")
        self.placeholder_label.pack(expand=True)

    def set_product(self, product_id):
        self.current_product_id = product_id
        
        db_p = productDatabaseManager()
        self.current_product_obj = db_p.get_product_by_id(product_id)
        
        self.combo.set("Select...")
        for widget in self.graph_frame.winfo_children():
            widget.destroy()

    def go_back(self):
        if self.current_product_id and self.current_product_obj:
            target = self.controller.show_frame("StoreProductScreen")
            
            p = self.current_product_obj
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
            target.load_product_details(product_data)
        else:
            self.controller.show_frame("StoreHomeScreen")

    def get_country_from_phone(self, phone):
        if not phone: return "Unknown"
        phone = str(phone).strip()
        if not phone.startswith('+'): phone = '+' + phone

        country_codes = {
            '+1': 'United States of America', '+7': 'Russia', '+20': 'Egypt', '+27': 'South Africa',
            '+30': 'Greece', '+31': 'Netherlands', '+32': 'Belgium', '+33': 'France',
            '+34': 'Spain', '+39': 'Italy', '+41': 'Switzerland', '+43': 'Austria',
            '+44': 'United Kingdom', '+46': 'Sweden', '+47': 'Norway', '+48': 'Poland',
            '+49': 'Germany', '+52': 'Mexico', '+54': 'Argentina', '+55': 'Brazil',
            '+56': 'Chile', '+57': 'Colombia', '+61': 'Australia', '+62': 'Indonesia',
            '+63': 'Philippines', '+64': 'New Zealand', '+65': 'Singapore', '+66': 'Thailand',
            '+81': 'Japan', '+82': 'South Korea', '+84': 'Vietnam', '+86': 'China',
            '+90': 'Turkey', '+91': 'India', '+92': 'Pakistan', '+98': 'Iran',
            '+234': 'Nigeria', '+351': 'Portugal', '+353': 'Ireland', '+358': 'Finland',
            '+966': 'Saudi Arabia', '+971': 'United Arab Emirates'
        }
        for code in sorted(country_codes.keys(), key=len, reverse=True):
            if phone.startswith(code):
                return country_codes[code]
        return "Other"

    def draw_graph(self):
        for widget in self.graph_frame.winfo_children():
            widget.destroy()

        selection = self.combo.get()
        if selection == "Select...": return

        db_sale = saleDatabaseManager()
        db_customer = customerDatabaseManager()
        all_sales = db_sale.get_all_sales_as_objects()
        
        if self.current_product_id is not None:
            sales = [s for s in all_sales if s.product_id == self.current_product_id]
        else:
            sales = all_sales

        if not sales:
            tk.Label(self.graph_frame, text="No sales data found for this product.", 
                     font=("Arial", 16), bg="white", fg="red").pack(expand=True)
            return

        fig = Figure(figsize=(9.5, 6), dpi=100)
        ax = fig.add_subplot(111)

        if selection == "Sales by Age Group":
            age_data = {}
            for sale in sales:
                customer = db_customer.get_customer_by_id(sale.customer_id)
                if customer:
                    age = int(customer.age)
                    age_data[age] = age_data.get(age, 0) + sale.quantity
            ages = sorted(age_data.keys())
            quantities = [age_data[a] for a in ages]
            ax.bar(ages, quantities, color='#3498db', edgecolor='black')
            ax.set_title("Sales by Customer Age Group", fontsize=14, fontweight="bold")
            ax.set_xlabel("Customer Age", fontsize=12)
            ax.set_ylabel("Total Sales Quantity", fontsize=12)
            ax.grid(axis='y', linestyle='--', alpha=0.7)

        elif selection == "Sales Distribution by Gender (Pie Chart)":
            gender_data = {"Male": 0, "Female": 0, "Other": 0}
            for sale in sales:
                customer = db_customer.get_customer_by_id(sale.customer_id)
                if customer:
                    gen = str(customer.gender).capitalize()
                    gender_data[gen if gen in gender_data else "Other"] += sale.quantity
            labels = [k for k, v in gender_data.items() if v > 0]
            values = [gender_data[l] for l in labels]
            ax.pie(values, labels=labels, autopct='%1.1f%%', startangle=140, colors=['#3498db', '#e74c3c', '#95a5a6'], shadow=True)
            ax.set_title("Total Sales Distribution by Gender", fontsize=14, fontweight="bold")

        elif selection == "Sales by Country (Bar Chart)":
            country_data = {}
            for sale in sales:
                customer = db_customer.get_customer_by_id(sale.customer_id)
                if customer:
                    country = self.get_country_from_phone(customer.phone)
                    country_data[country] = country_data.get(country, 0) + sale.quantity
            sorted_c = sorted(country_data.items(), key=lambda x: x[1], reverse=True)
            ax.bar([x[0] for x in sorted_c], [x[1] for x in sorted_c], color='#2ecc71', edgecolor='black')
            ax.set_title("Total Sales Quantity by Country", fontsize=14, fontweight="bold")
            ax.set_xlabel("Country", fontsize=12)
            ax.set_ylabel("Total Sales Quantity", fontsize=12)
            ax.tick_params(axis='x', rotation=45)
            ax.grid(axis='y', linestyle='--', alpha=0.7)

        elif selection == "Sales by Country (World Map)":
            country_data = {}
            for sale in sales:
                customer = db_customer.get_customer_by_id(sale.customer_id)
                if customer:
                    country = self.get_country_from_phone(customer.phone)
                    country_data[country] = country_data.get(country, 0) + sale.quantity
            current_dir = os.path.dirname(os.path.abspath(__file__))
            map_path = os.path.join(current_dir, "world_map.geojson")
            if os.path.exists(map_path):
                world = gpd.read_file(map_path)
                world['sales'] = world['name'].map(country_data).fillna(0)
                world.plot(column='sales', ax=ax, legend=True, legend_kwds={'shrink': 0.6}, cmap='YlOrRd', missing_kwds={'color': 'lightgrey'})
                ax.set_title("World Map - Total Sales Distribution", fontsize=14, fontweight="bold")
                ax.set_axis_off()

        elif selection == "Sales Quantity per Order":
            qty_data = {}
            for sale in sales:
                qty_data[sale.quantity] = qty_data.get(sale.quantity, 0) + 1
            qtys = sorted(qty_data.keys())
            ax.bar([str(q) for q in qtys], [qty_data[q] for q in qtys], color='#9b59b6', edgecolor='black')
            ax.set_title("Order Frequency by Sales Quantity", fontsize=14, fontweight="bold")
            ax.set_xlabel("Order Quantity", fontsize=12)
            ax.set_ylabel("Order Count", fontsize=12)
            ax.grid(axis='y', linestyle='--', alpha=0.7)

        elif selection == "Sales Trend by Date":
            date_data = {}
            for sale in sales:
                if sale.sale_date:
                    d = str(sale.sale_date)[:7]
                    date_data[d] = date_data.get(d, 0) + sale.quantity
            sorted_m = sorted(date_data.keys())
            ax.plot(sorted_m, [date_data[m] for m in sorted_m], marker='o', color='#e67e22', linewidth=2)
            ax.set_title("Monthly Sales Trend", fontsize=14, fontweight="bold")
            ax.set_xlabel("Month (Year-Month)", fontsize=12)
            ax.set_ylabel("Total Sales Quantity", fontsize=12)
            ax.tick_params(axis='x', rotation=45)
            ax.grid(True, linestyle='--', alpha=0.7)

        elif selection == "Product Price Change Graph (Time Series)":
            date_price = {}
            for sale in sales:
                if sale.sale_date:
                    d = str(sale.sale_date)[:7]
                    unit_price = float(sale.sale_price) / (float(sale.quantity) if sale.quantity else 1.0)
                    if d not in date_price: date_price[d] = []
                    date_price[d].append(unit_price)
            if date_price:
                sorted_m = sorted(date_price.keys())
                avgs = [sum(date_price[m])/len(date_price[m]) for m in sorted_m]
                ax.plot(sorted_m, avgs, marker='s', color='#c0392b', linewidth=2)
                ax.set_title(f"Unit Price History \n*Calculated from Order Totals", fontsize=14, fontweight="bold")
                ax.set_xlabel("Month (Year-Month)", fontsize=12)
                ax.set_ylabel("Unit Price (TL)", fontsize=12)
                ax.tick_params(axis='x', rotation=45)
                ax.grid(True, linestyle='--', alpha=0.7)

        fig.tight_layout()
        canvas = FigureCanvasTkAgg(fig, master=self.graph_frame)
        canvas.draw()
        canvas.get_tk_widget().pack(fill="both", expand=True)