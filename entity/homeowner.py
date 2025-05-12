# entity/homeowner.py
from db_config import get_connection

class Homeowner:
    def __init__(self, id, name=None, email=None):
        self.id = id
        self.name = name
        self.email = email

    @staticmethod
    def get_homeowner_by_id(homeowner_id):
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        query = "SELECT * FROM homeowners WHERE id = %s"
        cursor.execute(query, (homeowner_id,))
        homeowner = cursor.fetchone()
        cursor.close()
        conn.close()
        return homeowner

    @staticmethod
    def search_cleaners(query):
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        query_string = """
            SELECT s.id, s.title, s.price, a.first_name, a.last_name 
            FROM services s
            JOIN accounts a ON s.cleaner_id = a.id
            WHERE s.title LIKE %s
        """
        cursor.execute(query_string, (f"%{query}%",))
        cleaners = cursor.fetchall()
        cursor.close()
        conn.close()
        return cleaners
 
    # @staticmethod
    # def get_shortlisted_cleaners(homeowner_id):
    #     conn = get_connection()
    #     cursor = conn.cursor(dictionary=True)
    #     try:
    #         query = """
    #             SELECT a.first_name, a.last_name, a.email
    #             FROM shortlisted_cleaners sh
    #             JOIN accounts a ON sh.cleaner_id = a.id
    #             WHERE sh.homeowner_id = %s
    #         """
    #         cursor.execute(query, (homeowner_id,))
    #         cleaners = cursor.fetchall()
    #         return cleaners
    #     finally:
    #         cursor.close()
    #         conn.close()

    @staticmethod
    def get_shortlisted_cleaners(homeowner_id):
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        try:
            query = """
                SELECT a.first_name, a.last_name, a.email
                FROM shortlisted_cleaners sh
                JOIN accounts a ON sh.cleaner_id = a.id
                JOIN profiles p ON a.id = p.account_id
                WHERE sh.homeowner_id = %s 
                AND p.status = 'active'
            """
            cursor.execute(query, (homeowner_id,))
            return cursor.fetchall()
        finally:
            cursor.close()
            conn.close()



    @staticmethod
    def save_cleaner_to_shortlist(homeowner_id, cleaner_id):
        conn = get_connection()
        cursor = conn.cursor()
        try:
            # First check if already shortlisted
            cursor.execute(
                "SELECT 1 FROM shortlisted_cleaners WHERE homeowner_id = %s AND cleaner_id = %s",
                (homeowner_id, cleaner_id)
            )
            if cursor.fetchone():
                return False  # Already exists
                
            query = """
            INSERT INTO shortlisted_cleaners (homeowner_id, cleaner_id) 
            VALUES (%s, %s)
            """
            cursor.execute(query, (homeowner_id, cleaner_id))
            conn.commit()
            return True
        except Exception as e:
            conn.rollback()
            print(f"Error saving to shortlist: {e}")
            return False
        finally:
            cursor.close()
            conn.close()

    @staticmethod
    def remove_cleaner_from_shortlist(homeowner_id, service_id):
        conn = get_connection()
        cursor = conn.cursor()
        query = "DELETE FROM shortlisted_cleaners WHERE homeowner_id = %s AND service_id = %s"
        cursor.execute(query, (homeowner_id, service_id))
        conn.commit()
        cursor.close()
        conn.close()

    @staticmethod
    def is_cleaner_shortlisted(homeowner_id, cleaner_id):
        conn = get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute(
                "SELECT 1 FROM shortlisted_cleaners WHERE homeowner_id = %s AND cleaner_id = %s",
                (homeowner_id, cleaner_id)
            )
            return cursor.fetchone() is not None
        finally:
            cursor.close()
            conn.close()

    @staticmethod
    def attempt_shortlist(homeowner_id, cleaner_id):
        try:
            if Homeowner.is_cleaner_shortlisted(homeowner_id, cleaner_id):
                return False, "This cleaner is already in your shortlist"
                
            success = Homeowner.save_cleaner_to_shortlist(homeowner_id, cleaner_id)
            if success:
                return True, "Cleaner shortlisted successfully"
            else:
                return False, "An error occurred while shortlisting the cleaner"
        except Exception as e:
            print(f"[Entity Error] Shortlist attempt failed: {e}")
            return False, "An internal error occurred. Please try again later."

    # @staticmethod
    # def get_shortlisted_services(homeowner_id):
    #     conn = get_connection()
    #     cursor = conn.cursor(dictionary=True)
    #     try:
    #         query = """
    #             SELECT s.id, s.title, s.price, a.first_name, a.last_name, a.email
    #             FROM shortlisted_services sh
    #             JOIN services s ON sh.service_id = s.id
    #             JOIN accounts a ON s.cleaner_id = a.id
    #             WHERE sh.homeowner_id = %s
    #         """
    #         cursor.execute(query, (homeowner_id,))
    #         services = cursor.fetchall()
    #         return services
    #     finally:
    #         cursor.close()
    #         conn.close()

    @staticmethod
    def get_shortlisted_services(homeowner_id):
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        try:
            query = """
                SELECT s.id, s.title, s.price, a.first_name, a.last_name
                FROM shortlisted_services sh
                JOIN services s ON sh.service_id = s.id
                JOIN accounts a ON s.cleaner_id = a.id
                JOIN profiles p ON a.id = p.account_id
                WHERE sh.homeowner_id = %s
                AND s.status = 'active'
                AND p.status = 'active'
            """
            cursor.execute(query, (homeowner_id,))
            return cursor.fetchall()
        finally:
            cursor.close()
            conn.close()

    @staticmethod
    def save_service_to_shortlist(homeowner_id, service_id):
        conn = get_connection()
        cursor = conn.cursor()
        try:
            # Check if the service is already shortlisted
            cursor.execute(
                "SELECT 1 FROM shortlisted_services WHERE homeowner_id = %s AND service_id = %s",
                (homeowner_id, service_id)
            )
            if cursor.fetchone():
                return False  # Already exists
                
            query = """
            INSERT INTO shortlisted_services (homeowner_id, service_id) 
            VALUES (%s, %s)
            """
            cursor.execute(query, (homeowner_id, service_id))
            conn.commit()
            return True
        except Exception as e:
            conn.rollback()
            print(f"Error saving to shortlist: {e}")
            return False
        finally:
            cursor.close()
            conn.close()

    @staticmethod
    def remove_service_from_shortlist(homeowner_id, service_id):
        conn = get_connection()
        cursor = conn.cursor()
        try:
            query = "DELETE FROM shortlisted_services WHERE homeowner_id = %s AND service_id = %s"
            cursor.execute(query, (homeowner_id, service_id))
            conn.commit()
        except Exception as e:
            print(f"Error removing from shortlist: {e}")
        finally:
            cursor.close()
            conn.close()

    @staticmethod
    def is_service_shortlisted(homeowner_id, service_id):
        conn = get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute(
                "SELECT 1 FROM shortlisted_services WHERE homeowner_id = %s AND service_id = %s",
                (homeowner_id, service_id)
            )
            return cursor.fetchone() is not None
        finally:
            cursor.close()
            conn.close()

    @staticmethod
    def attempt_shortlist_service(homeowner_id, service_id):
        conn = get_connection()
        cursor = conn.cursor()

        # Check if the service is already shortlisted
        cursor.execute("""
            SELECT id FROM shortlisted_services
            WHERE homeowner_id = %s AND service_id = %s
        """, (homeowner_id, service_id))

        existing = cursor.fetchone()
        if existing:
            cursor.close()
            conn.close()
            return False, "Service already shortlisted."

        # Otherwise, insert the shortlist
        cursor.execute("""
            INSERT INTO shortlisted_services (homeowner_id, service_id)
            VALUES (%s, %s)
        """, (homeowner_id, service_id))
        conn.commit()

        cursor.close()
        conn.close()
        return True, "Service shortlisted successfully."
