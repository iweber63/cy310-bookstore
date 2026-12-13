import mysql.connector
from mysql.connector import Error
from dotenv import load_dotenv
import os

load_dotenv()

def get_connection():
    try:
        connection = mysql.connector.connect(
            host=os.getenv("DB_HOST"),
            port=int(os.getenv("DB_PORT", 3306)),
            database=os.getenv("DB_NAME"),
            user=os.getenv("DB_USER"),
            password=os.getenv("DB_PASSWORD")
        )

        if connection.is_connected():
            return connection
    except Error as e:
        print(f"Unable to connect to the database")
        return None

def close_connection(connection):
    """Safely close a database connection."""
    if connection and connection.is_connected():
        connection.close()