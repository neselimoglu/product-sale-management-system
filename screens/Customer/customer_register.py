import customtkinter as ctk
import tkinter as tk
from backend.gui_backend import funcitons as fn
import backend.manage.manage_customer as customer
from database.databaseManagers.customer_DatabaseManager import customerDatabaseManager
from backend.models import Customer

class CustomerRegisterScreen(ctk.CTkFrame):
    def __init__(self, parent, controller, **kwargs):
        super().__init__(parent, fg_color="#334155", **kwargs)
        self.controller = controller
        self.mode = "register"
        self.previous_page = "CustomerHomeScreen"

        # Panels
        ctk.CTkFrame(self, fg_color="#E2E8F0", width=480, height=720, corner_radius=0).place(x=400, y=0)

        u = 40  # Unit Size

        # Title
        self.lbl_title = ctk.CTkLabel(self, text="REGISTER", font=("Calibri", 32, "bold"), 
                                     fg_color="#E2E8F0", text_color="#1E293B", width=6*u, height=2*u)
        self.lbl_title.place(x=520, y=40)

        self.setup_form(u)

        # Back Button
        self.back_btn = ctk.CTkButton(self, 
                               text="\uE72B",             
                               font=("Segoe MDL2 Assets", 15),
                               width=35, height=35,
                               fg_color="transparent",    
                               text_color="#334155",     
                               hover_color="#CBD5E1",     
                               bg_color="#E2E8F0",       
                               corner_radius=18,          
                               command=self.handle_back)
        self.back_btn.place(x=410, y=10)

        # Main button (Register/Update)
        self.btn_action = ctk.CTkButton(self, 
                                        text="Register",
                                        font=("Segoe UI", 16, "bold"),
                                        fg_color="#10B981",
                                        text_color="#F8FAFC",
                                        hover_color="#059669",
                                        corner_radius=10,
                                        bg_color="#E2E8F0",
                                        cursor="hand2",
                                        width=4*u, height=u,
                                       command=self.handle_submit)
        self.btn_action.place(x=560, y=650)

    def setup_form(self, u):
        entry_kwargs = {"font": ("Segoe UI", 16),"bg_color": "#E2E8F0","fg_color": "#FFFFFF", "text_color": "#1E293B", 
                        "border_color": "#CBD5E1", "border_width": 2, "corner_radius": 10, "width": 8*u, "height": u}
        
        # Name
        ctk.CTkLabel(self, text="Name:", font=("Calibri", 16), fg_color="#E2E8F0", text_color="#1E293B", anchor="w", width=120, height=40).place(x=440, y=160)
        self.entry_name = ctk.CTkEntry(self, **entry_kwargs)
        self.entry_name.place(x=520, y=160)
        self.error_label_name = ctk.CTkLabel(self, text="", font=("Arial", 30), fg_color="#E2E8F0", text_color="#E11D48")
        self.error_label_name.place(x=410, y=160)

        # Surname
        ctk.CTkLabel(self, text="Surname:", font=("Calibri", 16), fg_color="#E2E8F0", text_color="#1E293B", anchor="w", width=120, height=40).place(x=440, y=210)
        self.entry_surname = ctk.CTkEntry(self, **entry_kwargs)
        self.entry_surname.place(x=520, y=210)
        self.error_label_surname = ctk.CTkLabel(self, text="", font=("Arial", 30), fg_color="#E2E8F0", text_color="#DC2626")
        self.error_label_surname.place(x=410, y=210)

        # Email
        ctk.CTkLabel(self, text="Email:", font=("Calibri", 16), fg_color="#E2E8F0", text_color="#1E293B", anchor="w", width=120, height=40).place(x=440, y=260)
        self.entry_email = ctk.CTkEntry(self, **entry_kwargs)
        self.entry_email.place(x=520, y=260)
        self.error_label_email = ctk.CTkLabel(self, text="", font=("Arial", 30), fg_color="#E2E8F0", text_color="#DC2626")
        self.error_label_email.place(x=410, y=260)

        # Password
        ctk.CTkLabel(self, text="Password:", font=("Calibri", 16), fg_color="#E2E8F0", text_color="#1E293B", anchor="w", width=120, height=40).place(x=440, y=310)
        self.entry_pass = ctk.CTkEntry(self, show="*", **entry_kwargs)
        self.entry_pass.place(x=520, y=310)
        self.error_label_password = ctk.CTkLabel(self, text="", font=("Arial", 30), fg_color="#E2E8F0", text_color="#DC2626")
        self.error_label_password.place(x=410, y=310)

        # Gender
        ctk.CTkLabel(self, text="Gender:", font=("Calibri", 16), fg_color="#E2E8F0", text_color="#1E293B", anchor="w", width=120, height=40).place(x=440, y=360)
        self.combo_gender = ctk.CTkComboBox(self, values=["Male", "Female", "Other"], bg_color="#E2E8F0", fg_color="#FFFFFF", text_color="#1E293B",border_color="#CBD5E1", border_width=1, corner_radius=10, state="readonly", width=3*u, height=u)
        self.combo_gender.place(x=520, y=360)
        self.error_label_gender = ctk.CTkLabel(self, text="", font=("Arial", 30), fg_color="#E2E8F0", text_color="#DC2626")
        self.error_label_gender.place(x=410, y=360)

        # Age
        ctk.CTkLabel(self, text="Age:", font=("Calibri", 16), fg_color="#E2E8F0", text_color="#1E293B", anchor="w", width=120, height=40).place(x=700, y=360)
        self.entry_age = ctk.CTkEntry(self, font=("Segoe UI", 14), bg_color="#E2E8F0", fg_color="#FFFFFF", text_color="#1E293B",border_color="#CBD5E1", border_width=1, corner_radius=10, width=2*u, height=u)
        self.entry_age.place(x=760, y=360)
        self.error_label_age = ctk.CTkLabel(self, text="", font=("Arial", 30), fg_color="#E2E8F0", text_color="#DC2626")
        self.error_label_age.place(x=680, y=360)

        # Address
        ctk.CTkLabel(self, text="Address:", font=("Calibri", 16), fg_color="#E2E8F0", text_color="#1E293B", anchor="w", width=120, height=40).place(x=440, y=410)
        self.text_address = ctk.CTkTextbox(self, font=("Segoe UI", 14), fg_color="#FFFFFF", bg_color="#E2E8F0", text_color="#1E293B", 
                                         border_color="#CBD5E1", border_width=1, corner_radius=10, width=8*u, height=2*u)
        self.text_address.place(x=520, y=410)
        self.error_label_address = ctk.CTkLabel(self, text="", font=("Arial", 30), fg_color="#E2E8F0", text_color="#DC2626")
        self.error_label_address.place(x=410, y=410)

        # Phone
        ctk.CTkLabel(self, text="Phone:", font=("Calibri", 16), fg_color="#E2E8F0", text_color="#1E293B", anchor="w", width=120, height=40).place(x=440, y=500)
        self.entry_phone = ctk.CTkEntry(self, **entry_kwargs)
        self.entry_phone.place(x=520, y=500)
        self.error_label_phone = ctk.CTkLabel(self, text="", font=("Arial", 30), fg_color="#E2E8F0", text_color="#DC2626")
        self.error_label_phone.place(x=410, y=500)

    def set_mode(self, mode_index, user_data=None, source_page="CustomerHomeScreen"):
        self.mode_index = mode_index
        self.previous_page = source_page
        
        if mode_index == 1:
            self.mode = "info"
            self.lbl_title.configure(text="INFO")
            self.btn_action.configure(text="Update", fg_color="#3B82F6", hover_color="#2563EB")
            
            if user_data:
                self.clear_form()
                self.fill_form(user_data)
            else:
                dummy_data = {"first_name": "xxx", "last_name": "xxx", "email": "xxx@xxx.com", "password": "xxx", "gender": "Male", "age": "xxx", "address": "xxx", "phone": "xxx"}
                self.fill_form(dummy_data)
            
            self.entry_email.configure(state="readonly")
        else:
            self.mode = "register"
            self.lbl_title.configure(text="REGISTER")
            self.btn_action.configure(text="Register", fg_color="#10B981", hover_color="#059669")
            self.entry_email.configure(state="normal")
            self.clear_form()

    def fill_form(self, data):
        self.entry_name.insert(0, data.get('first_name', ''))
        self.entry_surname.insert(0, data.get('last_name', ''))
        self.entry_email.insert(0, data.get('email', ''))
        self.entry_pass.insert(0, data.get('password', ''))
        self.combo_gender.set(data.get('gender', ''))
        self.entry_age.insert(0, data.get('age', ''))
        self.text_address.insert("1.0", data.get('address', ''))
        self.entry_phone.insert(0, data.get('phone', ''))
    
    def clear_form(self):
        self.entry_name.delete(0, tk.END)
        self.entry_surname.delete(0, tk.END)
        self.entry_email.delete(0, tk.END)
        self.entry_pass.delete(0, tk.END)
        self.entry_age.delete(0, tk.END)
        self.entry_phone.delete(0, tk.END)
        self.text_address.delete("1.0", tk.END)
        self.combo_gender.set('Male')

    def handle_back(self):
        if self.mode == "info":
            self.controller.show_frame(self.previous_page)
        else:
            self.controller.show_frame("LoginScreen")

    def handle_submit(self):
        name = self.entry_name.get() 
        surname = self.entry_surname.get()
        email = self.entry_email.get()
        password = self.entry_pass.get()
        gender = self.combo_gender.get()
        age = self.entry_age.get()
        address = self.text_address.get("1.0", "end-1c")
        
        if self.mode == "info":
            db_customer = customerDatabaseManager()
            active_user = db_customer.get_customer_by_id(Customer.active_user_id)
            phone = active_user.phone
        else:
            phone = self.entry_phone.get()

        message = fn.validate_registration_customer(name, surname, email, password, gender, age, address, phone)
        mistake = False

        fields = {
            "first_name": self.error_label_name,
            "last_name": self.error_label_surname,
            "email": self.error_label_email,
            "password": self.error_label_password,
            "gender": self.error_label_gender,
            "age": self.error_label_age,
            "address": self.error_label_address,
            "phone": self.error_label_phone
        }

        for key, label in fields.items():
            if key in message:
                label.configure(text="*")
                mistake = True
            else:
                label.configure(text="")

        if not mistake:
            if self.mode == "register":
                mail_check = customer.create_new_customer(name, surname, email, password, gender, age, address, phone)
                if mail_check is False:
                    self.error_label_email.configure(text="*")
                else:
                    self.controller.show_frame("LoginScreen")
            else:
                customer.update_customer(Customer.active_user_id, name, surname, email, password, gender, age, address, phone)
                print("updated")
                self.controller.show_frame("CustomerHomeScreen")