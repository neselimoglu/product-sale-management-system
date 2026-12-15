import os
import sys

import time
import customtkinter as ctk

current_dir = os.path.dirname(os.path.abspath(__file__))
root_dir = os.path.dirname(current_dir)

from backend.gui_backend import funcitons as fn
    
if root_dir not in sys.path:
    sys.path.insert(0, root_dir)
    


class LoginScreen(ctk.CTkFrame):
    def __init__(self, parent, controller, **kwargs):
        super().__init__(parent, fg_color="#334155", **kwargs)
        self.controller = controller

        ctk.CTkFrame(self, fg_color="#E2E8F0", corner_radius=0, width=480, height=720).place(x=400, y=0)

        # Title
        label = ctk.CTkLabel(self, text="Welcome Back", font=("Calibri", 32, "bold"), fg_color="#E2E8F0", text_color="#1E293B", width=240, height=80)
        label.place(x=520, y=80)

        # Error label
        self.error_label = ctk.CTkLabel(self, 
                               text="", 
                               font=("Segoe UI", 16, "bold"),
                               text_color="#E11D48", 
                               fg_color="transparent",
                               bg_color="#E2E8F0", width=400)
        self.error_label.place(x=440, y=380)

        # Email label
        ctk.CTkLabel(self, text="\uE715", font=("Segoe MDL2 Assets", 18), fg_color="#E2E8F0", text_color="#475569").place(x=445, y=210)
        ctk.CTkLabel(self, text="Email:", font=("Calibri", 18), fg_color="#E2E8F0", text_color="#1E293B", width=160, anchor="w").place(x=475, y=210)
        # Email entry
        self.email_entry = ctk.CTkEntry(self,
                                        font=("Segoe UI", 16), bg_color="#E2E8F0", fg_color="#FFFFFF",
                                        text_color="#1E293B", border_color="#CBD5E1", border_width=2, corner_radius=10,
                                        width=400, height=40)
        self.email_entry.place(x=440, y=240)

        # Password label
        ctk.CTkLabel(self, text="\uE72E", font=("Segoe MDL2 Assets", 18), fg_color="#E2E8F0", text_color="#475569").place(x=445, y=290)
        ctk.CTkLabel(self, text="Password:", font=("Calibri", 18), fg_color="#E2E8F0", text_color="#1E293B", anchor="w", width=160).place(x=475, y=290)
        # Password entry
        self.password_entry = ctk.CTkEntry(self,
                                           show="*",
                                           font=("Segoe UI", 16), bg_color="#E2E8F0", fg_color="#FFFFFF",
                                            text_color="#1E293B", border_color="#CBD5E1", border_width=2, corner_radius=10,
                                            width=400, height=40)
        self.password_entry.place(x=440, y=320)

        # Login Button
        login_btn = ctk.CTkButton(self,
                          text="LOGIN",
                          font=("Segoe UI", 16, "bold"),
                          fg_color="#334155",
                          text_color="#F8FAFC",
                          hover_color="#1E293B",
                          corner_radius=10,
                          bg_color="#E2E8F0",
                          width=240, height=45,
                          cursor="hand2",
                          command=self.handle_login)
        login_btn.place(x=520, y=420)

        # Register Buttons
        customer_register_btn = ctk.CTkButton(self,
                                      text="Create a Customer Account",
                                      font=("Segoe UI", 16, "underline"),
                                      fg_color="transparent", 
                                      text_color="#334155",
                                      hover_color="#CBD5E1",
                                      corner_radius=10,
                                      bg_color="#E2E8F0",
                                      width=240, height=35,
                                      command=self.open_customer_register)
        customer_register_btn.place(x=520, y=560)

        # Store Register Button
        store_register_btn = ctk.CTkButton(self,
                                   text="Create a Store Account",
                                   font=("Segoe UI", 16, "underline"),
                                   fg_color="transparent",
                                   text_color="#475569",
                                   hover_color="#CBD5E1",
                                   corner_radius=12,
                                   bg_color="#E2E8F0",
                                   cursor="hand2",
                                   width=240,
                                   height=35,
                                   command=lambda: controller.show_frame("StoreRegisterScreen"))
        store_register_btn.place(x=520, y=600)

    def open_customer_register(self):
        target_frame = self.controller.show_frame("CustomerRegisterScreen")
        
        target_frame.set_mode(0, source_page="LoginScreen")
    
    #Login button function
    def handle_login(self):
        email = self.email_entry.get()
        password = self.password_entry.get()

        success, destination_screen = fn.login_validate_registration(email, password)
        
        if not success:
            self.error_label.configure(text="No user with that information") 
        else:
            destination = self.controller.show_frame(destination_screen) 
        
            if destination == "StoreHomeScreen":
                destination.refresh_screen()
            