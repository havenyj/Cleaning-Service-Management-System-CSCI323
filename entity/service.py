import mysql.connector # type: ignore
from db_config import get_connection
import logging

logger = logging.getLogger(__name__)

class Service:
    def __init__(self, id, title, price, cleaner_id, view_count=0, shortlist_count=0):
        self.id = id
        self.title = title
        self.price = price
        self.cleaner_id = cleaner_id
        self.view_count = view_count
        self.shortlist_count = shortlist_count

    @staticmethod
    def create_service(title, price, cleaner_id):
        logging.info("Service.create called")

        conn = get_connection()
        cursor = conn.cursor()
        try:
            query = "INSERT INTO services (title, price, cleaner_id) VALUES (%s, %s, %s)"
            cursor.execute(query, (title, price, cleaner_id))
            conn.commit()
            return cursor.lastrowid  # return the new service ID if needed
        except Exception as e:
            print(f"Error creating service: {e}")
            return None
        finally:
            cursor.close()
            conn.close()

    # @staticmethod
    # def get_services_by_cleaner_id(cleaner_id):
    #     logging.info("get_services_by_cleaner_id called")

    #     conn = get_connection()
    #     cursor = conn.cursor()
    #     query = """SELECT id, title, price, view_count, shortlist_count FROM services WHERE cleaner_id = %s AND status = 'active'"""
    #     cursor.execute(query, (cleaner_id,))
    #     rows = cursor.fetchall()
    #     cursor.close()
    #     conn.close()
        
    #     services = []
    #     for row in rows:
    #         service = Service(id=row[0], title=row[1], price=row[2], cleaner_id=cleaner_id)
    #         service.view_count = row[3]
    #         service.shortlist_count = row[4]
    #         services.append(service)
        
    #     return services

    @staticmethod
    def get_services_by_cleaner_id(cleaner_id):
        logging.info("get_services_by_cleaner_id called")
        conn = get_connection()
        cursor = conn.cursor()
        query = """SELECT s.id, s.title, s.price, s.view_count, s.shortlist_count, c.name as category_name 
                FROM services s
                LEFT JOIN category_service_mapping cm ON s.id = cm.service_id
                LEFT JOIN categories c ON cm.category_id = c.id
                WHERE s.cleaner_id = %s AND s.status = 'active'"""
        cursor.execute(query, (cleaner_id,))
        rows = cursor.fetchall()
        cursor.close()
        conn.close()
        
        services = []
        for row in rows:
            service = Service(id=row[0], title=row[1], price=row[2], cleaner_id=cleaner_id)
            service.view_count = row[3]
            service.shortlist_count = row[4]
            service.category = row[5] or 'Uncategorized'
            services.append(service)
        
        return services
    
    # @classmethod
    # def get_service_with_category(cls, service_id):
    #     conn = get_connection()
    #     cursor = conn.cursor(dictionary=True)
    #     try:
    #         query = """
    #             SELECT s.id, s.title, s.price, s.cleaner_id, s.view_count, s.shortlist_count, c.name as category_name 
    #             FROM services s
    #             LEFT JOIN category_service_mapping cm ON s.id = cm.service_id
    #             LEFT JOIN categories c ON cm.category_id = c.id
    #             WHERE s.id = %s
    #         """
    #         cursor.execute(query, (service_id,))
    #         service = cursor.fetchone()
    #         if service:
    #             service['category'] = service.get('category_name', 'Uncategorized')
    #         return service
    #     except Exception as e:
    #         logger.error(f"Error fetching service with category: {str(e)}")
    #         return None
    #     finally:
    #         cursor.close()
    #         conn.close()

    @classmethod
    def get_service_with_category(cls, service_id):
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        try:
            query = """
                SELECT s.id, s.title, s.price, s.cleaner_id, 
                    c.id as category_id, c.name as category_name 
                FROM services s
                LEFT JOIN category_service_mapping cm ON s.id = cm.service_id
                LEFT JOIN categories c ON cm.category_id = c.id
                WHERE s.id = %s
            """
            cursor.execute(query, (service_id,))
            service = cursor.fetchone()
            if service:
                service['category'] = service.get('category_name', 'Uncategorized')
            return service
        except Exception as e:
            logger.error(f"Error fetching service with category: {str(e)}")
            return None
        finally:
            cursor.close()
            conn.close()

    
    @staticmethod
    def search_services_by_cleaner(cleaner_id, query):
        logging.info("search_services_by_cleaner called")

        conn = get_connection()
        cursor = conn.cursor()
        query_string = "SELECT id, title, price FROM services WHERE cleaner_id = %s AND title LIKE %s"
        cursor.execute(query_string, (cleaner_id, f"%{query}%"))
        rows = cursor.fetchall()
        cursor.close()
        conn.close()
        return [Service(id=row[0], title=row[1], price=row[2], cleaner_id=cleaner_id) for row in rows]
    
    @staticmethod
    def delete_by_id(service_id):
        logging.info("delete_by_id called")

        conn = get_connection()
        cursor = conn.cursor()
        try:
            # 1. Delete from category_service_mapping if it exists
            cursor.execute("DELETE FROM category_service_mapping WHERE service_id = %s", (service_id,))
            
            # 2. Delete from shortlisted_services if it exists
            cursor.execute("DELETE FROM shortlisted_services WHERE service_id = %s", (service_id,))
            
            # 3. Finally, delete from services
            cursor.execute("DELETE FROM services WHERE id = %s", (service_id,))
            
            conn.commit()
        except Exception as e:
            print(f"Error deleting service: {e}")
        finally:
            cursor.close()
            conn.close()


    @classmethod
    def update_service(cls, service_id, title, price):
        logging.info("update_service called")

        conn = get_connection()
        cursor = conn.cursor()
        query = """
            UPDATE services
            SET title = %s, price = %s
            WHERE id = %s
        """
        try:
            cursor.execute(query, (title, price, service_id))
            conn.commit()
            return True
        except Exception:
            return False
        finally:
            cursor.close()
            conn.close()

    @classmethod
    def get_by_id(cls, service_id):
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        try:
            query = "SELECT * FROM services WHERE id = %s"
            cursor.execute(query, (service_id,))
            return cursor.fetchone()
        finally:
            cursor.close()
            conn.close()
    
    @staticmethod
    def get_all_services():
        logging.info("get_all_services called")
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
            """
            cursor.execute(query)
            services = cursor.fetchall()
            return services
        except Exception as e:
            print(f"Error fetching services: {e}")
            return []
        finally:
            cursor.close()
            conn.close()

    @staticmethod
    def associate_with_category(service_id, category_id):
        #logging.info("associate_with_category called")
        logging.info(f"associate_with_category called for service_id: {service_id} ::: category_id : {category_id}")


        conn = get_connection()
        cursor = conn.cursor()
        try:
            #query = "UPDATE services SET category_id = %s WHERE id = %s"
            query = "INSERT into category_service_mapping(category_id, service_id) values (%s,%s)"
            cursor.execute(query, (category_id, service_id))
            conn.commit()
        except Exception as e:
            print(f"Error associating service: {e}")
        finally:
            cursor.close()
            conn.close()
        logging.info("associate_with_category ended.....")

    

    @staticmethod
    def get_services_by_category(category_id):
        logging.info("get_services_by_category called")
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
        finally:
            cursor.close()
            conn.close()
    
    # @staticmethod
    # def disassociate_from_category(service_id, category_id):
    #     logging.info("disassociate_from_category called")

    #     conn = get_connection()
    #     cursor = conn.cursor()
    #     query = "DELETE FROM categories WHERE service_id = %s AND category_id = %s"
    #     try:
    #         cursor.execute(query, (service_id, category_id))
    #         conn.commit()
    #         return True
    #     except mysql.connector.Error as err:
    #         print(f"Error disassociating service from category: {err}")
    #         return False
    #     finally:
    #         cursor.close()
    #         conn.close()

    @staticmethod
    def disassociate_from_category(service_id):
        logging.info(f"Disassociating all categories from service {service_id}")
        conn = get_connection()
        cursor = conn.cursor()
        try:
            query = "DELETE FROM category_service_mapping WHERE service_id = %s"
            cursor.execute(query, (service_id,))
            conn.commit()
            return True
        except Exception as e:
            logger.error(f"Error disassociating categories: {str(e)}")
            return False
        finally:
            cursor.close()
            conn.close()

    @staticmethod
    def increment_view_count(service_id):
        logging.info("increment_view_count called")
        conn = get_connection()
        cursor = conn.cursor()
        query = "UPDATE services SET view_count = view_count + 1 WHERE id = %s"
        cursor.execute(query, (service_id,))
        conn.commit()
        cursor.close()
        conn.close()
    
    @staticmethod
    def increment_shortlist_count(service_id):
        logging.info("increment_shortlist_count called")

        conn = get_connection()
        cursor = conn.cursor()
        try:
            query = "UPDATE services SET shortlist_count = shortlist_count + 1 WHERE id = %s"
            cursor.execute(query, (service_id,))
            conn.commit()
        finally:
            cursor.close()
            conn.close()

    @staticmethod
    def get_service_stats(cleaner_id):
        logging.info("get_service_stats called")

        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        try:
            query = """
                SELECT 
                    COUNT(*) AS total_services,
                    SUM(view_count) AS total_views,
                    SUM(shortlist_count) AS total_shortlists
                FROM services
                WHERE cleaner_id = %s
            """
            cursor.execute(query, (cleaner_id,))
            return cursor.fetchone()
        finally:
            cursor.close()
            conn.close()


   

    @staticmethod
    def get_view_count_for_cleaner(service_id, cleaner_id):
        logging.info("get_view_count_for_cleaner called")

        """Get view count only if service belongs to cleaner"""
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        try:
            # Verify ownership and get count in one query
            query = """
                SELECT view_count 
                FROM services 
                WHERE id = %s AND cleaner_id = %s
            """
            cursor.execute(query, (service_id, cleaner_id))
            result = cursor.fetchone()
            return result['view_count'] if result else None
        except Exception as e:
            print(f"Error getting view count: {e}")
            return None
        finally:
            cursor.close()
            conn.close()

    @staticmethod
    def get_shortlist_count_for_cleaner(service_id, cleaner_id):
        logging.info("get_shortlist_count_for_cleaner called")

        """Get shortlist count only if service belongs to cleaner"""
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        try:
            # Verify ownership and get count in one query
            query = """
                SELECT shortlist_count 
                FROM services 
                WHERE id = %s AND cleaner_id = %s
            """
            cursor.execute(query, (service_id, cleaner_id))
            result = cursor.fetchone()
            return result['shortlist_count'] if result else None
        except Exception as e:
            print(f"Error getting shortlist count: {e}")
            return None
        finally:
            cursor.close()
            conn.close()

    

    @staticmethod
    def add_to_shortlist(homeowner_id, service_id):
        logging.info("add_to_shortlist called")

        conn = get_connection()
        cursor = conn.cursor()
        try:
            # Check if already exists
            cursor.execute("SELECT * FROM shortlisted_services WHERE homeowner_id = %s AND service_id = %s", (homeowner_id, service_id))
            if cursor.fetchone():
                return False  # Already shortlisted

            # Insert if new
            query = "INSERT INTO shortlisted_services (homeowner_id, service_id) VALUES (%s, %s)"
            cursor.execute(query, (homeowner_id, service_id))
            conn.commit()
            return True
        except Exception as e:
            print(f"Error adding to shortlist: {e}")
            return False
        finally:
            cursor.close()
            conn.close()


    @classmethod
    def get_all_history(cls, cleaner_id):
        """Get all service history for a cleaner with joined data"""
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        try:
            query = """
                SELECT 
                    sh.id,
                    s.title AS service_title,
                    a_cleaner.first_name AS cleaner_first_name,
                    a_cleaner.last_name AS cleaner_last_name,
                    a_homeowner.first_name AS homeowner_first_name,
                    a_homeowner.last_name AS homeowner_last_name,
                    sh.booking_date,
                    sh.status
                FROM service_history sh
                JOIN services s ON sh.service_id = s.id
                JOIN accounts a_cleaner ON sh.cleaner_id = a_cleaner.id
                JOIN accounts a_homeowner ON sh.homeowner_id = a_homeowner.id
                WHERE sh.cleaner_id = %s
                ORDER BY sh.booking_date DESC
            """
            cursor.execute(query, (cleaner_id,))
            return cursor.fetchall()
        finally:
            cursor.close()
            conn.close()
    
 

    @staticmethod
    def search_history(cleaner_id, service_title, start_date, end_date):
        """
        Search for a cleaner's service history with filters.
        Args:
            cleaner_id: ID of the cleaner.
            service_title: The service title to filter.
            start_date: The start date to filter.
            end_date: The end date to filter.
        Returns:
            A list of services matching the filter criteria.
        """
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        try:
            # Base query
            query = """
                SELECT 
                    sh.id,
                    s.title AS service_title,
                    a_cleaner.first_name AS cleaner_first_name,
                    a_cleaner.last_name AS cleaner_last_name,
                    a_homeowner.first_name AS homeowner_first_name,
                    a_homeowner.last_name AS homeowner_last_name,
                    sh.booking_date,
                    sh.status
                FROM service_history sh
                JOIN services s ON sh.service_id = s.id
                JOIN accounts a_cleaner ON sh.cleaner_id = a_cleaner.id
                JOIN accounts a_homeowner ON sh.homeowner_id = a_homeowner.id
                WHERE sh.cleaner_id = %s
            """
            # Add filters to the query dynamically
            params = [cleaner_id]

            # Add filters based on parameters provided
            if service_title:
                query += " AND s.title LIKE %s"
                params.append(f"%{service_title}%")
            if start_date:
                query += " AND sh.booking_date >= %s"
                params.append(start_date)
            if end_date:
                query += " AND sh.booking_date <= %s"
                params.append(end_date)

            query += " ORDER BY sh.booking_date DESC"

            cursor.execute(query, params)
            return cursor.fetchall()

        except Exception as e:
            raise Exception(f"Failed to search history: {str(e)}")
        finally:
            cursor.close()
            conn.close()

    @classmethod
    def get_all_homeowner_history(cls, homeowner_id):
        """Get all service history for a homeowner with joined data"""
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        try:
            query = """
                SELECT 
                    sh.id,
                    s.title AS service_title,
                    a_cleaner.first_name AS cleaner_first_name,
                    a_cleaner.last_name AS cleaner_last_name,
                    a_homeowner.first_name AS homeowner_first_name,
                    a_homeowner.last_name AS homeowner_last_name,
                    sh.booking_date,
                    sh.status
                FROM service_history sh
                JOIN services s ON sh.service_id = s.id
                JOIN accounts a_cleaner ON sh.cleaner_id = a_cleaner.id
                JOIN accounts a_homeowner ON sh.homeowner_id = a_homeowner.id
                WHERE sh.homeowner_id = %s
                ORDER BY sh.booking_date DESC
            """
            cursor.execute(query, (homeowner_id,))
            return cursor.fetchall()
        finally:
            cursor.close()
            conn.close()

    @staticmethod
    def search_history_for_homeowner(homeowner_id, service_title, start_date, end_date):
        """
        Search for a homeowner's past bookings with optional filters.
        
        Args:
            homeowner_id: ID of the homeowner.
            service_title: Optional title to filter.
            start_date: Optional start date.
            end_date: Optional end date.
        
        Returns:
            List of matching service history records.
        """
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        try:
            query = """
                SELECT 
                    sh.id,
                    s.title AS service_title,
                    a_cleaner.first_name AS cleaner_first_name,
                    a_cleaner.last_name AS cleaner_last_name,
                    a_homeowner.first_name AS homeowner_first_name,
                    a_homeowner.last_name AS homeowner_last_name,
                    sh.booking_date,
                    sh.status
                FROM service_history sh
                JOIN services s ON sh.service_id = s.id
                JOIN accounts a_cleaner ON sh.cleaner_id = a_cleaner.id
                JOIN accounts a_homeowner ON sh.homeowner_id = a_homeowner.id
                WHERE sh.homeowner_id = %s
            """
            params = [homeowner_id]

            if service_title:
                query += " AND s.title LIKE %s"
                params.append(f"%{service_title}%")
            if start_date:
                query += " AND sh.booking_date >= %s"
                params.append(start_date)
            if end_date:
                query += " AND sh.booking_date <= %s"
                params.append(end_date)

            query += " ORDER BY sh.booking_date DESC"

            cursor.execute(query, params)
            return cursor.fetchall()

        except Exception as e:
            raise Exception(f"Failed to search homeowner history: {str(e)}")
        finally:
            cursor.close()
            conn.close()

    @staticmethod
    def get_view_count(service_id):
        conn = get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute("SELECT view_count FROM services WHERE id = %s", (service_id,))
            result = cursor.fetchone()
            return result[0] if result else 0
        finally:
            cursor.close()
            conn.close()


