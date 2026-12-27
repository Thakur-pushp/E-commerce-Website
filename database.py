import sqlite3

def get_connection():
    connect = sqlite3.connect('database.db')
    connect.row_factory = sqlite3.Row

    return connect

def create_user():
    connect = get_connection()
    connect.execute("""
        CREATE TABLE IF NOT EXISTS user(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            name TEXT NOT NULL
        )
    """)
    connect.commit()
    connect.close()
    print("Table user Created")

def products():
    connect = get_connection()
    connect.execute("""
        CREATE TABLE IF NOT EXISTS product
        (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            description TEXT NOT NULL,
            image TEXT NOT NULL,
            price INTEGER NOT NULL,
            created_at TIMESTAMP
        )
    """)
    connect.commit()
    connect.close()
    print("Product created successfully")

def add_cart():
    connect = get_connection()
    connect.execute("""
        CREATE TABLE IF NOT EXISTS cart
        (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            product_id INTEGER NOT NULL,
            user_id TEXT NOT NULL
        )
    """)
    connect.commit()
    connect.close()
    print("Cart Created")

def payments():
    connect = get_connection()
    connect.execute("""
        CREATE TABLE IF NOT EXISTS payment(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_name TEXT NOT NULL,
            product_id INTEGER NOT NULL,
            address TEXT NOT NULL,
            mobile INTEGER NOT NULL,
            mode TEXT NOT NULL
        )
    """)
    connect.commit()
    connect.close()
    print("Payment created")

create_user()
products()
add_cart()
payments()