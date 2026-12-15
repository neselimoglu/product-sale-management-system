import os
import sqlite3
from database.databaseManagers.category_DatabaseManager import categoryDatabaseManager
from database.databaseManagers.product_DatabaseManager import productDatabaseManager
from database.databaseManagers.sale_DatabaseManager import saleDatabaseManager
from database.databaseManagers.customer_DatabaseManager import customerDatabaseManager
from database.databaseManagers.store_DatabaseManager import storeDatabaseManager
from database.databaseManagers.admin_DatabaseManager import adminDatabaseManager

from datetime import datetime, timedelta
import random


def insert_test_data():
    customerDB = customerDatabaseManager()
    storeDB = storeDatabaseManager()
    productDB = productDatabaseManager()
    categoryDB = categoryDatabaseManager()
    saleDB = saleDatabaseManager()
    adminDB = adminDatabaseManager()

    adminDB.create_admin(name="admin", password= "adminadmin", email="adm@gmail.com")

    customerDB.create_customer(first_name="Boşluk", last_name="Adam", email="bosluk@testmail.com", password="12121212", gender="Male", age=21, address="Istanbul, Turkey", phone="+9011111111111")
    customerDB.create_customer(first_name="Alpgiray", last_name="Yazilim", email="alp@testmail.com", password="123123123", gender="Male", age=21, address="Istanbul, Turkey", phone="+9011111111111")
    customerDB.create_customer(first_name="Emin", last_name="Yazar", email="emin@testmail.com", password="12121212", gender="Male", age=21, address="Istanbul, Turkey", phone="+4911111111111")
  
    customerDB.create_customer(first_name="Ayşe", last_name="Yılmaz", email="ayse@test.com", password="123", gender="Female", age=34, address="Ankara, Turkey", phone="+4915123456789")
    customerDB.create_customer(first_name="Mehmet", last_name="Kaya", email="mehmet@test.com", password="123", gender="Male", age=45, address="Izmir, Turkey", phone="+33612345678")
    customerDB.create_customer(first_name="Elif", last_name="Demir", email="elif@test.com", password="123", gender="Female", age=19, address="Bursa, Turkey", phone="+919876543210")
    customerDB.create_customer(first_name="Can", last_name="Yıldız", email="can@test.com", password="123", gender="Male", age=28, address="Antalya, Turkey", phone="+918765432109")
    customerDB.create_customer(first_name="Zeynep", last_name="Çelik", email="zeynep@test.com", password="123", gender="Female", age=52, address="Istanbul, Turkey", phone="+917654321098")
    customerDB.create_customer(first_name="Ali", last_name="Şahin", email="ali@test.com", password="123", gender="Male", age=61, address="Konya, Turkey", phone="+819012345678")
    customerDB.create_customer(first_name="Fatma", last_name="Öz", email="fatma@test.com", password="123", gender="Female", age=25, address="Eskisehir, Turkey", phone="+818012345678")
    customerDB.create_customer(first_name="Deniz", last_name="Aydın", email="deniz@test.com", password="123", gender="Other", age=31, address="Mugla, Turkey", phone="+817012345678")
    customerDB.create_customer(first_name="Burak", last_name="Arslan", email="burak@test.com", password="123", gender="Male", age=38, address="Adana, Turkey", phone="+821012345678")
    customerDB.create_customer(first_name="Cemre", last_name="Koç", email="cemre@test.com", password="123", gender="Female", age=41, address="Mersin, Turkey", phone="+821098765432")
    customerDB.create_customer(first_name="Gökhan", last_name="Kurt", email="gokhan@test.com", password="123", gender="Male", age=22, address="Kayseri, Turkey", phone="+821055554444")
    customerDB.create_customer(first_name="Selin", last_name="Erdoğan", email="selin@test.com", password="123", gender="Female", age=47, address="Trabzon, Turkey", phone="+79161234567")
    customerDB.create_customer(first_name="Umut", last_name="Yavuz", email="umut@test.com", password="123", gender="Other", age=26, address="Samsun, Turkey", phone="+79261234567")
    customerDB.create_customer(first_name="Hasan", last_name="Doğan", email="hasan@test.com", password="123", gender="Male", age=55, address="Gaziantep, Turkey", phone="+12025550123")

    storeDB.create_store(
        store_name="Tech Market",
        email="contact@techmarket.com",
        password="store_password",
        address="Istanbul, Turkey",
        phone="+9011111111111",
        logo_path="storeImages/tech.jpg",
        category_id=["Technology", "Electronics"] 
    )
    
    storeDB.create_store(
        store_name="Sport Center",
        email="contact@sportcenter.com",
        password="store_password",
        address="Istanbul, Turkey",
        phone="+9011111111111",
        logo_path="./database/images/storeImages/sport.jpg",
        category_id=["Spor", "Personal Care"] 
    )

    storeDB.create_store(
        store_name="Office & Stationery Hub",
        email="contact@stationeryhub.com",
        password="store_password",
        address="Ankara, Turkey",
        phone="+9011111111111",
        logo_path="./database/images/storeImages/office stationar.jpg",
        category_id=["Stationery", "Technology", "Electronics"] 
    )

    storeDB.create_store(
        store_name="Chef's Corner",
        email="contact@chefscorner.com",
        password="store_password",
        address="Izmir, Turkey",
        phone="+9011111111111",
        logo_path="./database/images/storeImages/checscornner.jpg",
        category_id=["Cooking", "Electronics"] 
    )

    storeDB.create_store(
        store_name="Glow Personal Care",
        email="contact@beatyscorner.com",
        password="12",
        address="Istanbul, Turkey",
        phone="+9011111111111",
        logo_path="./database/images/storeImages/personlacare.jpg",
        category_id=["Personal Care", "Technology", "Electronics"] 
    )

    storeDB.create_store(
        store_name="Electronics World",
        email="contact@electronicsworld.com",
        password="store_password",
        address="Bursa, Turkey",
        phone="+9011111111111",
        logo_path="./database/images/storeImages/electronic.jpg",
        category_id=["Electronics", "Technology", "Cooking"] 
    )

    categoryDB.create_category(name="Technology", description="Technology products description example")
    categoryDB.create_category(name="Electronics", description="Electronics products description example")
    categoryDB.create_category(name="Spor", description="Sports products description example")
    categoryDB.create_category(name="Stationery", description="Stationery products description example")
    categoryDB.create_category(name="Cooking", description="Cooking products description example")
    categoryDB.create_category(name="Personal Care", description="Personal care products description example")

    # Store 1 (Tech Market) - Categories: 1 (Technology), 2 (Electronics)
    productDB.add_product(category_id=[1, 2], store_id=1, product_name="Gaming Laptop", product_description="15.6 inch 144Hz, RTX 4060, 16GB RAM", price=35000.00, rating=4.8, image_path="./database/images/productImages/1.jpg", quantity=20, coupon_code="TECH10", discount_rate=10)
    productDB.add_product(category_id=[1, 2], store_id=1, product_name="Wireless Keyboard", product_description="Mechanical switch RGB wireless keyboard", price=1200.00, rating=4.5, image_path="./database/images/productImages/2.jpg", quantity=45, coupon_code="", discount_rate=0)
    productDB.add_product(category_id=[1, 2], store_id=1, product_name="27-inch Monitor", product_description="1440p IPS panel 165Hz gaming monitor", price=8500.00, rating=4.7, image_path="./database/images/productImages/3.jpg", quantity=30, coupon_code="", discount_rate=0)
    productDB.add_product(category_id=[1],    store_id=1, product_name="1TB NVMe SSD", product_description="PCIe Gen4 up to 7000MB/s read speed", price=2100.00, rating=4.9, image_path="./database/images/productImages/4.jpg", quantity=100, coupon_code="", discount_rate=0)
    productDB.add_product(category_id=[1, 2], store_id=1, product_name="Smartwatch Pro", product_description="Health tracking, GPS, 5 days battery", price=4500.00, rating=4.6, image_path="./database/images/productImages/5.jpg", quantity=50, coupon_code="SMART15", discount_rate=15)
    productDB.add_product(category_id=[1, 2], store_id=1, product_name="Wi-Fi 6 Router", product_description="Dual-band gigabit wireless router", price=1800.00, rating=4.4, image_path="./database/images/productImages/6.jpg", quantity=35, coupon_code="", discount_rate=0)
    productDB.add_product(category_id=[1, 2], store_id=1, product_name="10-inch Tablet", product_description="64GB storage, Octa-core processor", price=6500.00, rating=4.3, image_path="./database/images/productImages/7.jpg", quantity=40, coupon_code="", discount_rate=0)
    productDB.add_product(category_id=[1, 2], store_id=1, product_name="Webcam 1080p", product_description="Full HD webcam with built-in microphone", price=850.00, rating=4.1, image_path="./database/images/productImages/8.jpg", quantity=60, coupon_code="", discount_rate=0)
    productDB.add_product(category_id=[1, 2], store_id=1, product_name="USB-C Hub", product_description="7-in-1 multi-port adapter with HDMI", price=650.00, rating=4.5, image_path="./database/images/productImages/9.jpg", quantity=80, coupon_code="", discount_rate=0)
    productDB.add_product(category_id=[1, 2], store_id=1, product_name="VR Headset", product_description="All-in-one virtual reality system 128GB", price=12500.00, rating=4.8, image_path="./database/images/productImages/10.jpg", quantity=15, coupon_code="", discount_rate=0)
    productDB.add_product(category_id=[1, 2], store_id=1, product_name="Mini Drone", product_description="4K camera compact foldable drone", price=9800.00, rating=4.7, image_path="./database/images/productImages/11.jpg", quantity=10, coupon_code="", discount_rate=0)
    productDB.add_product(category_id=[1, 2], store_id=1, product_name="32GB RAM Kit", product_description="2x16GB DDR5 6000MHz Desktop Memory", price=4200.00, rating=4.9, image_path="./database/images/productImages/12.jpg", quantity=25, coupon_code="", discount_rate=0)
    productDB.add_product(category_id=[1, 2], store_id=1, product_name="External HDD 2TB", product_description="USB 3.0 portable external hard drive", price=1900.00, rating=4.6, image_path="./database/images/productImages/13.jpg", quantity=55, coupon_code="", discount_rate=0)
    productDB.add_product(category_id=[1, 2], store_id=1, product_name="Ergonomic Mouse", product_description="Vertical wireless mouse for productivity", price=750.00, rating=4.4, image_path="./database/images/productImages/14.jpg", quantity=70, coupon_code="", discount_rate=0)
    productDB.add_product(category_id=[1, 2], store_id=1, product_name="Graphics Card", product_description="RTX 4070 12GB GDDR6X", price=24500.00, rating=4.9, image_path="./database/images/productImages/15.jpg", quantity=12, coupon_code="PCBUILD05", discount_rate=5)

    # Store 2 (Sport Center) - Categories: 3 (Spor), 6 (Personal Care)
    productDB.add_product(category_id=[3, 6], store_id=2, product_name="Yoga Mat", product_description="Non-slip 6mm yoga mat", price=250.00, rating=4.8, image_path="./database/images/productImages/31.jpg", quantity=50, coupon_code="YOGA10", discount_rate=10)
    productDB.add_product(category_id=[3],    store_id=2, product_name="Dumbbell Set", product_description="2x5kg adjustable dumbbells", price=450.00, rating=4.7, image_path="./database/images/productImages/32.jpg", quantity=20, coupon_code="", discount_rate=0)
    productDB.add_product(category_id=[3],    store_id=2, product_name="Resistance Bands", product_description="Set of 5 workout bands with different levels", price=180.00, rating=4.5, image_path="./database/images/productImages/33.jpg", quantity=100, coupon_code="", discount_rate=0)
    productDB.add_product(category_id=[3],    store_id=2, product_name="Jump Rope", product_description="Adjustable speed jump rope for cardio", price=120.00, rating=4.6, image_path="./database/images/productImages/34.jpg", quantity=150, coupon_code="", discount_rate=0)
    productDB.add_product(category_id=[3],    store_id=2, product_name="Kettlebell 8kg", product_description="Cast iron kettlebell for strength training", price=650.00, rating=4.9, image_path="./database/images/productImages/35.jpg", quantity=30, coupon_code="", discount_rate=0)
    productDB.add_product(category_id=[3, 6], store_id=2, product_name="Foam Roller", product_description="High-density muscle massage roller", price=220.00, rating=4.4, image_path="./database/images/productImages/36.jpg", quantity=60, coupon_code="", discount_rate=0)
    productDB.add_product(category_id=[3],    store_id=2, product_name="Protein Shaker Bottle", product_description="700ml leak-proof shaker cup", price=150.00, rating=4.3, image_path="./database/images/productImages/37.jpg", quantity=120, coupon_code="", discount_rate=0)
    productDB.add_product(category_id=[3],    store_id=2, product_name="Boxing Gloves", product_description="12oz synthetic leather training gloves", price=850.00, rating=4.7, image_path="./database/images/productImages/38.jpg", quantity=40, coupon_code="", discount_rate=0)
    productDB.add_product(category_id=[3],    store_id=2, product_name="Gym Bag", product_description="Waterproof duffel bag with shoe compartment", price=550.00, rating=4.8, image_path="./database/images/productImages/39.jpg", quantity=45, coupon_code="GYM15", discount_rate=15)
    productDB.add_product(category_id=[3, 6], store_id=2, product_name="Exercise Ball", product_description="65cm anti-burst yoga fitness ball", price=300.00, rating=4.5, image_path="./database/images/productImages/40.jpg", quantity=35, coupon_code="", discount_rate=0)
    productDB.add_product(category_id=[3],    store_id=2, product_name="Push-up Bars", product_description="Slip-resistant push up stands", price=200.00, rating=4.2, image_path="./database/images/productImages/41.jpg", quantity=70, coupon_code="", discount_rate=0)
    productDB.add_product(category_id=[3],    store_id=2, product_name="Pull-up Bar", product_description="Doorway heavy duty chin-up bar", price=400.00, rating=4.6, image_path="./database/images/productImages/42.jpg", quantity=50, coupon_code="", discount_rate=0)
    productDB.add_product(category_id=[3],    store_id=2, product_name="Ankle Weights", product_description="2x1kg adjustable ankle/wrist weights", price=280.00, rating=4.4, image_path="./database/images/productImages/43.jpg", quantity=65, coupon_code="", discount_rate=0)
    productDB.add_product(category_id=[3],    store_id=2, product_name="Treadmill", product_description="Foldable home running machine", price=12500.00, rating=4.8, image_path="./database/images/productImages/44.jpg", quantity=10, coupon_code="CARDIO20", discount_rate=20)
    productDB.add_product(category_id=[3, 6], store_id=2, product_name="Pilates Ring", product_description="Magic circle for core workouts", price=190.00, rating=4.3, image_path="./database/images/productImages/45.jpg", quantity=55, coupon_code="", discount_rate=0)

    # Store 3 (Office & Stationery Hub) - Categories: 4 (Stationery), 1 (Technology), 2 (Electronics)
    productDB.add_product(category_id=[4],    store_id=3, product_name="Fountain Pen", product_description="Elegant blue ink fountain pen", price=120.00, rating=4.2, image_path="./database/images/productImages/46.jpg", quantity=100, coupon_code="WRITE10", discount_rate=10)
    productDB.add_product(category_id=[4],    store_id=3, product_name="A5 Notebook", product_description="Hardcover dotted grid notebook", price=85.00, rating=4.9, image_path="./database/images/productImages/47.jpg", quantity=200, coupon_code="", discount_rate=0)
    productDB.add_product(category_id=[4],    store_id=3, product_name="Highlighter Set", product_description="Pack of 6 pastel color highlighters", price=65.00, rating=4.7, image_path="./database/images/productImages/48.jpg", quantity=150, coupon_code="", discount_rate=0)
    productDB.add_product(category_id=[4],    store_id=3, product_name="Sticky Notes", product_description="3x3 inch yellow sticky memo pads", price=45.00, rating=4.5, image_path="./database/images/productImages/49.jpg", quantity=300, coupon_code="", discount_rate=0)
    productDB.add_product(category_id=[4],    store_id=3, product_name="Gel Pens", product_description="10-pack 0.5mm black ink gel pens", price=95.00, rating=4.8, image_path="./database/images/productImages/50.jpg", quantity=120, coupon_code="COLOR15", discount_rate=15)
    productDB.add_product(category_id=[4],    store_id=3, product_name="Ring Binder", product_description="A4 size 2-ring folder", price=55.00, rating=4.3, image_path="./database/images/productImages/51.jpg", quantity=100, coupon_code="", discount_rate=0)
    productDB.add_product(category_id=[4],    store_id=3, product_name="Stapler", product_description="Standard desktop stapler with staples", price=110.00, rating=4.6, image_path="./database/images/productImages/52.jpg", quantity=80, coupon_code="", discount_rate=0)
    productDB.add_product(category_id=[4],    store_id=3, product_name="Whiteboard Markers", product_description="Set of 4 dry erase markers", price=75.00, rating=4.4, image_path="./database/images/productImages/53.jpg", quantity=140, coupon_code="", discount_rate=0)
    productDB.add_product(category_id=[4, 1], store_id=3, product_name="Desk Organizer", product_description="Mesh metal pen holder and tray", price=160.00, rating=4.7, image_path="./database/images/productImages/54.jpg", quantity=60, coupon_code="", discount_rate=0)
    productDB.add_product(category_id=[4],    store_id=3, product_name="Scissors", product_description="8-inch stainless steel office scissors", price=60.00, rating=4.5, image_path="./database/images/productImages/55.jpg", quantity=110, coupon_code="", discount_rate=0)
    productDB.add_product(category_id=[4],    store_id=3, product_name="Ruler Set", product_description="Geometry drafting tool set", price=40.00, rating=4.2, image_path="./database/images/productImages/56.jpg", quantity=180, coupon_code="", discount_rate=0)
    productDB.add_product(category_id=[4],    store_id=3, product_name="Pencil Case", product_description="Large capacity canvas pencil pouch", price=130.00, rating=4.8, image_path="./database/images/productImages/57.jpg", quantity=90, coupon_code="", discount_rate=0)
    productDB.add_product(category_id=[4],    store_id=3, product_name="Correction Tape", product_description="Pack of 3 white out tapes", price=50.00, rating=4.4, image_path="./database/images/productImages/58.jpg", quantity=160, coupon_code="", discount_rate=0)
    productDB.add_product(category_id=[4],    store_id=3, product_name="Calligraphy Set", product_description="Beginner pen and ink lettering kit", price=350.00, rating=4.9, image_path="./database/images/productImages/59.jpg", quantity=40, coupon_code="ART20", discount_rate=20)
    productDB.add_product(category_id=[4],    store_id=3, product_name="Sketchbook", product_description="A4 size 160gsm premium drawing paper", price=145.00, rating=4.7, image_path="./database/images/productImages/60.jpg", quantity=85, coupon_code="", discount_rate=0)

    # Store 4 (Chef's Corner) - Categories: 5 (Cooking), 2 (Electronics)
    productDB.add_product(category_id=[5],    store_id=4, product_name="Cast Iron Skillet", product_description="Pre-seasoned 12-inch skillet", price=1200.00, rating=4.9, image_path="./database/images/productImages/61.jpg", quantity=15, coupon_code="", discount_rate=0)
    productDB.add_product(category_id=[5],    store_id=4, product_name="Chef Knife", product_description="Stainless steel professional knife", price=550.00, rating=4.6, image_path="./database/images/productImages/62.jpg", quantity=30, coupon_code="CHEF15", discount_rate=15)
    productDB.add_product(category_id=[5, 2], store_id=4, product_name="Air Fryer", product_description="5.5L digital air fryer without oil", price=3500.00, rating=4.8, image_path="./database/images/productImages/63.jpg", quantity=25, coupon_code="FRY10", discount_rate=10)
    productDB.add_product(category_id=[5],    store_id=4, product_name="Cutting Board", product_description="Large bamboo chopping board", price=320.00, rating=4.5, image_path="./database/images/productImages/64.jpg", quantity=60, coupon_code="", discount_rate=0)
    productDB.add_product(category_id=[5],    store_id=4, product_name="Measuring Cups", product_description="Stainless steel set of 5 cups", price=250.00, rating=4.7, image_path="./database/images/productImages/65.jpg", quantity=80, coupon_code="", discount_rate=0)
    productDB.add_product(category_id=[5],    store_id=4, product_name="Spatula Set", product_description="Heat resistant silicone cooking utensils", price=280.00, rating=4.6, image_path="./database/images/productImages/66.jpg", quantity=70, coupon_code="", discount_rate=0)
    productDB.add_product(category_id=[5],    store_id=4, product_name="Dutch Oven", product_description="Enameled cast iron 5-quart pot", price=2100.00, rating=4.9, image_path="./database/images/productImages/67.jpg", quantity=12, coupon_code="", discount_rate=0)
    productDB.add_product(category_id=[5, 2], store_id=4, product_name="Blender", product_description="1000W high speed smoothie blender", price=1850.00, rating=4.4, image_path="./database/images/productImages/68.jpg", quantity=35, coupon_code="BLEND20", discount_rate=20)
    productDB.add_product(category_id=[5, 2], store_id=4, product_name="Toaster", product_description="2-slice stainless steel bread toaster", price=850.00, rating=4.3, image_path="./database/images/productImages/69.jpg", quantity=45, coupon_code="", discount_rate=0)
    productDB.add_product(category_id=[5, 2], store_id=4, product_name="Food Processor", product_description="Multi-functional chopper and slicer", price=2600.00, rating=4.7, image_path="./database/images/productImages/70.jpg", quantity=20, coupon_code="", discount_rate=0)
    productDB.add_product(category_id=[5],    store_id=4, product_name="Mixing Bowls", product_description="Set of 3 stainless steel nesting bowls", price=450.00, rating=4.5, image_path="./database/images/productImages/71.jpg", quantity=55, coupon_code="", discount_rate=0)
    productDB.add_product(category_id=[5],    store_id=4, product_name="Tongs", product_description="12-inch kitchen cooking tongs", price=120.00, rating=4.2, image_path="./database/images/productImages/72.jpg", quantity=100, coupon_code="", discount_rate=0)
    productDB.add_product(category_id=[5],    store_id=4, product_name="Whisk", product_description="Balloon wire whisk for baking", price=85.00, rating=4.1, image_path="./database/images/productImages/73.jpg", quantity=120, coupon_code="", discount_rate=0)
    productDB.add_product(category_id=[5],    store_id=4, product_name="Vegetable Peeler", product_description="Ergonomic potato and carrot peeler", price=65.00, rating=4.6, image_path="./database/images/productImages/74.jpg", quantity=150, coupon_code="", discount_rate=0)
    productDB.add_product(category_id=[5],    store_id=4, product_name="Baking Sheet", product_description="Non-stick roasting and baking pan", price=380.00, rating=4.8, image_path="./database/images/productImages/75.jpg", quantity=40, coupon_code="", discount_rate=0)

    # Store 5 (Glow Personal Care) - Categories: 6 (Personal Care), 1 (Technology), 2 (Electronics)
    productDB.add_product(category_id=[6],    store_id=5, product_name="Moisturizer", product_description="Hydrating face cream with SPF 30", price=320.00, rating=4.4, image_path="./database/images/productImages/76.jpg", quantity=40, coupon_code="GLOW10", discount_rate=10)
    productDB.add_product(category_id=[6, 2], store_id=5, product_name="Hair Dryer", product_description="Ionic 2200W professional hair dryer", price=950.00, rating=4.5, image_path="./database/images/productImages/77.jpg", quantity=12, coupon_code="", discount_rate=0)
    productDB.add_product(category_id=[6, 2], store_id=5, product_name="Electric Toothbrush", product_description="Rechargeable sonic toothbrush", price=1200.00, rating=4.8, image_path="./database/images/productImages/78.jpg", quantity=35, coupon_code="", discount_rate=0)
    productDB.add_product(category_id=[6],    store_id=5, product_name="Shaving Cream", product_description="Sensitive skin gel for men", price=150.00, rating=4.3, image_path="./database/images/productImages/79.jpg", quantity=80, coupon_code="", discount_rate=0)
    productDB.add_product(category_id=[6],    store_id=5, product_name="Safety Razor", product_description="Double edge metal classic razor", price=280.00, rating=4.7, image_path="./database/images/productImages/80.jpg", quantity=50, coupon_code="", discount_rate=0)
    productDB.add_product(category_id=[6],    store_id=5, product_name="Body Wash", product_description="Aloe vera infused shower gel 500ml", price=180.00, rating=4.5, image_path="./database/images/productImages/81.jpg", quantity=100, coupon_code="", discount_rate=0)
    productDB.add_product(category_id=[6],    store_id=5, product_name="Shampoo", product_description="Argan oil repairing hair shampoo", price=220.00, rating=4.6, image_path="./database/images/productImages/82.jpg", quantity=90, coupon_code="", discount_rate=0)
    productDB.add_product(category_id=[6],    store_id=5, product_name="Conditioner", product_description="Deep moisture hair conditioner", price=230.00, rating=4.5, image_path="./database/images/productImages/83.jpg", quantity=85, coupon_code="", discount_rate=0)
    productDB.add_product(category_id=[6],    store_id=5, product_name="Face Wash", product_description="Gentle foaming daily cleanser", price=250.00, rating=4.7, image_path="./database/images/productImages/84.jpg", quantity=70, coupon_code="", discount_rate=0)
    productDB.add_product(category_id=[6],    store_id=5, product_name="Sunscreen SPF 50", product_description="Water resistant face and body sun lotion", price=450.00, rating=4.9, image_path="./database/images/productImages/85.jpg", quantity=60, coupon_code="SUN15", discount_rate=15)
    productDB.add_product(category_id=[6],    store_id=5, product_name="Deodorant Spray", product_description="48h protection invisible dry", price=140.00, rating=4.2, image_path="./database/images/productImages/86.jpg", quantity=150, coupon_code="", discount_rate=0)
    productDB.add_product(category_id=[6],    store_id=5, product_name="Hand Cream", product_description="Shea butter intensive hand repair", price=110.00, rating=4.8, image_path="./database/images/productImages/87.jpg", quantity=120, coupon_code="", discount_rate=0)
    productDB.add_product(category_id=[6],    store_id=5, product_name="Lip Balm", product_description="Cherry flavored moisturizing balm", price=55.00, rating=4.4, image_path="./database/images/productImages/88.jpg", quantity=200, coupon_code="", discount_rate=0)
    productDB.add_product(category_id=[6, 2], store_id=5, product_name="Hair Clippers", product_description="Cordless professional trimmer kit", price=850.00, rating=4.6, image_path="./database/images/productImages/89.jpg", quantity=25, coupon_code="TRIM20", discount_rate=20)
    productDB.add_product(category_id=[6],    store_id=5, product_name="Bath Towel Set", product_description="100% cotton luxury 2-piece towel set", price=600.00, rating=4.7, image_path="./database/images/productImages/90.jpg", quantity=40, coupon_code="", discount_rate=0)

    # Store 6 (Electronics World) - Categories: 2 (Electronics), 1 (Technology), 5 (Cooking)
    productDB.add_product(category_id=[2, 1], store_id=6, product_name="Bluetooth Speaker", product_description="Waterproof portable speaker", price=1100.00, rating=4.7, image_path="./database/images/productImages/16.jpg", quantity=25, coupon_code="MUSIC20", discount_rate=20)
    productDB.add_product(category_id=[2, 1], store_id=6, product_name="Wireless Mouse", product_description="Ergonomic 2.4GHz optical mouse", price=290.00, rating=4.3, image_path="./database/images/productImages/17.jpg", quantity=60, coupon_code="", discount_rate=0)
    productDB.add_product(category_id=[2, 1], store_id=6, product_name="Noise Cancelling Headphones", product_description="Over-ear active noise cancelling", price=4500.00, rating=4.8, image_path="./database/images/productImages/18.jpg", quantity=30, coupon_code="", discount_rate=0)
    productDB.add_product(category_id=[2, 1], store_id=6, product_name="True Wireless Earbuds", product_description="Bluetooth 5.2 in-ear headphones", price=1200.00, rating=4.5, image_path="./database/images/productImages/19.jpg", quantity=100, coupon_code="", discount_rate=0)
    productDB.add_product(category_id=[2, 1], store_id=6, product_name="55-inch Smart TV", product_description="4K UHD LED Smart TV with HDR", price=18500.00, rating=4.6, image_path="./database/images/productImages/20.jpg", quantity=15, coupon_code="CINEMA10", discount_rate=10)
    productDB.add_product(category_id=[2, 1], store_id=6, product_name="Soundbar System", product_description="2.1 channel soundbar with subwoofer", price=3200.00, rating=4.4, image_path="./database/images/productImages/21.jpg", quantity=20, coupon_code="", discount_rate=0)
    productDB.add_product(category_id=[2, 1], store_id=6, product_name="20000mAh Power Bank", product_description="Fast charging portable charger", price=850.00, rating=4.7, image_path="./database/images/productImages/22.jpg", quantity=80, coupon_code="", discount_rate=0)
    productDB.add_product(category_id=[2, 1], store_id=6, product_name="Smart Plug", product_description="Wi-Fi enabled smart home plug", price=250.00, rating=4.2, image_path="./database/images/productImages/23.jpg", quantity=150, coupon_code="", discount_rate=0)
    productDB.add_product(category_id=[2, 1], store_id=6, product_name="Smart LED Bulb", product_description="Color changing RGB smart bulb", price=320.00, rating=4.5, image_path="./database/images/productImages/24.jpg", quantity=120, coupon_code="", discount_rate=0)
    productDB.add_product(category_id=[2, 1], store_id=6, product_name="Action Camera", product_description="4K waterproof action cam with accessories", price=2400.00, rating=4.3, image_path="./database/images/productImages/25.jpg", quantity=35, coupon_code="", discount_rate=0)
    productDB.add_product(category_id=[2, 1], store_id=6, product_name="Digital Camera", product_description="Mirrorless camera with 15-45mm lens", price=15500.00, rating=4.8, image_path="./database/images/productImages/26.jpg", quantity=10, coupon_code="PHOTO15", discount_rate=15)
    productDB.add_product(category_id=[2, 1], store_id=6, product_name="E-Reader", product_description="6-inch glare-free display 8GB", price=3800.00, rating=4.9, image_path="./database/images/productImages/27.jpg", quantity=40, coupon_code="", discount_rate=0)
    productDB.add_product(category_id=[2, 1], store_id=6, product_name="Mini Projector", product_description="Portable 1080p supported home theater", price=2100.00, rating=4.1, image_path="./database/images/productImages/28.jpg", quantity=22, coupon_code="", discount_rate=0)
    productDB.add_product(category_id=[2, 1], store_id=6, product_name="HDMI Cable 2m", product_description="4K 60Hz braided HDMI cord", price=150.00, rating=4.6, image_path="./database/images/productImages/29.jpg", quantity=200, coupon_code="", discount_rate=0)
    productDB.add_product(category_id=[2, 1], store_id=6, product_name="Universal Remote", product_description="Programmable remote for TV and Audio", price=450.00, rating=4.0, image_path="./database/images/productImages/30.jpg", quantity=55, coupon_code="", discount_rate=0)
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    img_path = os.path.join(BASE_DIR, "database", "images/telefon.jpeg")
    
    valid_customers = list(range(1, 22))
    db_manager = productDatabaseManager()
    all_products_from_db = db_manager.get_all_products_as_objects()

    now = datetime.now()

    for product in all_products_from_db:
        p_id = product.id
        p_store_id = product.store_id 
        p_price = product.price
        
        num_sales_for_this_product = random.randint(0, 15) 
        
        for _ in range(num_sales_for_this_product):
            customer_id = random.choice(valid_customers)
            quantity = random.randint(1, 5) 
            
            random_days_ago = random.randint(0, 1095)
            random_seconds = random.randint(0, 86400) 
            random_date = now - timedelta(days=random_days_ago, seconds=random_seconds)
            
            formatted_date = random_date.strftime("%Y-%m-%d %H:%M:%S")
            
            order_time_str = random_date.strftime("%Y%m%d-%H%M")
            fake_order_id = f"ORD-{order_time_str}-{random.randint(10, 99)}"
            
            saleDB.add_sale(
                customer_id=customer_id,
                product_id=p_id,
                store_id=p_store_id,
                sale_price=p_price * quantity,
                sold_quantity=quantity,
                order_id=fake_order_id, 
                sale_date=formatted_date
            )


