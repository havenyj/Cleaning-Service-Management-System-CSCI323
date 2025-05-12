import mysql.connector
from db_config import get_connection
from flask import session 
import logging

logger = logging.getLogger(__name__)

class UserAccount:
    def __init__(self, email, first_name, last_name, username, password):
        self.email = email
        self.first_name = first_name
        self.last_name = last_name
        self.username = username
        self.password = password


    def save_to_db(self):
        conn = get_connection()
        cursor = conn.cursor()
        query = """
            INSERT INTO accounts 
            (email, first_name, last_name, username, password) 
            VALUES (%s, %s, %s, %s, %s)
        """
        values = (self.email, self.first_name, self.last_name, self.username, self.password)
        try:
            cursor.execute(query, values)
            conn.commit()
        finally:
            cursor.close()
            conn.close()

        
    @classmethod
    def authenticate(cls, username, password):
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)

        query = "SELECT * FROM accounts WHERE username = %s"
        cursor.execute(query, (username,))
        user = cursor.fetchone()

        cursor.fetchall() 

        cursor.close()
        conn.close()

        if user and user['password'] == password:
            return user
        else:
            return None

    def update_fields(self, user_id, updated_fields: dict):
        conn = get_connection()
        cursor = conn.cursor()
        try:
            for field, value in updated_fields.items():
                query = f"UPDATE accounts SET {field} = %s WHERE id = %s"
                cursor.execute(query, (value, user_id))
            conn.commit()
        #     return True
        # except Exception:
        #     return False
        finally:
            cursor.close()
            conn.close()


    @classmethod
    def search(cls, username):
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        query = "SELECT * FROM accounts WHERE username = %s"
        cursor.execute(query, (username,))
        result = cursor.fetchone()
        cursor.close()
        conn.close()
        return result

    @classmethod
    def suspend(cls, user_id):
        conn = get_connection()
        cursor = conn.cursor()
        query = "DELETE FROM accounts WHERE id = %s"  
        try:
            cursor.execute(query, (user_id,))
            conn.commit()
        finally:
            cursor.close()
            conn.close()

    @classmethod
    def view(cls, user_id):
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        query = "SELECT * FROM accounts WHERE id = %s"
        cursor.execute(query, (user_id,))
        user = cursor.fetchone()
        cursor.close()
        conn.close()
        return user
    
    @staticmethod
    def logout():
        session.clear()
        return True
    
    # @staticmethod
    # def get_account_by_id(account_id):
    #     conn = get_connection()
    #     cursor = conn.cursor(dictionary=True)  # So we can access fields by name
    #     cursor.execute("SELECT first_name, last_name, email FROM accounts WHERE id = %s", (account_id,))
    #     row = cursor.fetchone()
    #     cursor.close()
    #     conn.close()
    #     return row 

    @classmethod
    def get_account_by_id(cls, account_id):
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM accounts WHERE id = %s", (account_id,))
        account = cursor.fetchone()
        cursor.close()
        conn.close()
        return account

    @classmethod
    def search_by_username(cls, username):
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        query = "SELECT * FROM accounts WHERE username LIKE %s"
        cursor.execute(query, (f"%{username}%",))
        accounts = cursor.fetchall()
        cursor.close()
        conn.close()
        return accounts
    
    
    # @staticmethod
    # def get_all_accounts():
    #     conn = get_connection()
    #     cursor = conn.cursor(dictionary=True)
    #     try:
    #         cursor.execute("""
    #             SELECT a.*, p.role, a.status 
    #             FROM accounts a
    #             LEFT JOIN profiles p ON a.id = p.account_id
    #         """)
    #         return cursor.fetchall()
    #     finally:
    #         cursor.close()
    #         conn.close()

    @staticmethod
    def get_all_accounts(status=None):
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        try:
            query = """
                SELECT a.*, p.role 
                FROM accounts a
                LEFT JOIN profiles p ON a.id = p.account_id
            """
            if status:
                query += " WHERE a.status = %s"
                cursor.execute(query, (status,))
            else:
                cursor.execute(query)
            return cursor.fetchall()
        finally:
            cursor.close()
            conn.close()

    # @staticmethod
    # def toggle_status(account_id):
    #     conn = get_connection()
    #     cursor = conn.cursor()
    #     try:
    #         cursor.execute("SELECT status FROM accounts WHERE id = %s", (account_id,))
    #         current_status = cursor.fetchone()[0]
    #         new_status = 'suspended' if current_status == 'active' else 'active'
    #         cursor.execute("UPDATE accounts SET status = %s WHERE id = %s", (new_status, account_id))
    #         conn.commit()
    #         return True
    #     except Exception as e:
    #         print(f"Error toggling status: {e}")
    #         return False
    #     finally:
    #         cursor.close()
    #         conn.close()

    # @staticmethod
    # def toggle_status(account_id):
    #     conn = get_connection()
    #     cursor = conn.cursor(dictionary=True)
    #     try:
    #         # Get current status
    #         cursor.execute("SELECT status FROM accounts WHERE id = %s", (account_id,))
    #         current_status = cursor.fetchone()['status']
    #         new_status = 'suspended' if current_status == 'active' else 'active'

    #         # Update account status
    #         cursor.execute("UPDATE accounts SET status = %s WHERE id = %s", 
    #                      (new_status, account_id))
            
    #         # If suspending, cascade to profiles and services
    #         if new_status == 'suspended':
    #             # Get all profiles for this account
    #             cursor.execute("SELECT * FROM profiles WHERE account_id = %s", (account_id,))
    #             profiles = cursor.fetchall()
                
    #             for profile in profiles:
    #                 # Suspend profile
    #                 cursor.execute("UPDATE profiles SET status = 'suspended' WHERE id = %s", 
    #                              (profile['id'],))
                    
    #                 # If cleaner profile, suspend services
    #                 if profile['role'] == 'cleaner':
    #                     cursor.execute("""
    #                         UPDATE services 
    #                         SET status = 'suspended' 
    #                         WHERE cleaner_id = %s
    #                     """, (account_id,))
            
    #         conn.commit()
    #         return True
    #     except Exception as e:
    #         conn.rollback()
    #         logger.error(f"Error toggling account status: {str(e)}")
    #         return False
    #     finally:
    #         cursor.close()
    #         conn.close()

    # @staticmethod
    # def toggle_status(account_id):
    #     conn = get_connection()
    #     cursor = conn.cursor(dictionary=True)
    #     try:
    #         # Get current account status
    #         cursor.execute("SELECT status FROM accounts WHERE id = %s", (account_id,))
    #         current_status = cursor.fetchone()['status']
    #         new_status = 'suspended' if current_status == 'active' else 'active'

    #         # Update account status
    #         cursor.execute("UPDATE accounts SET status = %s WHERE id = %s", 
    #                     (new_status, account_id))
            
    #         if new_status == 'suspended':
    #             # Delete all profiles associated with the account
    #             cursor.execute("DELETE FROM profiles WHERE account_id = %s", (account_id,))
                
    #             # Suspend all services created by this account (cleaner services)
    #             cursor.execute("""
    #                 UPDATE services 
    #                 SET status = 'suspended' 
    #                 WHERE cleaner_id = %s
    #             """, (account_id,))
            
    #         conn.commit()
    #         return True
    #     except Exception as e:
    #         conn.rollback()
    #         logger.error(f"Error toggling account status: {str(e)}")
    #         return False
    #     finally:
    #         cursor.close()
    #         conn.close()

    # @staticmethod
    # def toggle_status(account_id):
    #     conn = get_connection()
    #     cursor = conn.cursor(dictionary=True)
    #     try:
    #         # Get current account status
    #         cursor.execute("SELECT status FROM accounts WHERE id = %s", (account_id,))
    #         current_status = cursor.fetchone()['status']
    #         new_status = 'suspended' if current_status == 'active' else 'active'

    #         # Update account status
    #         cursor.execute("UPDATE accounts SET status = %s WHERE id = %s", 
    #                     (new_status, account_id))
            
    #         # Update all associated profiles' status
    #         cursor.execute("""
    #             UPDATE profiles 
    #             SET status = %s 
    #             WHERE account_id = %s
    #         """, (new_status, account_id))
            
    #         # Update services status
    #         service_status = 'suspended' if new_status == 'suspended' else 'active'
    #         cursor.execute("""
    #             UPDATE services 
    #             SET status = %s 
    #             WHERE cleaner_id = %s
    #         """, (service_status, account_id))
            
    #         conn.commit()
    #         return True
    #     except Exception as e:
    #         conn.rollback()
    #         logger.error(f"Error toggling account status: {str(e)}")
    #         return False
    #     finally:
    #         cursor.close()
    #         conn.close()

    @staticmethod
    def toggle_status(account_id):
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        try:
            # Get current account status
            cursor.execute("SELECT status FROM accounts WHERE id = %s", (account_id,))
            current_status = cursor.fetchone()['status']
            new_status = 'suspended' if current_status == 'active' else 'active'

            # Update account status
            cursor.execute("UPDATE accounts SET status = %s WHERE id = %s",
                        (new_status, account_id))
            
            # Cascade to profiles
            cursor.execute("""
                UPDATE profiles 
                SET status = %s 
                WHERE account_id = %s
            """, (new_status, account_id))
            
            # Update services status if cleaner
            if new_status == 'suspended':
                cursor.execute("""
                    UPDATE services 
                    SET status = 'suspended' 
                    WHERE cleaner_id = %s
                """, (account_id,))
            else:
                cursor.execute("""
                    UPDATE services 
                    SET status = 'active' 
                    WHERE cleaner_id = %s
                """, (account_id,))
            
            conn.commit()
            return True
        except Exception as e:
            conn.rollback()
            logger.error(f"Error toggling account status: {str(e)}")
            return False
        finally:
            cursor.close()
            conn.close()

    @classmethod
    def update_account(cls, account_id, username, first_name, last_name, email, password):
        conn = get_connection()
        cursor = conn.cursor()
        try:
            query = """
                UPDATE accounts 
                SET username = %s,
                    first_name = %s,
                    last_name = %s,
                    email = %s,
                    password = %s
                WHERE id = %s
            """
            cursor.execute(query, (username, first_name, last_name, email, password, account_id))
            conn.commit()
            return cursor.rowcount > 0
        except Exception as e:
            print(f"Error updating account: {e}")
            return False
        finally:
            cursor.close()
            conn.close()