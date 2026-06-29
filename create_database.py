from src.database import get_connection
from src.generate_customers import generate_customers
from src.generate_orders import generate_orders
from src.generate_sessions import generate_sessions
import random
from faker import Faker
from datetime import datetime

connection = get_connection()
cursor = connection.cursor()

fake = Faker()

cursor.execute("""
CREATE TABLE IF NOT EXISTS customers (
    customer_id INTEGER PRIMARY KEY,
    customer_name TEXT,
    city TEXT,
    gender TEXT,
    signup_date DATE
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS orders (
    order_id INTEGER PRIMARY KEY,
    customer_id INTEGER,
    order_date DATE,
    amount REAL,
    FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS sessions (
    session_id INTEGER PRIMARY KEY,
    customer_id INTEGER,
    session_date DATE,
    FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
)
""")

generate_customers(cursor)
connection.commit()

generate_orders(cursor)
connection.commit()

generate_sessions(cursor)
connection.commit()


connection.close()