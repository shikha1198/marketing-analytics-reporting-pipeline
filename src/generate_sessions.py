import random
from faker import Faker
from datetime import datetime

fake = Faker()


def generate_sessions(cursor):

    print("Generating Sessions...")

    cursor.execute("""
    SELECT customer_id, signup_date
    FROM customers
    """)

    customers = cursor.fetchall()

    for session_id in range(1, 50001):

        customer = random.choice(customers)

        customer_id = customer[0]

        signup_date = datetime.strptime(
            customer[1],
            "%Y-%m-%d"
        ).date()

        session_date = fake.date_between(
            start_date=signup_date,
            end_date="today"
        )

        cursor.execute("""
        INSERT INTO sessions (
            session_id,
            customer_id,
            session_date
        )
        VALUES (?, ?, ?)
        """, (
            session_id,
            customer_id,
            session_date
        ))

    print("✅ Sessions Generated")