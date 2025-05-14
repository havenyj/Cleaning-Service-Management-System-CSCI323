from db_config import get_connection
import mysql.connector
import logging

logger = logging.getLogger(__name__)

class Category:
    def __init__(self, id=None, name=None, description=None, status='active'):
        self.id = id
        self.name = name
        self.description = description
        self.status = status

    # Existing methods
    def save_to_db(self):
        logging.info("save_to_db called")
        conn = get_connection()
        cursor = conn.cursor()
        try:
            query = "INSERT INTO categories (name, description, status) VALUES (%s, %s, %s)"
            cursor.execute(query, (self.name, self.description, self.status))
            conn.commit()
            self.id = cursor.lastrowid
            return self.id
        except Exception as e:
            print(f"Error saving category: {e}")
            return None
        finally:
            cursor.close()
            conn.close()

    @staticmethod
    def get_by_id(category_id):
        logging.info(f">> get_by_id called for category_id {category_id}")
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        try:
            query = "SELECT * FROM categories WHERE id = %s"
            cursor.execute(query, (category_id,))
            category = cursor.fetchone()
            if category:
                return Category(
                    id=category['id'],
                    name=category['name'],
                    description=category['description'],
                    status=category.get('status', 'active')
                )
            return None
        finally:
            cursor.close()
            conn.close()

    @staticmethod
    def get_all_categories(status=None):
        logging.info("get_all_categories called")
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        try:
            query = "SELECT * FROM categories"
            params = []
            
            if status:
                query += " WHERE status = %s"
                params.append(status)
                
            cursor.execute(query, params)
            return [
                Category(
                    id=row['id'],
                    name=row['name'],
                    description=row['description'],
                    status=row.get('status', 'active')
                )
                for row in cursor.fetchall()
            ]
        except Exception as e:
            print(f"Error getting categories: {e}")
            return []
        finally:
            cursor.close()
            conn.close()

    @staticmethod
    def count_services(category_id):
        logging.info("count_services called")
        conn = get_connection()
        cursor = conn.cursor()
        try:
            query = """
                SELECT COUNT(*) 
                FROM category_service_mapping cm
                JOIN services s ON cm.service_id = s.id
                JOIN accounts a ON s.cleaner_id = a.id
                JOIN profiles p ON a.id = p.account_id
                WHERE cm.category_id = %s
                AND s.status = 'active'
                AND p.status = 'active'
            """
            cursor.execute(query, (category_id,))
            count = cursor.fetchone()[0]
            return count
        except Exception as e:
            print(f"Error counting services: {e}")
            return 0
        finally:
            cursor.close()
            conn.close()

    # Methods moved from PlatformManager
    # @staticmethod
    # def create(name, description=None):
    #     logging.info("Creating new category")
    #     new_category = Category(name=name, description=description)
    #     return new_category.save_to_db()

    @staticmethod
    def create(name, description=None):
        logging.info("Creating new category")
        new_category = Category(name=name, description=description)
        return new_category.save_to_db()

    # @staticmethod
    # def update_name(category_id, new_name):
    #     logging.info(f"Updating category {category_id} name to {new_name}")
    #     conn = get_connection()
    #     cursor = conn.cursor()
    #     try:
    #         query = "UPDATE categories SET name = %s WHERE id = %s"
    #         cursor.execute(query, (new_name, category_id))
    #         conn.commit()
    #         return cursor.rowcount > 0
    #     except Exception as e:
    #         print(f"Error updating category name: {e}")
    #         return False
    #     finally:
    #         cursor.close()
    #         conn.close()

    @staticmethod
    def update(category_id, new_name, new_description):
        logging.info(f"Updating category {category_id} name and description")
        conn = get_connection()
        cursor = conn.cursor()
        try:
            query = "UPDATE categories SET name = %s, description = %s WHERE id = %s"
            cursor.execute(query, (new_name, new_description, category_id))
            conn.commit()
            return cursor.rowcount > 0
        except Exception as e:
            print(f"Error updating category: {e}")
            return False
        finally:
            cursor.close()
            conn.close()

    @staticmethod
    def toggle_status(category_id):
        logging.info(f"Toggling status for category {category_id}")
        conn = get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute("SELECT status FROM categories WHERE id = %s", (category_id,))
            current_status = cursor.fetchone()[0]
            new_status = 'suspended' if current_status == 'active' else 'active'
            
            cursor.execute("UPDATE categories SET status = %s WHERE id = %s",
                        (new_status, category_id))
            conn.commit()
            return True
        except Exception as e:
            print(f"Error toggling category status: {e}")
            return False
        finally:
            cursor.close()
            conn.close()

    @staticmethod
    def search(query):
        logging.info(f"Searching categories with query: {query}")
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        try:
            query_string = "SELECT * FROM categories WHERE name LIKE %s OR description LIKE %s"
            cursor.execute(query_string, (f"%{query}%", f"%{query}%"))
            return [
                Category(
                    id=row['id'],
                    name=row['name'],
                    description=row['description'],
                    status=row.get('status', 'active')
                )
                for row in cursor.fetchall()
            ]
        except Exception as e:
            print(f"Error searching categories: {e}")
            return []
        finally:
            cursor.close()
            conn.close()

    @staticmethod
    def get_services(category_id):
        logging.info(f"Getting services for category {category_id}")
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        try:
            query = """
                SELECT s.id, s.title, s.price, a.first_name, a.last_name 
                FROM services s
                JOIN accounts a ON s.cleaner_id = a.id
                JOIN profiles p ON a.id = p.account_id
                WHERE s.status = 'active'
                AND p.status = 'active'
                AND s.id IN (
                    SELECT service_id 
                    FROM category_service_mapping 
                    WHERE category_id = %s
                )
            """
            cursor.execute(query, (category_id,))
            return cursor.fetchall()
        except Exception as e:
            print(f"Error getting category services: {e}")
            return []
        finally:
            cursor.close()
            conn.close()

    @staticmethod
    def remove_service(category_id, service_id):
        logging.info(f"Removing service {service_id} from category {category_id}")
        conn = get_connection()
        cursor = conn.cursor()
        try:
            query = "DELETE FROM category_service_mapping WHERE category_id = %s AND service_id = %s"
            cursor.execute(query, (category_id, service_id))
            conn.commit()
            return cursor.rowcount > 0
        except Exception as e:
            print(f"Error removing service from category: {e}")
            return False
        finally:
            cursor.close()
            conn.close()