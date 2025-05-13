from db_config import get_connection
from entity.category import Category
from entity.service import Service
import mysql.connector
import logging

logger = logging.getLogger(__name__)


class PlatformManager:
    def __init__(self, id, name=None, email=None):
        self.id = id
        self.name = name
        self.email = email

    @staticmethod
    def get_by_id(manager_id):
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        try:
            cursor.execute("""
            SELECT a.id, a.first_name, a.last_name, a.email
            FROM accounts a
            JOIN profiles p ON a.id = p.account_id
            WHERE a.id = %s AND p.role = 'platform_manager'
        """, (manager_id,))
            row = cursor.fetchone()
            if row:
                return PlatformManager(
                    id=row['id'],
                    name=f"{row['first_name']} {row['last_name']}",
                    email=row['email']
                )
            return None
        finally:
            cursor.close()
            conn.close()
