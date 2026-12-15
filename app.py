import customtkinter as ctk
from screens.login import LoginScreen
from screens.Customer.customer_register import CustomerRegisterScreen
from screens.Customer.customer_home_screen import CustomerHomeScreen
from screens.Customer.customer_cart_screen import CustomerCartScreen
from screens.Customer.customer_category_screen import CustomerCategoryScreen
from screens.Customer.customer_product_screen import CustomerProductScreen
from screens.Customer.customer_store_screen import CustomerStoreScreen
from screens.Customer.customer_sale_history_screen import CustomerSaleHistoryScreen
from screens.Store.store_register import StoreRegisterScreen
from screens.Store.store_home_screen import StoreHomeScreen
from screens.Store.store_add_product_screen import StoreAddProductScreen
from screens.Store.store_product_screen import StoreProductScreen
from screens.Store.store_graph_screen import StoreGraphScreen
from screens.Store.store_info_graph_screen import StoreInfoGraphScreen
from screens.Admin.admin_screen import AdminScreen


class Application(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        self.title("Product Sale")
        
        ctk.set_appearance_mode("Light")
        ctk.set_default_color_theme("blue")

        screen_width = self.winfo_screenwidth() 
        screen_height = self.winfo_screenheight()
        x = (screen_width//2) - (1280//2)
        y = (screen_height//2) - (720//2)
        self.geometry(f"1280x720+{x}+{y}")
        self.resizable(False, False)

        self.container = ctk.CTkFrame(self, width=1280, height=720)
        self.container.place(x=0, y=0)

        self.page_classes = {
            "LoginScreen": LoginScreen,
            "CustomerRegisterScreen": CustomerRegisterScreen,
            "CustomerHomeScreen": CustomerHomeScreen,
            "CustomerCartScreen": CustomerCartScreen,
            "CustomerSaleHistoryScreen": CustomerSaleHistoryScreen,
            "CustomerCategoryScreen": CustomerCategoryScreen,
            "CustomerProductScreen": CustomerProductScreen,
            "CustomerStoreScreen": CustomerStoreScreen,
            "StoreRegisterScreen": StoreRegisterScreen,
            "StoreHomeScreen": StoreHomeScreen,
            "StoreAddProductScreen": StoreAddProductScreen,
            "StoreProductScreen": StoreProductScreen,
            "StoreGraphScreen": StoreGraphScreen,
            "StoreInfoGraphScreen": StoreInfoGraphScreen,
            "AdminHomeScreen": AdminScreen
        }

        self.frames = {}
        self.show_frame("LoginScreen")

    def show_frame(self, page_name):
        for frame in self.frames.values():
            if frame is not None:
                frame.destroy()
        self.frames = {}

        page_class = self.page_classes[page_name]
        frame = page_class(parent=self.container, controller=self, width=1280, height=720)
        
        self.frames[page_name] = frame
        frame.place(x=0, y=0)
        frame.tkraise()

        return frame

if __name__ == "__main__":
    app = Application()
    app.mainloop()