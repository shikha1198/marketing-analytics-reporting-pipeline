import random
from faker import Faker

fake = Faker()


def generate_customers(cursor):

    print("Generating Customers...")

    for customer_id in range(1001, 2001):

        name = fake.name()

        city = fake.city()

        signup_date = fake.date_between(
            start_date="-2y",
            end_date="today"
        )

        gender = random.choice(["Male", "Female"])

        cursor.execute("""
        INSERT INTO customers (
            customer_id,
            customer_name,
            city,
            gender,
            signup_date
        )
        VALUES (?, ?, ?, ?, ?)
        """, (
            customer_id,
            name,
            city,
            gender,
            signup_date
        ))

    print("✅ Customers Generated")