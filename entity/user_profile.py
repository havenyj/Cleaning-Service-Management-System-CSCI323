

from db_config import get_connection
import mysql.connector
import logging

logger = logging.getLogger(__name__)

class UserProfile:
    def __init__(self, account_id, role, description=None, status='active'):
        self.account_id = account_id
        self.role = role
        self.description = description
        self.status = status

    def save_to_db(self):
        conn = get_connection()
        cursor = conn.cursor()
        query = """
            INSERT INTO profiles (account_id, role, description, status)
            VALUES (%s, %s, %s, %s)
        """
        values = (self.account_id, self.role, self.description, self.status)
        try:
            cursor.execute(query, values)
            conn.commit()
        finally:
            cursor.close()
            conn.close()

    # @staticmethod
    # def toggle_status(profile_id):
    #     conn = get_connection()
    #     cursor = conn.cursor()
    #     try:
    #         # Ensure status column exists in profiles
    #         cursor.execute("SHOW COLUMNS FROM profiles LIKE 'status'")
    #         if not cursor.fetchone():
    #             cursor.execute("ALTER TABLE profiles ADD COLUMN status VARCHAR(20) DEFAULT 'active'")
    #             conn.commit()

    #         # Get current status and profile details
    #         cursor.execute("SELECT status, account_id, role FROM profiles WHERE id = %s", (profile_id,))
    #         result = cursor.fetchone()
    #         if not result:
    #             return False
    #         current_status, account_id, role = result
            
    #         new_status = 'suspended' if current_status == 'active' else 'active'
    #         cursor.execute("UPDATE profiles SET status = %s WHERE id = %s", (new_status, profile_id))
            
    #         # If cleaner profile, update services status
    #         if role == 'cleaner':
    #             # Ensure services table has status column
    #             cursor.execute("SHOW COLUMNS FROM services LIKE 'status'")
    #             if not cursor.fetchone():
    #                 cursor.execute("ALTER TABLE services ADD COLUMN status VARCHAR(20) DEFAULT 'active'")
    #                 conn.commit()
                    
    #             cursor.execute("UPDATE services SET status = %s WHERE cleaner_id = %s", 
    #                         (new_status, account_id))
            
    #         conn.commit()
    #         return True
    #     except Exception as e:
    #         logger.error(f"Error toggling profile status: {e}")
    #         conn.rollback()
    #         return False
    #     finally:
    #         cursor.close()
    #         conn.close()

    @staticmethod
    def toggle_status(profile_id):
        conn = get_connection()
        cursor = conn.cursor()
        try:
            # Get current status
            cursor.execute("SELECT status FROM profiles WHERE id = %s", (profile_id,))
            current_status = cursor.fetchone()[0]
            new_status = 'suspended' if current_status == 'active' else 'active'
            
            # Update profile status
            cursor.execute("UPDATE profiles SET status = %s WHERE id = %s",
                        (new_status, profile_id))
            conn.commit()
            return True
        except Exception as e:
            print(f"Error toggling profile status: {e}")
            conn.rollback()
            return False
        finally:
            cursor.close()
            conn.close()

    # @staticmethod
    # def get_all_profiles(status=None):
    #     conn = get_connection()
    #     cursor = conn.cursor(dictionary=True)
    #     try:
    #         query = """
    #             SELECT p.*, a.username, a.email 
    #             FROM profiles p
    #             JOIN accounts a ON p.account_id = a.id
    #         """
    #         if status:
    #             query += " WHERE p.status = %s"
    #             cursor.execute(query, (status,))
    #         else:
    #             cursor.execute(query)
    #         return cursor.fetchall()
    #     finally:
    #         cursor.close()
    #         conn.close()

    # @staticmethod
    # def get_all_profiles(status=None):
    #     conn = get_connection()
    #     cursor = conn.cursor(dictionary=True)
    #     try:
    #         query = """
    #             SELECT p.*, a.username, a.email 
    #             FROM profiles p
    #             JOIN accounts a ON p.account_id = a.id
    #         """
    #         if status:
    #             query += " WHERE p.status = %s"
    #             cursor.execute(query, (status,))
    #         else:
    #             cursor.execute(query)
    #         return cursor.fetchall()
    #     finally:
    #         cursor.close()
    #         conn.close()

    # @staticmethod
    # def get_all_profiles(status=None):
    #     conn = get_connection()
    #     cursor = conn.cursor(dictionary=True)
    #     try:
    #         query = """
    #             SELECT 
    #                 p.*, 
    #                 a.username, 
    #                 a.email,
    #                 a.status AS account_status
    #             FROM profiles p
    #             JOIN accounts a ON p.account_id = a.id
    #         """
    #         if status:
    #             query += " WHERE p.status = %s"
    #             cursor.execute(query, (status,))
    #         else:
    #             cursor.execute(query)
                
    #         return cursor.fetchall()
    #     finally:
    #         cursor.close()
    #         conn.close()

    @staticmethod
    def get_all_profiles(status=None):
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        try:
            query = """
                SELECT 
                    p.*, 
                    a.username, 
                    a.email,
                    a.status AS account_status
                FROM profiles p
                JOIN accounts a ON p.account_id = a.id
            """
            if status:
                query += " WHERE p.status = %s"
                cursor.execute(query, (status,))
            else:
                cursor.execute(query)
            
            return cursor.fetchall()
        finally:
            cursor.close()
            conn.close()

    @staticmethod
    def get_by_account_id(account_id):
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        query = "SELECT * FROM profiles WHERE account_id = %s"
        cursor.execute(query, (account_id,))
        profile = cursor.fetchone()
        cursor.close()
        conn.close()
        return profile
    
    @staticmethod
    def get_role_by_account_id(account_id) -> dict:
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT role FROM profiles WHERE account_id = %s", (account_id,))
        result = cursor.fetchone()
        cursor.close()
        conn.close()
        return result if result else None

    @staticmethod
    def get_by_id(profile_id):
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        try:
            query = """
                SELECT p.*, a.username, a.email 
                FROM profiles p
                JOIN accounts a ON p.account_id = a.id
                WHERE p.id = %s
            """
            cursor.execute(query, (profile_id,))
            return cursor.fetchone()
        finally:
            cursor.close()
            conn.close()

    @staticmethod
    def search_by_role(role_query):
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        try:
            query = """
                SELECT p.*, a.username, a.email 
                FROM profiles p
                JOIN accounts a ON p.account_id = a.id
                WHERE p.role LIKE %s
            """
            cursor.execute(query, (f"%{role_query}%",))
            return cursor.fetchall()
        finally:
            cursor.close()
            conn.close()

    @staticmethod
    def update_description(profile_id, new_description):
        conn = get_connection()
        cursor = conn.cursor()
        try:
            query = "UPDATE profiles SET description = %s WHERE id = %s"
            cursor.execute(query, (new_description, profile_id))
            conn.commit()
            return cursor.rowcount > 0
        except Exception as e:
            logger.error(f"Error updating description: {e}")
            return False
        finally:
            cursor.close()
            conn.close()