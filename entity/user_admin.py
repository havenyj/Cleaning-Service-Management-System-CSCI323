from db_config import get_connection
import mysql.connector

class UserAdmin:
    @staticmethod
    def get_all_profiles():
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        try:
            cursor.execute("""
                SELECT p.*, a.username, a.email 
                FROM profiles p
                JOIN accounts a ON p.account_id = a.id
            """)
            return cursor.fetchall()
        except mysql.connector.Error as err:
            print(f"Error getting profiles: {err}")
            return []
        finally:
            cursor.close()
            conn.close()