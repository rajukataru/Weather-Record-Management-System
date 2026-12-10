
import mysql.connector

def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="Maha13181@",
        database="weather_db"
    )


# Test the connection
try:
    conn = get_connection()
    print("MySQL connected successfully!")
    conn.close()

except mysql.connector.Error as error:
    print("Connection failed:", error)
