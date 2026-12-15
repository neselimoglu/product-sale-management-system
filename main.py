from app import Application
import init_db
from database.databaseManagers.customer_DatabaseManager import customerDatabaseManager

def main():
    print("System is starting")

    #Before starting pip install -r requirements.txt
    
    init_db.create_database()
    init_db.insert_test_data()


    #adminDB password= "adminadmin", email="adm@gmail.com"
    #customer email="bosluk@testmail.com", password="12121212"
    #storeDB email="contact@techmarket.com",password="store_password"

    app = Application()
    app.mainloop()
    
if __name__ == "__main__":
    main()