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


    def save_to_db(self)->bool:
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
            return True
        except Exception as e:
            return False
        finally:
            cursor.close()
            conn.close()

    @classmethod
    def authenticate(cls, username, password):
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)

        # Join accounts with profiles and check both username and profile status
        query = """
        SELECT accounts.*, profiles.role, profiles.status AS profile_status
        FROM accounts
        JOIN profiles ON accounts.id = profiles.account_id
        WHERE accounts.username = %s
        """
        cursor.execute(query, (username,))
        user = cursor.fetchone()

        cursor.close()
        conn.close()

        if user and user['password'] == password and user['profile_status'] == 'active':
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