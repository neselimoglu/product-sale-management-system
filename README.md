# Product Sale Management System

A Python-based desktop application designed to manage a multi-store sales platform. The system brings customers, store owners, and administrators together in a single application, providing product management, shopping cart operations, sales tracking, and data visualization features.

Built with **Python, CustomTkinter, and SQLite**, this project demonstrates modular software architecture, database management, GUI development, and data analytics.

## Overview

The Product Sale Management System provides three different user interfaces based on user roles:

- **Customer:** Browse products, explore stores, manage shopping carts, and make purchases.
- **Store:** Manage products, update inventory, track sales, and analyze business performance.
- **Admin:** Manage customers, stores, categories, and platform operations.

Each module has its own interface and functionality, creating an organized and role-based application experience.

## Features

### Customer Module
- Customer registration and login.
- Browse products and product categories.
- Explore available stores.
- View product details, prices, ratings, and discounts.
- Add and remove products from the shopping cart.
- Apply discount and coupon codes.
- Complete purchase operations.
- View previous purchases and sales history.

### Store Module
- Store registration and login.
- Store profile management.
- Add, update, and manage products.
- Upload product images and store logos.
- Manage product prices and stock quantities.
- Organize products into categories.
- Configure discount rates and coupon codes.
- Monitor sales activities.
- Analyze store performance through graphical reports.

### Admin Module
- Administrative dashboard.
- Customer management.
- Store management.
- Product category management.
- Administrator account management.
- Centralized platform management.

### Data Visualization & Analytics

The application includes graphical reporting features powered by Matplotlib and GeoPandas.

Available analytics include:
- Sales distribution by category.
- Top-selling products.
- Customer age group distribution.
- Customer gender distribution.
- Sales performance by country.
- Geographical sales visualization using a world map.
- Monthly sales trends.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core application development |
| CustomTkinter | Modern desktop GUI |
| SQLite | Relational database management |
| Matplotlib | Graphs and data visualization |
| GeoPandas | Geographical data visualization |
| Pandas | Data processing |
| NumPy | Numerical operations |
| Pillow (PIL) | Image processing |

## Project Structure

```text
Product-Sale-Management-System/
│
├── main.py
├── app.py
├── init_db.py
│
├── backend/
│   ├── gui_backend/
│   ├── manage/
│   └── models.py
│
├── database/
│   ├── databaseManagers/
│   ├── database_functions.py
│   └── images/
│       ├── productImages/
│       └── storeImages/
│
├── screens/
│   ├── Admin/
│   ├── Customer/
│   ├── Store/
│   ├── login.py
│   └── world_map.geojson
│
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR-USERNAME/Product-Sale-Management-System.git
```

### 2. Navigate to the Project Directory

```bash
cd Product-Sale-Management-System
```

### 3. Create a Virtual Environment (Recommended)

```bash
python -m venv venv
```

Activate the environment:

**Windows:**
```bash
venv\Scripts\activate
```

**macOS / Linux:**
```bash
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the Application

```bash
python main.py
```

## Database Management

The application uses SQLite for persistent data storage.

Database initialization is handled automatically through `init_db.py`.

When the application starts:

1. `main.py` calls `init_db.create_database()`.
2. The `ecommerce_project.db` database is created.
3. Required database tables are initialized.
4. `init_db.insert_test_data()` populates the database with sample data.
5. The graphical application starts.

The database includes the following tables:

- Customers
- Stores
- Categories
- Admins
- Products
- Sales

**Important:** The current initialization script drops and recreates existing tables before inserting sample data. Consequently, existing database records are reset every time the application is started through `main.py`. Use this initialization process for demonstration purposes only.

## Application Architecture

The project follows a modular architecture that separates application responsibilities into different components.

- **Screens:** Handle the graphical interfaces for customers, stores, and administrators.
- **Backend:** Contains application logic and management operations.
- **Database Managers:** Handle SQLite database operations for different entities.
- **Models:** Represent the main application data structures.
- **Database Initialization:** Creates the database schema and inserts demonstration data.

This structure improves code organization, maintainability, and separation of responsibilities.

## Future Improvements

- Secure password hashing and improved authentication.
- Improved database initialization without deleting existing records.
- Automated unit and integration testing.
- Enhanced reporting and analytics.
- Improved application deployment and packaging.
- Additional order management capabilities.

## Author

Developed as a software development project using Python, CustomTkinter, and SQLite.

