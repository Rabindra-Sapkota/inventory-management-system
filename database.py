DB_NAME = "inventory.db"

import sqlite3


def get_db_connection():
    connection = sqlite3.connect(DB_NAME)
    connection.row_factory = sqlite3.Row  # Select result as list of dictionary
    return connection


def create_tables():
    print("Creating initial tables")

    USER_TABLE_DDL = """
    CREATE TABLE IF NOT EXISTS users (
      id INTEGER PRIMARY KEY AUTOINCREMENT,
      user_name TEXT,
      password TEXT,
      role TEXT
    );  
    """

    PRODUCT_TABLE_DDL = """
    CREATE TABLE IF NOT EXISTS products(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        product_name TEXT,
        product_quantity INTEGER,
        price REAL,
        alert_limit INTEGER,
        category TEXT
    );
    """
    SALES_DDL = """
    CREATE TABLE IF NOT EXISTS sales(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        product_id INTEGER,
        quantity INTEGER,
        selling_price REAL,
        transaction_date DATE,
        customer_name TEXT,
        cashier_name TEXT
    );
    """
    connection = get_db_connection()
    cursor = connection.cursor()

    cursor.execute(USER_TABLE_DDL)
    cursor.execute(PRODUCT_TABLE_DDL)
    cursor.execute(SALES_DDL)
    connection.commit()
