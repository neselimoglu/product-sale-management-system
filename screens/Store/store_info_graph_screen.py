import customtkinter as ctk
import tkinter as tk
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure
import os
import geopandas as gpd

from database.databaseManagers.sale_DatabaseManager import saleDatabaseManager
from database.databaseManagers.customer_DatabaseManager import customerDatabaseManager
from database.databaseManagers.product_DatabaseManager import productDatabaseManager
from database.databaseManagers.category_DatabaseManager import categoryDatabaseManager
from backend.models import Store

class StoreInfoGraphScreen(ctk.CTkFrame):
    def __init__(self, parent, controller, **kwargs):
        super().__init__(parent, fg_color="#334155", **kwargs)
        self.controller = controller
        
        self.previous_page = "StoreHomeScreen"
        self.original_user_id = None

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

        ctk.CTkLabel(self.top_controls, text="Store General Performance Analysis", 
                     font=("Arial", 18, "bold"), text_color="#2c3e50").pack()
        
        self.graph_options = [
            "Please Select a Graph...",
            "Sales Distribution by Category",
            "Top Selling Products (Top 5)",
            "Customer Age Group Distribution",
            "Customer Gender Ratio (Pie Chart)",
            "Sales Performance by Country",
            "Sales by Country (World Map)",
            "Monthly Sales Trend (Time Series)"
        ]
        
        self.combo = ctk.CTkComboBox(self.top_controls, values=self.graph_options, 
                                    font=("Arial", 12), width=400, height=35, state="readonly",
                                    command=self.draw_graph_ctk) 
        self.combo.set("Please Select a Graph...")
        self.combo.pack(pady=10)

        self.graph_frame = tk.Frame(self.main_content, bg="white", highlightbackground="#ccc", highlightthickness=1)
        self.graph_frame.pack(fill="both", expand=True, padx=30, pady=(10, 30))
        
        self.placeholder_label = tk.Label(self.graph_frame, text="Please select a graph to view analysis", 
                                          font=("Arial", 12), bg="white", fg="#7f8c8d")
        self.placeholder_label.pack(expand=True)

    def set_context(self, previous_page, original_user_id=None):
        self.previous_page = previous_page
        self.original_user_id = original_user_id
        
        self.combo.set("Please Select a Graph...")
        for widget in self.graph_frame.winfo_children():
            widget.destroy()

    def go_back(self):
        if self.original_user_id is not None:
            Store.active_user_id = self.original_user_id
            self.original_user_id = None
        self.controller.show_frame(self.previous_page)

    def draw_graph_ctk(self, selection):
        self.draw_graph()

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
            if phone.startswith(code): return country_codes[code]
        return "Other"

    def draw_graph(self):
        for widget in self.graph_frame.winfo_children():
            widget.destroy()

        selection = self.combo.get()
        if selection == "Please Select a Graph...": return

        db_sale = saleDatabaseManager()
        db_customer = customerDatabaseManager()
        db_product = productDatabaseManager()
        db_cat = categoryDatabaseManager()

        store_id = Store.active_user_id
        all_sales = db_sale.get_all_sales_as_objects()
        
        store_sales = []
        for s in all_sales:
            prod = db_product.get_product_by_id(s.product_id)
            if prod and prod.store_id == store_id:
                store_sales.append(s)

        if not store_sales:
            tk.Label(self.graph_frame, text="No sales data found for this store yet.", 
                     font=("Arial", 14), bg="white", fg="red").pack(expand=True)
            return

        fig = Figure(figsize=(9, 5.5), dpi=100)
        ax = fig.add_subplot(111)

        if selection == "Sales Distribution by Category":
            cat_stats = {}
            for sale in store_sales:
                prod = db_product.get_product_by_id(sale.product_id)
                if prod and prod.category_id:
                    for c_id in prod.category_id:
                        c_obj = db_cat.get_category_by_id(c_id)
                        c_name = c_obj.name if c_obj else f"Category {c_id}"
                        cat_stats[c_name] = cat_stats.get(c_name, 0) + sale.quantity
            ax.bar(cat_stats.keys(), cat_stats.values(), color='#9b59b6', edgecolor='black')
            ax.set_title("Total Sales Quantity by Category", fontsize=13, fontweight="bold")
            ax.tick_params(axis='x', rotation=45) 

        elif selection == "Top Selling Products (Top 5)":
            p_stats = {}
            for sale in store_sales:
                prod = db_product.get_product_by_id(sale.product_id)
                p_name = prod.name if prod else f"ID: {sale.product_id}"
                p_stats[p_name] = p_stats.get(p_name, 0) + sale.quantity
            top_5 = sorted(p_stats.items(), key=lambda x: x[1], reverse=True)[:5]
            ax.barh([x[0] for x in top_5], [x[1] for x in top_5], color='#3498db')
            ax.invert_yaxis()
            ax.set_title("Your Top Selling Products", fontsize=13, fontweight="bold")

        elif selection == "Customer Age Group Distribution":
            age_stats = {}
            for sale in store_sales:
                cust = db_customer.get_customer_by_id(sale.customer_id)
                if cust:
                    age = int(cust.age)
                    age_stats[age] = age_stats.get(age, 0) + sale.quantity
            ages = sorted(age_stats.keys())
            ax.bar(ages, [age_stats[a] for a in ages], color='#f1c40f')
            ax.set_title("Customer Age Distribution", fontsize=13, fontweight="bold")

        elif selection == "Customer Gender Ratio (Pie Chart)":
            g_data = {"Male": 0, "Female": 0, "Other": 0}
            for sale in store_sales:
                cust = db_customer.get_customer_by_id(sale.customer_id)
                if cust:
                    g = str(cust.gender).capitalize()
                    g_data[g if g in g_data else "Other"] += sale.quantity
            labels = [k for k, v in g_data.items() if v > 0]
            ax.pie([g_data[l] for l in labels], labels=labels, autopct='%1.1f%%', colors=['#3498db', '#e74c3c', '#95a5a6'])
            ax.set_title("Customer Gender Distribution")

        elif selection == "Sales Performance by Country":
            country_stats = {}
            for sale in store_sales:
                cust = db_customer.get_customer_by_id(sale.customer_id)
                if cust:
                    country = self.get_country_from_phone(cust.phone)
                    country_stats[country] = country_stats.get(country, 0) + sale.quantity
            ax.bar(country_stats.keys(), country_stats.values(), color='#e67e22')
            ax.set_title("Order Distribution by Country")
            ax.tick_params(axis='x', rotation=45) 

        elif selection == "Sales by Country (World Map)":
            country_data = {}
            for sale in store_sales:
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
            else:
                ax.text(0.5, 0.5, "world_map.geojson not found", ha='center', va='center')

        elif selection == "Monthly Sales Trend (Time Series)":
            trend = {}
            for sale in store_sales:
                if sale.sale_date:
                    parts = str(sale.sale_date).split("-")
                    year_short = parts[0][-2:] 
                    month_val = parts[1]      
                    formatted_date = f"{year_short}-{month_val}" 
                    trend[formatted_date] = trend.get(formatted_date, 0) + sale.quantity
            sorted_months = sorted(trend.keys())
            ax.plot(sorted_months, [trend[m] for m in sorted_months], marker='o', color='#2ecc71', linewidth=3)
            ax.set_title("Monthly Sales Trend", fontsize=13, fontweight="bold")
            ax.set_xlabel("Date (YY-MM)")
            ax.set_ylabel("Sales Quantity")
            ax.tick_params(axis='x', rotation=45) 
            ax.grid(True, alpha=0.3)

        fig.tight_layout()
        canvas = FigureCanvasTkAgg(fig, master=self.graph_frame)
        canvas.draw()
        canvas.get_tk_widget().pack(fill="both", expand=True)