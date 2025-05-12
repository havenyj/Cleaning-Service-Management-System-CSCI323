from db_config import get_connection
from db_config import get_connection

class Cleaner:
    def __init__(self, id, name=None, email=None):
        self.id = id
        self.name = name
        self.email = email

    # @staticmethod
    # def get_all_cleaners():
    #     conn = get_connection()
    #     cursor = conn.cursor(dictionary=True)
    #     try:
    #         cursor.execute("""
    #             SELECT a.id, a.first_name, a.email 
    #             FROM accounts a
    #             JOIN profiles p ON a.id = p.account_id
    #             WHERE p.role = 'cleaner'
    #         """)
    #         rows = cursor.fetchall()
    #         return [Cleaner(row['id'], row['first_name'], row['email']) for row in rows]
    #     finally:
    #         cursor.close()
    #         conn.close()

    # @staticmethod
    # def get_all_cleaners():
    #     conn = get_connection()
    #     cursor = conn.cursor(dictionary=True)
    #     try:
    #         cursor.execute("""
    #             SELECT a.id, a.first_name, a.email 
    #             FROM accounts a
    #             JOIN profiles p ON a.id = p.account_id
    #             WHERE p.role = 'cleaner' AND p.status = 'active'
    #         """)
    #         return [Cleaner(row['id'], row['first_name'], row['email']) for row in rows]
    #     finally:
    #         cursor.close()
    #         conn.close()

    # @staticmethod
    # def get_all_cleaners():
    #     conn = get_connection()
    #     cursor = conn.cursor(dictionary=True)
    #     try:
    #         cursor.execute("""
    #             SELECT a.id, a.first_name, a.email 
    #             FROM accounts a
    #             JOIN profiles p ON a.id = p.account_id
    #             WHERE p.role = 'cleaner' AND p.status = 'active'
    #         """)
    #         rows = cursor.fetchall()  # Fixed missing rows assignment
    #         return [Cleaner(row['id'], row['first_name'], row['email']) for row in rows]
    #     finally:
    #         cursor.close()
    #         conn.close()

    @staticmethod
    def get_all_cleaners():
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        try:
            cursor.execute("""
                SELECT a.id, a.first_name, a.last_name, a.email 
                FROM accounts a
                JOIN profiles p ON a.id = p.account_id
                WHERE p.role = 'cleaner' 
                AND p.status = 'active'
            """)
            rows = cursor.fetchall()
            return [Cleaner(row['id'], f"{row['first_name']} {row['last_name']}", row['email']) for row in rows]
        finally:
            cursor.close()
            conn.close()

    @staticmethod
    def get_by_id(cleaner_id):
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        try:
            cursor.execute("""
                SELECT a.id, a.first_name, a.last_name, a.email 
                FROM accounts a
                JOIN profiles p ON a.id = p.account_id
                WHERE a.id = %s AND p.role = 'cleaner'
            """, (cleaner_id,))
            row = cursor.fetchone()
            if row:
                return Cleaner(
                    id=row['id'],
                    name=row['first_name'] + " " + row['last_name'],
                    email=row['email']
                )
            return None
        finally:
            cursor.close()
            conn.close()



