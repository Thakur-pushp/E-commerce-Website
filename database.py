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

create_user()
products()