def create_database():

    base_dir = os.path.dirname(os.path.abspath(__file__))
    db_path = os.path.join(base_dir, 'ecommerce_project.db')
    
    connection = sqlite3.connect(db_path)
    cursor = connection.cursor()

    schema = """
    DROP TABLE IF EXISTS Sales;
    DROP TABLE IF EXISTS Products;
    DROP TABLE IF EXISTS Categories;
    DROP TABLE IF EXISTS Stores;
    DROP TABLE IF EXISTS Customers;
    DROP TABLE IF EXISTS Admins;

    CREATE TABLE Customers (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        first_name TEXT NOT NULL,
        last_name TEXT NOT NULL,
        email TEXT UNIQUE NOT NULL,
        password TEXT NOT NULL,
        gender TEXT,
        age INTEGER,
        address TEXT,
        phone TEXT,
        order_history TEXT DEFAULT '[]',
        cart TEXT DEFAULT '[]'
    );

    CREATE TABLE Stores (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        store_name TEXT UNIQUE NOT NULL,
        email TEXT UNIQUE NOT NULL,
        password TEXT NOT NULL,
        address TEXT,
        phone TEXT,
        logo BLOB,
        categories TEXT DEFAULT '[]'           
    );

    CREATE TABLE Categories (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        category_name TEXT NOT NULL,
        category_description TEXT
    );

    CREATE TABLE Admins (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    email TEXT NOT NULL,
    password TEXT NOT NULL
    );

    CREATE TABLE Products (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    category_id TEXT,               
    store_id INTEGER,
    product_name TEXT NOT NULL,
    product_description TEXT,
    price REAL NOT NULL,
    rating REAL DEFAULT 0,
    product_image BLOB,
    quantity INTEGER DEFAULT 0,                
    rated_users TEXT DEFAULT '[]',
    coupon_code TEXT,
    discount_rate REAL DEFAULT 0,
    FOREIGN KEY (store_id) REFERENCES Stores(id) 
);

    CREATE TABLE Sales (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        order_id TEXT NOT NULL,
        customer_id INTEGER NOT NULL,
        product_id INTEGER NOT NULL,
        store_id INTEGER NOT NULL,
        sale_price REAL NOT NULL,
        sold_quantity INTEGER NOT NULL, 
        sale_date TEXT DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (customer_id) REFERENCES Customers(id),
        FOREIGN KEY (product_id) REFERENCES Products(id),
        FOREIGN KEY (store_id) REFERENCES Stores(id)
    );
    """

    try:
        cursor.executescript(schema)
        connection.commit()
        print("Database and tables created successfully!")
    except Exception as e:
        print(f"An error occurred: {e}")
    finally:
        connection.close()

if __name__ == "__main__":
    create_database()
    insert_test_data()
   
    

     
    