import customtkinter as ctk
import tkinter as tk
from tkinter import filedialog
from PIL import Image, ImageTk
import io

from backend.gui_backend import funcitons as fn
import backend.manage.manage_store as store 
from database.databaseManagers.category_DatabaseManager import categoryDatabaseManager
from backend.models import Store

class StoreRegisterScreen(ctk.CTkFrame):
    def __init__(self, parent, controller, **kwargs):
        super().__init__(parent, **kwargs)
        self.controller = controller
        self.mode = "register"

        ctk.CTkFrame(self, fg_color="#334155", width=400, height=720, corner_radius=0).place(x=0, y=0)
        ctk.CTkFrame(self, fg_color="#334155", width=400, height=720, corner_radius=0).place(x=880, y=0)
        ctk.CTkFrame(self, fg_color="#E2E8F0", width=480, height=720, corner_radius=0).place(x=400, y=0)

        u = 40

        self.lbl_title = ctk.CTkLabel(self, text="REGISTER", font=("Arial", 32, "bold"), text_color="#1e293b", width=400, height=80,fg_color="#E2E8F0")
        self.lbl_title.place(x=440, y=40)

        self.setup_form(u)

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
        ctk.CTkLabel(self, text="Logo:", font=("Calibri", 18, "bold"), text_color="#64748b", fg_color="#E2E8F0").place(x=440, y=150)
        
        self.btn_image = tk.Button(self, bg="#999999", text="+", font=("Arial", 40, "bold"),
                                   command=self.add_image, bd=0, cursor="hand2")
        self.btn_image.place(x=520, y=160, width=120, height=120)
        
        self.error_label_image = ctk.CTkLabel(self, text="", text_color="#ef4444", font=("Arial", 20), fg_color="#E2E8F0")
        self.error_label_image.place(x=420, y=160)

        ctk.CTkLabel(self, text="Categories (Multi-select):", font=("Calibri", 14, "bold"), text_color="#64748b", fg_color="#E2E8F0").place(x=700, y=130)
        
        self.listbox_frame = ctk.CTkFrame(self, fg_color="#ffffff", border_color="#e2e8f0", border_width=1, width=160, height=100)
        self.listbox_frame.place(x=695, y=160)
        
        self.category_listbox = tk.Listbox(self.listbox_frame, selectmode=tk.MULTIPLE, bd=0, 
                                          highlightthickness=0, font=("Arial", 10),
                                          bg="#ffffff", selectbackground="#3b82f6")
        self.category_listbox.pack(side="left", fill="both", expand=True, padx=2, pady=2)
        
        db_category = categoryDatabaseManager()
        db_all_categories = db_category.get_all_categories_as_objects()
        self.available_categories = [cat.name for cat in db_all_categories]
        for cat in self.available_categories:
            self.category_listbox.insert(tk.END, cat)
        
        self.category_listbox.selection_set(0)
        self.last_selected_categories = (0,)
        self.category_listbox.bind("<<ListboxSelect>>", self.enforce_minimum_selection)

        fields = [
            ("Name:", "entry_name"),
            ("Email:", "entry_email"),
            ("Password:", "entry_pass"),
            ("Phone:", "entry_phone")
        ]

        start_y = 310
        for label_text, attr_name in fields:
            ctk.CTkLabel(self, text=label_text, font=("Calibri", 18, "bold"), text_color="#64748b", width=80, anchor="e", fg_color="#E2E8F0").place(x=420, y=start_y)
            entry = ctk.CTkEntry(self, height=35, fg_color="#ffffff", border_color="#e2e8f0", text_color="#1e293b", width=320)
            entry.place(x=520, y=start_y)
            setattr(self, attr_name, entry)
            error_lbl = ctk.CTkLabel(self, text="", text_color="#ef4444", font=("Arial", 20), fg_color="#E2E8F0")
            error_lbl.place(x=420, y=start_y)
            setattr(self, f"error_label_{label_text.lower().replace(':','')}", error_lbl)
            start_y += 50

        ctk.CTkLabel(self, text="Address:", font=("Arial", 12, "bold"), text_color="#64748b", anchor="e", width=80, fg_color="#E2E8F0").place(x=420, y=510)
        self.text_address = ctk.CTkTextbox(self, height=80, fg_color="#ffffff", border_color="#e2e8f0", border_width=1, text_color="#1e293b", width=320)
        self.text_address.place(x=520, y=510)
        self.error_label_address = ctk.CTkLabel(self, text="", text_color="#ef4444", font=("Arial", 20), fg_color="#E2E8F0")
        self.error_label_address.place(x=420, y=510)

    def set_mode(self, mode_index, user_data=None, source_page="StoreHomeScreen"):
        self.mode_index = mode_index
        self.previous_page = source_page
        
        if mode_index == 1:
            self.mode = "info"
            self.lbl_title.configure(text="STORE INFO")
            self.btn_action.configure(text="Update", fg_color="#3b82f6", hover_color="#2563eb")
            if user_data: 
                self.fill_form(user_data) 
            self.entry_email.configure(state="readonly")
        else:
            self.mode = "register"
            self.lbl_title.configure(text="REGISTER STORE")
            self.btn_action.configure(text="Register", fg_color="#22c55e", hover_color="#16a34a")
            self.entry_email.configure(state="normal")
            self.btn_image.config(image="", text="+")
            self.clear_form()
            
        self.btn_image.lift()

    def fill_form(self, data):
        self.entry_name.configure(state="normal")
        self.entry_email.configure(state="normal")
        self.entry_pass.configure(state="normal")
        self.entry_phone.configure(state="normal")

        self.entry_name.delete(0, tk.END)
        self.entry_email.delete(0, tk.END)
        self.entry_pass.delete(0, tk.END)
        self.text_address.delete("1.0", tk.END)
        self.entry_phone.delete(0, tk.END)

        self.entry_name.insert(0, data.get('name', ''))
        self.entry_email.insert(0, data.get('email', ''))
        self.entry_pass.insert(0, data.get('password', ''))
        self.text_address.insert("1.0", data.get('address', ''))
        self.entry_phone.insert(0, data.get('phone', ''))
        
        raw_image = data.get('image') 
        if raw_image:
            try:
                image_stream = io.BytesIO(raw_image)
                img = Image.open(image_stream).resize((120, 120), Image.Resampling.LANCZOS)
                self.photo = ImageTk.PhotoImage(img)
                self.btn_image.config(image=self.photo, text="")
                self.btn_image.image = self.photo
            except Exception as e:
                self.btn_image.config(image="", text="+")

        self.category_listbox.selection_clear(0, tk.END)
        saved_cats = data.get('categories', [])
        for i, cat in enumerate(self.available_categories):
            if cat in saved_cats or str(cat) in [str(x) for x in saved_cats]:
                self.category_listbox.selection_set(i)

    def clear_form(self):
        self.entry_name.delete(0, tk.END)
        self.entry_email.delete(0, tk.END)
        self.entry_pass.delete(0, tk.END)
        self.text_address.delete("1.0", tk.END)
        self.entry_phone.delete(0, tk.END)
        self.category_listbox.selection_clear(0, tk.END)
        self.category_listbox.selection_set(0)

    def handle_back(self):
        self.controller.show_frame("LoginScreen" if self.mode == "register" else "StoreHomeScreen")

    def add_image(self):
        file_path = filedialog.askopenfilename(title="Choose a Photo", filetypes=[("Image Files", "*.jpg *.jpeg *.png *.bmp")])
        if file_path:
            self.selected_logo_path = file_path 
            img = Image.open(file_path).resize((120, 120), Image.Resampling.LANCZOS)
            self.photo = ImageTk.PhotoImage(img)
            self.btn_image.config(image=self.photo, text="")
            self.btn_image.image = self.photo

    def handle_submit(self):
        name = self.entry_name.get()
        email = self.entry_email.get()
        password = self.entry_pass.get()
        address = self.text_address.get("1.0", "end-1c")
        phone = self.entry_phone.get()
        logo_path = getattr(self, 'selected_logo_path', None) 
        
        selected_indices = self.category_listbox.curselection()
        categories_list = [self.category_listbox.get(i) for i in selected_indices]
        
        for err in [self.error_label_name, self.error_label_email, self.error_label_password, 
                    self.error_label_address, self.error_label_phone, self.error_label_image]:
            err.configure(text="")

        message = fn.validate_registration_store(name, email, password, address, phone)
        mistake = False
        
        error_map = {"store_name": self.error_label_name, "email": self.error_label_email,
                     "password": self.error_label_password, "address": self.error_label_address,
                     "phone": self.error_label_phone}

        for key, widget in error_map.items():
            if key in message:
                widget.configure(text="*")
                mistake = True

        if not mistake:
            if self.mode == "register":
                new_store = store.create_new_store(name, email, password, address, phone, logo_path, categories_list)
                if new_store is None:
                    self.error_label_email.configure(text="*")
                else:
                    self.controller.show_frame("LoginScreen")
            else:
                store.update_store(Store.active_user_id, name, email, password, address, phone, logo_path, categories_list)
                self.controller.show_frame("StoreHomeScreen")

    def enforce_minimum_selection(self, event):
        current_selection = self.category_listbox.curselection()
        if not current_selection:
            for i in getattr(self, 'last_selected_categories', (0,)):
                self.category_listbox.selection_set(i)
        else:
            self.last_selected_categories = current_selection