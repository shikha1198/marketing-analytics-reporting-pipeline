import sqlite3


def get_connection():

    connection = sqlite3.connect("data/walmart.db")

    return connection