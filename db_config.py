import mysql.connector

def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",  
        password="pass",  
        database="cleaning_service"
    )


conn = mysql.connector.connect(
    host="localhost",
    user="root",  
    password="pass"  
)

cursor = conn.cursor()

cursor.execute("CREATE DATABASE IF NOT EXISTS cleaning_service")

conn.close()

conn = get_connection()
cursor = conn.cursor()


