import random
from faker import Faker
from datetime import datetime

fake = Faker()


def generate_orders(cursor):

    print("Generating Orders...")

    # Fetch customers
    cursor.execute("""
    SELECT customer_id, signup_date
    FROM customers
    """)

    customers = cursor.fetchall()

    for order_id in range(1, 15001):

        customer = random.choice(customers)

        customer_id = customer[0]

        signup_date = datetime.strptime(
            customer[1],
            "%Y-%m-%d"
        ).date()

        order_date = fake.date_between(
            start_date=signup_date,
            end_date="today"
        )

        amount = random.randint(200, 5000)

        cursor.execute("""
        INSERT INTO orders (
            order_id,
            customer_id,
            order_date,
            amount
        )
        VALUES (?, ?, ?, ?)
        """, (
            order_id,
            customer_id,
            order_date,
            amount
        ))

    print("✅ Orders Generated")