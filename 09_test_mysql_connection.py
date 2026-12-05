
import mysql.connector

try:
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="12345",
        database="urban_pulse_db"
    )

    if connection.is_connected():
        print("MySQL connection successful!")
        print("Connected database: urban_pulse_db")

    connection.close()

except mysql.connector.Error as error:
    print("MySQL connection failed:", error)